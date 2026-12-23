# kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF

## Resumen

LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF es una cuantización de 4 bits en formato ROCmFP4 del modelo LiquidAI/LFM2.5-8B-A1B, publicada por el usuario kingjones777. El archivo está pensado específicamente para GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S, conocida como Strix Halo) y solo funciona en el fork ROCmFPX de llama.cpp, que implementa el formato de tensor ROCmFP4 en tiempo de ejecución. El autor la presenta como la primera build ROCmFP4 de un checkpoint LFM2.5.

El modelo base es un MoE (arquitectura `lfm2moe`) de 8.467.856.832 parámetros totales, de los cuales aproximadamente 1.000 millones están activos por token (según la nomenclatura A1B del nombre). El archivo GGUF ocupa 4,48 GiB (4.809.862.624 bytes), con 256 tensores: 132 en ROCmFP4, 123 en F32 y un tensor de embedding en Q5_K. La longitud de contexto configurada es de 128.000 tokens.

Su relevancia es acotada pero concreta: permite ejecutar un modelo MoE de 8B en GPUs integradas AMD con memoria unificada, con throughput medido de 129-152 tok/s en generación y 2.941-3.732 tok/s en prompt processing sobre un Ryzen AI Max+ 395 con 128 GB. No es una build portable: depende de un runtime concreto (Super Roc / ROCmFPX) y de hardware AMD específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2moe` (MoE, según metadatos del GGUF) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | aproximadamente 1.000 millones (deducido de la nomenclatura "A1B"; no confirmado en la información disponible) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | ROCmFP4 (132 tensores), Q5_K (embedding), F32 (123 tensores); ftype 101 `Q4_0_ROCMFP4_LEAN` |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX) |
| Tamaño del archivo | 4.809.862.624 bytes (4,48 GiB) |
| Número de tensores | 256 |
| Modelo base | LiquidAI/LFM2.5-8B-A1B |
| Variantes | LEAN (ftype 101, embedding Q5_K) y COHERENT (ftype 102, embedding Q6_K) |

## Arquitectura y entrenamiento

El archivo es una cuantización, no un entrenamiento nuevo. La arquitectura declarada en los metadatos es `lfm2moe`, correspondiente al modelo base LiquidAI/LFM2.5-8B-A1B, un transformer con mezcla de expertos. La cuantización aplica ROCmFP4 a 132 tensores, mantiene 123 tensores en F32 y deja el tensor de embedding (`token_embd.weight`) en Q5_K en la variante LEAN. El modelo tiene la proyección de salida atada al embedding, por lo que no existe un `output.weight` separado que proteger.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO. La model card menciona que LiquidAI publica un especulador DSpark para este modelo, pero el autor midió que la decodificación especulativa con DSpark es una pérdida neta en este hardware: 85,1 tok/s frente a 137,3 tok/s sin drafter (-38,0%), con longitud media aceptada de 2,71 y tamaño de bloque 9. El mismo resultado negativo se observó en los tres tamaños de LFM2.5 (-28,4% en 1.2B, -19,1% en el siguiente tamaño). Por eso no se publica ningún draft ROCmFP4.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento ("thinking") desactivable por defecto y activable por petición mediante `chat_template_kwargs.enable_thinking`; la model card menciona etiquetas think.
- Soporte de tool calling / function calling: la model card reporta 7/8 llamadas correctas en modo requerido y 5/8 en modo automático.
- Caché de prompt: en el segundo turno se reutilizaron 4.815 de 4.855 tokens de prompt.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente local en portátiles o mini-PC con Ryzen AI Max+ 395: el modelo cabe en la memoria unificada de 128 GB con 128.000 tokens de contexto y genera a 129-152 tok/s, lo que permite un chat interactivo sin conexión a la nube.
- Generación de código en local sobre GPU AMD integrada: el autor mide 157,8 tok/s en dos prompts de código, suficiente para autocompletado y generación de funciones en un editor o pipeline de desarrollo.
- Procesamiento de documentos largos: con 128.000 tokens de contexto y prompt processing de 2.941 tok/s a 8K y 6.941 tok/s a 14.757-20.802 tokens, es viable resumir o extraer información de contratos, informes o repositorios completos.
- Agentes con tool calling: la tasa de 7/8 llamadas correctas en modo requerido permite construir flujos de agente con herramientas locales (búsqueda, ejecución de código, consultas a bases de datos).
- Servidor de inferencia local con Lemonade: la model card documenta `lemonade pull` y `lemonade chat` con el binario ROCm de Super Roc, lo que facilita desplegar el modelo como endpoint compatible con la API de OpenAI en una máquina de desarrollo.
- Evaluación de cuantizaciones ROCmFP4: el archivo sirve como referencia para comparar el rendimiento de ROCmFP4 frente a k-quants estándar (LiquidAI, unsloth) en hardware gfx1151.
- Prototipado de aplicaciones conversacionales con modo thinking: permite alternar razonamiento extendido por petición sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son de rendimiento en hardware AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, 128 GB, ROCm 7.13.0):

| Metrica | Valor |
|---|---|
| Carga del modelo | 6 s |
| Prompt tok/s (p1k) | 3.732,2 |
| Prompt tok/s (p8k) | 2.941,5 |
| Generación tok/s (p1k) | 152,62 |
| Generación tok/s (p8k) | 129,08 |
| Generación de código tok/s | 157,8 (media de 2 prompts) |
| Generación, `llama-cli -c 512 -n 64` | 147,1 t/s |
| Generación, `-c 2048 -n 512`, 3 repeticiones | 137,3 t/s |
| Super Roc 0.26.6, prompt processing (14.757-20.802 tokens) | 6.941 tok/s |
| Super Roc 0.26.6, generación (peticiones cortas de código) | 159,4 tok/s |
| Super Roc 0.21.3 vs llama.cpp (prompt ~2K) | 6.654 vs 3.224 tok/s (2,1x) |
| Super Roc 0.21.3 vs llama.cpp (prompt ~16K) | 6.337 vs 2.988 tok/s (2,1x) |
| Super Roc 0.21.3 vs llama.cpp (código corto) | 156,8 vs 152,1 tok/s (1,03x) |
| Con DSpark, `--spec-draft-n-max 8` | 85,1 t/s (-38,0%) |

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 4,48 GiB; con 128.000 tokens de contexto se necesita memoria adicional para la caché KV. En el Ryzen AI Max+ 395 se usa memoria unificada (hasta 125 GB disponibles en la configuración medida).
- GPU objetivo: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151, Strix Halo). Es el único chip con velocidades publicadas.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria del sistema a menor velocidad.
- GPU NVIDIA: no disponible; el formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade (con `llamacpp.rocm_bin` apuntando a Super Roc) y llama.cpp con el fork ROCmFPX. No es compatible con builds estándar de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; 129-159 tok/s en generación y 2.941-6.941 tok/s en prompt processing en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (LFM2.5-8B-A1B ROCmFP4 LEAN) | 8,47B totales / ~1B activos | 128.000 | 137-159 tok/s gen. en Strix Halo | lfm1.0 | GGUF solo para ROCmFPX / Super Roc |
| LFM2.5-8B-A1B (LiquidAI, k-quants) | 8,47B totales / ~1B activos | 128.000 | no medido en esta ficha | lfm1.0 | GGUF estándar en el Hub |
| LFM2.5-8B-A1B (unsloth, k-quants) | 8,47B totales / ~1B activos | 128.000 | no medido en esta ficha | lfm1.0 | GGUF estándar en el Hub |

La model card indica que todas las builds públicas existentes del modelo (LiquidAI, unsloth y otras) usan k-quants estándar, mientras que ROCmFP4 solo existe en el fork ROCmFPX. La comparación se hizo por contenido del repositorio, sin ejecutar ni medir builds de terceros.

## Limitaciones y advertencias

- Dependencia de runtime: el formato ROCmFP4 solo lo soporta el fork ROCmFPX de llama.cpp y Super Roc; no funciona con llama.cpp estándar, Ollama, vLLM ni TGI.
- Dependencia de hardware: las velocidades publicadas son solo para gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S). En otras GPU AMD el soporte es de vista previa y sin datos de rendimiento.
- Decodificación especulativa DSpark desaconsejada: empeora la generación un 38% en este hardware.
- Licencia lfm1.0: es una licencia "other" con términos propios; hay que revisar el enlace de licencia antes de uso comercial.
- Idiomas soportados no disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información disponible.
- Calidad de la cuantización: no se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) para este archivo; la cuantización a 4 bits puede degradar el rendimiento respecto al modelo base.
- Tool calling: la tasa de acierto en modo automático es de 5/8, inferior al modo requerido (7/8); en producción conviene forzar el modo requerido.
- Repositorio con pocas descargas (182) y 0 likes en el momento de la consulta; es una build de la comunidad, no oficial de LiquidAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/blob/main/LICENSE
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super Roc: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (fork de llama.cpp con ROCmFP4): https://github.com/charlie12345/ROCmFPX
- Vídeo de velocidad: https://huggingface.co/kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF/resolve/main/media/lfm2.5-8b-a1b.mp4
