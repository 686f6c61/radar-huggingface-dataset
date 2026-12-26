# BuyukBang/DeepSeek-V4.1-Flash-1214-OpenUncensored-GSQ-RCO-IQ2_XXS-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-OpenUncensored-GSQ-RCO-IQ2_XXS-Basalt es un empaquetado en un único archivo Basalt v2 del modelo DeepSeek-V4.1-Flash-1214, una arquitectura de mezcla de expertos (MoE) de 763.200 millones de parámetros totales y 40 capas con 384 expertos enrutados (6 activos por token) más un experto compartido por capa. El paquete combina la cuantización no uniforme GSQ-RCO IQ2_XXS (2,00 bits por peso) desarrollada por ISTA-DASLab con una edición quirúrgica de eliminación de rechazos (62 matrices densas del residual stream reemplazadas y almacenadas en Q8_0) procedente del proyecto OpenUncensored.

El resultado es un archivo de 241,63 GiB (259,45 GB) que integra además la tabla Engram IQ4_NL de 1214 entradas (110,60 GB), un borrador especulativo DSpark en Q8_0 y un proyector de visión en BF16. El modelo soporta un contexto nativo de hasta 1.048.576 tokens y entrada de imagen y texto (pipeline image-text-to-text). Su relevancia radica en que permite ejecutar un modelo MoE de más de 700.000 millones de parámetros en hardware NVIDIA Blackwell (sm_120/sm_121) mediante cuantización agresiva a 2 bits y decodificación especulativa integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V4.1-Flash-1214 (`deepseek41`), transformer MoE con 40 capas, 384 expertos enrutados (6 activos por token) + 1 experto compartido por capa |
| Parametros totales | 763,2 B |
| Parametros activos | 6 de 384 expertos enrutados + 1 compartido por capa (cifra exacta de parámetros activos no disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | IQ2_XXS (2,00 bpw) en el backbone GSQ-RCO; Q8_0 en las 62 matrices editadas y en el borrador DSpark; IQ4_NL en la tabla Engram; BF16 en el proyector de visión |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Basalt v2 (`deepseek41`), archivo único `.basalt`; componentes internos en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa, de los cuales se activan 6 por token, más un experto compartido por capa. El backbone se cuantiza con la asignación no uniforme GSQ-RCO IQ2_XXS de ISTA-DASLab, que reparte 120 tensores de expertos enrutados entre 63 tensores IQ1_M, 33 IQ2_XXS y 24 IQ2_XS, logrando una media de 2,00 bits por peso sin recuantizar los expertos originales. La tabla Engram compartida usa IQ4_NL con 768.022.850 filas de 256 valores (144 bytes por fila) y se lee directamente de disco mediante `--ple-io direct`.

La edición OpenUncensored reemplaza quirúrgicamente 62 matrices densas del residual stream (tensores `blk.0..31.attn_output_b.weight` y otros) por versiones sin rechazos almacenadas en Q8_0 para evitar el efecto de retorno de la retícula Q5_K. Se integra además un borrador especulativo DSpark en Q8_0 para decodificación especulativa y un proyector de visión BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Procesamiento multimodal de imagen y texto mediante el proyector de visión BF16 integrado (pipeline image-text-to-text).
- Decodificación especulativa nativa mediante el borrador DSpark en Q8_0, que acelera la generación en hardware compatible.
- Razonamiento de múltiples pasos y soporte de agentes gracias al contexto de 1M tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Comportamiento sin censura (abliterated): las 62 matrices editadas eliminan los mecanismos de rechazo del modelo base.

## Casos de uso

- Análisis de documentos extensos: el contexto nativo de 1.048.576 tokens permite procesar libros completos, expedientes legales o bases de código en una sola pasada sin fragmentación, algo inviable en modelos de 128K.
- Investigación sobre alineación y comportamiento: la edición abliterated de 62 matrices permite estudiar cómo se manifiestan los mecanismos de rechazo en el residual stream y comparar respuestas con y sin la edición.
- Generación de código en pipelines de CI/CD: el modelo puede integrarse como generador de parches o revisiones de código con contexto de repositorio completo, siempre que el entorno disponga de GPU Blackwell.
- Asistentes multimodales de imagen y texto: el proyector BF16 habilita tareas de descripción de imágenes, extracción de información de capturas o análisis de diagramas técnicos junto con texto.
- Evaluación de cuantizaciones extremas: el paquete sirve como referencia para medir la degradación de calidad de un MoE de 763B a 2,00 bpw frente al modelo en BF16.
- Despliegue en un solo nodo Blackwell: al ser un archivo único con todos los componentes (backbone, Engram, visión, borrador), simplifica la distribución y verificación por SHA-256 en entornos de investigación.
- Generación especulativa de alta velocidad: el borrador DSpark integrado permite servir respuestas con menor latencia en aplicaciones interactivas sobre hardware sm_120/sm_121.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo completo ocupa 241,63 GiB (259,45 GB); la tabla Engram de 110,60 GB puede leerse directamente de disco (`--ple-io direct`), lo que reduce la VRAM necesaria en esa cantidad, pero el backbone de expertos (123,30 GiB) y el resto de secciones siguen requiriendo memoria o acceso mapeado.
- GPU recomendadas: NVIDIA Blackwell con sm_120 o sm_121 (requisito explícito del runtime Basalt). No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; el requisito de arquitectura Blackwell y el tamaño del archivo hacen improbable su ejecución en GPU consumer de gama alta convencional.
- Opciones de despliegue: runtime Basalt (https://github.com/jesdga95/basalt), que lee el archivo `.basalt` v2. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la decodificación especulativa con DSpark Q8_0 está integrada para reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OpenUncensored-GSQ-RCO-IQ2_XXS-Basalt | 763,2 B totales (MoE) | 1.048.576 tokens | MIT | Archivo Basalt único en Hugging Face |
| DeepSeek-V4.1-Flash-1214 (base) | 763,2 B totales (MoE) | 1.048.576 tokens | No disponible en la información | Modelo original de deepseek-ai |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | 763,2 B totales (MoE) | 1.048.576 tokens | No disponible en la información | GGUF en 5 shards + Engram separado |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | 763,2 B totales (MoE) | 1.048.576 tokens | No disponible en la información | Overlay safetensors |

La diferencia principal del paquete Basalt frente a las alternativas es la integración en un único archivo verificable con SHA-256, la edición Q8_0 anti-snapback y la inclusión del borrador especulativo y el proyector de visión. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La edición abliterated elimina los mecanismos de rechazo: el modelo puede producir contenido que el modelo base rechazaría, con implicaciones legales y de seguridad en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad tras la cuantización a 2,00 bpw; la asignación IQ1_M en 63 tensores de expertos puede degradar la precisión en tareas sensibles.
- Requisito de hardware muy restrictivo: solo funciona en NVIDIA Blackwell (sm_120/sm_121) con el runtime Basalt, lo que excluye la mayoría de infraestructuras actuales.
- Tamaño del archivo de 241,63 GiB: la distribución y el almacenamiento requieren infraestructura específica; la lectura directa de la tabla Engram desde disco añade dependencia de E/S.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Licencia MIT declarada en el paquete, pero las licencias de los modelos base y de los overlays de terceros no están detalladas en la información disponible; conviene verificarlas antes de uso comercial.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- No se han publicado benchmarks que confirmen que la cuantización GSQ-RCO IQ2_XXS preserve la calidad del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/BuyukBang/DeepSeek-V4.1-Flash-1214-OpenUncensored-GSQ-RCO-IQ2_XXS-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Edición OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Overlay OpenUncensored: https://huggingface.co/darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay
