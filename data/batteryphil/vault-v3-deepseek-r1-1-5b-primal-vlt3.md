# batteryphil/VAULT-v3-DeepSeek-R1-1.5B-PRIMAL-VLT3

## Resumen

VAULT-v3-DeepSeek-R1-1.5B-PRIMAL-VLT3 es un paquete de inferencia y cuantizacion extrema del modelo DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario batteryphil. Distribuye el modelo como binarios unicos `.vlt3` acompanados de un runtime de inferencia en C99 sin dependencias (`runtime/vault3_host`) y un lanzador en Python (`run_chat.py`), con el objetivo de ejecutar razonamiento de tipo R1 en CPU con huella de memoria inferior a 1 GB en su variante de 2 bits.

El paquete ofrece cinco niveles de cuantizacion: 8 bits (`V3_Q8_0`, 1.77 GiB), 4 bits (`V3_P4_0`, 1.18 GiB), 2 bits (`V3_Q2_0`, 650 MiB), 1,58 bits hibrido y 1,58 bits ternario puro. El autor reporta velocidades de 43 a 59 tokens por segundo en CPU de 24 hilos y una cache KV de memoria constante (`O(1)`) declarada para contextos de 100K o mas tokens, ademas de un procedimiento de "uncensoring" en espacio de pesos (`WSP`).

La relevancia de este repositorio es fundamentalmente experimental: propone tecnicas de cuantizacion basadas en tablas de busqueda armonico-primas (`PRIMAL`), transformada de Walsh-Hadamard de 128 puntos y ternarizacion post-entrenamiento, con mediciones propias sobre GSM8K y WikiText-2. No es un modelo nuevo, sino un derivado cuantizado y modificado del destilado de 1.5B de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de DeepSeek-R1-Distill-Qwen-1.5B); cuantizacion con tablas armonico-primas y ternarizacion post-entrenamiento |
| Parametros totales | 1.5B (modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto nativo del modelo base no disponible; el autor declara cache KV `O(1)` y pruebas NIAH hasta 100K tokens |
| Tipos de cuantizacion | 8-bit (`V3_Q8_0`), 4-bit (`V3_P4_0`), 2-bit (`V3_Q2_0`), 1.58-bit hibrido (`T1_58_HYBRID`), 1.58-bit ternario puro (`T1_58_PURE`) |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | `bartsch-personal-free-5pct-commercial` (licencia "other" personalizada, archivo LICENSE en el repo) |
| Formato de pesos | Binarios propietarios `.vlt3` (no safetensors ni GGUF); runtime C99 propio `runtime/vault3_host` |
| Tamano del repositorio | 5.1 GB |
| Modelo base | batteryphil/VAULT-v3-DeepSeek-R1-1.5B-PRIMAL y deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Pipeline | text-generation |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.5B parametros obtenido por destilacion de trazas de razonamiento de DeepSeek-R1 sobre la base Qwen-1.5B. Este repositorio no reentrena el modelo desde cero: aplica un proceso de cuantizacion post-entrenamiento sobre un derivado previo (`VAULT-v3-DeepSeek-R1-1.5B-PRIMAL`).

Las innovaciones tecnicas declaradas por el autor son tres. Primero, `PRIMAL` (Prime-Harmonic LUT), una cuantizacion mediante tablas de busqueda en rejillas armonico-primas con estados enteros de entrenamiento. Segundo, para la variante de 2 bits, una transformada de Walsh-Hadamard offline de 128 puntos (`H_128`) combinada con un metodo de Gauss-Newton proximal que permite usar valores asimetricos `{-2, -1, 0, +1}` en lugar de ternario puro. Tercero, `WSP` ("direct weight-space uncensoring"), una modificacion directa de pesos para eliminar rechazos del modelo; el autor la describe como "uncensored" sin detallar el procedimiento. No se especifican datos de entrenamiento adicionales, numero de tokens ni uso de RLHF o DPO en esta etapa.

## Capacidades

- Generacion de texto y razonamiento paso a paso en modo "thinking" (etiquetas think), heredado de DeepSeek-R1-Distill.
- Modo directo sin razonamiento mediante el flag `--nothink`, con respuestas mas cortas.
- Resolucion de problemas matematicos de tipo GSM8K (el autor reporta 71,0% en la variante 4-bit y 8-bit).
- Recuperacion en contexto largo declarada hasta 100K tokens con 8/8 aciertos en NIAH adversarial en las variantes 4-bit y 8-bit, y 7/8 en 2-bit.
- Generacion de codigo: no se reportan benchmarks especificos, pero el modelo base Qwen-1.5B tiene capacidad de codigo basica.
- Multilingue limitado a ingles y chino.
- Sin soporte declarado de tool calling, function calling, vision, audio ni agentes multi-paso.
- Ejecucion en CPU sin GPU mediante runtime C99 propio; tambien hay lanzador Python.

## Casos de uso

- Inferencia en dispositivos edge sin GPU: la variante `V3_Q2_0` ocupa 650 MiB en disco y unos 910 MiB de RAM pico, lo que permite ejecutar un modelo de razonamiento de 1.5B en mini-PC, Raspberry Pi de gama alta o portatiles antiguos con CPU de varios nucleos.
- Razonamiento matematico offline: con 71,0% en GSM8K-200 en las variantes 4-bit y 8-bit, es adecuado para resolver problemas aritmeticos y algebraicos sencillos en entornos aislados sin conexion, usando el modo thinking para trazas paso a paso.
- Analisis de documentos largos en memoria constante: la cache KV `O(1)` declarada permite procesar contextos de hasta 100K tokens en equipos con poca RAM, util para resumen o busqueda de informacion en documentos extensos en ingles o chino.
- Investigacion en cuantizacion extrema: las cinco variantes permiten comparar 8-bit, 4-bit, 2-bit y 1,58-bit sobre el mismo modelo base con el mismo arnes de evaluacion, util para estudiar el compromiso entre bits por peso y calidad.
- Prototipado de runtimes de inferencia en C: el codigo `runtime/vault3_host` sirve como referencia para implementar motores de inferencia sin dependencias en entornos embebidos o sistemas con restricciones de librerias.
- Evaluacion de tecnicas de "uncensoring" en pesos: el mecanismo `WSP` permite estudiar el efecto de modificaciones directas de pesos sobre el comportamiento de rechazo del modelo, en un contexto de investigacion controlada.
- Generacion de texto en ingles y chino en entornos de bajo consumo: para tareas de chat o generacion creativa sin requisitos de calidad altos, con 43-59 tok/s en CPU de 24 hilos.

## Benchmarks y rendimiento

Datos reportados por el autor bajo un arnes propio (`max_new_tokens = 1536` en GSM8K-200, WikiText-2 con stride 512, y suite NIAH adversarial de 8 sondas hasta 100K tokens):

| Modelo / variante | Tamano | RAM pico CPU | tok/s (24 hilos) | WT2 Word PPL | GSM8K-200 | NIAH 100K (8 sondas) |
|---|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B BF16 (original) | 3,55 GB | no disponible (PyTorch GPU) | no disponible | 52,71 | 78,50% | 0/8 (0%) |
| V3_Q8_0 (PRIMAL + WSP) | 1.805 MB | 2.115 MiB | 43,11 | 60,60 | 71,00% | 8/8 (100%) |
| V3_P4_0 (4-bit) | 1.200 MB | 1.509 MiB | 53,86 | 62,72 | 71,00% | 8/8 (100%) |
| V3_Q2_0 (2-bit) | 680,9 MB | 910 MiB | 54,78 | 117,56 | 31,50% | 7/8 (87,5%) |
| V3_T1_58 (1,58-bit puro) | 597,7 MB | ~830 MiB | 59,17 | 202,93 | 9,50% | no disponible |

Notas: el autor atribuye el 0/8 del modelo original en NIAH 100K a un colapso de RoPE con `theta=10k`. La caida de calidad es abrupta por debajo de 4 bits: la variante 2-bit pierde mas de la mitad del rendimiento en GSM8K (31,5% frente a 71,0%) y la ternaria pura es practicamente inutilizable en matematicas (9,5%). No hay benchmarks independientes ni comparaciones con otros modelos publicadas en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en modo CPU; el runtime C99 funciona sin GPU. Para ejecucion en GPU no se documenta soporte.
- RAM pico en CPU (segun variante): 830 MiB (ternario puro), 910 MiB (2-bit), 1.509 MiB (4-bit), 2.115 MiB (8-bit).
- GPU recomendadas: no disponibles; el proyecto esta orientado a CPU.
- Cabe en cualquier equipo con 1-2 GB de RAM libre, incluidos mini-PC y placas embebidas con CPU x86 o ARM de varios nucleos (no se confirma soporte ARM).
- Opciones de despliegue: runtime C99 propio (`make -C runtime` y `./runtime/vault3_host`), lanzador Python `run_chat.py` con `huggingface_hub`, y modo interactivo `--interactive`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento declarado: 43,11 tok/s (8-bit), 53,86 tok/s (4-bit), 54,78 tok/s (2-bit), 59,17 tok/s (ternario) en CPU de 24 hilos. Latencia no reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|
| VAULT-v3-DeepSeek-R1-1.5B-PRIMAL-VLT3 (4-bit) | 1.5B | 100K declarado (cache O(1)) | 71,0% (arnes propio) | bartsch-personal-free-5pct-commercial | `.vlt3` + runtime C99 |
| DeepSeek-R1-Distill-Qwen-1.5B (original) | 1.5B | 32K (Qwen base) | 78,50% (arnes del autor) | MIT (modelo base) | safetensors |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K | no disponible en esta informacion | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-1B-Instruct | 1.2B | 128K | no disponible en esta informacion | Llama 3.2 Community | safetensors, GGUF |

La comparativa se limita a datos de la informacion proporcionada; no hay evaluaciones cruzadas con Qwen2.5 o Llama-3.2 en el mismo arnes. Frente al original, la variante 4-bit sacrifica 7,5 puntos de GSM8K y anade 10 puntos de perplejidad en WikiText-2 a cambio de reducir el tamano de 3,55 GB a 1,2 GB y habilitar ejecucion en CPU.

## Limitaciones y advertencias

- Licencia personalizada `bartsch-personal-free-5pct-commercial`: el nombre sugiere uso personal gratuito y un limite del 5% para uso comercial, pero las condiciones exactas no estan detalladas en la informacion disponible; revisar el archivo LICENSE antes de cualquier uso en produccion.
- La variante de 2 bits pierde mas de la mitad del rendimiento matematico (31,5% en GSM8K) y la ternaria pura es inviable para tareas de razonamiento (9,5%); solo la 4-bit y la 8-bit son utilizables con calidad razonable.
- El mecanismo `WSP` elimina los rechazos del modelo de forma deliberada; esto implica riesgo de generar contenido inapropiado o danoso sin filtros, y responsabilidad legal para el desplegador.
- Riesgo de alucinacion propio de un modelo de 1.5B, agravado por la cuantizacion; no se han publicado evaluaciones de veracidad.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- El contexto de 100K se declara mediante cache KV `O(1)` y pruebas NIAH propias, pero no se especifica el contexto nativo del modelo base ni si el rendimiento se mantiene en tareas generativas reales a esa longitud.
- El runtime `.vlt3` es propietario y sin soporte de ecosistemas estandar (transformers, llama.cpp, vLLM); la integracion en pipelines existentes requiere trabajo adicional.
- Repositorio con 0 descargas y 0 likes, creado en noviembre de 2026 segun los metadatos; sin validacion externa de la comunidad.
- Los benchmarks son autoinformados por el autor con un arnes propio; no hay replicacion independiente.
- No se documenta soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/VAULT-v3-DeepSeek-R1-1.5B-PRIMAL-VLT3
- Repo principal en transformers: https://huggingface.co/batteryphil/VAULT-v3-DeepSeek-R1-1.5B-PRIMAL
- Repo 3B: https://huggingface.co/batteryphil/VAULT-v3-3B-PRIMAL
- Repo 3B VLT3: https://huggingface.co/batteryphil/VAULT-v3-3B-PRIMAL-VLT3
- TTS Tiny Voca: https://huggingface.co/batteryphil/VAULT-PRIMAL-Tiny-Voca-4.5M
- TTS VITS 29M: https://huggingface.co/batteryphil/VAULT-PRIMAL-VITS-29M
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
