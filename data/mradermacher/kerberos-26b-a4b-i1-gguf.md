# mradermacher/Kerberos-26B-A4B-i1-GGUF

## Resumen

Kerberos-26B-A4B-i1-GGUF es la versión cuantizada en formato GGUF, generada con imatrix, del modelo Naphula/Kerberos-26B-A4B. El autor de la cuantización es mradermacher, un conocido mantenedor de cuantizaciones GGUF en Hugging Face, mientras que el modelo original procede del usuario Naphula. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con aproximadamente 25.970 millones de parámetros totales y unos 4.000 millones de parámetros activos, según indica el sufijo A4B del nombre.

El modelo está orientado a la generación creativa de texto: escritura de ficción, roleplay, generación de tramas y sub-tramas, narrativa de suspense, terror, romance y ciencia ficción. Los tags de la model card lo describen como "uncensored", con capacidad de lenguaje explícito ("swearing") y escritura vívida. Está construido a partir de la familia Gemma (etiquetas gemma y gemma4) y parece ser el resultado de una fusión de modelos mediante mergekit, con variantes MoE.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar localmente un modelo de ~26B con solo ~4B activos, lo que reduce drásticamente los requisitos de cómputo en inferencia. La licencia es Apache 2.0 según los metadatos, aunque se recomienda verificar las condiciones del modelo base. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en la familia Gemma, resultado de fusión con mergekit |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (indicado por el sufijo A4B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K (10,9 GB), además de otras cuantizaciones i1 e IQ listadas en la model card; cuantizaciones estáticas en el repositorio hermano |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), derivado de la familia Gemma según los tags de la model card. El modelo base Naphula/Kerberos-26B-A4B parece haberse construido mediante una fusión con mergekit (tags mergekit y mergekit-exp), combinando componentes de modelos Gemma con una capa MoE. El sufijo A4B indica aproximadamente 4.000 millones de parámetros activos por token sobre un total de ~26.000 millones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card original no detalla el proceso de entrenamiento. La cuantización i1-GGUF se ha generado con imatrix, lo que mejora la calidad de las cuantizaciones de baja precisión respecto a las estáticas. El repositorio incluye un archivo imatrix (0,2 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto creativo: ficción, narrativa, prosa vívida y descripciones detalladas.
- Roleplay y conversación multi-turno con mantenimiento de personaje.
- Generación de tramas y sub-tramas narrativas (plot generation, sub-plot generation).
- Continuación de escenas (scene continue) y escritura colaborativa.
- Cobertura de géneros: terror, suspense, romance, ciencia ficción y escritura oscura.
- Modo "uncensored": menor rechazo a contenido explícito o soez, según los tags.
- Capacidad de visión: la model card indica que es un modelo de visión y que los archivos mmproj, si existen, están en el repositorio estático.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking: no disponible.

## Casos de uso

- Escritura de ficción asistida: el modelo puede generar capítulos completos, diálogos y descripciones de escena en géneros como terror o suspense, aprovechando su orientación a prosa vívida y su entrenamiento declarado en escritura creativa.
- Roleplay conversacional: adecuado para personajes con personalidad consistente en sesiones multi-turno, gracias a su naturaleza conversacional y a la ausencia de filtros estrictos de contenido.
- Generación de tramas para guiones o novelas: puede producir esquemas de argumento, giros y sub-tramas a partir de una premisa breve, lo que lo hace útil en fases de ideación.
- Continuación de escenas en talleres de escritura: permite a un autor pegar un fragmento y obtener continuaciones coherentes con el tono y el estilo.
- Prototipado de videojuegos narrativos: integrable en motores de diálogo para generar respuestas de NPC en inglés, con la ventaja de que solo ~4B parámetros activos reducen la latencia en inferencia local.
- Creación de contenido para comunidades de rol: útil para generar material de campañas de rol de mesa o foros de rol por escrito, dado su enfoque en roleplaying y escritura oscura.
- Experimentación con cuantizaciones: investigadores pueden usar el archivo imatrix incluido para generar sus propias cuantizaciones y evaluar el equilibrio calidad/tamaño en un MoE de ~26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la cuantización i1-Q2_K ocupa 10,9 GB, por lo que requiere al menos ~12 GB de VRAM para cargar el modelo completo en GPU, más overhead de contexto. Otras cuantizaciones de mayor precisión (Q4, Q5, Q6) ocuparán más espacio, aunque no se detallan sus tamaños en la información disponible.
- GPU recomendadas: para la cuantización Q2_K, una RTX 3060 de 12 GB o RTX 4070 de 12 GB podría ser suficiente; para cuantizaciones mayores se recomiendan RTX 4090 (24 GB), A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: sí, al menos la cuantización i1-Q2_K en GPUs de 12 GB o más; las cuantizaciones superiores requerirán 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. No se indica soporte nativo para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con ~4B activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kerberos-26B-A4B-i1-GGUF | ~26B | ~4B | no disponible | Apache 2.0 | GGUF |
| Qwen3-30B-A3B (referencia de mradermacher) | ~30B | ~3B | no disponible | no disponible | GGUF |
| Gemma 2 27B (modelo denso de referencia) | 27B | 27B | no disponible | Gemma license | safetensors/GGUF |

La comparación con Qwen3-30B-A3B se basa en que mradermacher mantiene cuantizaciones de ese modelo y comparte la categoría MoE de ~30B con ~3-4B activos. No se dispone de datos de rendimiento comparativo entre Kerberos y estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de ficción sin filtros, puede reproducir estereotipos presentes en los datos de entrenamiento.
- Riesgo de alucinación: alto en tareas factuales, ya que el modelo está orientado a escritura creativa y no a precisión factual.
- Limitaciones de contexto: la longitud de contexto no está disponible; no se debe asumir una ventana larga sin verificarla.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Licencia: Apache 2.0 según los metadatos, pero el modelo base es una fusión de componentes Gemma, cuya licencia original puede imponer restricciones adicionales; conviene revisar las condiciones del modelo base Naphula/Kerberos-26B-A4B antes de uso comercial.
- Contenido: el modelo se describe como "uncensored" y con lenguaje soez; no es adecuado para aplicaciones dirigidas a menores o entornos con políticas de contenido estrictas sin una capa de moderación.
- Producción: al ser una cuantización GGUF de un modelo de fusión, la calidad puede degradarse en cuantizaciones muy bajas (Q2); se recomienda Q4 o superior para uso serio.
- Fecha de creación: los metadatos indican 2026-12-12, lo que puede indicar una fecha futura o un error de registro; verificar la vigencia del repositorio.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/mradermacher/Kerberos-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Naphula/Kerberos-26B-A4B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Kerberos-26B-A4B-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Kerberos-26B-A4B-i1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de comparación de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub de mradermacher: https://github.com/mradermacher
