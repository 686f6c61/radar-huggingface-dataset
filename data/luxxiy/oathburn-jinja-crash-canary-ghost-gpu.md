# luxxiy/oathburn-jinja-crash-canary-ghost-gpu

## Resumen

El modelo `luxxiy/oathburn-jinja-crash-canary-ghost-gpu` es una publicación de terceros (autor "luxxiy") derivada de `HuggingFaceTB/SmolLM2-135M`, el modelo compacto de lenguaje de la familia SmolLM2 de Hugging Face. Se trata de un modelo de generación de texto de tipo Transformer decoder con 134.515.008 parámetros, pensado para ejecución en dispositivos con recursos muy limitados (CPU, móvil, navegador). Resuelve el problema de disponer de un LM desplegable localmente con requisitos mínimos de hardware y consumo.

La publicación se etiqueta como cuantizada respecto al modelo base y ofrece artefactos en formatos safetensors, ONNX y compatibilidad con transformers.js, lo que apunta a escenarios de inferencia en el navegador o en entornos web sin GPU dedicada. La model card replicada corresponde a la de SmolLM2 de Hugging Face, con una arquitectura Transformer decoder entrenada sobre 2 billones de tokens.

Es relevante ahora porque los LM de menos de 200 millones de parámetros se han convertido en la base de aplicaciones on-device, filtrado previo al enrutado hacia modelos grandes y componentes de pipelines ligeros. No obstante, este repositorio es una derivada no oficial de un único autor, sin descargas ni validaciones registradas, y el nombre del proyecto sugiere contenido de prueba o canario más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (SmolLM2) |
| Parametros totales | 134.515.008 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (etiqueta `SmolLM2-135M-8k` en la evaluación del base) |
| Tipos de cuantizacion | No disponible (etiqueta `base_model:quantized` sin detalle del esquema) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, TensorBoard, transformers.js |

## Arquitectura y entrenamiento

El modelo base, SmolLM2-135M, es un Transformer decoder entrenado en precisión bfloat16 con 2 billones de tokens procedentes de una combinación de datasets: FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propietarios de Hugging Face. El entrenamiento se realizó con 64 GPU H100. La model card indica también que la variante instruct se obtuvo mediante SFT sobre datos públicos y propios (smol-smoltalk) y posteriormente DPO con UltraFeedback, aunque el repositorio publicado solo declara `language: en` y `pipeline_tag: text-generation` sin especificar si incorpora funciones de instruct.

Para esta publicación en concreto no se detalla qué procedimiento de cuantización o ajuste llevó a cabo el autor "luxxiy" sobre SmolLM2-135M. El tamaño del repo (1,8 GB) frente a los ~270 MB esperables para 134M parámetros en fp16 sugiere la coexistencia de varios artefactos (ONNX y safetensors, posiblemente varias precisiones), pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto en inglés para tareas generales de lenguaje.
- Seguimiento básico de instrucciones en la variante instruct del base (IFEval de 29,9 en la evaluación de SmolLM2-135M-Instruct).
- Razonamiento elemental y sentido común a escala mínima (MMLU cloze de 29,3, BBH de 28,2).
- Matemáticas simbólicas muy limitadas (GSM8K de 1,4 en 5-shot, cifra que evidencia ausencia real de capacidad aritmética).
- Exportación a ONNX y uso con transformers.js para inferencia en navegador (según etiquetas del repo).
- Compatibilidad con el pipeline `text-generation` de transformers y con text-generation-inference (según etiquetas `text-generation-inference` y `endpoints_compatible`).
- No disponible: capacidades de visión, audio, tool calling o agentes de múltiples pasos para este tamaño (la model card de SmolLM2 restringe el function calling a la variante de 1.7B).

## Casos de uso

- Autocompletado y sugerencias de texto en editores o formularios web: el modelo cabe en ONNX/transformers.js y puede ejecutarse íntegramente en el navegador sin servidor, útil para sugerencias de corto alcance en inglés.
- Clasificación y etiquetado rápido de textos cortos: con 134M parámetros, se puede afinar ligeramente y ejecutar en CPU para moderación básica, filtrado de spam o categorización de titulares.
- Enrutado previo de consultas: como clasificador de intención o de dificultad antes de delegar una petición a un LM grande, reduciendo coste de inferencia en servicios multi-modelo.
- Prototipado de chatbots mínimos y pruebas de integración (CI): sirve para validar pipelines de transformers, TGI o endpoints compatibles con OpenAI antes de desplegar modelos de mayor tamaño, gracias a sus pesos pequeños y tiempos de carga bajos.
- Aplicaciones de borde o embebidas: escenarios con memoria RAM limitada (móvil, Raspberry Pi, dispositivos IoT) donde se requiere generación de texto en inglés de forma local y sin red.
- Generación de datos sintéticos y aumentación de corpus en inglés: dado su coste de inferencia y bajo requisito de VRAM, permite generar lotes grandes de texto plantilla para tareas auxiliares (no para datos de alta calidad factual).
- Educativo y de experimentación: permite estudiar cuantización, exportación a ONNX y despliegue en transformers.js con un modelo pequeño y de licencia permisiva.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al modelo base SmolLM2-135M y a su variante instruct de Hugging Face, no a los pesos específicos de `luxxiy/oathburn-jinja-crash-canary-ghost-gpu`. Se incluyen como referencia.

Modelo base (zero-shot salvo indicación; evaluado con lighteval):

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42,1 | 41,2 |
| ARC (media) | 43,9 | 42,4 |
| PIQA | 68,4 | 68,4 |
| MMLU (cloze) | 31,5 | 30,2 |
| CommonsenseQA | 33,9 | 32,7 |
| TriviaQA | 4,1 | 4,3 |
| Winogrande | 51,3 | 51,3 |
| OpenBookQA | 34,6 | 34,0 |
| GSM8K (5-shot) | 1,4 | 1,0 |

Variante instruct:

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (media prompt/instr) | 29,9 | 17,2 |
| MT-Bench | 19,8 | 16,8 |
| HellaSwag | 40,9 | 38,9 |
| ARC (media) | 37,3 | 33,9 |
| PIQA | 66,3 | 64,0 |
| MMLU (cloze) | 29,3 | 28,3 |
| BBH (3-shot) | 28,2 | 25,2 |
| GSM8K (5-shot) | 1,4 | 1,4 |

No se han publicado resultados de benchmarks propios del repositorio de `luxxiy`.

## Requisitos de hardware

- VRAM estimada: no disponible para este repositorio en concreto. Como referencia, 134M parámetros en fp16 ocupan ~0,27 GB de pesos; en int8 ~0,14 GB y en int4 ~0,08 GB, a lo que se suman activaciones y caché KV (el contexto de 8k puede añadir varios cientos de MB).
- GPU recomendadas: no se requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con más de 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090) es sobrada.
- Cabe en GPU consumer: sí, incluidas GPUs integradas y soluciones ARM; también en memoria de dispositivo móvil.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU o WebGPU), transformers.js en navegador, TRL CLI para chat, text-generation-inference (etiqueta del repo) y, previsiblemente, llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la información disponible).
- Latencia y throughput: no disponible. Dado el tamaño, es esperable decenas de tokens por segundo en CPU moderna y centenares en GPU consumer, pero no hay mediciones publicadas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `luxxiy/oathburn-jinja-crash-canary-ghost-gpu` | 134.515.008 | 8.192 (según base) | Sin benchmarks propios | Apache 2.0 | 0 descargas, 0 likes |
| SmolLM2-135M (HuggingFaceTB) | 135M | 8.192 | HellaSwag 42,1; MMLU 31,5 | Apache 2.0 | Oficial, mantenido |
| SmolLM2-360M (HuggingFaceTB) | 360M | 8.192 | Mejor que 135M en la misma tabla del paper | Apache 2.0 | Oficial |
| Qwen2.5-0.5B | ~494M | 32.768 | Ampliamente superior a 135M | Apache 2.0 | Oficial, multilingüe |
| MobileLLM-125M (Meta) | 125M | no disponible | Diseñado para móvil | No disponible | Oficial |

Comparativa de rendimiento detallada frente a Qwen2.5-0.5B o MobileLLM: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: la model card del base advierte de sesgos heredados de los datos de entrenamiento; aplicables también a esta derivada.
- Alucinación: el modelo admite explícitamente que el contenido generado puede no ser factualmente exacto ni lógicamente consistente; no debe usarse como fuente de información.
- Multiplicación de errores en aritmética y razonamiento: GSM8K 1,4 indica que las operaciones matemáticas complejas no son fiables.
- Idioma: solo inglés; no hay soporte declarado para castellano y la calidad en otros idiomas será pobre.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ha publicado documentación sobre el proceso de transformación (posible cuantización) ni garantías de calidad.
- Riesgo de disponibilidad: el nombre del repositorio ("oathburn-jinja-crash-canary-ghost-gpu") y la ausencia de descargas y likes sugieren que podría tratarse de una publicación de prueba o canario, no de un peso estable para producción.
- Compatibilidad dudosa: la etiqueta `endpoints_compatible` y `text-generation-inference` no están validadas por un despliegue real; conviene probar antes de integrar.
- Contexto 8.192: insuficiente para documentos extensos o conversaciones muy largas; habrá truncamiento.
- Producción: no se recomienda emplear esta derivada específica sin verificar la integridad de los pesos (hashes, comparación con SmolLM2-135M oficial) y reproducir benchmarks básicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luxxiy/oathburn-jinja-crash-canary-ghost-gpu
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Variante instruct de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Recetas de ajuste SmolLM2: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Herramienta de evaluación lighteval: https://github.com/huggingface/lighteval
