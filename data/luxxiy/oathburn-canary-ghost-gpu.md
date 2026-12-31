# luxxiy/oathburn-canary-ghost-gpu

## Resumen

Oathburn Canary Ghost GPU (ID `luxxiy/oathburn-canary-ghost-gpu`) es un checkpoint de generacion de texto publicado por el usuario luxxiy sobre la base de HuggingFaceTB/SmolLM2-135M, el modelo compacto de 135 millones de parametros de Hugging Face. El repositorio se presenta como un derivado cuantizado del modelo base, con pesos en safetensors y artefactos ONNX, pensado para inferencia en dispositivo y para su uso desde Transformers.js.

El modelo resuelve el problema de disponer de un generador de texto muy ligero (134.515.008 parametros en pesos completos) que pueda ejecutarse en CPU, en navegador o en GPU de gama baja sin requerir infraestructura de servidor. Su relevancia radica en que hereda el entrenamiento de SmolLM2-135M: 2 billones de tokens sobre FineWeb-Edu, DCLM y The Stack, con ajuste supervisado y DPO posteriores en la variante instruct.

La informacion disponible no detalla que ajuste especifico aplico el autor sobre el modelo base, por lo que las capacidades descritas se corresponden con las de la familia SmolLM2-135M documentada en la model card referenciada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y ocupa 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (segun model card de SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8k (denominacion SmolLM2-135M-8k en la evaluacion del modelo base; no se detalla en el repositorio derivado) |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors y ONNX; no se especifican formatos GGUF ni niveles de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo base SmolLM2-135M es un transformer decoder de 135 millones de parametros entrenado en precision bfloat16 sobre 2 billones de tokens. La composicion del dataset incluye FineWeb-Edu, DCLM y The Stack, junto con datasets filtrados propios de Hugging Face. El entrenamiento se realizo sobre 64 GPU H100. La variante instruct se obtuvo mediante ajuste supervisado (SFT) con datasets publicos y propios (smol-smoltalk), seguido de Direct Preference Optimization (DPO) usando UltraFeedback binarizado.

La model card del modelo base menciona que la variante instruct soporta reescritura de texto, resumen y function calling, aunque esta ultima capacidad se atribuye explicitamente al modelo de 1.7B y no al de 135M. El repositorio derivado de luxxiy no documenta que procedimiento de cuantizacion o ajuste se aplico, ni si se partio de la version base o de la instruct de SmolLM2-135M. Los tags del repositorio incluyen `custom_code`, `onnx` y `transformers.js`, lo que indica que el autor preparo artefactos para ejecucion en JavaScript y posible codigo personalizado de inferencia.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de hasta 8k tokens (segun el modelo base).
- Razonamiento basico y respuesta a preguntas de conocimiento general, con rendimiento limitado por el tamano de 135M.
- Generacion de codigo muy basica, derivada de la inclusion de The Stack en el entrenamiento.
- Soporte de plantilla de chat y formato conversacional (rol system/user/assistant) en la variante instruct del modelo base.
- Ejecucion en navegador mediante Transformers.js y en ONNX Runtime.
- No se documenta soporte de tool calling en el tamano 135M (la model card lo circunscribe al 1.7B).
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Autocompletado y generacion de texto en navegador: el modelo puede cargarse con Transformers.js y ejecutarse en el cliente sin servidor, usando su ventana de 8k tokens para mantener contexto de conversacion en aplicaciones web ligeras.
- Prototipado rapido de pipelines de generacion: sirve para validar integraciones de transformers, ONNX Runtime o text-generation-inference antes de escalar a modelos mayores, gracias a su huella de memoria reducida.
- Clasificacion y etiquetado de texto en ingles: con prompts adecuados puede generar etiquetas o categorias para volumenes moderados de documentos en tareas de bajo riesgo.
- Generacion de respuestas cortas en asistentes embebidos: adecuado para dispositivos con recursos limitados donde se necesita un chatbot simple en ingles sin conexion a la nube.
- Filtrado y reescritura de texto: la variante instruct del modelo base soporta reescritura y resumen, util para normalizar descripciones o notas breves en ingles.
- Educacion y demos tecnicas: util para mostrar el funcionamiento de un LLM en charlas, talleres o entornos docentes donde el coste de GPU es un factor limitante.
- Generacion de datos sinteticos de baja calidad para pruebas: puede producir borradores o textos de relleno en pipelines de test que no requieren fidelidad factual.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base SmolLM2-135M y a su variante instruct, no al checkpoint derivado de luxxiy. Se presentan tal cual aparecen en la model card referenciada.

Modelo base preentrenado:

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42.1 | 41.2 |
| ARC (Average) | 43.9 | 42.4 |
| PIQA | 68.4 | 68.4 |
| MMLU (cloze) | 31.5 | 30.2 |
| CommonsenseQA | 33.9 | 32.7 |
| TriviaQA | 4.1 | 4.3 |
| Winogrande | 51.3 | 51.3 |
| OpenBookQA | 34.6 | 34.0 |
| GSM8K (5-shot) | 1.4 | 1.0 |

Modelo instruct:

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (Average prompt/inst) | 29.9 | 17.2 |
| MT-Bench | 19.8 | 16.8 |
| HellaSwag | 40.9 | 38.9 |
| ARC (Average) | 37.3 | 33.9 |
| PIQA | 66.3 | 64.0 |
| MMLU (cloze) | 29.3 | 28.3 |
| BBH (3-shot) | 28.2 | 25.2 |
| GSM8K (5-shot) | 1.4 | 1.4 |

No se han publicado resultados de benchmarks especificos del checkpoint `luxxiy/oathburn-canary-ghost-gpu` en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 134,5 millones de parametros, en bfloat16 el modelo ocupa aproximadamente 270 MB de pesos; en float32, unos 540 MB. Con cuantizacion a 8 bits o 4 bits (si el autor la proporciona, no confirmado) se reduciria a rangos de 135-200 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente. Funciona en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, y tambien en iGPU modernas y en Apple Silicon.
- Cabe en GPU de consumo y en CPU: si, cabe en practicamente cualquier hardware consumer, incluidos moviles y navegadores via Transformers.js.
- Opciones de despliegue: Transformers (AutoModelForCausalLM), Transformers.js, ONNX Runtime, text-generation-inference (el repositorio es endpoints_compatible) y trl chat para CLI. No se confirma compatibilidad con llama.cpp o Ollama al no haber pesos GGUF documentados.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano, se esperan decenas a cientos de tokens por segundo en CPU moderna y muy superiores en GPU, pero no hay cifras publicadas del checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| luxxiy/oathburn-canary-ghost-gpu (derivado de SmolLM2-135M) | 134,5M | 8k (heredado del base) | Apache 2.0 | Hugging Face (repo con 0 descargas) |
| HuggingFaceTB/SmolLM2-135M | 135M | 8k | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | 8k | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5B | 32k | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | 1,2B | 128k | Llama 3.2 Community License | Hugging Face |

Los benchmarks del checkpoint derivado no estan publicados; los del modelo base se detallan en la seccion anterior. Frente a Qwen2.5-0.5B y Llama 3.2 1B, este modelo es entre 4 y 9 veces mas pequeno, lo que reduce requisitos de memoria a costa de capacidad de razonamiento y cobertura multilingue (solo ingles en SmolLM2-135M).

## Limitaciones y advertencias

- Sesgos: el modelo puede reproducir sesgos presentes en los datos de entrenamiento (web filtrada, codigo, datasets curados por Hugging Face); no hay analisis de sesgo publicado para el derivado.
- Alucinacion: riesgo alto, especialmente en tareas factuales, dado el tamano de 135M; los resultados en TriviaQA (4,1) y GSM8K (1,4) son muy bajos.
- Idioma: solo ingles; no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Contexto: 8k tokens segun el modelo base; el checkpoint derivado no documenta cambios en la ventana.
- Licencia: Apache 2.0 permite uso comercial, pero al tratarse de un derivado conviene verificar que se cumplan las condiciones de atribucion y que no se anadan restricciones adicionales en el checkpoint.
- Caveats de produccion: el repositorio tiene 0 descargas y 0 likes, fue creado y actualizado el mismo dia y no incluye informacion sobre el proceso de cuantizacion o ajuste; no se recomienda su uso en produccion sin evaluacion propia.
- El tag `custom_code` implica que la carga puede requerir `trust_remote_code=True`, con el riesgo de seguridad que conlleva ejecutar codigo del autor.
- La model card del repositorio reproduce la de SmolLM2 sin adaptarla al derivado, por lo que las capacidades descritas pueden no coincidir exactamente con el comportamiento del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/luxxiy/oathburn-canary-ghost-gpu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Codigo de ajuste: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Dataset DPO UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Organizacion Argilla: https://huggingface.co/argilla
