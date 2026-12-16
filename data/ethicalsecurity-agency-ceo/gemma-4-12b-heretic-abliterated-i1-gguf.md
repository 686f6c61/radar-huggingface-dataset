# EthicalSecurity-Agency-ceo/gemma-4-12b-heretic-abliterated-i1-GGUF

## Resumen

`EthicalSecurity-Agency-ceo/gemma-4-12b-heretic-abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato i1 (imatrix) del modelo `culturerevolt/gemma-4-12b-heretic-abliterated`, una variante "abliterated" (sin los mecanismos de rechazo aplicados mediante edición de pesos) de la familia Gemma 4 de 12B. El repositorio lo publica la cuenta EthicalSecurity-Agency-ceo, mientras que las cuantizaciones i1 siguen la metodología de mradermacher con ficheros imatrix.

El modelo base cuenta con 11.907.350.576 parámetros según los metadatos del Hub, lo que sitúa la variante en la categoría de 12B. La model card del repositorio indica que se trata de un modelo con capacidades de visión (se mencionan ficheros `mmproj` en el repositorio estático), orientado a conversación y con etiquetas que lo describen como "uncensored" y "heretic". La licencia declarada es Apache 2.0 y el idioma soportado según los metadatos es únicamente inglés.

Su relevancia radica en que ofrece una versión con las capas de seguridad reducidas por ablación de direcciones de rechazo, empaquetada en más de veinte niveles de cuantización GGUF (desde IQ1_S de 3,1 GB hasta Q6_K), lo que permite ejecutar un modelo de 12B en GPUs de consumo con distintos compromisos de calidad y tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles internos no disponibles) |
| Parámetros totales | 11.907.350.576 (11,9B) |
| Parámetros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Gemma 4 de 12B en la información proporcionada: no se especifican número de capas, dimensión de atención, mecanismo de atención (lineal o completa), ni si incorpora capas híbridas o de estado recurrente. Los metadatos indican únicamente que pertenece a la familia Gemma 4 y que el pipeline es conversacional.

Tampoco se detallan los datos de entrenamiento del modelo base: no hay cifras de tokens, composición del dataset ni si se aplicó RLHF, DPO u otra técnica de alineamiento. Lo que sí se documenta es el proceso de modificación: la variante "heretic-abliterated" implica una ablación de los vectores de dirección que gobiernan el rechazo en el modelo original, de modo que el modelo deja de negarse a responder determinadas peticiones. Las cuantizaciones i1 se han generado con ficheros imatrix (matrices de importancia) para optimizar la asignación de bits según la relevancia de cada tensor, y se ofrece además un fichero `imatrix.gguf` de 0,1 GB para que el usuario pueda generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional en inglés, en formato multi-turno.
- Capacidades de visión: la model card indica que es un modelo de visión y que los ficheros `mmproj` (proyector multimodal) están en el repositorio estático asociado.
- Razonamiento y generación de código: no se documentan explícitamente en la información disponible; al derivar de Gemma 4 es previsible que conserve capacidades generales de lenguaje, pero no hay confirmación en la ficha.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos del Hub.
- Modo "uncensored": por construcción, la ablación elimina las negativas aprendidas, por lo que el modelo responde a peticiones que el modelo original rechazaría.
- No se menciona modo de pensamiento (etiquetas think), audio ni otras capacidades especiales.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo responde un modelo sin capas de rechazo, comparando sus salidas con las de Gemma 4 original para analizar sesgos y mecanismos de negativa. Es adecuado porque la ablación aísla el efecto de las direcciones de rechazo.
- Evaluación de robustez de filtros de contenido: se puede usar como generador adversarial para probar clasificadores de seguridad y sistemas de moderación en pipelines propios, ya que produce respuestas que un modelo alineado bloquearía.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción con temáticas sensibles (violencia, terror, contenido adulto) en entornos controlados, aprovechando que el modelo no aplica negativas aprendidas.
- Red teaming de aplicaciones LLM: simular un atacante que genera prompts y respuestas dañinas para auditar defensas de un sistema antes de producción, usando las cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y velocidad.
- Despliegue local en GPU de consumo: con cuantizaciones de 4 a 8 GB (Q4_K_S, Q4_K_M, Q5_K_M) cabe en tarjetas de 8-12 GB y permite experimentar con un 12B en estación de trabajo sin depender de la nube.
- Análisis de documentos e imágenes en local: si se acompaña del fichero `mmproj` del repositorio estático, puede procesar entradas visuales junto con texto en un entorno aislado, útil para prototipos de OCR o descripción de imágenes sin enviar datos a terceros.
- Base para fine-tuning o experimentación con cuantizaciones: el fichero imatrix incluido permite generar cuantizaciones propias adaptadas a un dominio concreto, ajustando el compromiso tamaño/calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF, más overhead de contexto y KV cache):
  - IQ1_S / IQ1_M: ~3,1-3,3 GB de pesos; cabe en GPUs de 6-8 GB con contexto corto.
  - IQ2_* / Q2_K: ~3,7-4,9 GB; apto para GPUs de 8 GB.
  - IQ3_* / Q3_K_*: ~4,9-6,7 GB; apto para GPUs de 8-12 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: ~6,7-7,5 GB; recomendado para GPUs de 12 GB (RTX 3060 12GB, RTX 4070, RTX 4080).
  - Q5_K_*: ~8,4-8,6 GB; requiere 12-16 GB.
  - Q6_K: no consta el tamaño exacto en la información proporcionada, pero por proporción se sitúa por encima de Q5_K_M; requiere 16 GB o más.
- GPU recomendadas: RTX 3060 12GB, RTX 4070/4080 para cuantizaciones Q4-Q5; A100/H100 solo si se busca throughput alto con contexto largo o se sirve a varios usuarios.
- Cabe en GPU de consumo: sí, desde cuantizaciones IQ2 en tarjetas de 8 GB hasta Q5_K_M en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, koboldcpp, y servidores compatibles con GGUF como llama-cpp-python; para el modelo base en safetensors, transformers y posiblemente vLLM/TGI (no confirmado para esta variante).
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 12B heretic-abliterated i1-GGUF (este) | 11,9B | No disponible | Apache 2.0 | GGUF (i1, imatrix) | Variante abliterated, solo inglés, con visión |
| `culturerevolt/gemma-4-12b-heretic-abliterated` | 11,9B | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este repo |
| `mradermacher/gemma-4-12b-heretic-abliterated-GGUF` | 11,9B | No disponible | Apache 2.0 | GGUF (static quants) | Cuantizaciones estáticas del mismo modelo base |
| Gemma 4 12B original (no abliterated) | ~12B | No disponible | Gemma Terms of Use (no confirmado) | safetensors | Modelo alineado con rechazos; no disponible en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a estas alternativas.

## Limitaciones y advertencias

- La ablación de rechazos elimina las negativas de seguridad aprendidas: el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtro, lo que exige controles externos si se despliega en producción.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 4 es previsible que herede sesgos del modelo original, pero no hay evidencia publicada en esta ficha.
- Riesgo de alucinación: no cuantificado; las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la coherencia y aumentan la probabilidad de errores, según las propias notas del autor ("for the desperate", "very low quality").
- Limitación de idioma: los metadatos indican únicamente inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no disponible; no se puede planificar el uso con documentos largos sin verificar la configuración del modelo base.
- Licencia: Apache 2.0 en este repositorio, pero debe verificarse la licencia del modelo base Gemma 4 original, ya que las condiciones de uso de Gemma pueden imponer restricciones adicionales que prevalezcan sobre la del derivado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de calidad ni validación independiente de las cuantizaciones.
- El tamaño del repo (140,3 GB) refleja la suma de todas las cuantizaciones; descargar solo el fichero GGUF deseado, no el repositorio completo.
- No se han publicado benchmarks: cualquier afirmación sobre su calidad relativa frente a otros modelos sería especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-12b-heretic-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/culturerevolt/gemma-4-12b-heretic-abliterated
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/gemma-4-12b-heretic-abliterated-GGUF
- Página de descarga de cuantizaciones i1 (mradermacher): https://hf.tst.eu/model#gemma-4-12b-heretic-abliterated-i1-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
