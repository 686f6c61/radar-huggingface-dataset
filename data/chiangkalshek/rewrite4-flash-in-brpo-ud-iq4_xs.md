# ChiangKalshek/rewrite4-flash-in-brpo-UD-IQ4_XS

## Resumen

rewrite4-flash-in-brpo-UD-IQ4_XS es una cuantización GGUF del modelo rewrite4-flash-in-brpo, un ajuste fino de Qwen4-35B-A3B (arquitectura MoE) desarrollado por el usuario ChiangKalshek a partir del trabajo de beileng. El modelo está especializado en la reescritura de texto en chino para eliminar el estilo "de IA" en novelas web y roleplay conversacional; no es un modelo de generación creativa desde cero, sino de transformación de texto existente.

La relevancia de esta versión concreta reside en su estrategia de cuantización por capas denominada hotLayerMix: en lugar de aplicar un único ancho de bits a todo el modelo, se identifican las 12 capas de 40 con mayor concentración de tráfico en los expertos enrutados y se les asigna precisión UD-IQ4_XS, mientras que las 28 restantes usan UD-IQ2_XXS. El resultado ocupa 24,57 GiB (3,7422 BPW) frente a los 30,5 GiB de una cuantización UD-IQ4_XS completa, lo que permite ejecutarlo en GPU de consumo de 24 GiB descargando la tabla PLE a memoria del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con MTP (multi-token prediction) nativo y tabla PLE embebida |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B activos según nomenclatura del modelo base |
| Parametros activos | A3B (aproximadamente 3B activos por token, según el nombre del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF UD-IQ4_XS con mezcla por capas: 12/40 capas con expertos enrutados en IQ4_XS (gate/up) y Q4_K (down); 28/40 capas en IQ2_XS/IQ2_S; tensores no expertos en UD3.5 IQ4_XS; tabla PLE en IQ4_NL |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a las condiciones de Qwen oficial) |
| Formato de pesos | GGUF (llama.cpp), 24,57 GiB / 25.149,93 MiB, 3,7422 BPW |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35B parámetros totales y unos 3B activos por token. Sobre él se aplicó un ajuste fino de reescritura de texto en chino mediante refuerzo por preferencias (etiquetas brpo y divpo en el repositorio), del que esta versión corresponde a un checkpoint intermedio (Wave 29) en precisión BF16 antes de cuantizar. El modelo incorpora una tabla PLE (`per_layer_token_embd`) de unos 20,5B parámetros que se consulta de forma dispersa y no participa en operaciones matriciales densas, además de una capa de predicción multi-token (MTP) nativa para decodificación especulativa.

La cuantización se realizó con Unsloth Dynamic v3.5 (receta oficial para Qwen4 de 2026-12-28) y el cuantizador `b13729-mix-2232914`, usando una matriz de importancia `imatrix_unsloth.gguf_file` de 93 chunks. Para elegir las capas de alta precisión se ejecutaron 754 prompts de reescritura con temperatura 1.0 y MTP desactivado (unos 3,81M tokens generados), midiendo en cada capa la fracción de tráfico que absorbían sus 10% de expertos más usados. Las 12 capas seleccionadas (20, 28, 29, 30, 32, 33, 34, 35, 36, 37, 38 y 39) concentran ese tráfico y reciben IQ4_XS en gate/up y Q4_K en down; el resto usa IQ2_XS, salvo 5 capas con down en IQ2_S. La mezcla es por capa, no por experto individual.

## Capacidades

- Reescritura de texto en chino para eliminar marcas de estilo "de IA" en novelas web y prosa conversacional.
- Transformación de texto existente con preservación de contenido; no está entrenado para creación ni continuación desde cero.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Decodificación especulativa mediante la capa MTP nativa incluida en los pesos.
- Capacidades multilingües: limitadas al chino según la etiqueta de idioma del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Reescritura de capítulos de novelas web: el modelo recibe un fragmento de capítulo y devuelve una versión con vocabulario y ritmo más naturales, eliminando fórmulas repetitivas de IA; es su tarea principal de entrenamiento y la que motivó el ajuste por refuerzo.
- Integración en SillyTavern (酒馆): el backend oficial `bei-leng/rewrite` expone el modelo como servicio de reescritura en roleplay, de modo que las respuestas del personaje pasan por el modelo antes de mostrarse al usuario.
- Servicio de API de reescritura: el mismo backend permite exponer un endpoint HTTP para que otras aplicaciones envíen texto y reciban la versión reescrita, útil para plataformas de publicación de ficción.
- Edición asistida de manuscritos: autores que quieren pulir diálogos o descripciones manteniendo la trama pueden pasar párrafos por el modelo y revisar la salida antes de publicar.
- Corrección de estilo en pipelines editoriales: como el modelo trabaja sobre texto ya generado, encaja como paso posterior a un modelo de generación en un flujo de dos etapas (generar con un modelo grande, reescribir con este).
- Evaluación de calidad de reescritura: el backend incluye `locate` para localizar el cuerpo del texto y `JEVnovel` para puntuación a nivel de oración, lo que permite medir automáticamente la mejora antes y después de la reescritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite a un informe técnico y a un fichero de ejemplos de reescritura en el repositorio `beileng/rewrite4-flash-in-brpo-q4km`, pero no se incluyen cifras numéricas de evaluación en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 24,57 GiB si se carga el modelo completo en GPU; unos 13-14 GiB si se descarga la tabla PLE (`per_layer_token_embd`, aproximadamente 10,7 GiB en IQ4_NL) a memoria del sistema con `-ot "per_layer_token_embd=CPU"`.
- GPU recomendadas: 48 GiB o más (A6000, L40S, A100 80GB, H100) para carga completa; GPU de consumo de 24 GiB (RTX 3090, RTX 4090) con la tabla PLE en CPU.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GiB con la opción de descarga de PLE; en tarjetas de 16 GiB no hay datos que confirmen que funcione.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, cuantizador `b13729-mix-2232914`), backend `bei-leng/rewrite` para uso como servicio de reescritura, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| rewrite4-flash-in-brpo-UD-IQ4_XS (este) | 56,4B totales / ~3B activos | No disponible | Apache-2.0 | Cuantización hotLayerMix de 24,57 GiB; 12/40 capas en IQ4_XS |
| rewrite4-flash-in-brpo GGUF Q4_K_M | 56,4B totales / ~3B activos | No disponible | Apache-2.0 | Cuantización uniforme Q4_K_M del mismo checkpoint Wave 29 |
| rewrite4-flash-in-brpo GGUF Q3_K_M | 56,4B totales / ~3B activos | No disponible | Apache-2.0 | Cuantización uniforme Q3_K_M, menor tamaño y precisión |
| rewrite4-flash-in-brpo BF16 | 56,4B totales / ~3B activos | No disponible | Apache-2.0 | Versión sin cuantizar del checkpoint Wave 29 |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para reescritura en chino; no debe usarse para generación desde cero ni para otros idiomas.
- Es una cuantización agresiva en 28 de las 40 capas (IQ2_XS/IQ2_S en expertos enrutados), por lo que puede degradar la calidad frente al BF16 o al Q4_K_M en prompts fuera de la distribución de reescritura.
- La mezcla de precisión es por capa y no por experto; los expertos poco usados dentro de las capas de alta precisión también reciben IQ4_XS, y los muy usados dentro de las capas de baja precisión reciben IQ2_XS.
- El autor indica que el modelo es solo para investigación y pide no usarlo para generación ilegal o inapropiada.
- La licencia Apache-2.0 del repositorio queda supeditada a las condiciones oficiales de Qwen para el modelo base; conviene revisarlas antes de uso comercial.
- No hay datos publicados de benchmarks ni de latencia, lo que dificulta comparar su rendimiento real frente a otras cuantizaciones.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de reescritura, puede introducir cambios de contenido no solicitados que requieren revisión humana.
- El repositorio no incluye el prompt de sistema; el autor advierte que cada versión de rewrite requiere su prompt de sistema específico y que debe configurarse correctamente en el backend.
