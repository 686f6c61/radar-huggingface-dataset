# kusuriya-labs/Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8

## Resumen

Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8 es una variante "abliterated" (sin rechazos) del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario kusuriya-labs en Hugging Face. El pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada y genera texto. La abliteracion es una tecnica de edicion de pesos que elimina la direccion de activacion asociada a los rechazos, reduciendo la tasa de negativas del modelo sin reentrenarlo.

Sobre esa base se aplica una cuantizacion EXL3 en formato INT8, orientada a reducir el espacio de pesos del repositorio, que ocupa 85,8 GB en safetensors. El modelo se distribuye bajo la licencia qwen-community-1.0 y se etiqueta como experimental y de investigacion. No se dispone de datos verificados de parametros totales, contexto ni idiomas, por lo que la evaluacion debe apoyarse en la ficha del modelo base.

La relevancia de esta ficha es acotada: es un artefacto de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado para entornos controlados de investigacion sobre comportamiento sin filtros y para probar cuantizaciones EXL3, no para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-Flash-Next; familia Qwen3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con precision INT8 (segun el nombre del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. El modelo deriva de Qwen/Qwen3.8-Flash-Next, de la familia Qwen3, y hereda su pipeline image-text-to-text, lo que implica un componente de vision integrado junto al modelo de lenguaje. La model card no documenta numero de capas, dimensiones, mecanismos de atencion, datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

La innovacion tecnica declarada es la abliteracion: se identifica una direccion en el espacio de activaciones responsable de los rechazos y se proyecta fuera de los pesos, segun la implementacion de referencia remove-refusals-with-transformers. El autor la describe como una implementacion "cruda" y de prueba de concepto, sin TransformerLens. Sobre el resultado se aplica la cuantizacion EXL3 INT8, que reduce el tamano del repositorio a 85,8 GB.

## Capacidades

- Generacion de texto conversacional, con el tag "conversational".
- Entrada multimodal image-text-to-text: acepta imagenes junto a texto.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-Flash-Next (sin datos verificados en esta ficha).
- Comportamiento "uncensored": tasa de rechazos reducida respecto al modelo base.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve como sujeto de estudio para medir cuanto cambia la tasa de rechazos tras la abliteracion frente al modelo base, en un entorno de laboratorio con revision manual de salidas.
- Evaluacion de cuantizacion EXL3 INT8: permite comparar la degradacion de calidad de esta cuantizacion frente a los pesos originales en tareas de generacion y vision-lenguaje.
- Pruebas de robustez de filtros en pipelines propios: util para verificar que los guardarrailes propios del sistema, y no solo los del modelo, bloquean contenido inapropiado.
- Analisis de sesgos y contenido sensible: genera respuestas que un modelo alineado rechazaria, lo que facilita la recopilacion de ejemplos para auditorias de riesgo.
- Prototipado academico de aplicaciones multimodal en entornos aislados sin acceso a red, donde el modelo actua como generador de texto a partir de imagenes.
- Red teaming interno: generacion controlada de casos adversarios para entrenar o validar clasificadores de contenido en un equipo de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales en la model card, ni comparativas con el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 85,8 GB en safetensors, lo que da una cota inferior del espacio en disco y de memoria necesaria para cargar los pesos completos; el autor advierte que el recuento de parametros no esta verificado y no debe inferirse tamano ni VRAM a partir de el.
- GPU recomendadas: no disponibles. Con un peso de 85,8 GB, la carga completa exige GPU de clase centro de datos (A100 80 GB, H100 80 GB o configuraciones multi-GPU); no cabe en GPU de consumo individual en precision completa.
- GPU de consumo: no es viable cargar el modelo completo en una RTX 4090 (24 GB) sin tecnicas adicionales de offload; no hay datos de variantes GGUF en este repositorio.
- Opciones de despliegue: transformers (libreria declarada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y la cuantizacion EXL3 requiere kernels especificos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8 | no disponible | no disponible | sin benchmarks | qwen-community-1.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | no disponible | no disponible | sin benchmarks | no disponible | Hugging Face |
| Otras variantes abliterated de la familia Qwen3 | no disponible | no disponible | no disponible | variable | Hugging Face |

No hay datos suficientes para una comparativa cuantitativa; la unica diferencia verificable es la cuantizacion EXL3 INT8 de esta version frente al modelo abliterated original de huihui-ai.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: el propio autor advierte del riesgo de salidas sensibles, controvertidas o inapropiadas.
- No apto para todo publico: se desaconseja su uso en entornos publicos, con menores o en aplicaciones que requieran alta seguridad.
- Responsabilidad legal y etica: el usuario asume toda la responsabilidad sobre el contenido generado y debe cumplir la legislacion local.
- Uso recomendado solo en investigacion, pruebas o entornos controlados; el autor evita recomendar su uso en produccion o en aplicaciones comerciales de cara al publico.
- Sin garantias de seguridad por defecto: el modelo no ha pasado optimizacion de seguridad rigurosa.
- Licencia qwen-community-1.0: conviene revisar sus terminos antes de cualquier uso comercial, ya que las restricciones pueden afectar a la redistribucion y al despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la abliteracion puede aumentar la generacion de contenido no veraz.
- Datos incompletos: no hay informacion sobre contexto maximo, idiomas, parametros ni arquitectura, lo que dificulta planificar el despliegue.
- Cuantizacion EXL3 INT8: puede introducir degradacion de calidad frente a los pesos originales; no hay evaluaciones publicadas que lo cuantifiquen.
- Repositorio de nicho: 0 descargas y 0 likes, sin evidencia de comunidad ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de abliteracion de referencia: https://github.com/Sumandora/remove-refusals-with-transformers
- Apoyo al autor original (Ko-fi): https://ko-fi.com/huihuiai
- Licencia: LICENSE en el repositorio de Hugging Face del modelo
