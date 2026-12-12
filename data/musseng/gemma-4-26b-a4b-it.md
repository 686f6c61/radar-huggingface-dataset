# musseng/gemma-4-26B-A4B-it

## Resumen

Gemma 4 26B A4B es un modelo multimodal de Google DeepMind que combina una arquitectura de mezcla de expertos (MoE) con capacidades de entrada de texto e imagen. Esta ficha corresponde a la variante instruction-tuned publicada por el usuario musseng en Hugging Face, un fine-tune del modelo base `google/gemma-4-26B-A4B`. Con 25.805.936.206 parámetros totales y aproximadamente 3.8B activos por token, está disenado para ofrecer un equilibrio entre calidad de razonamiento y eficiencia de inferencia, apuntando a estaciones de trabajo con GPU de consumo y servidores de gama media.

El modelo emplea una atención híbrida que intercala ventanas deslizantes locales con atención global, con RoPE proporcional (p-RoPE) en las capas globales y claves/valores unificados para reducir el consumo de memoria en contextos largos. Soporta una ventana de contexto de 256K tokens, un vocabulario de 262K entradas y un codificador visual de aproximadamente 550M de parámetros. La familia Gemma 4 introduce modos de razonamiento configurables, soporte nativo del rol `system` y function calling, orientado a flujos agénticos y de código.

La relevancia de esta variante radica en su licencia Apache 2.0 (frente a las licencias más restrictivas de iteraciones anteriores de Gemma) y en su formato safetensors listo para `transformers`, lo que facilita su integración en pipelines existentes. No obstante, al tratarse de un fine-tune de un tercero con cero descargas y sin métricas de evaluación publicadas en la información disponible, conviene tratarlo como un artefacto a validar antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) y atención híbrida (sliding window + global) |
| Parametros totales | 25.805.936.206 (≈25.2B según model card) |
| Parametros activos | ≈3.8B (8 expertos activos de 128 totales + 1 compartido) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | más de 140 idiomas (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 30 capas, 128 expertos totales de los que se activan 8 por token más un experto compartido, lo que resulta en aproximadamente 3.8B parámetros activos sobre 25.2B totales. La atención es híbrida: intercala capas con ventana deslizante local de 1024 tokens con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y p-RoPE para contener el coste de memoria en contextos de hasta 256K tokens. El vocabulario es de 262K entradas y el codificador visual ronda los 550M de parámetros, con soporte de imagen de relación de aspecto y resolución variables.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en esta variante concreta. La model card del modelo base menciona que la familia se distribuye en variantes preentrenada e instruction-tuned, con modos de razonamiento configurables y soporte nativo del rol `system`, pero no detalla la receta de alineamiento. Tampoco se especifica qué datos adicionales usó el autor del fine-tune `musseng` ni qué metodología de ajuste aplicó.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Generación de código y tareas de matemáticas, con mejoras declaradas en benchmarks de coding respecto a generaciones anteriores.
- Function calling y tool calling nativo, orientado a flujos agénticos.
- Razonamiento multi-paso y ejecución de agentes autónomos.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Procesamiento de contexto largo de hasta 256K tokens.
- No soporta audio en esta variante (el audio está limitado a E2B, E4B y 12B en la familia).

## Casos de uso

- Atención al cliente automatizada: la ventana de 256K tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto inyectada, sin truncar contexto relevante.
- Generación de código en producción: el soporte de function calling y el modo de razonamiento configurable permiten integrarlo en pipelines de CI/CD para revisión de parches, generación de tests y resolución de incidencias con acceso a herramientas.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede procesar capturas, diagramas o formularios escaneados junto con texto para extraer y resumir información estructurada.
- Agentes autónomos de investigación: la combinación de razonamiento multi-paso, tool calling y contexto largo lo hace adecuado para orquestar consultas a APIs y sintetizar resultados en una sola sesión.
- Asistentes de soporte técnico multilingüe: con más de 140 idiomas declarados, puede atender consultas en distintos mercados sin desplegar modelos separados por idioma.
- Migración y modernización de código legacy: el contexto de 256K permite cargar módulos completos y razonar sobre dependencias cruzadas antes de proponer refactorizaciones.
- Generación de documentación técnica a partir de repositorios: puede leer código y ficheros de configuración en una ventana amplia y producir guías o resúmenes de arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 52 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPU de 80 GB (A100, H100) para contexto largo.
- Cuantización a 8 bits: en torno a 26 GB de pesos, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o descarga parcial de capas.
- Cuantización a 4 bits: aproximadamente 13-14 GB de pesos, lo que permite ejecución en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080, con degradación de calidad a validar.
- GPU recomendadas: H100 o A100 80 GB para producción con contexto largo; RTX 4090/3090 para desarrollo y prototipado con cuantización.
- Opciones de despliegue: `transformers` de forma nativa; vLLM y TGI para serving de alto throughput si se publican pesos compatibles; llama.cpp u Ollama para cuantizaciones GGUF (no confirmado en la información disponible).
- Latencia y throughput: no disponibles. Al activar solo ~3.8B parámetros por token, el coste computacional por token es inferior al de un modelo denso de 25B, pero el tráfico de expertos y la memoria de pesos condicionan el rendimiento real.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Modalidades | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B A4B (este fine-tune) | 25.8B / ~3.8B | 256K | Apache 2.0 | Texto, imagen | Hugging Face (transformers, safetensors) |
| Gemma 4 31B Dense | 30.7B / 30.7B | 256K | Apache 2.0 | Texto, imagen | Hugging Face |
| Gemma 4 12B Unified | 11.95B / 11.95B | 256K | Apache 2.0 | Texto, imagen, audio | Hugging Face |
| Gemma 4 E4B | 4.5B efectivos / 4.5B | 128K | Apache 2.0 | Texto, imagen, audio | Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) en la información proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación de este fine-tune concreto; el rendimiento real puede diferir del modelo base.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de razonamiento largo y contextos de 256K tokens.
- El modelo no soporta audio en esta variante; solo texto e imagen.
- Sesgos conocidos: no disponibles en la información proporcionada, pero deben evaluarse antes de uso en producción.
- Aunque la licencia declarada es Apache 2.0, la model card enlaza a la licencia específica de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`); conviene verificar los términos exactos para uso comercial.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo día; no hay evidencia de validación por la comunidad.
- No se especifican los tipos de cuantización soportados ni si existen pesos GGUF publicados.
- El autor del fine-tune es un tercero (`musseng`), no Google DeepMind; la procedencia y metodología del ajuste no están documentadas.

## Enlaces

- [Hugging Face: musseng/gemma-4-26B-A4B-it](https://huggingface.co/musseng/gemma-4-26B-A4B-it)
- [Colección Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [GitHub: google-gemma](https://github.com/google-gemma)
- [Blog de lanzamiento de Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
- [Documentación de Gemma](https://ai.google.dev/gemma/docs/core)
- [Informe técnico (arXiv:2607.02770)](https://arxiv.org/abs/2607.02770)
- [Licencia Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Google DeepMind: Gemma](https://deepmind.google/models/gemma/)
