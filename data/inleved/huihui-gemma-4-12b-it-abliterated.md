# Inleved/Huihui-gemma-4-12B-it-abliterated

## Resumen

Huihui-gemma-4-12B-it-abliterated es una variante sin filtros de seguridad (abliterated) del modelo multimodal google/gemma-4-12B-it, publicada por el usuario Inleved en Hugging Face y derivada del trabajo de huihui.ai. El proceso de abliteracion elimina la direccion de rechazo en los pesos de las capas 23 a 28, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaria, tanto en modo con razonamiento (thinking) como sin el.

El modelo conserva la arquitectura y el peso del Gemma 4 de 12B (11.959.730.224 parametros, unos 24 GB en el repositorio en safetensors), con pipeline any-to-any e image-text-to-text, por lo que mantiene capacidades de vision y texto. Es relevante para investigadores que necesitan estudiar el comportamiento de un modelo multimodal sin alineacion de seguridad, o para desarrolladores que quieren evaluar hasta que punto la abliteracion degrada capacidades frente al modelo base.

La ficha se limita a los datos disponibles en los metadatos del Hub y en la model card; no se han publicado resultados de benchmarks ni informacion detallada de entrenamiento para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, tipo gemma4_unified); no disponible el detalle interno |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor distribuye una version GGUF via Ollama: huihui_ai/gemma-4-abliterated:12b) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 en el Hub, con license_link al Gemma 4 license de Google |
| Formato de pesos | safetensors (tamano del repo: 24.0 GB); version GGUF para Ollama |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de la referencia a google/gemma-4-12B-it y al tipo gemma4_unified, y no aporta datos sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO. El pipeline declarado es any-to-any con capacidad image-text-to-text, lo que confirma un modelo multimodal de entrada de imagen y texto.

La modificacion aplicada es la abliteracion: se elimina la direccion asociada al rechazo en los pesos de las capas 23 a 28, segun indica la model card, y se aplica tanto al modo thinking como al modo sin razonamiento. La implementacion se basa en el repositorio remove-refusals-with-transformers de Sumandora, descrita por el autor como una prueba de concepto sin TransformerLens. La model card advierte de que los pesos de la primera publicacion de google/gemma-4-12B-it presentaban problemas y que el modelo fue re-abliterado y resubido, por lo que conviene redescargar los ficheros si se habia descargado la version anterior.

## Capacidades

- Generacion de texto e inferencia multimodal (entrada de imagen y texto) heredada del modelo base.
- Dos modos de operacion: con razonamiento (thinking) y sin el; ambos fueron abliterados.
- Eliminacion de rechazos: el modelo responde a peticiones que el gemma-4-12B-it original rechazaria por politicas de seguridad.
- No hay informacion disponible sobre tool calling, function calling, soporte de agentes, capacidades multilingues o tareas especificas de codigo y matematicas.
- No se documentan capacidades de audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar respuestas del modelo abliterado frente al gemma-4-12B-it original en un conjunto de prompts sensibles para medir el efecto de la eliminacion de la direccion de rechazo en las capas 23-28.
- Red teaming y evaluacion de robustez: usar el modelo como generador de respuestas no filtradas para probar filtros de moderacion propios antes de desplegarlos.
- Analisis academico de modelos multimodales: estudiar como la abliteracion afecta a tareas de vision-lenguaje frente a tareas puramente de texto.
- Pruebas en entorno controlado de generacion de contenido sobre temas que el modelo base bloquea, con revision manual obligatoria por parte del investigador.
- Experimentos con Ollama en local: la version GGUF huihui_ai/gemma-4-abliterated:12b permite ejecutar el modelo en un entorno de desarrollo sin GPU de datacenter.
- Comparativa de tecnicas de abliteracion: replicar el proceso con remove-refusals-with-transformers y medir diferencias de comportamiento y de calidad.
- Evaluacion de sesgos y toxicidad: usar el modelo sin filtros como fuente para construir conjuntos de datos de evaluacion de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 11.96B parametros, en bf16 se necesitan aproximadamente 24 GB de VRAM solo para los pesos, y en cuantizacion de 4 bits alrededor de 7-8 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles. Por tamano, el modelo en bf16 requiere al menos 24 GB, lo que corresponde a A100 40/80 GB, H100 o un par de consumer GPUs de 24 GB; en cuantizacion 4 bits podria caber en una RTX 4090 o similar.
- Opciones de despliegue: transformers (libreria declarada), Ollama con la version mas reciente (huihui_ai/gemma-4-abliterated:12b); el tag endpoints_compatible indica compatibilidad con Inference Endpoints. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inleved/Huihui-gemma-4-12B-it-abliterated | 11.96B | no disponible | any-to-any (texto e imagen) | apache-2.0 (enlace a Gemma 4 license) | Hugging Face, Ollama (huihui_ai/gemma-4-abliterated:12b) |
| google/gemma-4-12B-it | 11.96B | no disponible | any-to-any (texto e imagen) | Gemma 4 license | Hugging Face |
| Versiones abliterated de huihui-ai para otros Gemma | no disponible | no disponible | texto | apache-2.0 segun el Hub | Hugging Face, Ollama |

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido significativamente; el modelo puede generar contenido sensible, controvertido o inapropiado.
- No apto para todos los publicos ni para aplicaciones que requieran altos requisitos de seguridad o que se expongan al publico.
- El autor recomienda uso en investigacion, pruebas o entornos controlados, con revision manual de las salidas, y desaconseja su uso directo en produccion o en aplicaciones comerciales de cara al publico.
- No hay garantias de seguridad por defecto: el modelo no ha pasado por un proceso de optimizacion de seguridad y el autor declina responsabilidad por consecuencias derivadas de su uso.
- Riesgo de alucinacion y de sesgos: no hay informacion evaluada especifica, pero al eliminar los mecanismos de rechazo aumenta la probabilidad de afirmaciones no verificadas sobre temas sensibles.
- La model card no detalla el impacto de la abliteracion en la calidad de las respuestas ni en el rendimiento de la modalidad de imagen; las capas modificadas son 23-28, lo que puede degradar tareas que dependan de esas representaciones.
- Existe una version previa con pesos defectuosos; hay que asegurarse de usar la resubida.
- Licencia apache-2.0 en los metadatos del Hub con enlace a Gemma 4 license de Google; hay que verificar los terminos reales de uso comercial antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Inleved/Huihui-gemma-4-12B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Version en Ollama: https://ollama.com/huihui_ai/gemma-4-abliterated:12b
- Releases de Ollama: https://github.com/ollama/ollama/releases/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Donaciones del autor: https://ko-fi.com/huihuiai
