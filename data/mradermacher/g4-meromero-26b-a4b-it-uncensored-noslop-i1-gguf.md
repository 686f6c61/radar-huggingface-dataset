# mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF

## Resumen

G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF es una colección de cuantizaciones GGUF en formato imatrix (etiquetadas como i1) generada por mradermacher a partir del modelo alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop. El modelo original es un ajuste fino de tipo "uncensored" orientado a roleplay y escritura creativa, etiquetado por el autor como perteneciente a la familia gemma4 y con arquitectura MoE (mixture of experts), según los metadatos de la ficha.

El repositorio pone a disposición una amplia variedad de niveles de cuantización (desde IQ1_S de 8,4 GB hasta Q4_K_M de 16,9 GB, entre otros), pensados para ejecutar el modelo en hardware de consumo y en servidores con llama.cpp y otros motores compatibles con GGUF. La relevancia de esta ficha reside en que permite ejecutar localmente un modelo MoE de aproximadamente 25,2 mil millones de parámetros totales con una activación reducida (la nomenclatura A4B sugiere unos 4 mil millones de parámetros activos), manteniendo licencia Apache 2.0.

El modelo se publica bajo licencia apache-2.0, está orientado a generación de texto conversacional y declara el inglés como único idioma soportado. El repositorio de cuantizaciones es de gran tamaño (301 GB) porque contiene todos los niveles de compresión y archivos auxiliares como la matriz de importancia (imatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia gemma4 segun etiquetas del autor; detalles de capas y atencion no disponibles |
| Parametros totales | 25.233.142.046 (25,2 mil millones, segun metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura A4B sugiere aproximadamente 4B activos, sin confirmacion en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M (imatrix/i1) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); modelo base en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

El modelo base alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop se presenta, por las etiquetas y la nomenclatura del autor, como un modelo de mezcla de expertos de la familia gemma4, con 25,2 mil millones de parámetros totales y presumiblemente alrededor de 4 mil millones activos por token en cada paso de inferencia (etiqueta A4B). La ficha no detalla el número de capas, la dimensión del modelo, el número de expertos, ni los mecanismos de atención; estos datos se marcan como no disponibles.

Tampoco se especifican los datos de entrenamiento (número de tokens, composición del dataset), ni si se aplicaron técnicas de ajuste como RLHF, DPO o supervisión específica. Las etiquetas "uncensored", "no-slop" y "heretic" indican una intención de eliminar filtros de seguridad y reducir respuestas genéricas o de relleno, pero no se documenta la metodología empleada. La versión aquí publicada es una cuantización imatrix (i1) producida por mradermacher, que pesa cada capa según su importancia para conservar calidad en compresiones bajas.

## Capacidades

- Generación de texto conversacional en inglés, con soporte para diálogos multi-turno.
- Escritura creativa y roleplay, según las etiquetas del autor (roleplay, creative-writing).
- Modelo de tipo "uncensored": el autor indica que se han retirado o reducido los filtros de seguridad habituales.
- "No-slop": la ficha sugiere reducción de respuestas repetitivas o genéricas, sin más detalle.
- Capacidades de visión mencionadas en la ficha de cuantización ("this is a vision model"), aunque los archivos mmproj se ubican en el repositorio estático y no se detallan en esta página.
- El repositorio no documenta explícitamente tool calling, function calling, agentes ni razonamiento multi-paso; se marcan como no disponibles.
- Etiqueta "heretic" sin definición técnica en la ficha.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo se ha ajustado explícitamente para este escenario y no aplica filtros de contenido, lo que resulta útil en plataformas de entretenimiento o simulaciones conversacionales con adultos.
- Escritura creativa asistida: ayuda a redactar ficción, guiones o narrativa de forma local, sin depender de servicios en la nube y con coste marginal cero.
- Experimentación en investigación sobre seguridad de modelos: al ser una variante "uncensored", permite estudiar el comportamiento de modelos sin alineación, útil para análisis de sesgos y riesgos.
- Inferencia local en equipos de consumo: las cuantizaciones IQ2 a Q4 caben en GPUs de 12-24 GB de VRAM, permitiendo ejecutar un MoE de 25B con llama.cpp.
- Prototipos de chatbots sin restricciones para entornos cerrados: útil en pruebas internas donde se desea estudiar respuestas sin rechazo automático.
- Evaluación de cuantizaciones: las múltiples variantes i1 (IQ1 a Q4_K_M) permiten comparar el equilibrio entre tamaño, velocidad y calidad en distintos hardware.
- Aplicaciones multimodales básicas: la ficha indica que el modelo tiene capacidades de visión, por lo que podría usarse con el archivo mmproj correspondiente para tareas imagen-texto, aunque no se detallan prestaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,4 GB para IQ1_S, 10-12 GB para cuantizaciones IQ2-IQ3, 14-17 GB para Q4_K_M (incluyendo overhead de contexto, cálculo orientativo).
- GPU recomendadas: para cuantizaciones Q4_K_M, una RTX 4090 (24 GB) o una A100/H100 para despliegue en servidor; cuantizaciones IQ2-IQ3 pueden ejecutarse en RTX 3060 Ti/4060 Ti de 16 GB o en GPUs de 12 GB con contexto reducido.
- Compatibilidad con GPU de consumo: sí, las cuantizaciones IQ1 a Q3 y Q4_K_S caben en GPUs de 8-16 GB; IQ4_XS/Q4_K_M requieren 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime que soporte GGUF cuantizado con imatrix; el modelo puede ser convertido a transformadores para vLLM o TGI si se dispone de los pesos completos, aunque no se documenta compatibilidad directa.
- Throughput y latencia: no disponibles; dependen del hardware y del nivel de cuantización elegido.

## Comparativa con modelos similares

No disponible: en la información proporcionada no se incluyen modelos comparables de la misma categoría (MoE de ~25B, etiqueta gemma4 y ajuste uncensored) con datos de benchmarks o parámetros para elaborar una comparativa fiable.

## Limitaciones y advertencias

- El modelo es "uncensored", por lo que puede generar contenido inapropiado, ofensivo o riesgoso; debe desplegarse con supervisión y en contextos controlados.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks y el ajuste orientado a roleplay puede reforzar respuestas creativas antes que factuales.
- Soporte idiomático limitado al inglés; no se garantiza calidad en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador.
- El modelo tiene etiquetas de visión pero los archivos mmproj están en el repositorio estático; no se detallan sus capacidades visuales en la ficha.
- Las cuantizaciones IQ1 y Q2 pueden degradar significativamente la calidad; el autor advierte explícitamente que IQ1_S es "for the desperate" y Q2_K_S "very low quality".
- El tamaño del repositorio (301 GB) puede dificultar la descarga completa; para uso práctico conviene descargar solo el GGUF deseado y, si se requiere visión, el mmproj correspondiente del repositorio estático.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF
- Modelo base: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop
- Página de listado de descargas: https://hf.tst.eu/model#G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
