# loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) creado por el usuario loom-draft a partir del checkpoint GGUF cuantizado de mradermacher `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-GGUF`. El modelo subyacente es una variante "abliterated" de Qwen3-30B-A3B-Instruct-2507, un MoE de 30 000 millones de parámetros totales y 3 000 millones activos, con contexto extendido a 40 960 tokens en este paquete. La variante Huihui busca eliminar los mecanismos de rechazo del ajuste instructivo original, orientándola a usos donde se requiere menos censura en las respuestas.

La relevancia de esta publicación radica en el soporte para hardware AMD mediante el runtime Loom de ROCm (`hrx-loom`), orientado a GPUs Strix Halo en lugar de CUDA. El paquete incluye medidas de rendimiento frente a llama.cpp ROCm en runners Strix Halo a 85 W, con velocidades de decodificación de 86,9 tok/s en contexto corto y 26,3 tok/s a 32k, y cifras de prefill entre 655 y 1720 tok/s según longitud del documento.

Se trata de una publicación de borrador (draft runtime) generada automáticamente con `loom-port` sin intervención de un LLM, con 40 descargas y cero "likes" en el momento de la consulta. Las pruebas de corrección de kernels (`kernel_tests`) y de comparación con referencia llama.cpp (`golden`) aparecen como "no evidence", por lo que su fiabilidad numérica todavía no está validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3-30B-A3B), según el modelo base |
| Parametros totales | 30,5 mil millones (30B) según nomenclatura del modelo base |
| Parametros activos | 3,3 mil millones (3B, A3B) |
| Longitud de contexto | 40 960 tokens por petición en el paquete Loom (contexto nativo del modelo base no disponible en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) empaquetado como programa Loom |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF cuantizado Q4_K_M empaquetado como `.loom` |
| Salida máxima por petición | 4 096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` compatible con OpenAI |
| Tamaño del repositorio | 0,0 GB (según Hugging Face; aparentemente los pesos no se alojan en este repo) |

## Arquitectura y entrenamiento

El paquete reutiliza sin modificar el GGUF `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1-Q4_K_M.gguf`, por lo que la arquitectura y el entrenamiento corresponden al modelo base. Qwen3-30B-A3B es un transformer con mezcla de expertos (MoE) con 30 000 millones parámetros totales y 3 000 millones activos por token. La variante "Instruct-2507" es la iteración de julio de 2025 del ajuste instructivo de Qwen3, y "abliterated" indica un proceso de edición de pesos que minimiza la dirección de rechazo, aplicado por el usuario Huihui-ai.

El repositorio en sí es un artefacto de conversión: `loom-port` (commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85`) genera los programas `.loom` y el `model.json` a partir del GGUF, sin bucle de LLM ni ajuste adicional. No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset, RLHF/DPO ni innovaciones del entrenamiento original en esta búsqueda. Tampoco se confirma si el modelo base usa decodificación especulativa con cabeza MTP; la propia model card indica que "no MTP head in the GGUF y no drafter published for this exact model", por lo que la decodificación especulativa queda marcada como "no aplicable" en el paquete Loom.

La capa Loom ejecuta internamente kernels generados para AMDGPU/Strix Halo, con dos parámetros clave de servicio: `completion_spin_ns=4294967295` (espera activa de finalización GPU) y `--pool_backing=fixed` (reserva fija del presupuesto de memoria). No se han ejecutado pruebas unitarias de esos kernels ni comparaciones golden contra llama.cpp.

## Capacidades

- Generación de texto en chat multi-turno mediante API compatible OpenAI (`/v1/chat/completions`).
- Contexto de 40 960 tokens por petición, útil para documentos largos.
- Modelo instructivo con ajuste "abliterated" que elimina parte de los mecanismos de rechazo del Qwen3-30B-A3B-Instruct-2507 original.
- Capacidades de razonamiento/código/matemáticas dependientes del modelo base Qwen3; no verificadas en esta ficha.
- Tool calling / function calling: no determinado según la tabla de características del autor.
- Razonamiento o modo "thinking": no determinado según la tabla de características (la model card no confirma si las etiquetas think están disponibles).
- Esfuerzo de razonamiento configurable: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP y sin drafter publicado para este modelo).
- Entrada de imagen: no aplicable. Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidad multi-idioma: no disponible en esta ficha.

## Casos de uso

- Despliegue en GPUs AMD Strix Halo: es el caso de uso literal del paquete. El `model.json` y los `.loom` permiten servir el modelo con `loom-serve` o Lemonade sin necesidad de recompilar el GGUF ni recurrir a CUDA, alcanzando 86,9 tok/s en decodificación de contexto corto a 85 W en los runners DevLab.
- Generación de texto en asistentes locales con contexto largo: con 40 960 tokens por petición se pueden cargar documentos extensos en un único prompt; el margen de prefill a 16k (1031,8 tok/s) y a 32k (655,2 tok/s) frente a llama.cpp indica que la ventaja de Loom se reduce pero se mantiene competitiva.
- Evaluación experimental de runtimes: útil para investigadores que comparan motores de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo GGUF y mismo hardware; el paquete incluye la metodología, los argumentos de llama.cpp (`-ngl 99 -cram 0 -c 65536 -np 1`) y los resultados en `info.json`.
- Integración en Lemonade: el repositorio se puede instalar con `lemonade pull loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-loom`, pensado para usuarios de Lemonade Server que quieran añadir un modelo MoE de 30B sin cabecera CUDA.
- Experimentos de red teaming o generación sin rechazo: el ajuste abliterated reduce negativas, resultando útil en estudios controlados de seguridad de modelos, aunque con las advertencias descritas más abajo.
- Prototipado de agentes en una sola petición concurrente: la API OpenAI-like permite encajar este servicio en un cliente tipo OpenAI sin modificar el código, aunque la limitación a una petición concurrente lo hace apto solo para desarrollo o pruebas, no para producción de alto tráfico.

## Benchmarks y rendimiento

Los únicos datos publicados en el repositorio son las medidas propias de Loom frente a llama.cpp ROCm `b1413` en runners AMD DevLab Dispatch Strix Halo a 85 W, sobre el mismo GGUF, con mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 86,9 | +10 % |
| Decode tok/s, contexto 2k | 76,4 | +5 % |
| Decode tok/s, contexto 32k | 26,3 | -28 % |
| Prefill tok/s, documento 1k | 1652,7 | -1 % |
| Prefill tok/s, documento 2k | 1720,1 | +3 % |
| Prefill tok/s, documento 8k | 1468,8 | +1 % |
| Prefill tok/s, documento 16k | 1031,8 | -9 % |
| Prefill tok/s, documento 32k | 655,2 | -19 % |
| 4 streams, decode agregado | no registrado | no registrado |
| Decodificación especulativa | no aplicable | no aplicable |

Metodología: Loom servido con `completion_spin_ns=4294967295` y `--pool_backing=fixed`; llama.cpp ROCm `b1413` con `-ngl 99 -cram 0 -c 65536 -np 1`; medición del cliente para Loom y del servidor para llama.cpp; drafting desactivado en ambos motores. Roofline no calculado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MATH, etc.) en la información disponible; las únicas cifras son las de throughput arriba indicadas.

## Requisitos de hardware

- VRAM estimada: no disponible en la información del repositorio (el GGUF Q4_K_M de un MoE 30B ronda normalmente los 18-20 GB, pero esta cifra no se ha publicado en la ficha revisada y no debe tomarse como dato del autor).
- GPU objetivo explícita: AMD Strix Halo (APU con memoria unificada), medida en runners AMD DevLab Dispatch (X2-LA03-S01-D08).
- GPU recomendadas según el autor: no disponibles; la única plataforma validada en las medidas es Strix Halo con ROCm/`hrx-system`.
- Compatibilidad con GPUs consumer NVIDIA/CUDA: no disponible en esta publicación, que está orientada a AMDGPU.
- Opciones de despliegue proporcionadas: `hrx-loom` (`loom-fetch` y `loom-serve`), y Lemonade Server (`lemonade pull loom-draft/...`).
- Aviso: las versiones publicadas `hrx-loom 0.3.0` y Lemonade actuales no pueden servir este paquete; requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parámetros de servicio relevantes: `completion_spin_ns=4294967295` (espera activa; consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (memoria reservada up-front).
- Latencia y throughput: consultar la tabla de la sección anterior; a 85 W en Strix Halo, decodificación entre 26,3 y 86,9 tok/s y prefill entre 655 y 1720 tok/s según longitud.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en este repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom (Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated Q4_K_M) | 30B totales / 3B activos | 40 960 tokens (preset Loom) | 86,9 tok/s decode corto; prefill 1652 tok/s 1k | MIT | Hugging Face (loom-draft) |
| llama.cpp ROCm `b1413` sobre el mismo GGUF | 30B / 3B | hasta 65 536 según `-c 65536` | Punto de comparación; Loom tiene entre -28 % y +10 % según fila | MIT | GitHub (llama.cpp) |
| Lemonade Server | Depende del modelo | Depende del preset | No puede servir este paquete en su versión actual | Variable | lemonade-server.ai |
| Qwen3-30B-A3B-Instruct-2507 original | 30B / 3B | Contexto nativo del modelo base (no disponible en esta búsqueda) | Sin datos en este repo | Qwen (no verificada en esta búsqueda) | Hugging Face |

No se han publicado comparativas frente a otros modelos de la misma categoría (por ejemplo, otras variantes MoE de ~30B) en la información disponible.

## Limitaciones y advertencias

- Estado "draft": las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no sirven este paquete; requiere compilar `loom-serve` desde un commit concreto de `loom-port` (`85a695125d`). Considerarlo inestable para producción.
- Correctitud no verificada: la model card marca como "no evidence" las pruebas `kernel_tests` (respecto a implementaciones de referencia) y `golden` (greedy tokens y top-5 log-probs frente a llama.cpp ROCm en prompts cortos y documentos de 1k a 32k). No hay garantía de que la salida coincida bit-a-bit con llama.cpp.
- Rendimiento inferior en contextos largos: -28 % en decode a 32k y -19 % en prefill a 32k frente al mejor llama.cpp medido; mala elección si el caso de uso depende de prompts muy extensos.
- Abliterated: el ajuste elimina parte de los mecanismos de rechazo. Aumenta el riesgo de generar contenido sensible, ofensivo o inseguro que el Qwen3-30B-A3B-Instruct-2507 original rechazaría; requiere filtrado y evaluación de seguridad propios antes de cualquier uso público.
- Riesgo de alucinación: no evaluado en esta publicación ni documentado; presúmase el riesgo típico de un modelo instructivo de 30B sin datos de evaluación de factualidad.
- Idiomas soportados: no disponible; aunque la familia Qwen3 suele ser multilingüe, esta ficha no confirma cobertura.
- Licencia MIT en este paquete: la licencia del modelo base Qwen3 y de la variante Huihui no se verifica en esta búsqueda; conviene comprobar la licencia original antes de un uso comercial.
- Repositorio sin pesos visibles: "tamaño del repo 0.0 GB"; el paquete enlaza al GGUF externo de mradermacher y no lleva pesos incrustados, por lo que la descarga depende de ese repositorio.
- Concurrencia limitada a una petición: la suma de tokens por segundo con 4 streams no está registrada; no se ha publicado el dato.
- Sin tool calling ni modo thinking confirmados: ambos quedan como "not determined"; no asumir compatibilidad con frameworks de agentes hasta verificarlo.
- Muestreo no determinado: la configuración de temperatura/top-p/top-k no está documentada en la card.
- Plataforma: sólo validado en AMD Strix Halo con ROCm; en NVIDIA/CUDA no hay instrucciones ni rendimiento medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-GGUF
- Repositorio de `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecución DevLab citada: https://github.com/loom-fun/loom-port/actions/runs/50742233213
