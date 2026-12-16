# Bleepest/phase2-v2-b4b2

## Resumen

Bleepest/phase2-v2-b4b2 es un conjunto de adaptadores de interpretabilidad (activation readers) para el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario Bleepest como contribución al Looped Lens Challenge de NDIF. No es un modelo generativo independiente: es un lector de activaciones de una sola posición que, dado el estado oculto de una visita concreta del backbone, proyecta una predicción sobre el token siguiente o el contenido eventual de la respuesta. El repositorio ocupa 0,6 GB e incluye únicamente los adaptadores en FP32 para CPU, dos referencias de enrutamiento de tokens derivadas de Mini y dos tablas de limpieza de vocabulario; el backbone no se distribuye.

La relevancia de esta ficha es metodológica: muestra cómo se empaqueta un artefacto de interpretabilidad reproducible (pesos safetensors, licencia MIT, créditos de fuentes de datos) frente a un modelo de propósito general. El lector de texto está compuesto por diez adaptadores Bleep G10 de anchura 1.024, entrenados sobre 407.198 ejemplos con semilla 20261215 y seleccionados sobre 2.656 ejemplos de validación, y lee las visitas 27, 29, 36, 39, 42, 43, 44, 45, 46 y 47. El lector de imagen usa el estado del primer bloque con una proyección de anchura 2.048 y se ajustó sobre 156.800 ejemplos de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de lectura de activaciones (activation readers) sobre el backbone thinkingmachines/Inkling-2-Mini; no es un transformer completo |
| Parametros totales | No disponible (repo de 0,6 GB; adaptadores de texto de anchura 1.024 y proyección de imagen de anchura 2.048) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en FP32 para CPU |
| Idiomas soportados | No disponible |
| Licencia | MIT para la contribución de Bleepest; Apache 2.0 para las referencias de enrutamiento derivadas de Mini; los trabajos fuente conservan sus propios términos |
| Formato de pesos | safetensors (adaptadores FP32 para CPU, dos referencias de enrutamiento de tokens y dos tablas de limpieza de vocabulario) |

## Arquitectura y entrenamiento

El artefacto no contiene un modelo de lenguaje, sino lectores que transforman el estado oculto de Mini en predicciones de token. El lector de imagen utiliza el estado del primer bloque, una proyección de anchura 2.048 y la normalización y cabeza de salida de Mini; su salida se repite en las diez visitas y se ajustó con 156.800 ejemplos de imagen, incluyendo anotaciones de objetos y atributos de Visual Genome. Los diez adaptadores de texto son los lectores Bleep G10, de anchura 1.024, entrenados con 407.198 ejemplos (semilla 20261215) y seleccionados sobre 2.656 ejemplos de validación; sus máscaras excluyeron la extensión de Visual Genome y las tres ramas de texto comparten pesos. Cada llamada consume únicamente la posición suministrada en esa visita, y el lector de texto transforma el estado en ejecución y los bloques anteriores para las capas finales de Mini.

El entrenamiento empleó prompts transformados, ejercicios generados, recortes y etiquetas procedentes de un conjunto amplio de fuentes: LVIS, COCO y COCO-Stuff, TextOCR, Open Images, CLEVR, DocVQA, UltraChat, Tulu 3, OASST, TyDi QA, FineWeb-Edu, 2WikiMultihopQA, MuSiQue, MQuAKE, PopQA, Wikidata5M, GSM8K, SVAMP, MathQA y CRUXEval, además de ChartQA, DROP y HotpotQA en la revisión de procedencia. El release excluye el backbone, los registros de entrenamiento, las imágenes, los elementos de evaluación, el estado del optimizador y las credenciales. No se documenta RLHF, DPO ni ninguna técnica de alineación.

## Capacidades

- Lectura de activaciones de una sola posición en diez visitas concretas (27, 29, 36, 39, 42, 43, 44, 45, 46 y 47) del backbone Inkling-2-Mini.
- Predicción de token siguiente o de contenido eventual a partir del estado oculto suministrado, con la normalización y la cabeza de salida de Mini.
- Rama de imagen basada en el estado del primer bloque con proyección de anchura 2.048, entrenada con ejemplos de imagen y anotaciones de Visual Genome.
- Tres ramas de texto que comparten los pesos de los adaptadores G10 y transforman el estado en ejecución y los bloques anteriores para las capas finales.
- Dos referencias de enrutamiento de tokens derivadas de Mini, normalizadas para comparación con el estado de bloque suministrado.
- Dos tablas de limpieza de vocabulario incluidas en el safetensors.
- No dispone de generación de texto autónoma, tool calling, capacidades de agente, visión de extremo a extremo ni soporte multilingüe documentado: depende por completo del backbone y del código del lens de la Fase 2.

## Casos de uso

- Auditoría de mecanismos internos en investigación de interpretabilidad: usar los lectores sobre las visitas 27 a 47 para inspeccionar qué predicciones emergen en cada visita y comparar la trayectoria de la representación con la respuesta final del modelo.
- Validación de hipótesis causales en estudios de razonamiento: emplear las predicciones por visita como señal correlacional para diseñar experimentos de intervención posteriores, teniendo en cuenta que el propio autor advierte que no establecen una explicación causal.
- Reproducción de resultados del Looped Lens Challenge: ejecutar el código del lens de la Fase 2 con estos adaptadores para verificar predicciones sobre los mismos ejemplos y comparar con otras contribuciones del reto.
- Análisis de representaciones multimodales: aplicar la rama de imagen (estado del primer bloque, proyección 2.048) para estudiar cómo se codifican objetos y atributos de Visual Genome en las capas iniciales de Mini.
- Diagnóstico de vocabulario y tokenización: utilizar las dos tablas de limpieza de vocabulario y las referencias de enrutamiento para depurar discrepancias entre los tokens predichos por el lector y el vocabulario efectivo del backbone.
- Docencia y formación en interpretabilidad mecanicista: servir como ejemplo reproducible y ligero (0,6 GB, FP32 en CPU, licencia MIT) de cómo se empaqueta un lector de activaciones con sus créditos de datos y sus límites explícitos.
- Integración en pipelines de evaluación de modelos base: conectar los adaptadores a un servicio que exponga estados de bloque de Mini para obtener señales de predicción temprana en puntos intermedios del cálculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el artefacto completo; los adaptadores se distribuyen en FP32 para CPU y el repositorio pesa 0,6 GB, por lo que caben en memoria de sistema convencional. El backbone Inkling-2-Mini no se incluye y sus requisitos no están documentados en la información proporcionada.
- GPU recomendadas: no disponible. El artefacto está pensado para ejecutarse en CPU; para el backbone habría que consultar la ficha de thinkingmachines/Inkling-2-Mini.
- Cabe en GPU consumer: sí para los adaptadores (0,6 GB en FP32); para el backbone, no disponible.
- Opciones de despliegue: carga directa de safetensors en CPU junto con el código del lens de la Fase 2 del Looped Lens Challenge y el backbone Inkling-2-Mini. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bleepest/phase2-v2-b4b2 | Lectores de activaciones sobre Inkling-2-Mini | No disponible (0,6 GB, FP32) | No disponible | MIT (adaptadores) | Hugging Face, 0 descargas, 0 likes |
| Bleepest/phase2-v2-g10 | Lectores de texto G10 (mismos pesos que las tres ramas de texto de este release) | Anchura 1.024 | No disponible | MIT | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base multimodal | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros del backbone en la información proporcionada, por lo que la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Las predicciones del lector pueden describir contenido adyacente o la respuesta eventual; no establecen una explicación causal del razonamiento del modelo, según advierte el propio autor.
- El lector de imagen repite su salida en las diez visitas, por lo que no aporta información diferenciada por visita.
- El release excluye el backbone, los registros de entrenamiento, las imágenes, los elementos de evaluación, el estado del optimizador y las credenciales: no es un modelo autónomo y requiere el código del lens de la Fase 2 y el modelo Mini.
- Las tres ramas de texto comparten pesos, de modo que no son lectores independientes.
- Las máscaras de entrenamiento excluyeron la extensión de Visual Genome, lo que puede introducir sesgo de cobertura en la rama de imagen.
- La licencia MIT cubre solo la contribución de Bleepest; los trabajos fuente y el modelo base conservan sus propios términos (Apache 2.0 para Mini, GPL-3.0 para ChartQA, CC BY-SA para DROP, HotpotQA y varias fuentes léxicas, licencia de WordNet 3.0 de Princeton). La aplicación de estos términos a los parámetros aprendidos no está resuelta en la model card.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado ni idiomas documentados: no hay evidencia de uso en producción ni de validación externa.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de contexto o idioma del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Bleepest/phase2-v2-b4b2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Lectores Bleep G10: https://huggingface.co/Bleepest/phase2-v2-g10
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Visual Genome: https://visualgenome.org/
- Open Images: https://storage.googleapis.com/openimages/web/factsfigures.html
- LVIS: https://www.lvisdataset.org/
- ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- DROP: https://huggingface.co/datasets/ucinlp/drop
- HotpotQA: https://hotpotqa.github.io/
- CMUdict: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- Open Multilingual Wordnet: https://github.com/omwn/omw-data
- Apache License 2.0: https://www.apache.org/licenses/LICENSE-2.0
- GPL-3.0: https://www.gnu.org/licenses/gpl-3.0.html
- CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
