# Completenxx8/TAMARA-Gector

## Resumen

TAMARA-Gector es una adaptación del modelo GECToR RoBERTa de Grammarly, convertida a ONNX y cuantizada a INT8 para su ejecución en navegador mediante Transformers.js. El autor (Completenxx8) lo utiliza como componente de corrección gramatical dentro de un sistema mayor denominado TAMARA V2.0, orientado a evaluar redacciones y respuestas de chat de candidatos. El modelo realiza detección de errores gramaticales mediante etiquetado de tokens (token classification), no mediante reescritura generativa.

La relevancia de esta ficha radica en que ilustra un caso de despliegue ligero: un modelo de corrección gramatical en inglés, de tamaño de repo de 0,1 GB, que cabe en un navegador. No se trata de un modelo fundacional nuevo, sino de una conversión y cuantización de un modelo existente (GECToR RoBERTa, Apache 2.0). El modelo solo soporta inglés y su uso principal es la detección y corrección de errores gramaticales en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (transformer encoder) con cabeza de clasificación de etiquetas de edición (GECToR) |
| Parametros totales | No disponible (el modelo original es RoBERTa base, ~125M; el repo cuantizado INT8 ocupa ~122 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (RoBERTa base admite hasta 512 tokens) |
| Tipos de cuantizacion | INT8 dinámica (QInt8, onnxruntime `quantize_dynamic`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo se basa en GECToR (Grammatical Error Correction: Tag, Not Rewrite, BEA 2020), que utiliza un encoder RoBERTa base y una cabeza de clasificación con 5.002 etiquetas de edición. En lugar de generar texto corregido, el modelo predice etiquetas de edición por token (por ejemplo, inserción, borrado o sustitución), que posteriormente se aplican al texto original. El tokenizador es el de RoBERTa base (`FacebookAI/roberta-base`, licencia MIT) con un token adicional `$START` (id 50265), requisito de GECToR.

Los pesos originales en PyTorch (`roberta_1_gectorv2.th`) fueron convertidos a ONNX y comprimidos con cuantización dinámica INT8. Según la model card, los pesos no se reentrenaron: se trata exclusivamente de una conversión y cuantización para inferencia en navegador. No se dispone de información sobre datos de entrenamiento, número de tokens, ni si hubo RLHF o DPO, ya que el modelo hereda el entrenamiento del GECToR original.

## Capacidades

- Detección de errores gramaticales en inglés mediante etiquetado de tokens (token classification).
- Predicción de etiquetas de edición (5.002 etiquetas) que permiten corregir el texto aplicando las ediciones sugeridas.
- Ejecución en navegador mediante Transformers.js y ONNX Runtime.
- Inferencia ligera gracias a la cuantización INT8 (~122 MB).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- No es un modelo generativo: no produce texto libre, solo etiquetas de edición.
- Soporte multilingüe: no disponible (solo inglés).

## Casos de uso

- Corrección gramatical en formularios web: el modelo puede ejecutarse en el navegador del usuario para señalar errores gramaticales en tiempo real mientras se escribe, sin enviar datos a un servidor, gracias a su formato ONNX INT8 y a Transformers.js.
- Evaluación de redacciones de candidatos: tal como indica la model card, se usa para revisar ensayos y respuestas de chat en procesos de selección, detectando errores gramaticales de forma automática.
- Preprocesado de textos en pipelines de NLP: puede utilizarse como paso previo para limpiar y corregir texto en inglés antes de alimentar otro modelo (por ejemplo, un clasificador o un sistema de búsqueda).
- Herramientas de asistencia a la escritura en aplicaciones web: integrado en editores de texto o chats, ofrece sugerencias de corrección sin necesidad de backend, reduciendo costes de infraestructura.
- Filtrado de calidad en corpus: permite puntuar o marcar documentos con errores gramaticales en conjuntos de datos en inglés antes de su uso en entrenamiento.
- Educación y aprendizaje de inglés: puede señalar errores en ejercicios de estudiantes y mostrar las ediciones sugeridas, aunque no genera explicaciones (al ser un modelo de etiquetado, no de generación).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX INT8 ocupa ~122 MB, por lo que la inferencia cabe en CPU y en memoria de navegador.
- GPU recomendadas: no disponible; al ser un modelo pequeño y cuantizado, puede ejecutarse en CPU sin GPU.
- Cabe en GPU consumer: sí, con margen amplio (el modelo completo en INT8 es de ~122 MB), aunque no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js (navegador), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAMARA-Gector (este) | ~125M (RoBERTa base) | No disponible (512 tokens en RoBERTa base) | Token classification (GEC) | Apache 2.0 | Hugging Face, ONNX INT8 |
| GECToR RoBERTa original | ~125M | 512 tokens | GEC (etiquetado) | Apache 2.0 | GitHub Grammarly |
| RoBERTa base | ~125M | 512 tokens | Modelo base (encoder) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no es adecuado para otros idiomas.
- Al ser un modelo de etiquetado de tokens, no genera texto explicativo ni correcciones en lenguaje natural: solo produce etiquetas de edición.
- Los pesos no fueron reentrenados; cualquier limitación del GECToR original se hereda.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible, por lo que no se puede evaluar su precisión frente a alternativas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir ediciones incorrectas o falsos positivos en la detección de errores.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente o poco validado por la comunidad.
- La fecha de creación indicada (2026-12-31) es futura respecto a la información habitual; conviene verificar la procedencia y vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Completenxx8/TAMARA-Gector
- Repositorio GECToR (Grammarly): https://github.com/grammarly/gector
- Paper GECToR (BEA 2020): Omelianchuk, Atrasevych, Chernodub y Skurzhanskyi, *GECToR – Grammatical Error Correction: Tag, Not Rewrite*
- Tokenizador base: https://huggingface.co/FacebookAI/roberta-base
