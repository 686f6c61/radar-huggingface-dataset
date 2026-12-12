# mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-i1-GGUF

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-i1-GGUF es una cuantizacion GGUF en formato i1 (imatrix) del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, publicado por el usuario mradermacher en Hugging Face. Se trata de un derivado de la familia Gemma 4 de Google, en una variante de aproximadamente 26 mil millones de parametros con arquitectura de mezcla de expertos (MoE) y unos 4 mil millones de parametros activos por token, segun indica el sufijo "A4B" del nombre. La etiqueta "Uncensored" sugiere que el modelo original ha sido modificado para reducir los filtros de seguridad y rechazo.

El modelo base (master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored) ha sido reempaquetado por mradermacher en un amplio abanico de cuantizaciones (desde IQ1_S hasta Q6_K, pasando por Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, etc.), empleando pesos ponderados con matriz de importancia (imatrix) para preservar la calidad en los niveles de compresion mas agresivos. El repositorio ocupa 23,1 GB y contiene 25.233.142.046 parametros reales segun los safetensors de referencia.

La relevancia de esta ficha es acotada: el repositorio no incluye model card descriptiva, no declara licencia, idiomas ni pipeline, y no se han publicado resultados de benchmarks. Ademas, el modelo base no es un lanzamiento oficial de Google, sino una variante no oficial, por lo que cualquier evaluacion debe tomarse con cautela y verificar el origen antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Gemma 4, segun el sufijo "A4B"; detalles exactos no disponibles |
| Parametros totales | 25.233.142.046 (25,2 B) |
| Parametros activos | Aproximadamente 4 B (inferido del sufijo "A4B"); no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de una arquitectura de mezcla de expertos (MoE) con unos 25,2 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, segun la nomenclatura del nombre del modelo. No se detalla el numero de expertos, la funcion de enrutamiento, el tipo de atencion ni la composicion del dataset de entrenamiento.

El proceso de cuantizacion documentado en la model card indica el uso de pesos ponderados por matriz de importancia (imatrix) generados a partir del modelo original, con version de cuantizacion 2 y conversion de tipo "hf". No hay informacion sobre RLHF, DPO, numero de tokens de entrenamiento ni innovaciones tecnicas adicionales. La variante "Uncensored" implica una modificacion del comportamiento de rechazo respecto al modelo base, pero no se especifica la metodologia empleada (por ejemplo, abliteration u otro ajuste).

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica uso previsto para dialogos multi-turno.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que el formato GGUF puede servirse mediante infraestructura de inferencia compatible con Hugging Face.
- Razonamiento y conocimiento general: heredado del modelo Gemma 4 base, aunque sin verificacion documentada.
- Posible soporte multimodal: el nombre "Omni" sugiere capacidades multimodales en el modelo original, pero no se confirma en la informacion disponible.
- Comportamiento sin censura: la variante "Uncensored" reduce los rechazos, aunque el alcance exacto no esta documentado.
- Tool calling, agentes, modo thinking, audio o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en equipos con VRAM limitada: las cuantizaciones IQ2/IQ3 (entre 8 y 12 GB aproximadamente para 25 B en MoE) permiten ejecutar el modelo en GPUs de consumo como la RTX 4090, usando llama.cpp u Ollama, con la ventaja de que solo se activan unos 4 B de parametros por token.
- Experimentacion con modelos sin filtros: util para investigadores que estudian el comportamiento de modelos "uncensored" en tareas de analisis de sesgos, red teaming o evaluacion de salvaguardas, siempre en entornos controlados.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion o guiones donde los filtros estandar limitan el contenido, asumiendo la responsabilidad legal y etica del uso.
- Servicio de chat autoalojado: mediante endpoints compatibles o vLLM con soporte GGUF, para prototipos de asistentes conversacionales en infraestructura propia.
- Fine-tuning posterior sobre cuantizaciones altas (Q5_K_M, Q6_K): aunque el ajuste sobre GGUF es limitado, sirve como base de evaluacion antes de adaptar el modelo original en precision completa.
- Benchmarking de tecnicas de cuantizacion: el repositorio ofrece 24 variantes del mismo modelo, lo que permite comparar la degradacion de calidad entre IQ1_S y Q6_K en una misma tarea, un caso de uso metodologico claro para investigadores de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (25,2 B totales, ~4 B activos): las cuantizaciones IQ1_S e IQ2 rondan los 6-9 GB; IQ3 y Q4_K_S entre 11 y 15 GB; Q5_K_M y Q6_K entre 18 y 22 GB. Cifras orientativas calculadas a partir del tamano del repositorio y del numero de parametros, no publicadas por el autor.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K y precision completa; RTX 3090 o 4080 (16 GB) para IQ3/IQ4.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con cuantizaciones IQ2/IQ3, y en RTX 4090 con Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM requiere conversion o soporte especifico de MoE en GGUF, no confirmado.
- Latencia y throughput: no disponibles; al ser MoE con ~4 B activos, se espera un rendimiento por token superior al de un modelo denso de 25 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-i1-GGUF | 25,2 B (MoE, ~4 B activos) | No disponible | No disponible | GGUF en Hugging Face |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30 B (MoE, ~3 B activos) | No disponible en la informacion | No disponible | GGUF en Hugging Face |
| Gemma 4 oficial (familia) | Segun variante | No disponible | Licencia Gemma | Peso oficial de Google |

La comparacion con Qwen3-30B-A3B-abliterated es la mas directa por tratarse del mismo cuantizador y una filosofia similar (MoE con pocos parametros activos y variante sin censura), pero no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay informacion sobre licencia, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para produccion.
- Origen no oficial: el modelo base no procede de Google, sino de un usuario de Hugging Face, por lo que la calidad y la integridad de los pesos no estan garantizadas.
- Riesgo elevado de alucinacion y de contenido inapropiado: la variante "Uncensored" elimina o reduce los rechazos, lo que puede producir respuestas daninas, sesgadas o inexactas sin aviso.
- Licencia indeterminada: al no declararse licencia, no se puede asumir permiso para uso comercial; es necesario contactar con el autor o verificar el modelo base.
- Idiomas no declarados: no se puede confirmar el soporte de castellano ni de otros idiomas distintos del ingles.
- Cuantizaciones muy agresivas (IQ1_S, IQ2_XXS): degradacion notable de calidad y coherencia; solo recomendables para pruebas.
- Sin benchmarks ni evaluaciones de seguridad: no hay evidencia publica de rendimiento ni de sesgos medidos.
- Fecha de creacion futura (2026-12-12): el repositorio parece reciente o con metadatos anomalos; conviene verificar su estado actual antes de descargarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Perfil del cuantizador en Hugging Face: https://huggingface.co/mradermacher
- Perfil del cuantizador en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Ejemplo de cuantizacion similar (Qwen3-30B-A3B-abliterated): https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
