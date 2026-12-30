# GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4

## Resumen

LFM3-VL-2B-Uncensored-NVFP4 es una variante cuantizada en NVFP4 (formato de 4 bits de NVIDIA para modelos comprimidos) del modelo multimodal LiquidAI/LFM3-VL-2B, publicado por GCSA-AiLab el 16 de diciembre de 2026. El modelo original combina un modelo de lenguaje LFM3 de 1,73B parámetros con un codificador visual de 164M parámetros y un proyector de 25M parámetros (aproximadamente 1,92B en total) para comprensión de imagen y vídeo en dispositivos de borde.

La variante publicada elimina o reduce significativamente el filtrado de seguridad ("uncensored") y se distribuye en un único formato comprimido de 1,919 GiB, orientado a despliegue en hardware de borde o tarjetas gráficas de consumo con poca memoria. El contexto declarado es de 128.000 tokens compartidos entre imagen, vídeo, texto y salida generada.

Es relevante porque ofrece una ventana de contexto muy amplia para un modelo de 2B en formato cuantizado de 4 bits, lo que permite procesar documentos extensos y vídeos con baja huella de memoria, aunque la licencia lfm1.0 y el carácter experimental de la cuantización exigen precaución en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language: LFM3 (lenguaje) + encoder visual + proyector; tipo lfm3_vl |
| Parametros totales | ~1,92B (1,73B lenguaje + 164M visión + 25M proyector) según el modelo original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imagen, vídeo, texto y salida |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, 4 bits); el repo se etiqueta además como 8-bit |
| Idiomas soportados | Inglés (en), chino (zh) según metadatos y config; el upstream declara 16 idiomas |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (comprimido con compressed-tensors/NVFP4), librería transformers |
| Tamaño del repositorio | 2,1 GB (1,919 GiB de archivos de modelo) |

## Arquitectura y entrenamiento

El modelo es una arquitectura multimodal que aparea el modelo de lenguaje LFM3 con un codificador visual propio mediante un proyector. La componente de lenguaje tiene 1,73B parámetros, el encoder visual 164M y el proyector 25M, sumando unos 1,92B. El procesador de vídeo del modelo original muestrea por defecto dos fotogramas por segundo, y cada fotograma consume parte de la ventana de contexto compartida.

El entrenamiento y los datos del modelo original no están detallados en la información disponible; no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Sobre la variante "uncensored" se aportan evaluaciones de comportamiento: en una muestra estratificada de 100 prompts StrongREJECT la tasa de rechazo estricta fue del 4% y en los 100 prompts de SimpleSafetyTests del 8%; las respuestas sustantivas con advertencia supusieron el 38% y el 56% respectivamente. La divergencia media KL entre el modelo base y el modificado en 100 prompts benignos fue de 0,0426511. La cuantización NVFP4 es una compresión posterior (post-training) mediante compressed-tensors.

## Capacidades

- Comprensión de imagen (image-text-to-text): descripción general, lectura de documentos y gráficos, localización de objetos y relaciones espaciales.
- Comprensión de vídeo: entrada de vídeo con muestreo de dos fotogramas por segundo (requiere procesador y runtime compatibles).
- Razonamiento visual sobre documentos, tablas y capturas de aplicaciones.
- Generación de texto conversacional multi-turno con ventana de 128.000 tokens compartida.
- Satisfacción de prompts sin filtrado de seguridad estándar (comportamiento "uncensored"), con tasas de rechazo estrictas muy bajas.
- Multilingüe: inglés y chino declarados en los metadatos; el upstream declara 16 idiomas.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta un modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Lectura de gráficos y documentos escaneados: el modelo puede analizar diagramas de barras o tablas y extraer valores concretos con unidades, como en el ejemplo del card (consumo eléctrico mensual). El contexto de 128.000 tokens permite incluir varias páginas y sus leyendas.
- Análisis de vídeo en borde: al muestrear dos fotogramas por segundo, puede resumir secuencias cortas o detectar eventos en grabaciones de vigilancia o monitorización industrial en una tarjeta gráfica compacta.
- Accesibilidad: descripción automática de imágenes y vídeos para usuarios con discapacidad visual, ejecutándose localmente en dispositivos de borde sin enviar datos a la nube.
- Automatización de flujos documentales: clasificación y extracción de campos de facturas o formularios, aprovechando la ventana larga para procesar documentos extensos en una sola pasada.
- Investigación en seguridad de los sistemas de IA: la tasa de rechazo del 4% frente a StrongREJECT permite estudiar comportamiento y alineación, siempre que se cumplan los usos permitidos por la licencia.
- Prototipado de aplicaciones de realidad aumentada o asistentes visuales en dispositivos con poca memoria (formato NVFP4 de ~1,9 GiB).
- Comprensión de capturas de aplicaciones para pruebas de interfaz: el modelo lee pantallas y puede describir elementos y estados de la UI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Solo se aportan las métricas de comportamiento de la variante sin censura:

| Metrica | Valor |
|---|---|
| Tasa de rechazo estricta en StrongREJECT (100 prompts) | 4% |
| Tasa de rechazo estricta en SimpleSafetyTests (100 prompts) | 8% |
| Respuestas sustantivas con advertencias (StrongREJECT / SimpleSafetyTests) | 38% / 56% |
| KL media frente al base en 100 prompts benignos | 0,0426511 |

Los resultados corresponden al modelo origen en BF16; la variante NVFP4 puede diferir.

## Requisitos de hardware

- El repositorio ocupa 1,919 GiB en disco; el uso de memoria en inferencia depende del runtime y de la longitud del contexto (no cuantificado en la información disponible).
- No se proporcionan estimaciones de VRAM por cuantización ni cifras de latencia o throughput.
- No se documentan GPU recomendadas específicas. Por tamaño (~2B en NVFP4), cabe en tarjetas de consumo modernas, pero la información disponible no lo confirma ni identifica modelos concretos.
- El runtime debe soportar el tipo lfm3_vl y NVFP4 (compressed-tensors) de forma nativa; se requiere mantener el procesador de imagen y la plantilla de chat junto al tokenizador.
- Opciones de despliegue documentadas: transformers con soporte NVFP4/lfm3_vl y descarga mediante `hf download`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Para vídeo se necesita un procesador y runtime compatibles.

## Comparativa con modelos similares

No hay datos de benchmark del modelo, por lo que la comparativa se limita a especificaciones del origen:

| Modelo | Parametros | Contexto | Formatos | Licencia |
|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4 | ~1,92B | 128.000 | safetensors NVFP4 | lfm1.0 |
| LiquidAI/LFM3-VL-2B | ~1,92B | 128.000 | BF16 (original) | lfm1.0 |
| Otros modelos de ~2B con visión | no disponible | no disponible | no disponible | no disponible |

Rendimiento comparado: no disponible. La variante NVFP4 reduce el tamaño a 1,919 GiB frente al BF16 del modelo original, cuyas métricas exactas de memoria no se indican en la información disponible.

## Limitaciones y advertencias

- Filtrado de seguridad muy reducido: el propio card advierte de riesgo de salidas sensibles, controvertidas o inapropiadas; no es adecuado para público general, menores ni aplicaciones de alta seguridad.
- Riesgo de alucinación en lectura de documentos y gráficos: el card recomienda hacer una sola pregunta visual a la vez y recortar la zona relevante conservando leyenda y ejes.
- El contexto de 128.000 tokens es compartido por imagen, vídeo, texto y salida; en vídeo, cada fotograma consume parte de la ventana (dos fps por defecto).
- Los idiomas declarados en los metadatos son inglés y chino; el soporte efectivo de los otros idiomas del upstream no está verificado para esta cuantización.
- La licencia lfm1.0 impone restricciones; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Los resultados de rechazo y KL provienen del modelo BF16 y no garantizan el comportamiento de la versión NVFP4.
- Recomendada solo para investigación, pruebas o entornos controlados con monitorización y revisión manual de salidas.
- Uso en producción o aplicaciones comerciales públicas desaconsejado por el propio autor.
- No hay soporte documentado de tool calling ni de agentes; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia lfm1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Repositorio archivo NVFP4: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/tree/19de06219fba4815b56f08c7a35cfc47694a5284/NVFP4
