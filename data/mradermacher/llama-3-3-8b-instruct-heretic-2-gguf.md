# mradermacher/Llama-3.3-8B-Instruct-heretic-2-GGUF

## Resumen

Llama-3.3-8B-Instruct-heretic-2-GGUF es el conjunto de cuantizaciones en formato GGUF publicadas por mradermacher a partir del modelo c4tdr0ut/Llama-3.3-8B-Instruct-heretic-2, una variante "abliterated" o "decensored" de Llama-3.3-8B-Instruct de Meta. El objetivo de esta familia es reducir los mecanismos internos de rechazo del modelo original para obtener un asistente conversacional sin negativas por contenido sensible, manteniendo la estructura y la capacidad base de un transformer de 8.030.261.248 parámetros.

El repositorio agrupa cuantizaciones estáticas que van desde Q2_K (3,3 GB) hasta f16 (16,2 GB), cubriendo tanto despliegues en GPU de consumo como inferencia en CPU. El modelo se distribuye bajo la licencia llama3.3 y declara únicamente el idioma inglés. Su relevancia radica en que permite ejecutar localmente una variante sin filtros de seguridad de un modelo de 8B con herramientas estándar de GGUF, aunque con implicaciones legales y éticas que deben evaluarse antes del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Llama-3.3-8B-Instruct, no disponible en detalle en la informacion proporcionada) |
| Parametros totales | 8.030.261.248 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (compatible con transformers y motores GGUF) |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo base c4tdr0ut/Llama-3.3-8B-Instruct-heretic-2. Por la nomenclatura y el modelo de origen, se trata de una variante de Llama-3.3-8B-Instruct sobre la que se ha aplicado una técnica de "abliteration" (eliminación o reducción de la dirección de rechazo en los pesos) conocida como heretic. Los tags del repositorio incluyen heretic, uncensored, decensored, abliterated y reproducible.

mradermacher documenta la generación de cuantizaciones estáticas mediante un pipeline propio (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO adicionales. Tampoco se han publicado cuantizaciones con imatrix o ponderadas por el autor en el momento de la ficha.

## Capacidades

- Generación de texto conversacional en inglés (pipeline declarado como conversacional).
- Respuestas a instrucciones sin las negativas habituales del modelo original (comportamiento "decensored").
- Capacidad de razonamiento y generación de código heredada de Llama-3.3-8B-Instruct (no verificada con benchmarks en esta fuente).
- Compatible con endpoints de inferencia estándar (tag endpoints_compatible).
- Capacidad multilingüe limitada: el modelo declara exclusivamente inglés.
- No se documenta soporte explícito de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: permite comparar el comportamiento de un modelo 8B alineado frente a su variante abliterated, midiendo tasas de rechazo y calidad en tareas controladas.
- Evaluación de técnicas de abliteration: sirve para reproducir experimentos sobre dirección de rechazo en pesos (el tag "reproducible" apunta a esta aplicación).
- Generación creativa sin restricciones en entornos privados: redacción de ficción o guiones con temáticas sensibles en entornos de investigación controlados.
- Inferencia local en equipos modestos: las cuantizaciones Q4_K_M (5,0 GB) o IQ4_XS (4,6 GB) permiten ejecutar el modelo en GPU de consumo y en CPU vía llama.cpp u Ollama.
- Análisis de contenido sensible en entornos forenses o de moderación: estudiar qué salidas produce un modelo sin filtros para diseñar mejores sistemas de detección.
- Desarrollo de prototipos conversacionales internos: integración rápida mediante GGUF con llama.cpp en pipelines locales donde no se requiere cobertura multilingüe.
- Comparación de cuantizaciones: el repositorio incluye desde Q2_K hasta f16, lo que permite estudiar la degradación de calidad frente al tamaño del archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización:
  - Q2_K (3,3 GB): aproximadamente 4 GB de VRAM o memoria de sistema.
  - Q4_K_M (5,0 GB): aproximadamente 6-8 GB de VRAM, recomendado por el autor ("fast, recommended").
  - Q8_0 (8,6 GB): aproximadamente 10-12 GB de VRAM.
  - f16 (16,2 GB): requiere aproximadamente 18-20 GB de VRAM; el autor lo califica como "overkill".
- GPU de consumo: cabe en GPUs de 8 GB con cuantizaciones Q4_K_M o inferiores; viable en GPUs de 12-16 GB con Q6_K o Q8_0. GPUs de gama profesional (A100, H100) no son necesarias para un modelo de 8B.
- Despliegue: llama.cpp, Ollama, motores compatibles con GGUF; también cargable vía transformers con soporte GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3.3-8B-Instruct-heretic-2-GGUF | 8,03B | No disponible | llama3.3 | Variante abliterated en GGUF; solo inglés; 12 cuantizaciones |
| Llama-3.3-8B-Instruct (Meta, original) | 8,03B | No disponible en esta fuente | llama3.3 | Modelo alineado de referencia; sí con filtros de seguridad |
| Otras variantes abliterated de Llama-3 (p. ej. de la comunidad) | ~8B | Variable | llama3.x | Propósitos similares; no se dispone de comparación cuantitativa |

No se han publicado comparativas de rendimiento en la información disponible; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- El modelo es una variante "decensored": se ha reducido el mecanismo de rechazo, lo que implica un riesgo elevado de generar contenido inapropiado, peligroso o ilegal. No debe desplegarse en productos de cara al público sin moderación adicional.
- Riesgo de alucinación inherente a modelos de 8B; no se documentan evaluaciones de honestidad o calibración.
- Limitación idiomática: declara únicamente inglés; su uso en castellano no está garantizado.
- Licencia llama3.3: el uso comercial está sujeto a la Licencia Comunitaria de Llama, con sus condiciones de atribución y restricciones; debe revisarse antes de cualquier despliegue comercial.
- La abliteration puede degradar capacidades de razonamiento y coherencia respecto al modelo original; no hay benchmarks publicados que lo cuantifiquen.
- Cuantizaciones muy bajas (Q2_K, Q3_K_S) pueden introducir pérdida significativa de calidad; el autor recomienda Q4_K_M o superiores.
- El modelo no declara capacidades de tool calling ni agentes verificadas.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.3-8B-Instruct-heretic-2-GGUF
- Modelo base: https://huggingface.co/c4tdr0ut/Llama-3.3-8B-Instruct-heretic-2
- Vista rápida del repositorio: https://hf.tst.eu/model#Llama-3.3-8B-Instruct-heretic-2-GGUF
- Página de peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora de mradermacher: https://www.nethype.de/
