# Databeeg/Beegy-Bilge-9B-Instruct-GGUF-Q5_K_M

## Resumen

Beegy-Bilge-9B-Instruct-GGUF-Q5_K_M es una cuantización de 5 bits en formato GGUF del modelo Beegy-Bilge-9B-Instruct-BF16, desarrollado por Databeeg y construido sobre la base Bilge-9B de TÜBİTAK BİLGEM. Se trata de un modelo instruct/chat orientado al turco (tr) con soporte secundario de inglés (en), afinado para seguimiento de instrucciones, salida estructurada en JSON y llama a herramientas (tool calling / function calling) en entornos de agentes.

El modelo resuelve el problema de desplegar un LLM turco de calidad en hardware modesto: la versión Q5_K_M reduce el peso del repositorio a aproximadamente 6,4 GB, manteniendo un rendimiento casi idéntico al BF16 en las pruebas publicadas (macro media de 71,72 % frente a 71,91 % del BF16 y 59,29 % de la base Bilge-9B). La cuantización permite ejecutarlo en GPU de consumo y en CPU mediante llama.cpp.

Es relevante ahora porque cubre un nicho poco atendido —el turco como idioma principal con capacidades de agente y salida estructurada— y porque su licencia comunitaria (bilge-community-1.0) y su formato GGUF facilitan la evaluación local y la integración en pipelines existentes sin requerir infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Bilge-9B), modelo instruct/chat |
| Parametros totales | No disponible (el recuento de parametros del repo figura como no verificado; el nombre indica 9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (5 bits); el modelo base está en BF16 |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp); base en BF16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de su designación como Bilge-9B. Los tags de la ficha indican que el entrenamiento instruct se realizó mediante SFT y QLoRA, con datos sintéticos (synthetic-data), partiendo del modelo base Databeeg/Beegy-Bilge-9B-Instruct-BF16. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación destacable de esta ficha concreta es la cuantización Q5_K_M: cuantizada en 5 bits con el esquema K-quants de llama.cpp, conserva un rendimiento muy cercano al BF16 (71,72 % frente a 71,91 % en la macro media de cuatro pruebas en turco), lo que la hace adecuada para despliegues con presupuesto de memoria reducido sin degradar de forma apreciable la calidad. El autor señala que las mediciones se hicieron cargando los pesos GGUF y comparándolos con BF16 en el mismo servidor, y que los resultados con llama.cpp pueden variar ligeramente.

## Capacidades

- Generación de texto en turco e inglés con enfoque instruct y chat.
- Seguimiento de instrucciones (instruction-following) evaluado con pruebas en turco.
- Llama a herramientas (tool calling) y function calling, con soporte para el rol de agente.
- Salida estructurada en JSON (structured-output).
- Razonamiento y conocimiento general: el autor reporta resultados en ARC-Challenge-TR, GSM8K-TR, HellaSwag-TR y PIQA-TR.
- Matemáticas de nivel escolar (GSM8K-TR) con solución corta.
- Capacidad conversacional y de continuación de texto.
- No se indica soporte de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Atención al cliente en turco: el modelo puede mantener conversaciones multi-turno y generar respuestas coherentes en turco; conviene verificar la ventana de contexto real antes de producción, ya que no está documentada.
- Asistentes con llamada a herramientas: gracias al soporte de tool calling y function calling, puede integrarse como capa de decisión en agentes que consultan APIs (reservas, facturación, consultas de estado) devolviendo llamadas estructuradas.
- Extracción de datos a JSON: su salida estructurada permite convertir textos o formularios en turco en objetos JSON tipados para pipelines de ingestión.
- Automatización de agentes multi-paso: el modelo puede encadenar razonamiento y acciones en flujos de automatización, por ejemplo en operaciones internas con catálogo de funciones definido.
- Procesamiento de documentación en turco: resúmenes, clasificación y respuesta a preguntas sobre textos administrativos o legales en turco.
- Despliegue local y edge: al estar en GGUF Q5_K_M (~6,4 GB en el repositorio), puede ejecutarse con llama.cpp en máquinas sin GPU dedicada o con GPU de consumo para prototipos y evaluación offline.
- Educación y tutoría en turco: resolución de problemas matemáticos y explicaciones de ciencias, apoyándose en los resultados reportados en GSM8K-TR y ARC-Challenge-TR.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan la cuantización Q5_K_M con el modelo BF16 y con la base Bilge-9B en cuatro pruebas en turco. La evaluación instruct se realizó con cada pregunta como mensaje de usuario independiente, sin ejemplos, temperatura 0; en opción múltiple se evaluó la etiqueta elegida y en GSM8K-TR el número de la última línea de la solución. Se contaron como incorrectas 19 respuestas que no respetaron el formato en ARC, GSM8K, HellaSwag y PIQA.

| Test | Preguntas | GGUF Q5_K_M | BF16 | Bilge-9B-base |
|---|---|---|---|---|
| ARC-Challenge-TR (ciencias) | 1.172 | 73,29 % | 72,87 % | 54,35 % |
| GSM8K-TR (matemáticas) | 1.319 | 66,79 % | 67,10 % | 51,48 % |
| HellaSwag-TR (continuación de texto) | 1.554 | 71,88 % | 72,27 % | 58,40 % |
| PIQA-TR (sentido práctico) | 1.838 | 74,92 % | 75,41 % | 72,91 % |
| Macro media | 5.883 | 71,72 % | 71,91 % | 59,29 % |

Nota del autor: los resultados de la base provienen de la model card de BILGEM-AI/Bilge-9B-base y los métodos de medición pueden diferir. No se han publicado resultados de benchmarks en inglés ni comparativas con modelos de otros desarrolladores en la información disponible.

## Requisitos de hardware

- Peso del repositorio: 6,4 GB, correspondiente a los pesos GGUF Q5_K_M; el requisito de memoria para inferencia debe añadir la caché KV y el margen del runtime, que no están documentados.
- GPU recomendadas: no disponibles en la model card; al tratarse de un GGUF de ~6,4 GB, cabría en GPU de consumo con suficiente VRAM, pero el dato concreto no está publicado.
- Opciones de despliegue: llama.cpp (tag llama-cpp) y runtimes compatibles con GGUF; se indica endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (macro turco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beegy-Bilge-9B-Instruct-GGUF-Q5_K_M | ~9B (no verificado) | No disponible | 71,72 % | bilge-community-1.0 | Hugging Face (GGUF) |
| Beegy-Bilge-9B-Instruct-BF16 | ~9B | No disponible | 71,91 % | bilge-community-1.0 | Hugging Face (BF16) |
| Bilge-9B-base | ~9B | No disponible | 59,29 % | No disponible en esta ficha | Hugging Face (BILGEM-AI) |

No se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio figura como no verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de la etiqueta del nombre.
- La longitud de contexto no está documentada, lo que limita el diseño de aplicaciones con conversaciones o documentos largos.
- El modelo está orientado principalmente al turco; su rendimiento en inglés no se ha publicado y puede ser inferior.
- El autor advierte que los resultados con llama.cpp pueden variar respecto a las mediciones hechas cargando los pesos GGUF en servidor.
- La licencia bilge-community-1.0 es "other": hay que revisar el archivo LICENSE antes de uso comercial o redistribución, ya que las condiciones concretas no están detalladas en la ficha.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; como en todo LLM de este tamaño, conviene validar salidas en dominios sensibles.
- Los benchmarks de la base Bilge-9B provienen de otra model card con métodos posiblemente distintos, por lo que la comparación directa debe tomarse con cautela.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Databeeg/Beegy-Bilge-9B-Instruct-GGUF-Q5_K_M
- Modelo base BF16: https://huggingface.co/Databeeg/Beegy-Bilge-9B-Instruct-BF16
- Bilge-9B-base (TÜBİTAK BİLGEM): https://huggingface.co/BILGEM-AI/Bilge-9B-base#benchmark-results
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
