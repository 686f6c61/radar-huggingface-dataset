# minimodels-ai/vision-one

## Resumen

Minimodels Vision One es un modelo multimodal de decisión desarrollado por minimodels-ai, distribuido bajo licencia Apache 2.0 y orientado a la toma de decisiones calibrada sobre entradas de texto e imagen. Se sirve como un runtime autocontenido sobre vLLM (versión 0.34.0) que expone endpoints HTTP propios (`/v1/systemone`, `/systemone` y `/health`) para las operaciones `choice`, `noul` y `score`, en lugar de una API de chat convencional. El modelo se etiqueta internamente como `gemma4` y cuenta con 31.273.088.876 parámetros totales según los pesos en safetensors.

La propuesta diferencial no es tanto el modelo base como el perfil de servicio: un backbone de lenguaje cuantizado en FP8 (W8A8) combinado con un codificador visual nativo en BF16, decodificación especulativa por bloques paralelos incluida en el repositorio (`speculator/`) y un presupuesto de tokens de visión en dos etapas gobernado por incertidumbre. Todo el conjunto (shards BF16, tokenizer, pesos del drafter y configuraciones de calibración) vive en el propio repositorio, de modo que el contenedor Docker puede construirse y ejecutarse completamente offline.

Es relevante ahora porque empaqueta en una sola imagen de contenedor un pipeline de decisión calibrada con visión, pensado para despliegues aislados (sin red, sin acceso a servicios externos) en los que se necesita una salida estructurada y una medida de confianza por petición, más que generación de texto libre. El modelo es muy reciente (creado el 25 de noviembre de 2026) y tiene una adopción todavía muy baja: 64 descargas y 0 likes en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), etiquetado internamente como `gemma4`; backbone de lenguaje cuantizado FP8 W8A8 y codificador visual nativo BF16 |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 W8A8 (backbone de lenguaje, cuantización online); BF16 nativo (codificador visual y shards fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards BF16 fusionados), más pesos del drafter especulativo en `speculator/` |

## Arquitectura y entrenamiento

La información disponible describe un modelo multimodal con dos componentes diferenciados: un backbone de lenguaje cuantizado en FP8 con esquema W8A8 (activaciones y pesos en 8 bits) y un codificador visual nativo que se mantiene en BF16. Sobre esa base se añade un mecanismo de decodificación especulativa sin pérdida mediante un drafter de bloques paralelos empaquetado en el repositorio, que según la model card alcanza entre 130 y 170+ tokens por segundo con caché de prefijo activada. El modelo se sirve exclusivamente a través de vLLM 0.34.0 en configuración de una sola GPU.

El rasgo técnico más distintivo es la gestión adaptativa del presupuesto visual y de razonamiento en función de la incertidumbre. Cada petición con imagen arranca con 560 tokens de visión (latencia mediana declarada de 210 a 240 ms) y solo escala a 1.120 tokens cuando el sistema detecta incertidumbre en gráficos analíticos, tablas financieras, documentos o diagramas geométricos. El pipeline admite BMP, PNG, JPEG y WEBP, corrige la orientación EXIF, procesa escala de grises de 16 bits y compone imágenes RGBA transparentes sobre fondo blanco. El enrutamiento de razonamiento sigue el mismo principio: una fase de incertidumbre analítica basada en esquema y prompt, seguida de una lectura calibrada posterior al razonamiento y de un límite estricto de tiempo de reloj por petición.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación.

## Capacidades

- Toma de decisiones estructurada sobre texto e imagen mediante las operaciones `choice`, `noul` y `score` expuestas en los endpoints propios.
- Comprensión de documentos, tablas financieras, gráficos analíticos y diagramas geométricos, con escalado automático del presupuesto de tokens visuales cuando la confianza es baja.
- Calibración explícita de la confianza: la arquitectura incorpora configuraciones de calibración y una lectura calibrada posterior al razonamiento.
- Decodificación especulativa sin pérdida integrada, orientada a reducir latencia en producción.
- Procesamiento de imágenes en múltiples formatos (BMP, PNG, JPEG, WEBP), con soporte de orientación EXIF, escala de grises de 16 bits y transparencia RGBA.
- Despliegue offline autocontenido: el contenedor funciona con `--network none` y sin privilegios de root.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido en el sentido habitual de los modelos conversacionales.

## Casos de uso

- Clasificación documental con confianza: el modelo puede recibir una imagen de un documento y devolver una decisión `choice` junto con una puntuación calibrada, lo que permite derivar automáticamente los casos de baja confianza a revisión humana.
- Extracción de decisiones sobre tablas financieras: gracias al escalado a 1.120 tokens de visión en tablas y gráficos analíticos, resulta adecuado para decidir categorías o validar cifras en informes escaneados.
- Validación de diagramas técnicos: en entornos de ingeniería se puede usar para comprobar si un diagrama geométrico cumple un esquema esperado, aprovechando el presupuesto visual ampliado en casos inciertos.
- Enrutamiento de tickets con imagen adjunta: la operación `score` permite puntuar la pertenencia de una captura o foto a una categoría concreta dentro de un flujo de triaje, con umbrales ajustados sobre la calibración del modelo.
- Despliegue en entornos aislados o regulados: al ejecutarse con `--network none` y sin root, encaja en infraestructuras con requisitos de confidencialidad donde no se permite tráfico saliente ni dependencias externas en tiempo de ejecución.
- Evaluación automática de calidad en pipelines internos: el endpoint `/v1/systemone` con límite de tiempo por petición permite integrar el modelo como juez binario o puntuador en procesos batch de control de calidad.
- Sistemas de decisión con latencia controlada: la decodificación especulativa y el presupuesto visual inicial de 560 tokens (210-240 ms) lo hacen apto para servicios interactivos que necesitan respuestas en el orden de décimas de segundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara métricas de servicio: 130-170+ tokens por segundo con decodificación especulativa, latencia mediana de 210-240 ms para el primer nivel de presupuesto visual y un tiempo de arranque en frío de 45-100 segundos para la captura de grafos CUDA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 31.273 millones de parámetros y shards BF16 en repositorio (67,9 GB), el peso en BF16 ronda los 62 GB; el backbone en FP8 W8A8 reduce el coste del lenguaje a aproximadamente 1 byte por parámetro, aunque el codificador visual y el drafter permanecen en BF16.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un despliegue en una sola GPU requiere previsiblemente aceleradores de 80 GB (A100, H100) o superiores; no hay confirmación oficial.
- GPU de consumo: no hay información que confirme que quepa en tarjetas consumer (RTX 4090 de 24 GB u otras); el tamaño del repositorio y los 31.000 millones de parámetros lo hacen improbable sin cuantización adicional no documentada.
- Opciones de despliegue: vLLM 0.34.0 como runtime oficial, empaquetado en imagen Docker propia con endpoints `/health`, `/v1/models` y `/v1/systemone`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 130-170+ tokens por segundo declarados; 210-240 ms de latencia mediana en el primer nivel de tokens visuales; arranque en frío de 45-100 s.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión multimodal calibrada con runtime propio), y no se dispone de datos de benchmarks que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Adopción muy baja: 64 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación por terceros.
- Ausencia total de benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni métricas de decisión que permitan evaluar su calidad frente a alternativas.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingüe sin verificación previa.
- Longitud de contexto no especificada: limita la planificación de casos con documentos o conversaciones largas.
- API no convencional: expone operaciones `choice`, `noul` y `score` en lugar de una API de chat estándar, lo que exige adaptar la integración y no es compatible directamente con clientes OpenAI genéricos.
- Dependencia fuerte de vLLM 0.34.0 y de un drafter especulativo propio: actualizar el runtime o sustituir componentes puede romper la calibración o el rendimiento declarado.
- Riesgo de alucinación y de calibración mal transferida: la confianza calibrada se ha ajustado para dominios concretos (documentos, tablas, gráficos, diagramas); fuera de esos dominios la puntuación puede no ser fiable.
- El límite estricto de tiempo por petición puede truncar el razonamiento en casos complejos, degradando la decisión sin aviso explícito al consumidor.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse `NOTICES.md` para las atribuciones de terceros asociadas al modelo base y a los componentes empaquetados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minimodels-ai/vision-one
- Repositorio de pesos y runtime (mismo repositorio, shards, tokenizer, `speculator/` y configuraciones de calibración): https://huggingface.co/minimodels-ai/vision-one/tree/main
- Licencia Apache 2.0: https://huggingface.co/minimodels-ai/vision-one/blob/main/LICENSE
- Atribuciones de terceros: https://huggingface.co/minimodels-ai/vision-one/blob/main/NOTICES.md
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos enlazados por el autor.
