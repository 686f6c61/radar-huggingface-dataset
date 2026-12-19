# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF es una derivacion comunitaria no oficial del modelo multimodal zai-org/GLM-5.3-Flash, publicada por GCSA-AiLab en formato GGUF. Se trata de un modelo de 320.000 millones de parametros totales con arquitectura MoE (18.000 millones activos por token, 45 capas, 8 de 288 expertos enrutados mas un experto compartido) al que se le han aplicado tecnicas de abliteration y un LoRA v2 ya fusionado para reducir los comportamientos de rechazo, ademas de cuantizarse en Q4, Q6 y Q8_0.

El modelo base es el primer GLM-5 entrenado de forma nativa en multiples modalidades, con unos 30 billones de tokens multimodales de preentrenamiento y una ventana de contexto de hasta 1.048.576 tokens. Sin embargo, esta version GGUF no incluye proyector visual independiente, por lo que en la practica debe usarse para texto y codigo. Su relevancia actual radica en que permite ejecutar un modelo de escala 320B en infraestructura local o privada mediante cuantizacion, con la contrapartida de un tamano de repositorio de 705,2 GB y requisitos de hardware muy elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atencion dispersa y atencion lineal), 45 capas, 8 de 288 expertos enrutados mas 1 experto compartido por capa |
| Parametros totales | 320B (313.326.811.966 segun metadatos del Hub) |
| Parametros activos | 18B por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original |
| Tipos de cuantizacion | Q4 (127,659 GiB), Q6 (218,759 GiB), Q8_0 (310,318 GiB) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts con 45 capas, donde cada capa MoE selecciona 8 de 288 expertos enrutados mas un experto compartido, lo que da 18B parametros activos sobre un total de 320B. Incorpora atencion dispersa y atencion lineal para reducir el coste computacional en entradas largas, lo que permite sostener una ventana de contexto de hasta 1.048.576 tokens. El preentrenamiento del modelo original utilizo aproximadamente 30 billones de tokens multimodales (texto, imagen y video) y el modelo dispone de tres niveles de esfuerzo de razonamiento.

Sobre esta base, GCSA-AiLab aplica un proceso de abliteration orientado a modificar el comportamiento de rechazo, junto con un LoRA v2 que ya viene fusionado en los pesos (no debe volver a cargarse el adaptador original). Las etiquetas del repositorio indican tecnicas RCO y GSQ, aunque la model card no detalla su implementacion tecnica. Esta version GGUF carece de proyector visual separado, por lo que las capacidades de imagen y video del modelo original no estan operativas en este paquete.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (segun el modelo base).
- Generacion de codigo y planificacion de secuencias de llamadas a herramientas para aplicaciones.
- Soporte de tool calling y planificacion multi-paso, heredado del modelo base.
- Capacidades multilingues: no disponibles en detalle en la informacion proporcionada.
- Capacidades de vision y video: presentes en el modelo base, pero no operativas en este GGUF al no incluir proyector visual.
- Comportamiento de rechazo reducido mediante abliteration, orientado a usos sin filtros de contenido.

## Casos de uso

- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse como servicio de inferencia para revision de codigo, generacion de tests o refactorizacion, aprovechando su soporte de tool calling y su contexto de hasta 1M tokens para analizar repositorios completos.
- Analisis de documentos extensos: con una ventana de 1.048.576 tokens, es adecuado para resumir, extraer entidades o responder preguntas sobre contratos, informes tecnicos o bases de codigo de gran tamano en una sola pasada.
- Agentes autonomos multi-paso: la planificacion de secuencias de tool calls del modelo base permite construir agentes que encadenan busquedas, ejecucion de codigo y llamadas a APIs.
- Investigacion sobre seguridad y alineacion: al ser una version con abliteration, sirve como objeto de estudio para evaluar como cambian los comportamientos de rechazo y que riesgos introduce la modificacion.
- Despliegue privado en entornos con requisitos de soberania de datos: al ejecutarse en formato GGUF con llama.cpp o motores compatibles, permite inferencia local sin enviar datos a terceros.
- Generacion de contenido creativo sin restricciones editoriales: el ajuste de rechazo lo hace util para escritura tecnica o creativa en dominios donde el modelo original declinaria responder.
- Prototipado de asistentes conversacionales: la naturaleza conversacional del paquete y su licencia MIT facilitan experimentos en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 128 GiB para Q4, 219 GiB para Q6 y 310 GiB para Q8_0, segun los tamanos de los repositorios de cada cuantizacion.
- GPU recomendadas: no cabe en GPUs de consumo; requiere configuraciones multi-GPU de clase servidor (por ejemplo, varios H100 o A100 de 80 GB en paralelo) o descarga en CPU/RAM con llama.cpp.
- GPU de consumo: no es viable en RTX 4090 ni similares por el tamano de los pesos.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF (este) | 320B totales / 18B activos | 1.048.576 tokens (original) | MIT | GGUF Q4/Q6/Q8 en Hugging Face |
| zai-org/GLM-5.3-Flash (original) | 320B totales / 18B activos | 1.048.576 tokens | MIT | Pesos originales con soporte multimodal completo |
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive (version anterior) | 320B totales / 18B activos | 1.048.576 tokens (original) | MIT | Coleccion multi-precision anterior |

La diferencia clave frente al original es la ausencia de proyector visual en el GGUF y la modificacion del comportamiento de rechazo; frente a la coleccion anterior, este paquete se presenta como archivo publico con versiones separadas por cuantizacion para evitar descargar el repositorio completo.

## Limitaciones y advertencias

- La abliteration altera los mecanismos de rechazo del modelo; la model card advierte explicitamente de que los cambios experimentales pueden modificar las salvaguardas y recomienda validar las salidas y las medidas de seguridad antes de usarlo.
- Al no incluir proyector visual, las capacidades de imagen y video del modelo base no estan disponibles en este GGUF.
- El tamano de 705,2 GB del repositorio completo y los 127,659 GiB minimos de la cuantizacion Q4 hacen inviable su despliegue en hardware de consumo.
- Riesgo de alucinacion: no se aportan datos especificos, pero es un riesgo inherente a modelos de este tipo y debe mitigarse con validacion.
- Idiomas soportados: no disponibles en la informacion proporcionada; la model card solo ofrece guias en varios idiomas, no una lista de idiomas del modelo.
- Licencia MIT: permite uso comercial, pero se deben respetar los terminos del modelo upstream y la legislacion aplicable, especialmente dado el ajuste de rechazo.
- Es una derivacion comunitaria no oficial; no cuenta con el respaldo de zai-org y su mantenimiento depende de GCSA-AiLab.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Licencia upstream: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Cuantizacion Q4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4
- Cuantizacion Q6: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6
- Cuantizacion Q8_0: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0
- Coleccion anterior: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive
- Guia en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/en.md
- Detalles tecnicos en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/technical-en.md
