# Banaxi-Tech/Supra2.5-Ultra-archived-for-investigating-convert-to-safetensors

## Resumen

Supra2.5-Ultra es un modelo de lenguaje base de tipo causal, entrenado desde cero por SupraLabs, con 148,9 millones de parametros y una arquitectura compatible con Qwen3 (`Qwen3ForCausalLM`) pero con dimensiones y tokenizador propios. Emplea un decodificador transformer denso de 16 capas, anchura oculta de 768 y atencion con query grouping (12 cabezas de consulta, 4 de clave/valor), junto con un tokenizador byte-level BPE de 32.000 tokens entrenado especificamente para este modelo. Su ventana de contexto es de 2.048 tokens.

El modelo se presenta como una alternativa compacta a la familia SmolLM y a otros modelos de menos de 200 millones de parametros, con un presupuesto de entrenamiento declarado de 150.000 millones de tokens repartidos entre web en ingles (Ultra-FineWeb y DCLM), contenido educativo sintetico (Cosmopedia V2), codigo en once lenguajes y matematicas. El checkpoint publicado corresponde al paso 273.085 de ese entrenamiento, con pesos en FP32 y licencia Apache 2.0.

La ficha que nos ocupa, sin embargo, no es el modelo original: es una conversion automatica a ONNX publicada por el usuario Banaxi-Tech bajo un identificador que indica explicitamente que esta archivada y pensada para investigar una conversion a safetensors. El repositorio tiene 1,9 GB, 124 descargas y ningun "like", y su libreria declarada es transformers.js. Es relevante ahora como ejemplo de distribucion de modelos pequenos para inferencia en navegador o en el borde, aunque su estado de conservacion y su procedencia deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, compatible con Qwen3 (`Qwen3ForCausalLM`) |
| Parametros totales | 148.859.648 (contando embeddings atados una sola vez) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye como conversion ONNX; el modelo original publica pesos en FP32) |
| Idiomas soportados | Ingles (principal); el entrenamiento incluye lenguajes de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repositorio de conversion); el modelo base publica safetensors en FP32 |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso con 16 capas, anchura oculta de 768, anchura de feed-forward de 2.688 con activacion SwiGLU, 12 cabezas de consulta y 4 de clave/valor (GQA) con dimension de cabeza 64. Usa RoPE con theta de 100.000, RMSNorm con epsilon 1e-6 y normalizacion QK por cabeza, embeddings de entrada y salida atados, y un vocabulario de 32.000 tokens con tokenizador byte-level BPE propio y congelado. Aunque reutiliza los componentes de bloque de Qwen3, el modelo se entrena desde cero y no inicializa pesos desde Qwen; la exportacion carga con Transformers estandar sin codigo remoto.

El entrenamiento declara un presupuesto completo de 150.000 millones de tokens con la siguiente mezcla: Ultra-FineWeb en ingles (45%, 67,5B), DCLM `dclm_100bt` (25%, 37,5B), Cosmopedia V2 de `smollm-corpus` (10%, 15B), UltraData-Code L2 (15%, 22,5B) y UltraData-Math L1 (5%, 7,5B). El codigo cubre Python, JavaScript, Java, C++, C#, Go, PHP, Rust, Ruby, Shell y R. El optimizador combina Muon2 para pesos matriciales (learning rate pico 0,02, betas 0,95/0,95, 3 iteraciones de Newton-Schulz) y AdamW para embeddings y normalizacion (pico 6e-4, minimo 6e-5, betas 0,9/0,95), con warm-up de 1B tokens, decaimiento coseno, batch global de 524.288 tokens (256 secuencias de 2.048), weight decay 0,1 y clipping de gradiente 1,0. Se aplicaron `torch.compile`, RMSNorm nativo y atencion cuDNN. La model card menciona ademas una destilacion "pesada" desde modelos profesor de mayor tamano, aunque el texto proporcionado queda truncado y no detalla el procedimiento.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prompt, en modo base (sin ajuste por instrucciones).
- Razonamiento de sentido comun y conocimiento general a escala de modelo pequeno, medido en ARC, PIQA y HellaSwag.
- Aritmetica basica y problemas numericos sencillos (ArithMark-3).
- Generacion y comprension de codigo en once lenguajes de programacion, gracias a la mezcla de UltraData-Code.
- Modelado de lenguaje para tareas derivadas: perplejidad, clasificacion por embeddings, completado de texto.
- Soporte de tool calling / function calling: no disponible (es un modelo base, sin ajuste para instrucciones ni para llamadas a herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria ajuste fino adicional.
- Capacidades multilingues: limitadas al ingles como idioma principal; no se declara soporte de otros idiomas naturales.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de inferencia en navegador: la conversion ONNX con libreria transformers.js permite ejecutar generacion de texto en el cliente sin backend, util para demos y para validar pipelines de WebGPU antes de invertir en infraestructura.
- Completado de texto y autocompletado en editores ligeros: con 2.048 tokens de contexto y 149M de parametros, encaja en entornos con recursos limitados donde un modelo mayor no es viable.
- Filtrado y clasificacion de texto por perplejidad: el modelo base puede puntuar secuencias para detectar contenido anomalo o fuera de dominio en pipelines de datos.
- Generacion de codigo asistida en entornos de borde: su entrenamiento en once lenguajes permite completar fragmentos cortos en herramientas de desarrollo con latencia baja y sin GPU dedicada.
- Experimentacion academica con optimizadores Muon2: sirve como referencia reproducible de un entrenamiento desde cero con mezcla de datos documentada y checkpoint intermedio publicado.
- Base para ajuste fino supervisado en tareas concretas: al ser un modelo base con licencia Apache 2.0, se puede adaptar a clasificacion, extraccion o resumen en dominios especificos con presupuestos de computo modestos.
- Evaluacion de cadenas de conversion (ONNX, safetensors): el propio repositorio esta marcado como archivado para investigar una conversion a safetensors, por lo que es util como caso de estudio de interoperabilidad de formatos.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo original Supra2.5-Ultra, no necesariamente a esta conversion ONNX. La metrica INT (indice agregado) es 39,7398 en el paso 273.085.

| Modelo | Parametros | ARC-Easy | ARC-Challenge | PIQA | HellaSwag | ArithMark-3 | INT |
|---|---:|---:|---:|---:|---:|---:|---:|
| Supra2.5 Ultra | 148,9M | 69,70% | 40,87% | 72,14% | 56,31% | 46,50% | 39,74 |
| GPT-X3-150M | 149,0M | 59,64% | 31,31% | 71,33% | 46,16% | 50,90% | 33,05 |
| SmolLM2-135M | 135,0M | 58,63% | 29,69% | 68,44% | 43,22% | 39,20% | 27,13 |
| SmolLM-135M | 135,0M | 56,31% | 29,01% | 68,28% | 42,70% | 36,80% | 25,74 |
| MobileLLM-R1-140M-base | 140,0M | 49,92% | 24,74% | 63,22% | 33,84% | 65,70% | 24,64 |
| GPT-X2-125M | 125,0M | 51,47% | 27,82% | 67,30% | 40,41% | 37,20% | 23,36 |
| Supra2.5 Pro Base | 65,0M | 50,80% | 25,77% | 63,11% | 34,35% | 49,60% | 21,29 |
| Supra2.1-Ultra | 229,7M | 50,46% | 26,28% | 64,91% | 37,18% | 38,20% | 20,64 |
| Supra2-100M-Base | 100,7M | 47,81% | 24,83% | 65,40% | 35,98% | 36,90% | 19,41 |
| Supra-50M-Base | 51,8M | 45,88% | 25,00% | 62,51% | 31,83% | 36,30% | 15,85 |
| OPT-125M | 125,0M | 40,28% | 22,70% | 62,24% | 31,31% | 35,20% | 13,80 |
| GPT-2 | 124,0M | 39,35% | 22,35% | 62,08% | 31,26% | 35,70% | 13,58 |
| Pythia-160M | 162,3M | 39,65% | 23,63% | 61,97% | 30,27% | 35,10% | 13,31 |
| Supra2-Medium-Base | 25,4M | 41,67% | 24,15% | 59,68% | 29,29% | 34,80% | 12,09 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 149M de parametros, en FP32 ocupa aproximadamente 0,6 GB solo en pesos; en FP16 unos 0,3 GB; en cuantizacion de 8 bits alrededor de 0,15 GB. La memoria de activaciones y el contexto de 2.048 tokens son marginales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) sobra para este modelo; tambien funciona en CPU y en WebGPU via transformers.js.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada e incluso en iGPU recientes con suficiente memoria compartida.
- Opciones de despliegue: transformers.js (formato ONNX del repositorio), ONNX Runtime, y para el modelo base original vLLM, llama.cpp, Ollama o TGI tras conversion a GGUF o safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera inferencia interactiva en GPU consumer y aceptable en CPU para generacion corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | INT | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Supra2.5 Ultra | 148,9M | 2.048 | 39,74 | Apache 2.0 | Hugging Face (original y conversion ONNX) |
| SmolLM2-135M | 135,0M | 8.192 (segun model card publica) | 27,13 | Apache 2.0 | Hugging Face |
| MobileLLM-R1-140M-base | 140,0M | no disponible en la informacion | 24,64 | no disponible en la informacion | Hugging Face |
| GPT-X3-150M | 149,0M | no disponible en la informacion | 33,05 | no disponible en la informacion | Hugging Face |

Supra2.5 Ultra lidera el indice INT agregado de la tabla publicada, con ventaja clara en ARC-Easy y ARC-Challenge frente a SmolLM2-135M, aunque MobileLLM-R1-140M-base obtiene mejor ArithMark-3 (65,70% frente a 46,50%). La comparacion de contexto favorece a SmolLM2 si se confirma su ventana de 8.192 tokens, muy superior a los 2.048 de Supra2.5.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable ni mantiene dialogos; para uso conversacional requiere ajuste fino.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas naturales no esta validado y probablemente sea bajo.
- Riesgo de alucinacion y de generar contenido factualmente incorrecto, especialmente en un modelo de 149M de parametros con conocimiento limitado.
- Sesgos heredados de los corpus web (Ultra-FineWeb, DCLM) y del contenido sintetico; no se documentan evaluaciones de sesgo.
- El repositorio es una conversion automatica y esta marcado como archivado por el propio autor, con identificador que indica que se conserva para investigar una conversion a safetensors: no debe tratarse como artefacto de produccion estable.
- La model card menciona destilacion desde modelos profesor mayores, pero el texto disponible esta truncado y no detalla el procedimiento ni las implicaciones de licencia de los profesores.
- Las licencias de los datasets de entrenamiento son independientes de la licencia Apache 2.0 del modelo; conviene revisarlas antes de un uso comercial.
- No hay garantia de que los benchmarks publicados correspondan exactamente a esta conversion ONNX; pueden reflejar el checkpoint original.

## Enlaces

- Repositorio de la conversion ONNX: https://huggingface.co/Banaxi-Tech/Supra2.5-Ultra-archived-for-investigating-convert-to-safetensors
- Modelo base original: https://huggingface.co/SupraLabs/Supra2.5-Ultra
- Espacio de conversion a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- Documentacion de transformers.js para text-generation: https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.TextGenerationPipeline
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset DCLM 100BT: https://huggingface.co/datasets/HuggingFaceFW/dclm_100bt
- Dataset SmolLM corpus (Cosmopedia V2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- SmolLM2-135M (comparativa): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- SmolLM-135M (comparativa): https://huggingface.co/HuggingFaceTB/SmolLM-135M
- MobileLLM-R1-140M-base (comparativa): https://huggingface.co/facebook/MobileLLM-R1-140M-base
- GPT-X3-150M (comparativa): https://huggingface.co/AxiomicLabs/GPT-X3-150M
- GPT-X2-125M (comparativa): https://huggingface.co/AxiomicLabs/GPT-X2-125M
- Supra2.5 Pro Base (comparativa): https://huggingface.co/SupraLabs/Supra2.5-Pro-Base
- Supra2.1-Ultra (comparativa): https://huggingface.co/SupraLabs/Supra2.1-Ultra
- Supra2-100M-Base (comparativa): https://huggingface.co/SupraLabs/Supra2-100M-Base
- Supra-50M-Base (comparativa): https://huggingface.co/SupraLabs/Supra-50M-Base
- Supra2-Medium-Base (comparativa): https://huggingface.co/SupraLabs/Supra2-Medium-Base
- OPT-125M (comparativa): https://huggingface.co/facebook/opt-125m
- GPT-2 (comparativa): https://huggingface.co/openai-community/gpt2
- Pythia-160M (comparativa): https://huggingface.co/EleutherAI/pythia-160m
