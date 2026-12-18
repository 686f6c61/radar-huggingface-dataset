# Baekpica/NemoChonk-Flash-422B-A24B-Preview-VQ-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral AI dentro de su línea Mistral 5, en su variante Flash Preview. Combina 422.000 millones de parámetros totales con 24.000 millones activos por token, y una arquitectura híbrida que mezcla atención lineal Gated DeltaProduct (GDP) con atención dispersa DSA, además de un bloque MTP para decodificación especulativa y una torre de visión ViT de 30 capas.

La ficha que nos ocupa, publicada por el usuario Baekpica, es una cuantización GGUF experimental de ese modelo base, orientada a ejecutar el modelo completo con su contexto de 1.048.576 tokens en una única DGX Spark de 128 GB. El checkpoint original de 258 GB (expertos enrutados en MXFP4, resto en BF16) se reduce a unos 117 GB de partes GGUF mediante una técnica propia denominada hVQ (vector quantization con libros de códigos calibrados y reasignación por error feedback estilo GPTQ/GPTVQ), que comprime los expertos enrutados a 1,63–2,63 bits por peso, muy por debajo de las cuantizaciones GGUF de 4 bits habituales.

Es relevante ahora porque ilustra una tendencia emergente: cuantizaciones de muy bajo bit para modelos MoE de gran escala que mantienen contexto de un millón de tokens con memoria gestionada por SSD, y porque el propio autor advierte de que el formato es experimental y de que el runtime que lo sirve (ds4-dfm-rs) todavía no está escrito. Las cifras marcadas como planificadas en la model card son cálculos de formato, no mediciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE latente: 3 wide-residual streams de 5.632 ocultos, 52 bloques mezcladores (40 GDP lineal + 12 DSA dispersa), 36 bloques MoE enrutados + 4 FFN densos (22.528) |
| Parametros totales | 422B (aprox. 405,9B en expertos enrutados) |
| Parametros activos | 24B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Expertos enrutados en VQ de 8 dimensiones (13 bits, K=8.192; 12 capas con etapa residual de 8 bits, K=256), 1,63–2,63 bits por peso (media 1,96); proyecciones GDP/DSA, expertos compartidos, FFN denso y cabeza de salida en Q4_K con importancia por columna; proyección de consulta del indexador DSA en Q8_0; router en BF16, bias F32, RMSNorm y proyecciones críticas en precisión original; embeddings BF16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (partes separadas: pesos residentes, tabla de tokens y torre de visión) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con tres wide-residual streams de dimensión 5.632 y 52 bloques mezcladores: 40 bloques de Gated DeltaProduct (atención lineal con 40 cabezas, clave 128 / valor 64, 3 pasos Householder por token y conv de 4) y 12 bloques de atención dispersa DSA (32 cabezas de consulta de 256, una cabeza K/V, sin codificación posicional y un indexador lightning de 8 × 128 que selecciona 2.048 tokens). El estado recurrente de GDP es constante en contexto (50 MiB por secuencia), mientras que las claves del indexador DSA permanecen residentes (FP8, 1,55 GiB a 1M tokens) y las filas K/V más antiguas que los últimos 131.072 tokens se almacenan en SSD y se leen bajo demanda cuando el indexador las selecciona.

El componente MoE es un latent MoE con 36 bloques de atajo: 512 expertos enrutados con top-10 más 1 experto compartido, cada experto con dimensión 1.536 → 7.168 → 1.536 en un latente de 1.536, activación ReLU al cuadrado con recorte tanh. El vocabulario es de 262.144 tokens con cabeza no atada. Incluye un bloque MTP de borrador de 3 tokens para decodificación especulativa. La torre de visión es un ViT de 30 capas y 2.048 de ancho con fusión de parches 2×2 y adaptador (1,70B de parámetros), en BF16 original.

No se dispone en la información proporcionada de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La cuantización hVQ se realizó con libros de códigos ponderados por calibración y reasignación de cada código de experto mediante error feedback estilo GPTQ/GPTVQ a través de la correlación de entrada del experto, con el número de bits por capa seleccionado mediante una medición de extremo a extremo (R13+8 en 12 capas, R13 en las 24 restantes).

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (low / high / max) mediante el protocolo de chat Tekken `n4-v6`.
- Generación de código y matemáticas (capacidad esperable por el tipo de modelo, sin benchmarks publicados en la información disponible).
- Visión: pipeline image-text-to-text con torre ViT de 30 capas y adaptador de 1,70B de parámetros.
- Soporte de tool calling / function calling según el protocolo de chat Mistral Tekken.
- Capacidades de agente y razonamiento multi-paso, reforzadas por el bloque MTP de decodificación especulativa.
- Multilingüe en 11 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino y árabe.
- Contexto de 1.048.576 tokens con gestión híbrida de memoria (estado recurrente constante, indexador residente, K/V antiguo en SSD).
- Decodificación especulativa nativa mediante el bloque MTP del checkpoint.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, manteniendo el historial completo de interacciones sin truncar, gracias a la ventana de 1.048.576 tokens y al estado recurrente constante de las capas GDP.
- Análisis de documentos extensos y código base completo: con 1M de tokens de contexto y una torre de visión, permite ingerir repositorios enteros o informes con imágenes y hacer preguntas sobre ellos en una sola pasada.
- Generación de código en producción: el soporte de tool calling y el protocolo Tekken permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests y corrección automática con llamadas a herramientas.
- Agentes autónomos multi-paso: el bloque MTP de decodificación especulativa y los niveles de esfuerzo de razonamiento (low/high/max) permiten ajustar latencia frente a calidad en flujos de agente con múltiples llamadas a herramientas.
- Asistencia multimodal sobre imágenes: la torre ViT de 30 capas con adaptador de 1,70B permite describir, clasificar y razonar sobre imágenes en aplicaciones de soporte técnico o documentación.
- Despliegue en hardware de borde de alta capacidad: el diseño está pensado para ejecutar el modelo completo en una DGX Spark de 128 GB con pesos residentes de 103,3 GiB y lectura de embeddings, torre de visión y K/V antiguo desde SSD.
- Investigación en cuantización de bajo bit: el repositorio sirve como referencia reproducible de la receta hVQ (libros de códigos calibrados, error feedback, selección de bits por capa) para estudiar el impacto de 1,6–2,6 bits por peso en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones frente al modelo original y la tabla de ficheros se añadirán al repositorio cuando termine la conversión, y que las cifras marcadas como planificadas son recuentos de bytes derivados de los formatos, no mediciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 117 GB de partes GGUF, de los cuales 103,3 GiB de pesos permanecen residentes; la tabla de tokens y la torre de visión se leen desde SSD; las filas K/V DSA más antiguas que 131.072 tokens (5,41 GiB a 1M de contexto) también residen en SSD.
- GPU recomendadas: el diseño apunta a una DGX Spark de 128 GB (plataforma GB10); no se indican otras GPU en la información disponible.
- Cabe en GPU de consumo: no disponible; el tamaño residente de 103,3 GiB excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: el runtime previsto es ds4-dfm-rs (familia nueva, todavía no escrita); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El bloque MTP de 3 tokens de borrador está pensado para decodificación especulativa, pero no hay cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (original, Mistral AI) | 422B totales / 24B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face (checkpoint de 258 GB, MXFP4/BF16) |
| NemoChonk-Flash-422B-A24B-Preview VQ GGUF (esta ficha) | 422B totales / 24B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face (GGUF experimental, ~117 GB, runtime pendiente) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de otros fabricantes con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- Versión experimental de bajo bit: los expertos enrutados, que concentran el 96 % de los pesos, se almacenan a 1,6–2,6 bits por peso, muy por debajo de las cuantizaciones GGUF de 4 bits habituales; el impacto en calidad no está medido.
- Soporte de runtime pendiente: la familia ds4-dfm-rs que sirve este formato en DGX Spark todavía no está escrita, por lo que el modelo no es ejecutable con las herramientas actuales.
- Conversión incompleta: la model card advierte de que el diseño se publica primero y que los pesos se están convirtiendo; las partes GGUF, las mediciones frente al original y la tabla de ficheros se añadirán cuando termine la conversión.
- Cifras planificadas: los recuentos de bytes y memoria marcados como planificados son cálculos de formato, no mediciones reales.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni de tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license ("other") debe revisarse antes de cualquier uso comercial; no se detallan sus términos en la información proporcionada.
- Dependencia de SSD: con contextos largos, las filas K/V DSA más antiguas que 131.072 tokens y la tabla de tokens se leen desde SSD, lo que introduce latencia dependiente del almacenamiento.
- Cobertura idiomática: 11 idiomas declarados; el rendimiento por idioma no está medido.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que refleja su carácter reciente y experimental.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Baekpica/NemoChonk-Flash-422B-A24B-Preview-VQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/418b84aa0a1f4c912fe220f544f515a44b259389
- Runtime previsto (ds4-dfm-rs): https://github.com/Baekpica/ds4-dfm-rs
