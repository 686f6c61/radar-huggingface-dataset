# mradermacher/Pictor-27B-i1-GGUF

## Resumen

Pictor-27B-i1-GGUF es la versión cuantizada del modelo Pictor-27B, desarrollado originalmente por CodeImageGen y distribuida en formato GGUF por mradermacher. Se trata de un modelo de generación de imágenes basado en código: en lugar de producir píxeles directamente, genera código JavaScript que, al ejecutarse, renderiza la imagen solicitada. Esta aproximación híbrida entre modelo de lenguaje y motor gráfico permite control preciso sobre el resultado y facilita la inspección y edición del código intermedio.

El modelo base cuenta con 27.320.697.856 parámetros totales y está etiquetado para la tarea text-to-image, con capacidades conversacionales. La versión aquí descrita incorpora cuantizaciones con imatrix (denominadas i1), que ofrecen mejor relación calidad/tamaño que las cuantizaciones estáticas equivalentes, con opciones que van desde Q2_K (11,3 GB) hasta Q6_K (22,5 GB).

Esta ficha es relevante para desarrolladores que necesitan desplegar generación de imágenes en hardware de consumo mediante llama.cpp u otros runners compatibles con GGUF, ya que las cuantizaciones de 4 bits permiten ejecutar el modelo en GPUs de gama alta para consumidores, algo inviable con los pesos completos en precisión original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante específica) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (con imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el tamaño (27,3 mil millones de parámetros) y la librería declarada (transformers), se trata de un transformer de gran escala orientado a la generación de código JavaScript como representación intermedia de imágenes. La tarea declarada es "code-based-image-generation", lo que implica que el modelo aprende a mapear descripciones textuales a programas que dibujan la imagen mediante APIs gráficas de JavaScript.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La versión distribuida por mradermacher aplica cuantizaciones ponderadas con imatrix generadas a partir del modelo base CodeImageGen/Pictor-27B, lo que mejora la fidelidad de las cuantizaciones de baja precisión respecto a las cuantizaciones estáticas.

## Capacidades

- Generación de imágenes mediante código: produce programas JavaScript que renderizan la imagen solicitada, lo que permite inspeccionar y modificar el resultado a nivel de código.
- Generación de texto conversacional: el modelo está etiquetado como conversacional y puede mantener diálogos multi-turno.
- Generación de código JavaScript: capacidad central del modelo, ya que la salida de imagen se materializa como código ejecutable.
- Tarea text-to-image: pipeline declarado en Hugging Face.
- Idiomas: soporte limitado al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de ilustraciones programáticas en pipelines web: el modelo produce JavaScript que puede integrarse directamente en aplicaciones web para renderizar gráficos vectoriales o canvas, evitando almacenar binarios de imagen y permitiendo parametrizar el resultado.
- Prototipado rápido de assets gráficos: equipos de diseño pueden describir un recurso en lenguaje natural y obtener código reproducible que se versiona junto al resto del proyecto.
- Generación de visualizaciones de datos: el modelo puede producir código que dibuje gráficos o diagramas a partir de descripciones, útil en herramientas de business intelligence.
- Educación y enseñanza de programación gráfica: el código generado sirve como ejemplo didáctico de uso de APIs de canvas o SVG en JavaScript.
- Automatización de contenido para documentación técnica: generar diagramas e ilustraciones reproducibles que se regeneran con cada cambio de texto.
- Despliegue local en hardware de consumo: con cuantizaciones i1-Q4_K_M (17,1 GB) el modelo puede ejecutarse en GPUs de gama alta para consumidores mediante llama.cpp, habilitando generación de imágenes sin dependencia de servicios en la nube.
- Investigación en generación basada en código: estudiar cómo los modelos de lenguaje representan imágenes como programas y evaluar la fidelidad de esa representación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo de cuantización más overhead de contexto. Para i1-Q4_K_M (17,1 GB) se recomienda al menos 20-24 GB de VRAM; para i1-Q2_K (11,3 GB), al menos 14-16 GB.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones de 4 bits; A100 40/80 GB o H100 para cuantizaciones de 5-6 bits o para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con Q2_K o IQ3_XXS.
- Opciones de despliegue: llama.cpp, Ollama (si soporta la arquitectura), y runners compatibles con GGUF; el modelo base puede ejecutarse con transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de generación de imágenes basada en código en la documentación proporcionada. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Pictor-27B-i1-GGUF | 27,3 B | no disponible | apache-2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación en el código generado: el JavaScript producido puede contener errores, APIs inexistentes o resultados visuales distintos a los solicitados, por lo que requiere validación antes de ejecutarse en producción.
- No se dispone de información sobre sesgos del modelo base ni sobre evaluaciones de seguridad.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base CodeImageGen/Pictor-27B, ya que la cuantización hereda sus restricciones.
- Las cuantizaciones de 2-3 bits pueden degradar notablemente la calidad del código generado; se recomienda Q4_K_M o superior para uso en producción.
- El modelo genera código que debe ejecutarse en un entorno controlado (sandbox) para evitar riesgos de seguridad derivados de la ejecución de JavaScript no verificado.
- No hay información sobre la longitud de contexto soportada, lo que limita la planificación de conversaciones largas.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Pictor-27B-i1-GGUF
- Modelo base: https://huggingface.co/CodeImageGen/Pictor-27B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Pictor-27B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Pictor-27B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
