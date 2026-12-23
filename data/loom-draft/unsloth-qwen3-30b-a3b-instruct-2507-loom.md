# loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom

## Resumen

`loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF`, en su variante `Qwen3-30B-A3B-Instruct-2507-UD-Q4_K_XL.gguf`. El autor del paquete es `loom-draft`, y los pesos subyacentes corresponden al modelo Qwen3-30B-A3B-Instruct-2507 de Qwen (Alibaba), un modelo de mezcla de expertos (MoE) de 30.000 millones de parametros totales con aproximadamente 3.000 millones activos por token.

El paquete no contiene pesos nuevos ni un ajuste fino: es una portabilidad del GGUF original al runtime Loom, orientado a GPUs AMD (en concreto Strix Halo) mediante ROCm y el proyecto `hrx-system`. Su relevancia es de infraestructura mas que de modelado: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve` o Lemonade, con mediciones publicadas frente a llama.cpp ROCm.

Se trata de una publicacion en estado de borrador ("Draft runtime"): los programas se generaron con `loom-port` en el commit `85a695125d`, compilado contra `ROCm/hrx-system` en `cffb8e5e85`, y la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, heredada de Qwen3-30B-A3B-Instruct-2507 (detalle interno no disponible en la informacion proporcionada) |
| Parametros totales | 30.000 millones (segun el identificador del modelo base) |
| Parametros activos | 3.000 millones (segun el identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (unsloth dynamic quant); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` y tarjeta `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-30B-A3B-Instruct-2507, es un transformer de mezcla de expertos con 30.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La informacion proporcionada no detalla el numero de capas, el numero de expertos, la dimension de atencion ni la composicion del dataset de entrenamiento, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas adicionales del modelo base.

El paquete Loom en si no modifica los pesos: traduce el GGUF `Qwen3-30B-A3B-Instruct-2507-UD-Q4_K_XL.gguf` a un conjunto de programas ejecutables por el runtime `hrx-system` sobre ROCm. La generacion se hizo con `loom-port` (solo el generador, sin LLM en el bucle). El preset expone un contexto de 40.960 tokens por peticion, una concurrencia de 1 peticion simultanea y un maximo de 4.096 tokens de salida. El paquete incluye opciones de servido como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). La decodificacion especulativa figura como no aplicable en las mediciones publicadas.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo de pensamiento: el paquete lo marca como "not determined"; la model card no confirma el soporte de etiquetas think en este runtime.
- Tool calling / function calling: marcado como "not determined" en la tabla de caracteristicas del paquete.
- Capacidades de agente y razonamiento multi-paso: no determinadas en este paquete.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Entrada de imagen: no aplicable. Entrada o salida de audio: no aplicable.
- Muestreo: marcado como "not determined".
- Concurrencia: 1 peticion concurrente; maximo de 4.096 tokens de salida por peticion.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar el codigo de aplicacion.
- Asistente de desarrollo en estacion de trabajo con iGPU AMD: con 40.960 tokens de contexto por peticion se pueden pegar ficheros y fragmentos de repositorio en una misma conversacion, siempre que se acepte la concurrencia de 1 peticion.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens admite resumenes y preguntas sobre documentos de decenas de miles de tokens; las mediciones de prefill muestran 1.683 tok/s con 1k de documento y 673 tok/s con 32k.
- Evaluacion comparativa de runtimes en AMD: el paquete incluye cifras de decode y prefill frente a llama.cpp ROCm `b1413`, util para decidir entre motores en el mismo hardware y el mismo GGUF.
- Prototipado de pipelines de generacion de codigo o texto con cuantizacion Q4_K_XL: al ser una cuantizacion dinamica de unsloth, reduce el espacio de memoria frente a Q8 o FP16, a costa de la precision que se detalla en las advertencias.
- Integracion en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion interna, aunque conviene verificar la licencia del modelo base Qwen3-30B-A3B-Instruct-2507 antes de uso comercial.

## Benchmarks y rendimiento

Las unicas mediciones publicadas son de rendimiento del runtime Loom frente a llama.cpp ROCm `b1413`, sobre AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W, mismo GGUF y mismos prompts. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 87,6 | +10 % |
| Decode tok/s, contexto de 2k | 76,5 | +5 % |
| Decode tok/s, contexto de 32k | 27,0 | -27 % |
| Prefill tok/s, documento de 1k | 1.683,4 | -9 % |
| Prefill tok/s, documento de 2k | 1.721,6 | -2 % |
| Prefill tok/s, documento de 8k | 1.530,9 | +0 % |
| Prefill tok/s, documento de 16k | 1.058,3 | -10 % |
| Prefill tok/s, documento de 32k | 673,1 | -20 % |
| 4 flujos, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La seccion de correccion del paquete marca como "no evidence" las puertas `kernel_tests`, `golden`, `compare` y `kl`.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada), mediante ROCm y `hrx-system`. Las mediciones se hicieron en runners AMD DevLab Dispatch Strix Halo a 85 W.
- VRAM estimada: no disponible de forma explicita. El paquete usa un GGUF `UD-Q4_K_XL` de un modelo MoE de 30.000 millones de parametros totales; el preset admite `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- GPU NVIDIA: no soportadas por este paquete, que apunta a `amdgpu://` en el runtime Loom.
- Cabe en GPU de consumo: si, en iGPU AMD Strix Halo con memoria unificada; no hay datos para GPUs de consumo NVIDIA con este runtime.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom`) y compilacion manual de `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput estimado: 87,6 tok/s de decode con prompt corto, 76,5 tok/s con 2k de contexto y 27,0 tok/s con 32k; prefill entre 673 y 1.721 tok/s segun longitud del documento.
- Latencia: no disponible de forma explicita; puede inferirse a partir del throughput de decode y prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom` | 30B totales / 3B activos | 40.960 tokens por peticion | 87,6 tok/s decode (Strix Halo, Q4_K_XL) | MIT | Paquete Loom en HF; runtime en borrador |
| `unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF` | 30B totales / 3B activos | no disponible | Referencia GGUF del mismo modelo; medido con llama.cpp ROCm `b1413` | no disponible en la informacion | Publicado en HF |
| Qwen3-30B-A3B-Instruct-2507 (original) | 30B totales / 3B activos | no disponible | no disponible | no disponible | Publicado por Qwen |

La comparativa se limita al mismo modelo en distintos empaquetados, porque la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria. No hay datos de benchmarks de calidad que permitan comparar frente a otros modelos de 30B.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` en el commit `85a695125d`; la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por peticion en el preset.
- El contexto por peticion queda fijado en 40.960 tokens; el contexto nativo del modelo base no se documenta en la informacion disponible.
- Tool calling, razonamiento con etiquetas think y muestreo figuran como "not determined": no hay evidencia de que funcionen en este runtime.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Rendimiento degradado en contexto largo: -27 % en decode con 32k y -20 % en prefill con 32k frente al mejor llama.cpp.
- La cuantizacion `UD-Q4_K_XL` introduce perdida de precision frente a FP16; no se publican mediciones de calidad que cuantifiquen el impacto.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia MIT en el paquete, pero la licencia del modelo base Qwen3-30B-A3B-Instruct-2507 no se detalla en la informacion; conviene verificarla antes de uso comercial.
- El paquete solo apunta a GPUs AMD (`amdgpu://`); no hay soporte documentado para NVIDIA.
- La opcion `completion_spin_ns=4294967295` usa CPU mientras hay trabajo en GPU en vuelo, lo que puede afectar a despliegues con CPU limitada.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de generacion: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark: https://github.com/loom-fun/loom-port/actions/runs/50667709970
