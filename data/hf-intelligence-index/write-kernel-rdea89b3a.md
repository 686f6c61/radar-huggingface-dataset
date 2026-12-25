# hf-intelligence-index/write-kernel-rdea89b3a

## Resumen

`hf-intelligence-index/write-kernel-rdea89b3a` es un repositorio de Hugging Face que no contiene un checkpoint de un modelo de lenguaje, sino un kernel CUDA precompilado llamado Nucleus, orientado a realizar muestreo top-p por lotes sobre GPUs NVIDIA con arquitectura Ampere de gama media, en concreto SM 8.6 (A10G). Lo publica la cuenta `hf-intelligence-index` bajo licencia MIT y con las etiquetas `cuda`, `pytorch` y `sampling`.

El problema que resuelve es la seleccion de un token por fila a partir de logits y parametros de muestreo (`temperature`, `top_p` y un numero uniforme `u`), devolviendo un tensor int64 de forma `[batch]`. La implementacion evita compilacion en tiempo de ejecucion, dependencias del toolkit CUDA, readback al host e RNG interno, lo que la hace adecuada para integrarse en pipelines de inferencia de baja latencia donde el generador de numeros aleatorios se gestiona fuera del kernel.

Es relevante ahora porque los kernels de muestreo suelen ser cuellos de botella en decodificacion autoregresiva con lotes grandes, y este repositorio ofrece una variante precompilada para SM 8.6, Linux x86-64, CPython 3.12 y PyTorch 2.16.0+cu132, probada con `kernels` 0.19.3. El tamano del repositorio es de 0,0 GB segun la metadata de Hugging Face, coherente con un artefacto de compilacion pequeno y no con pesos de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: kernel CUDA de muestreo top-p por lotes (`top_p_sample`) con variantes histogram, resident, walk y general |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no es un modelo de pesos); acepta logits en float32, float16 y bfloat16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de kernel precompilado; directorio `build/` con codigo nativo `sm_86` y metadatos con digests) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos: el repositorio contiene un binding de PyTorch (`src/bindings.cpp` y `src/nucleus.cu`) y cuatro rutas de ejecucion CUDA. `src/histogram.cuh` trata filas largas y alineadas de 16 bits resumiendo tiles por bloque, representando la cola negativa comun con conteos exactos de valores nativos de logit en lugar de representantes redondeados; un segundo kernel combina los resumenes, selecciona un logit y una cuota de sus empates, y calcula masas por tile, releyendo solo el tile muestreado. `src/resident.cuh` mantiene los logits en registros y memoria compartida para filas medianas alineadas en float32, localizando la bin de probabilidad frontera con un histograma ponderado replicado y refinando por los bits reales del logit; usa sumas atomicas enteras para que el resultado no dependa del orden de insercion. `src/walk.cuh` recorre prefijos de masa ordenados por indice y conteos de empates para reducir el sorteo a un tile, a un grupo de vectores del tamano de un warp y finalmente a un token. `src/general.cuh` es la ruta de espacio de trabajo constante con biseccion sobre claves float ordenadas, pensada para tamanos impares, almacenamiento no alineado y distribuciones fuera del rango de las rutas compactas; el desbordamiento nunca provoca truncamiento, sino el cambio a la ruta general.

El contrato exige entradas contiguas, en un mismo dispositivo y de solo lectura; `logits` es `[batch, vocab]` en float32, float16 o bfloat16, sin NaN ni +inf, con `-inf` como mascara y al menos una entrada finita por fila; `temperature`, `top_p` y `u` son float32 de forma `[batch]`, respectivamente no negativa, en `[0, 1]` y en `[0, 1)`. Con temperatura cero o top-p cero se elige el primer maximo; en caso contrario se ordena por logit decreciente con empates resueltos por indice creciente, se toma el prefijo mas corto que alcanza la masa `top_p` de la softmax escalada por temperatura (top-p igual a 1 conserva todo) y se recorre ese subconjunto por indice creciente devolviendo el primer token cuya masa acumulada supera estrictamente `u` veces la masa del subconjunto. El algoritmo es determinista dadas las entradas, con tolerancia pretendida de `1e-5` de la masa total frente a una referencia en float64.

## Capacidades

- Muestreo top-p por lotes: devuelve `[batch]` tokens int64 a partir de logits `[batch, vocab]`, con temperatura, top-p y uniforme por fila.
- Ejecucion asincrona sobre el stream CUDA actual de PyTorch, sin sincronizacion ni readback al host.
- Soporte de mascaras mediante entradas `-inf` en los logits.
- Determinismo respecto a las entradas, con independencia del orden de insercion de candidatos en la ruta resident.
- Compatibilidad con streams CUDA no predeterminados, comprobada en `python test.py`.
- Sin RNG interno: el generador de numeros aleatorios (`u`) se aporta desde fuera.
- Sin compilacion en tiempo de ejecucion ni dependencia del toolkit CUDA en explotacion.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Decodificacion autoregresiva en servidores de inferencia: sustituir el muestreo top-p de PyTorch por este kernel precompilado para SM 8.6 reduce el coste de la fase de seleccion de token cuando el lote es grande, al evitar readback al host y RNG interno.
- Servicio en GPUs A10G (SM 8.6) en Linux x86-64: el repositorio incluye el directorio `build/torch216-cxx11-cu132-x86_64-linux/`, suficiente para usar el binario sin compilar, lo que simplifica el despliegue en entornos con PyTorch 2.16.0+cu132 y CPython 3.12.
- Integracion con generadores de numeros aleatorios externos y reproducibles: al recibir `u` como tensor, el pipeline puede fijar semillas fuera del kernel y garantizar reproducibilidad extremo a extremo en evaluaciones.
- Decodificacion especulativa o verificacion por lotes: la salida `[batch]` y la ejecucion asincrona encajan con esquemas donde se muestrean varias filas (candidatos, prefijos o beams) en una sola llamada sobre el stream actual.
- Ajuste fino de experimentos de muestreo: con temperatura cero o top-p cero se selecciona el primer maximo, util para modos codiciosos dentro de la misma API y para comparar configuraciones de `top_p` por fila.
- Pruebas de regresion numerica en pipelines propios: `python test.py` cubre mascaras, empates repartidos entre varios tiles, streams no predeterminados y preservacion de entradas, lo que sirve como base de verificacion al actualizar PyTorch o drivers.
- Reconstruccion en entornos controlados: `python build.py` permite regenerar el codigo nativo `sm_86` con PyTorch 2.16, Python 3.12, g++ 13 y CUDA 13.2 (`nvidia-cuda-nvcc==13.2.86` con `nvidia-cuda-crt` y `nvidia-nvvm` equivalentes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA con arquitectura SM 8.6; el caso objetivo declarado es la A10G. El build emite codigo nativo `sm_86`, por lo que no hay garantia de ejecucion en otras arquitecturas sin reconstruir.
- VRAM: no se indica una cifra concreta; el consumo depende de la forma `[batch, vocab]` y del tipo de los logits (float32, float16 o bfloat16). Las rutas `histogram` y `resident` evitan materializar estructuras auxiliares de mayor tamano que la entrada, y `resident` mantiene los logits en registros y memoria compartida.
- Cabe en GPU de consumo: no disponible; los tags y el contrato apuntan a SM 8.6, que no corresponde a las RTX de consumo de esa generacion en sentido estricto, y no se menciona soporte para otras arquitecturas.
- Entorno: Linux x86-64, CPython 3.12, PyTorch 2.16.0+cu132, `kernels` 0.19.3. Para reconstruir: cabeceras de Python, g++ 13 y CUDA 13.2 (`CUDA_HOME` o el directorio `nvidia/cu13` en site-packages).
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` y `kernels.get_local_kernel(Path(repo)).top_p_sample`; tambien se puede pasar directamente la raiz que contiene `build/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | write-kernel-rdea89b3a (Nucleus) | Muestreo top-p de PyTorch | Alternativas de kernels de muestreo |
|---|---|---|---|
| Tipo | Kernel CUDA precompilado | Implementacion de referencia en PyTorch | no disponible |
| Parametros / contexto | no aplica | no aplica | no aplica |
| Licencia | MIT | BSD-3-Clause (segun PyTorch; no indicado en la informacion) | no disponible |
| Disponibilidad | Repositorio de Hugging Face con build `sm_86` | Incluida en PyTorch | no disponible |
| Rendimiento | Sin datos publicados | Sin datos publicados en la informacion | no disponible |

## Limitaciones y advertencias

- No es un modelo: no genera texto ni dispone de pesos, tokenizador, contexto o capacidades linguisticas.
- Restriccion de hardware: el binario precompilado emite codigo nativo `sm_86`; en otras arquitecturas hay que reconstruir o no funcionara.
- Restriccion de entorno: Linux x86-64, CPython 3.12, PyTorch 2.16.0+cu132 y `kernels` 0.19.3; otras versiones requieren recompilacion.
- Precedencia numerica: reducciones, exponenciacion y bining de probabilidades tienen precision finita; no se garantiza coincidencia bit a bit con una referencia en float64 en sorteos o cortes sobre fronteras de redondeo, con tolerancia pretendida de `1e-5` de la masa total.
- Contrato estricto de entradas: logits contiguos, sin NaN ni +inf, con al menos una entrada finita por fila; `temperature` no negativa; `top_p` en `[0, 1]`; `u` en `[0, 1)`. No se reutiliza estado por fila entre llamadas.
- No hay RNG interno: el llamante debe suministrar `u` y asumir la gestion de aleatoriedad y semillas.
- Lazos de empate: un grupo empatado puede dividirse al alcanzar `top_p`, por lo que el resultado depende del desempate por indice creciente.
- Rendimiento variable: en la ruta `general` la velocidad depende de la forma y de la distribucion; los desbordamientos o distribuciones fuera del rango de la representacion derivan a esa ruta.
- Uso comercial: la licencia MIT permite uso comercial sin restricciones explicitas adicionales, aunque el modelo card no detalla avisos de patentes ni condiciones especificas de NVIDIA para el codigo generado.
- Sin resultados de benchmarks: no hay mediciones publicadas de latencia ni throughput que respalden decisiones de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/write-kernel-rdea89b3a
- Documentacion de `huggingface_hub` (`snapshot_download`): https://huggingface.co/docs/huggingface_hub
- Paquete `kernels`: https://pypi.org/project/kernels/
- PyTorch: https://pytorch.org/
- CUDA Toolkit: https://developer.nvidia.com/cuda-toolkit
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
