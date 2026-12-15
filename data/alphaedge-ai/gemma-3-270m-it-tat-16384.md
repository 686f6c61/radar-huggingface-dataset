# alphaedge-ai/gemma-3-270m-it-tat-16384

## Resumen

gemma-3-270m-it-tat-16384 es una version podada por vocabulario del modelo google/gemma-3-270m-it, publicada por alphaedge-ai y optimizada para el idioma tatar (codigo ISO `tt`). Mediante la tecnica de trimming, se reduce el vocabulario original de 262.144 tokens a 16.384 (un 93,75% menos), lo que rebaja el total de parametros de 268.098.176 a 110.811.776 (un 58,67% menos) y deja el repositorio en 0,2 GB.

El modelo conserva la arquitectura transformer de Gemma 3 en su variante de 270 millones de parametros, con pesos en safetensors y compatibles con transformers y text-generation-inference. Su proposito es ofrecer una huella de memoria mucho menor para despliegues en tatar, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario.

Es relevante para desarrolladores que necesitan un modelo conversacional pequeno, desplegable en entornos con recursos muy limitados, y que trabajan especificamente con contenido en tatar. Al derivar de Gemma 3, hereda las condiciones de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text) |
| Parametros totales | 110.811.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | tatar (`tt`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una poda de vocabulario del gemma-3-270m-it de Google. No se ha reentrenado desde cero: se parte del modelo instruct original y se eliminan los tokens del vocabulario poco relevantes para el tatar, reduciendo la matriz de embeddings y la capa de salida. El vocabulario resultante tiene 16.384 tokens frente a los 262.144 originales.

La seleccion de tokens se realizo con la tecnica de trimming descrita en el blog de Hugging Face, usando 27.911 textos del dataset lbourdois/fineweb-2-trimming para minar la frecuencia de tokens en tatar. No se documentan datos de entrenamiento adicionales, ni procesos de RLHF o DPO especificos para esta version podada; se heredan del modelo base. La innovacion principal es la reduccion de huella de memoria (58,67% menos parametros) manteniendo el comportamiento esperado en el idioma objetivo.

## Capacidades

- Generacion de texto conversacional en tatar, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo instruct de Gemma 3.
- Generacion de codigo y matematicas basicas (capacidad heredada del modelo base, no garantizada tras la poda).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al tatar; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en tatar: el modelo puede gestionar conversaciones multi-turno en tatar con una huella de memoria minima, adecuado para entornos donde el idioma principal es el tatar y los recursos son escasos.
- Generacion de contenido editorial en tatar: redaccion de textos, resumenes y respuestas en tatar con un modelo de 110 millones de parametros desplegable en CPU o GPU de gama baja.
- Prototipado rapido de asistentes conversacionales: al ocupar 0,2 GB en disco, permite iterar rapidamente en local con transformers sin necesidad de infraestructura GPU.
- Educacion y tutoria en tatar: respuestas a preguntas frecuentes o explicaciones sencillas en tatar, con la ventaja de un despliegue ligero en aulas o dispositivos modestos.
- Clasificacion y etiquetado de texto en tatar: uso del modelo como base para tareas de generacion condicionada o extraccion de informacion en corpus en tatar.
- Integracion en pipelines de text-generation-inference: el modelo es compatible con TGI y endpoints, lo que facilita su despliegue como servicio HTTP en produccion.
- Experimentacion con tecnicas de trimming: util como referencia para investigadores que quieran evaluar el impacto de la poda de vocabulario en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 110,8 millones de parametros, en fp16 requiere aproximadamente 0,22 GB de pesos; en cuantizacion de 8 bits, alrededor de 0,11 GB; en 4 bits, unos 0,06 GB. A esto hay que sumar la memoria del contexto y del tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general herramientas compatibles con safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-tat-16384 | 110.811.776 | 16.384 | no disponible | gemma | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | gemma | Hugging Face |
| Otros modelos podados por trimming | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado mas directo es su base, google/gemma-3-270m-it, del que reduce un 58,67% los parametros y un 93,75% el vocabulario, a cambio de perder cobertura multilingue fuera del tatar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Gemma 3, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de 270 millones de parametros; la poda de vocabulario puede agravarlo en contextos fuera del tatar.
- Limitaciones de contexto o idioma: el modelo esta optimizado exclusivamente para tatar; el autor advierte explicitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens del vocabulario.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: no se han publicado benchmarks que validen el rendimiento tras la poda; conviene evaluar en el caso de uso concreto antes de desplegar. La reduccion de vocabulario puede afectar a la tokenizacion de texto mixto (por ejemplo, codigo o nombres propios).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tat-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
