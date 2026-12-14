# mradermacher/MAICAv1-DAA4E1-27B-Dense-Instruct-GGUF

## Resumen

MAICAv1-DAA4E1-27B-Dense-Instruct es un modelo de lenguaje conversacional de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) publicado por el usuario edgeinfinity y cuantizado en formato GGUF por mradermacher. Se trata de un modelo denso (no MoE) etiquetado con los identificadores `qwen3_5`, `qwen3.8` y `maica`, lo que sugiere una arquitectura derivada de la familia Qwen, orientada a instrucciones y conversación en inglés.

El repositorio distribuido por mradermacher contiene únicamente las cuantizaciones estáticas en GGUF del modelo original, además de los ficheros `mmproj` (multimodal projection) que indican soporte de entrada multimodal (visión). El tamaño total del repositorio es de 192,6 GB, lo que refleja la acumulación de todas las variantes de cuantización disponibles, desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB).

Su relevancia radica en que permite ejecutar un modelo de 27B en hardware de consumo mediante cuantizaciones de 4 bits (Q4_K_M, 17,1 GB), algo viable en GPUs de 24 GB como la RTX 4090. La licencia es propietaria (`maica-tos`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiquetado como `qwen3_5` / `qwen3.8`; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `maica-tos` (licencia propietaria, enlace: https://maica.monika.love/tos) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face/transformers |
| Tamano del repositorio | 192,6 GB |
| Libreria | transformers |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizaciones no proporciona detalles sobre la arquitectura interna, los datos de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO. Los únicos indicios son las etiquetas `qwen3_5` y `qwen3.8`, que apuntan a una arquitectura de la familia Qwen, y la etiqueta `maica`, que corresponde al proyecto del autor original (edgeinfinity). El nombre del modelo incluye "Dense", confirmando que no es una arquitectura de mezcla de expertos.

La presencia de ficheros `mmproj` (multimodal projection) en el repositorio indica que el modelo base incorpora un componente de proyección multimodal, presumiblemente para entrada de imágenes, aunque la model card no lo detalla explícitamente. No se dispone de información sobre innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en inglés, orientada a instrucciones (`Instruct`).
- Entrada multimodal (visión): el repositorio incluye ficheros `mmproj-Q8_0` y `mmproj-f16`, lo que indica soporte de proyección de imágenes, aunque las capacidades exactas no están documentadas.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en inglés: el modelo puede gestionar diálogos multi-turno en inglés gracias a su formato instruct, adecuado para chatbots de atención al cliente o asistentes internos en organizaciones anglófonas.
- Análisis de imágenes con descripción textual: los ficheros `mmproj` permiten integrar entrada visual en pipelines de llama.cpp, útil para tareas de descripción de imágenes, extracción de información de capturas o moderación visual.
- Despliegue en estación de trabajo con GPU de consumo: con la cuantización Q4_K_M (17,1 GB) el modelo cabe en una RTX 4090 de 24 GB, permitiendo inferencia local sin depender de la nube para prototipos y desarrollo.
- Evaluación de modelos en investigación: al ser un modelo de 27B denso con cuantizaciones desde Q2_K hasta Q8_0, es útil para estudiar el impacto de la cuantización en la calidad de las respuestas (comparando Q2_K frente a Q8_0).
- Generación de texto en entornos con restricciones de conectividad: la disponibilidad en GGUF permite ejecutarlo con llama.cpp u Ollama en máquinas aisladas, siempre que la licencia `maica-tos` lo permita.
- Integración en pipelines de transformers: el modelo base está disponible en formato Hugging Face, por lo que puede cargarse con la librería `transformers` para tareas de generación condicionada en investigación.
- Benchmarking de cuantizaciones: el repositorio ofrece 11 variantes de cuantización estática, lo que facilita estudios comparativos de perplejidad y latencia entre niveles de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: aproximadamente 11,4 GB de pesos, más overhead de contexto (estimado 12-14 GB).
  - Q4_K_M: aproximadamente 17,1 GB de pesos, más overhead (estimado 18-20 GB).
  - Q8_0: aproximadamente 29,2 GB de pesos, más overhead (estimado 31-33 GB).
  - Ficheros `mmproj`: 0,7 GB (Q8_0) o 1,0 GB (f16) adicionales si se usa entrada multimodal.
- GPU recomendadas:
  - RTX 4090 (24 GB): viable con Q4_K_M o inferiores.
  - RTX 3090 (24 GB): viable con Q4_K_M o inferiores.
  - A100 (40/80 GB): viable con Q8_0 y contexto largo.
  - H100 (80 GB): viable con Q8_0 y contexto largo.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con cuantizaciones de 4 bits o menores; en GPUs de 16 GB solo con Q2_K o Q3_K_S (con riesgo de degradación de calidad).
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF), y el modelo base mediante transformers. No se menciona compatibilidad explícita con vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MAICAv1-DAA4E1-27B-Dense-Instruct | 27,3B | No disponible | `maica-tos` (propietaria) | GGUF (mradermacher) y base en HF | Multimodal (mmproj), solo inglés |
| Qwen2.5-32B-Instruct | 32,5B | 128K (según documentación pública de Qwen) | Apache 2.0 (según documentación pública) | HF, GGUF, múltiples proveedores | Multilingüe, ampliamente soportado |
| Gemma 2 27B IT | 27B | 8K (según documentación pública) | Gemma Terms of Use | HF, GGUF | Multilingüe, licencia con restricciones |
| Mistral Small 3 (24B) | 24B | 32K (según documentación pública) | Apache 2.0 (según documentación pública) | HF, GGUF | Multilingüe, tool calling |

Nota: los datos de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta búsqueda; se incluyen solo como referencia orientativa. La comparación directa de rendimiento no está disponible porque MAICAv1 no publica benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks publicados, no hay evidencia de su fiabilidad en tareas factuales.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés (`en`); no se especifica la longitud de contexto, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: la licencia `maica-tos` es propietaria y remite a https://maica.monika.love/tos; es imprescindible revisar sus términos antes de cualquier uso comercial o redistribución.
- Caveats para producción: no hay benchmarks publicados, ni documentación de tool calling, ni de capacidades de agentes; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción nula y ausencia de validación comunitaria.
- Las cuantizaciones estáticas (sin imatrix) pueden degradar más la calidad que las cuantizaciones con imatrix en niveles bajos (Q2_K, Q3_K); el autor indica que no hay cuantizaciones ponderadas/imatrix disponibles por el momento.
- El repositorio ocupa 192,6 GB, por lo que la descarga completa no es práctica; conviene descargar solo la cuantización deseada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MAICAv1-DAA4E1-27B-Dense-Instruct-GGUF
- Modelo base: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-27B-Dense-Instruct
- Licencia: https://maica.monika.love/tos
- Página de descargas del autor: https://hf.tst.eu/model#MAICAv1-DAA4E1-27B-Dense-Instruct-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafo comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
