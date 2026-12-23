# Maani/ARNS.GMA4-E4B

## Resumen

ARNS.GMA4-E4B es una redistribución en formato GGUF del modelo Gemma-4-E4B-IT de Google, modificado mediante técnicas de "abliteration" y publicada por el usuario Maani. Los pesos provienen a su vez de la variante HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive, que elimina los mecanismos de rechazo del modelo original manteniendo, según el autor, el resto de capacidades intactas. El resultado es un modelo multimodal (texto, imagen, vídeo y audio) de aproximadamente 4.000 millones de parámetros con una ventana de contexto de 131.000 tokens.

El modelo base, google/gemma-4-e4b-it, emplea una arquitectura transformer de 42 capas con atención mixta (ventana deslizante de 512 tokens combinada con atención completa) y 18 capas con KV compartida para reducir el consumo de memoria. La ficha se centra en la versión GGUF distribuida por Maani, con pesos cuantizados mediante importance matrix (imatrix) en múltiples niveles de precisión (Q2 a Q8) y un proyector multimodal separado (mmproj) en f16.

La relevancia de esta ficha reside en que combina tres factores poco habituales en modelos de su tamaño: soporte nativo de imagen, vídeo y audio, contexto largo de 131K tokens y una política de contenido sin rechazos. Esto lo hace interesante para despliegues locales en hardware de consumo, aunque con las advertencias legales y éticas que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención mixta (sliding window de 512 tokens + atención completa), 42 capas, 18 capas con KV compartida |
| Parametros totales | 7.518.069.290 según metadatos del Hub; 4B según la model card del autor |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.000 tokens |
| Tipos de cuantizacion | Q2_K_P, IQ3_M, Q3_K_M, Q3_K_P, IQ4_XS, Q4_K_M, Q4_K_P, Q5_K_M, Q5_K_P, Q6_K, Q6_K_P, Q8_0, Q8_K_P; proyector multimodal en f16 |
| Idiomas soportados | Inglés y multilingüe (según etiquetas del Hub) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | GGUF (llama.cpp y runtimes compatibles) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Gemma-4-E4B-IT de Google: un transformer de 42 capas que alterna atención de ventana deslizante de 512 tokens con atención completa, e incorpora 18 capas con KV compartida para reducir el coste de memoria en contextos largos. El modelo es nativamente multimodal y acepta entradas de texto, imagen, vídeo y audio; el procesamiento visual y auditivo se realiza mediante un proyector multimodal separado (archivo mmproj) que debe cargarse junto al GGUF principal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La modificación introducida por HauhauCS consiste en una ablación de los mecanismos de rechazo ("abliterated"), que según el autor no altera datasets ni capacidades del modelo original. Las cuantizaciones K_P ("Perfect") son perfiles de cuantización personalizados que, según el autor, preservan calidad equivalente a 1-2 niveles superiores con solo un 5-15% más de tamaño, y todas las cuantizaciones se generaron con importance matrix (imatrix) para minimizar la pérdida de calidad en pesos ablacionados.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.000 tokens.
- Comprensión multimodal: imagen, vídeo y audio (requiere el archivo mmproj en f16).
- Razonamiento y matemáticas (capacidades heredadas del modelo base Gemma 4).
- Generación de código y soporte de conversaciones técnicas.
- Capacidad multilingüe (etiqueta "multilingual" en el Hub; el detalle de idiomas no está especificado).
- Respuestas sin rechazos: el autor reporta 0/465 rechazos en su evaluación.
- Compatible con endpoints y runtimes GGUF estándar (llama.cpp, LM Studio, Jan, koboldcpp).
- No se menciona soporte explícito de tool calling ni de modo thinking en la información disponible.

## Casos de uso

- Asistente local multimodal en escritorio: con cuantización Q4_K_M (5,0 GB) y el proyector mmproj (945 MB) cabe en GPU de consumo de 8 GB y permite conversaciones con imágenes, capturas de pantalla o clips cortos de audio y vídeo sin conexión.
- Análisis de documentos escaneados y facturas: el modelo puede recibir una imagen y extraer texto estructurado o resumir contenido, aprovechando el contexto de 131K tokens para procesar lotes de documentos en una sola sesión.
- Transcripción y resumen de audio: el soporte nativo de audio permite resumir reuniones o notas de voz directamente en local, sin depender de servicios externos.
- Investigación en seguridad de IA y red-teaming: la variante sin rechazos es útil para estudiar comportamientos de modelos ablacionados y evaluar riesgos de contenido, en entornos controlados.
- Generación de código en entornos air-gapped: al ejecutarse con llama.cpp y no requerir red, puede integrarse en estaciones de trabajo sin conexión para autocompletado y revisión de código.
- Prototipado de agentes conversacionales con contexto largo: los 131K tokens permiten mantener historiales extensos o incluir documentación completa en el prompt, útil para pruebas de concepto de asistentes especializados.
- Evaluación comparativa de cuantizaciones: los múltiples niveles (Q2 a Q8) y los perfiles K_P permiten medir el impacto de la cuantización en tareas multimodales sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo aportado por el autor es la tasa de rechazos (0/465) en su propia evaluación, sin detallar el conjunto de prompts ni la metodología.

## Requisitos de hardware

- VRAM estimada para inferencia (solo texto, con overhead de contexto): aproximadamente 4,5-5,5 GB con Q4_K_M, 5,5-6,5 GB con Q5_K_M, 6,5-7,5 GB con Q6_K y 8-9 GB con Q8_K_P. Las cuantizaciones Q2/Q3 bajan de 4,5 GB pero con pérdida de calidad apreciable.
- Con visión/audio hay que sumar el proyector mmproj f16 (945 MB) más la memoria de las características visuales o auditivas procesadas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para Q8 con contexto largo; A100/H100 solo si se necesita servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, desde 8 GB (Q4_K_M con contexto moderado) hasta 12-16 GB para cuantizaciones altas y contexto extendido.
- Opciones de despliegue: llama.cpp (con flag --jinja para la plantilla de chat), LM Studio, Jan, koboldcpp y cualquier runtime compatible con GGUF; para serving concurrente se puede usar llama-server.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Ajustes recomendados por el autor: temperature=1.0, top_p=0.95, top_k=64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARNS.GMA4-E4B (este) | ~4B (7,5B según metadatos) | 131K | Texto, imagen, vídeo, audio | Gemma | GGUF en Hugging Face |
| google/gemma-4-e4b-it | ~4B | 131K | Texto, imagen, vídeo, audio | Gemma | Pesos originales en Hugging Face |
| HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive | ~4B | 131K | Texto, imagen, vídeo, audio | Gemma | GGUF en Hugging Face (fuente de este modelo) |
| Gemma 3 4B IT | ~4B | 128K | Texto e imagen (sin audio) | Gemma | Pesos y GGUF en Hugging Face |

La diferencia principal frente al modelo original es la eliminación de rechazos; frente a la variante HauhauCS, esta redistribución no añade cambios técnicos conocidos. Los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- La ablación de rechazos elimina las barreras de seguridad del modelo original: puede generar contenido dañino, ilegal o éticamente problemático sin filtros. No es apto para aplicaciones orientadas al público sin una capa de moderación externa.
- El autor advierte de que la variante "Aggressive" puede añadir breves disclaimers heredados del entrenamiento del modelo base, aunque el contenido completo siempre se genera.
- Riesgo de alucinación inherente a modelos de ~4B: menor fiabilidad en tareas factuales complejas que modelos de mayor tamaño.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; hay que revisar sus términos antes de desplegar en producción, especialmente tras la modificación de los pesos.
- Los metadatos del Hub indican 7.518.069.290 parámetros mientras la model card declara 4B; la discrepancia no está explicada y conviene verificarla antes de dimensionar hardware.
- El soporte multilingüe está etiquetado pero no se detalla la lista de idiomas ni la calidad por idioma; el castellano no está confirmado explícitamente.
- Las cuantizaciones K_P pueden mostrarse como "?" en la columna de cuantización de LM Studio (problema de visualización, no de carga).
- El widget de compatibilidad de hardware de Hugging Face no reconoce los cuants K_P y puede ocultar archivos; hay que revisar "Files and versions" para ver todas las variantes.
- No hay benchmarks publicados que permitan verificar la afirmación de que la ablación es "lossless" ni comparar el rendimiento con el modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maani/ARNS.GMA4-E4B
- Modelo fuente de los pesos: https://huggingface.co/HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/google/gemma-4-e4b-it
- Discord del autor de la ablación: https://discord.gg/SZ5vacTXYf
