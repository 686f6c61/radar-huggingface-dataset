# mradermacher/rewrite2-27b-bf16-i1-GGUF

## Resumen

rewrite2-27b-bf16-i1-GGUF es la colección de cuantizaciones GGUF, generadas con matriz de importancia (imatrix), del modelo rewrite2-27b-bf16 del usuario beileng. No se trata de un modelo entrenado por el autor de esta ficha, sino de una redistribución optimizada para inferencia local mediante llama.cpp y herramientas compatibles. El modelo subyacente es un transformer de aproximadamente 26.900 millones de parámetros (26.895.998.464 según los safetensors del modelo base), orientado a tareas de reescritura y expansión de novelas en chino.

La relevancia de esta ficha radica en que ofrece el mismo modelo en 24 variantes de cuantización que van desde los 7,2 GB (i1-IQ1_S) hasta los 22,2 GB (i1-Q6_K), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con 8-12 GB de VRAM hasta estaciones de trabajo con 24 GB o más. Las cuantizaciones i1 (imatrix) suelen ofrecer mejor relación calidad/tamaño que las estáticas equivalentes, especialmente en los rangos bajos.

El modelo está especializado en chino (etiqueta de idioma `zh`) y en dominios creativos concretos: reescritura de novelas y expansión de texto narrativo. No hay información pública sobre la longitud de contexto, la licencia original ni los datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | GGUF (imatrix/i1); el modelo base está en bf16 |
| Tamano del repositorio | 300,3 GB (incluye todas las variantes) |
| Modelo base | beileng/rewrite2-27b-bf16 |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que es un transformer de ~26,9 mil millones de parámetros en precisión bf16. No se especifican el número de capas, la dimensión oculta, el tipo de atención ni si emplea técnicas como atención lineal o decodificación especulativa. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí se conoce es el proceso de cuantización: mradermacher ha generado las variantes i1 utilizando una matriz de importancia (imatrix) calculada sobre el modelo base, lo que mejora la preservación de la calidad en cuantizaciones agresivas. Las etiquetas del repositorio indican especialización en `novel-rewrite` y `novel-expansion`, lo que sugiere un ajuste fino orientado a tareas de reescritura y ampliación de texto narrativo en chino.

## Capacidades

- Generación de texto narrativo en chino, con especialización en reescritura de novelas y expansión de pasajes.
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- El soporte multilingüe se limita al chino según la etiqueta de idioma; no hay evidencia de capacidades sólidas en otros idiomas.
- No se mencionan etiquetas think ni modos de pensamiento extendido en la model card.

## Casos de uso

- Reescritura de capítulos de novela: el modelo puede tomar un borrador y reformularlo manteniendo la trama, gracias a su ajuste específico en `novel-rewrite`. Adecuado para autores que quieren pulir estilo sin perder contenido.
- Expansión de escenas narrativas: a partir de un resumen o esquema breve, el modelo genera texto descriptivo ampliado, útil en flujos de escritura asistida.
- Edición literaria automatizada: integrado en un pipeline de prepublicación, puede normalizar estilo y mejorar fluidez en manuscritos en chino antes de la revisión humana.
- Generación de variantes de un mismo pasaje: permite producir múltiples reescrituras de un párrafo para que el autor elija, con la cuantización i1-Q4_K_M como compromiso calidad/velocidad.
- Despliegue local en estaciones de trabajo: con la variante i1-Q4_K_S (15,7 GB) cabe en GPUs de 24 GB como la RTX 4090, lo que permite iterar sin depender de servicios en la nube.
- Prototipado de asistentes de escritura en chino: la etiqueta `endpoints_compatible` facilita montar un servidor de inferencia compatible con OpenAI y probar la experiencia de usuario antes de escalar.
- Investigación sobre cuantización: el repositorio incluye el fichero imatrix y 24 variantes, lo que lo convierte en un banco de pruebas para estudiar la degradación de calidad entre tipos de cuantización en un modelo de ~27 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF, con overhead adicional para contexto y KV cache):
  - i1-IQ1_S: ~7,2 GB.
  - i1-IQ2_M: ~10,1 GB.
  - i1-IQ3_M: ~12,7 GB.
  - i1-Q4_K_M: ~16,6 GB.
  - i1-Q5_K_M: ~19,3 GB.
  - i1-Q6_K: ~22,2 GB.
- GPUs recomendadas:
  - RTX 3060 12 GB / RTX 4070 12 GB: variantes IQ2 e IQ3.
  - RTX 4080 16 GB / RTX 4090 24 GB: variantes Q4_K_M y Q5_K_M con contexto moderado.
  - A100 40 GB / H100 80 GB: variantes Q6_K o bf16 con contexto largo.
- Cabe en GPU de consumo: sí, desde 8 GB (variantes IQ1/IQ2) hasta 24 GB (Q4/Q5). Las variantes Q6_K requieren 24 GB o reparto CPU/GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI a través de wrappers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (reescritura de novelas en chino) en la documentación proporcionada. Como referencia estructural, se puede comparar con otros transformers de ~27 B en formato GGUF, pero sin datos de rendimiento no es posible establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| rewrite2-27b-bf16 (i1-GGUF) | ~26,9 B | no disponible | no disponible | GGUF | Especializado en reescritura/expansión de novelas en chino |
| Alternativas de ~27 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base (beileng/rewrite2-27b-bf16) antes de desplegarlo en producción.
- Idiomas: el modelo está etiquetado únicamente como chino; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Sesgos: no se documentan sesgos conocidos, pero al ser un modelo entrenado para narrativa en chino puede reproducir estereotipos presentes en el corpus original.
- Alucinación: no hay evaluación publicada sobre tasas de alucinación; en tareas de reescritura el riesgo principal es la deriva argumental (introducir o alterar hechos de la trama).
- Contexto: se desconoce la longitud máxima de contexto, lo que impide planificar el procesamiento de novelas largas sin truncado.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 pueden degradar notablemente la coherencia; el propio autor las describe como "for the desperate" o "mostly desperate".
- Producción: al ser una cuantización de terceros, conviene validar la calidad frente al modelo bf16 original antes de sustituirlo en un pipeline.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/rewrite2-27b-bf16-i1-GGUF
- Modelo base: https://huggingface.co/beileng/rewrite2-27b-bf16
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/rewrite2-27b-bf16-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#rewrite2-27b-bf16-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
