# ITLL/ARLoop-1.2B

## Resumen

ARLoop-1.2B es un modelo de lenguaje de tipo transformer con pesos recurrentes compartidos ("looped transformer") y residuales de atencion, publicado por el grupo OSU-NLP (Ohio State University) bajo el identificador de Hub ITLL/ARLoop-1.2B. Se trata de un modelo base preentrenado de 1.208.655.360 parametros (aproximadamente 1,2 mil millones) entrenado sobre 500.000 millones de tokens, disenado para completado de texto y como punto de partida para mid-training y post-training.

La peculiaridad arquitectonica es que el modelo fisico tiene solo 24 capas de transformer, pero estas se reutilizan en 3 pasadas recurrentes, lo que da una profundidad efectiva de 72 capas con el coste de memoria de 24. Ademas emplea residuales de atencion con bloques de 24 subcapas, embeddings de valor compartidos entre capas fisicas alternas y un vocabulario de 49.152 tokens basado en el tokenizador de SmolLM2. El contexto maximo es de 4.096 tokens.

Su relevancia actual radica en que es una release completamente abierta (pesos, codigo y paper) que permite estudiar el paradigma de transformers recurrentes frente a transformers profundos convencionales, con 23 checkpoints intermedios publicados cada 10.000 pasos de optimizacion, lo que facilita analisis de dinamica de entrenamiento y experimentos de scaling de profundidad efectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (looped) con residuales de atencion; 24 capas fisicas compartidas en 3 pasadas (profundidad efectiva 72) |
| Parametros totales | 1.208.655.360 (1,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (los pesos se cargan en BF16 para inferencia; el checkpoint almacena FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,8 GB) |
| Ancho oculto / MLP intermedio | 2.048 / 5.632 |
| Cabezas de atencion / KV | 16 / 4 |
| Base RoPE | 50.000 |
| Tamano de bloque de residuales de atencion | 24 subcapas |
| Bloques residuales recientes | 3, con embedding de entrada retenido |
| Embeddings de valor | Compartidos entre capas fisicas alternas |
| Vocabulario | 49.152 (tokenizador SmolLM2) |
| Cabeza de salida | Atada a los embeddings de tokens |
| Tokens de entrenamiento | 499.996.688.384 (aprox. 500B) |

## Arquitectura y entrenamiento

ARLoop es un transformer de tipo decoder-only con pesos recurrentes: las 24 capas fisicas se aplican tres veces en secuencia, de modo que el modelo efectivo tiene 72 capas de profundidad con la huella de parametros y memoria de 24. La atencion usa 16 cabezas de consulta y 4 cabezas KV (GQA), con RoPE de base 50.000, y el MLP tiene una anchura intermedia de 5.632. La innovacion principal son los residuales de atencion, organizados en bloques de 24 subcapas, con los 3 bloques residuales mas recientes retenidos junto al embedding de entrada; los embeddings de valor se comparten entre capas fisicas alternas para reducir parametros. La cabeza de salida esta atada a los embeddings de tokens.

El entrenamiento se realizo sobre aproximadamente 500.000 millones de tokens en ingles, con 238.417 pasos de optimizacion finales. El autor publica 23 checkpoints intermedios programados (de 10k a 230k pasos, cada uno con el numero exacto de tokens consumidos, desde 20.971.520.000 hasta 482.344.960.000) mas el checkpoint final `step-238417`. No se detalla en la informacion disponible la composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento; el modelo se describe explicitamente como base preentrenado sin post-training. Tampoco se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y completado autoregresivo en ingles, en modo base (sin instrucciones ni chat).
- Razonamiento y conocimiento general derivados del preentrenamiento sobre 500B tokens, evaluables mediante benchmarks de modelos base.
- Capacidad de punto de partida para mid-training y post-training (SFT, DPO, RLHF) por parte de terceros.
- Profundidad efectiva de 72 capas con coste de 24, lo que permite experimentar con computo recurrente en inferencia.
- Checkpoints intermedios para estudiar la evolucion del aprendizaje y hacer fine-tuning desde estados tempranos.
- No dispone de soporte documentado de tool calling, function calling, agentes, modo thinking, vision ni audio.
- Multilingue: solo ingles declarado en la model card y en los metadatos del Hub.

## Casos de uso

- Investigacion en transformers recurrentes: el modelo permite reproducir y extender los experimentos del paper ARLoop sobre profundidad efectiva frente a profundidad fisica, cargando los checkpoints intermedios con `revision="step-XXXXXX"` para trazar curvas de aprendizaje cada 10k pasos.
- Mid-training y post-training propio: al ser un base model Apache 2.0 de 1,2B, es adecuado como inicializacion para SFT o DPO en dominios concretos (codigo, legal, biomedico) con coste de computo bajo en comparacion con modelos de 7B o superiores.
- Completado de texto en produccion de bajo coste: con 1,2B parametros y contexto de 4.096 tokens, puede servir para autocompletado, generacion de descripciones o resumenes cortos en ingles desplegado en una sola GPU consumer.
- Banco de pruebas de cuantizacion y eficiencia: su arquitectura compartida entre pasadas recurrentes lo convierte en un caso interesante para medir el impacto de cuantizaciones (aunque el autor no publica recetas GGUF, la comunidad puede generarlas) y de optimizaciones de atencion.
- Educacion y docencia: el codigo abierto y los checkpoints intermedios permiten explicar de forma practica como evoluciona un modelo durante el preentrenamiento y como funciona un transformer con pesos compartidos.
- Evaluacion comparativa de arquitecturas: util como baseline en estudios que comparen transformers densos de ~1,2B con transformers recurrentes de profundidad efectiva equivalente, midiendo perplejidad y rendimiento en tareas downstream.
- Generacion de datos sinteticos en ingles: al ser un modelo base, puede emplearse para muestrear completados que sirvan como datos de destilacion o aumento de dataset, siempre con revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una figura (`assets/figure1.png`) con resultados de ARLoop, pero los valores numericos no aparecen en el texto proporcionado, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,4 GB solo para pesos (1,208B x 2 bytes), mas cache KV y activaciones; en la practica, entre 3 y 5 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en FP32: aproximadamente 4,8 GB solo para pesos, coherente con el tamano del repo (4,8 GB).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM es suficiente; RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 y L4 funcionan sin problema. En GPUs de 6-8 GB puede requerirse cuantizacion o reducir la longitud de contexto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: la model card solo documenta carga con `transformers==5.12.1`, `safetensors` y `accelerate`, con `trust_remote_code=True` y `dtype=torch.bfloat16`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al tratarse de codigo personalizado (`custom_code`) y pesos recurrentes compartidos, la compatibilidad con esos motores no esta garantizada y requeriria portar la arquitectura.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La profundidad efectiva de 72 capas (3 pasadas sobre 24 capas fisicas) implica mas computo por token que un transformer denso de 24 capas del mismo tamano, aunque el coste de memoria de pesos sea equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| ARLoop-1.2B | 1,2B | 4.096 | Transformer recurrente, 24 capas x 3 pasadas (72 efectivas) | Apache 2.0 | Base preentrenado, 500B tokens, 23 checkpoints intermedios |
| SmolLM2-1.7B | 1,7B | 8.192 | Transformer denso | Apache 2.0 | Base e instruct; usa el mismo tokenizador de 49.152 tokens |
| Llama 3.2 1B | 1,2B | 128.000 | Transformer denso | Llama 3.2 Community License | Base e instruct; contexto mucho mayor |
| Qwen2.5-1.5B | 1,5B | 32.768 | Transformer denso | Apache 2.0 | Base e instruct; multilingue |

La comparativa se limita a parametros, contexto y licencia porque no hay datos de benchmarks de ARLoop en la informacion disponible. Frente a sus alternativas, ARLoop destaca por la profundidad efectiva de 72 capas con 1,2B de parametros y por la publicacion de checkpoints intermedios, pero queda por detras en longitud de contexto (4.096 frente a 32k-128k) y en disponibilidad de variantes instruct y de soporte en motores de inferencia estandar.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no sigue instrucciones ni mantiene formato de chat de forma fiable; requiere post-training antes de usarse como asistente.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion propio de un modelo base de 1,2B entrenado sobre 500B tokens; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datos web en ingles, es esperable que herede sesgos de ese corpus, aunque no se documentan.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones de uso adicionales conocidas.
- Requiere `trust_remote_code=True` y una version concreta de transformers (`5.12.1`), lo que implica ejecutar codigo personalizado del autor y revisar su procedencia antes de desplegar en produccion.
- Compatibilidad limitada con motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) no documentada; el despliegue en produccion exigiria validar o portar la arquitectura.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion en el Hub es 2026-12-20; se trata de una release muy reciente sin validacion comunitaria.
- El identificador del Hub en la informacion proporcionada es ITLL/ARLoop-1.2B, mientras que la model card y los ejemplos de codigo usan `osunlp/ARLoop-1.2B`; conviene verificar cual es el repositorio canonico antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/ARLoop-1.2B
- Repositorio alternativo citado en la model card: https://huggingface.co/osunlp/ARLoop-1.2B
- Paper (arXiv:2611.05234): https://arxiv.org/abs/2611.05234
- Codigo: https://github.com/OSU-NLP-Group/ARLoop
- Checkpoints intermedios: https://huggingface.co/osunlp/ARLoop-1.2B/tree/step-010000 (y sucesivos hasta step-238417)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
