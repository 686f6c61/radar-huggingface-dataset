# anonymous-review-0/FCP-360M

## Resumen
FCP-360M es un modelo de lenguaje de 361,8 millones de parámetros desarrollado por el autor anónimo `anonymous-review-0` y publicado en Hugging Face. Implementa una técnica de preentrenamiento denominada Fact-Conditional Pretraining (FCP), en la que el modelo se condiciona durante el entrenamiento a tripletas factuales extraídas de cada documento antes de predecir el texto original, lo que reduce la presión de memorizar asociaciones factuales en los propios parámetros.

Se inicializó desde cero sobre la arquitectura y el tokenizador de SmolLM2-360M, es de tipo causal LM (familia Llama) y se distribuye en formato BF16 safetensors. El repositorio contiene el checkpoint final de preentrenamiento en el paso 97.560, antes de cualquier ajuste fino específico de tareas. El corpus de preentrenamiento procesado, con 20.000 millones de tokens (según la nomenclatura del dataset `FCP-pretrained-20B`), está publicado por separado.

Su relevancia radica en que es un modelo de investigación pequeño y de código abierto que demuestra cómo condicionar la generación a evidencia externa explícita (tripletas de hechos) durante el preentrenamiento y la inferencia, un enfoque útil para estudiar memorización frente a recuperación condicional de conocimiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Llama, basada en SmolLM2-360M) |
| Parametros totales | 361.825.920 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (formato publicado); no se indica compatibilidad explícita con otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible (existe `LICENSE-code` para el código helper; la licencia de los pesos no está especificada) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
FCP-360M es un transformer causal decoder-only de arquitectura Llama, inicializado desde cero con la arquitectura y el tokenizador de SmolLM2-360M. El tokenizador incorpora marcadores especiales para las tripletas factuales y una plantilla de chat ChatML. El modelo se entrenó mediante Fact-Conditional Pretraining: para cada documento se extraen tripletas factuales y el modelo se condiciona a ellas para predecir el texto original. El tokenizador y la plantilla de chat soportan este esquema de condicionamiento.

El checkpoint publicado corresponde al paso 97.560 del preentrenamiento, sin ajuste fino posterior. Los estados del optimizador, los logs de entrenamiento y la procedencia privada se excluyeron de la release; el repositorio incluye un `manifest.json` con hashes de los ficheros. La extracción de tripletas en producción se realiza con `Qwen/Qwen3-8B` como modelo extractor independiente, tal como se describe en la model card. El dataset de preentrenamiento procesado está publicado como `anonymous-review-0/FCP-pretrained-20B`.

## Capacidades
- Generación de texto autoregresiva en inglés, con plantilla de chat ChatML (conversacional y conversational).
- Generación condicionada a evidencia: recibe un pasaje y una pregunta, y usa tripletas factuales extraídas del pasaje para condicionar la respuesta.
- Acepta el pipeline helper `FCPPipeline` que orquesta la extracción de tripletas con Qwen3-8B y la generación condicionada.
- Carga estándar con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`), compatible con text-generation-inference y endpoints compatibles según las etiquetas del Hub.
- No consta soporte documentado de tool calling, function calling, agentes, visión, audio ni modo razonamiento.

## Casos de uso
- Preguntas y respuestas sobre un pasaje con evidencia: se extraen tripletas del contexto con el extractor Qwen3-8B y se condiciona la respuesta de FCP-360M, reduciendo la dependencia de memorización en los parámetros.
- Demostración y estudio de memorización frente a recuperación: al comparar respuestas condicionadas y no condicionadas, permite investigar hasta qué punto el conocimiento factual reside en los pesos.
- Investigación académica sobre preentrenamiento condicional: el checkpoint y el dataset de 20.000 millones de tokens publicado permiten reproducir y analizar la técnica FCP.
- Evaluación de reducción de alucinaciones: el condicionamiento a tripletas extraídas explícitamente sirve como base para experimentos de fidelidad factual.
- Prototipado de generación conversacional en inglés con un modelo ligero de 360M parámetros, adecuado para entornos con recursos limitados.
- Generación de texto condicional en dominios concretos donde se dispone de fuentes estructuradas de hechos (extracción de tripletas previa), sirviendo como pieza base para sistemas de QA documental.
- Uso como modelo base para ajuste fino posterior en tareas downstream específicas, dado que se publica el checkpoint de preentrenamiento antes de fine-tuning.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El checkpoint BF16 pesa aproximadamente 0,72 GB (361,8 M parámetros × 2 bytes); el repositorio ocupa 1,4 GB.
- Caben en cualquier GPU de consumo: una RTX 4090 o una GPU con 4-8 GB de VRAM permite cargar el modelo en BF16/FP16 y ejecutar inferencia sin dificultad.
- El pipeline `FCPPipeline` requiere además el extractor de tripletas `Qwen/Qwen3-8B`, que con BF16 necesita aproximadamente 16 GB de VRAM adicionales; en caso de ejecutarse en consumer GPU será necesario cuantizar el extractor o cargarlo en otra GPU/nodo.
- Opciones de despliegue: `transformers`, text-generation-inference (etiqueta presente en el Hub) y endpoints compatibles; no consta soporte específico documentado de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FCP-360M | 361,8 M | no disponible | Preentrenamiento condicional a tripletas (FCP) | no disponible | Hugging Face (repo, checkpoint de preentrenamiento) |
| SmolLM2-360M | 360 M | no disponible | Causal LM instruct base | no disponible en esta ficha (verificar en el repo original) | Hugging Face (`HuggingFaceTB/SmolLM2-360M`) |
| Qwen3-8B | ~8.000 M | no disponible | Causal LM, usado como extractor en FCP | no disponible en esta ficha | Hugging Face (`Qwen/Qwen3-8B`) |

SmolLM2-360M comparte arquitectura y tokenizador (salvo los marcadores de tripletas), por lo que es la comparación más directa; FCP-360M añade el condicionamiento a evidencia y se publica antes de fine-tuning downstream, mientras que SmolLM2-360M se distribuye como modelo base/instruct. Según la model card, Qwen3-8B es el extractor de tripletas del pipeline, no un modelo comparable en tamaño. No hay datos de rendimiento publicados para FCP-360M que permitan comparar en cifras.

## Limitaciones y advertencias
- Solo soporta inglés; no consta capacidad multilingüe.
- La licencia de los pesos no está especificada en el Hub, lo que impide confirmar su uso comercial sin consultar la repository o `LICENSE-code`.
- Es un checkpoint de preentrenamiento sin ajuste fino instruct: puede requerir plantilla de chat ChatML y probablemente instrucciones específicas para obtener respuestas útiles.
- Riesgo de alucinación: aunque FCP reduce la necesidad de memorizar datos en los parámetros, no se han publicado evaluaciones de fidelidad o de alucinación.
- Limitación de dependencia: el pipeline de generación condicionada a evidencia requiere cargar un extractor de ~8B parámetros (Qwen3-8B), lo que eleva los requisitos de memoria y la latencia.
- La longitud de contexto no está documentada, lo que limita su uso en conversaciones o documentos largos sin validación previa.
- Es un repositorio de autor anónimo con 8 descargas y 0 likes; la madurez y el mantenimiento del proyecto no están garantizados.
- La release excluye estados del optimizador y logs de entrenamiento, lo que dificulta la auditoría completa del proceso de entrenamiento.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/anonymous-review-0/FCP-360M
- Dataset de preentrenamiento: https://huggingface.co/datasets/anonymous-review-0/FCP-pretrained-20B
- Arquitectura y tokenizador base (SmolLM2-360M): https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Extractor de tripletas (Qwen3-8B): https://huggingface.co/Qwen/Qwen3-8B
