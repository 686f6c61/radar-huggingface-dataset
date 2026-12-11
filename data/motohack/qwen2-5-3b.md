# motohack/Qwen2.5-3B

## Resumen

Qwen2.5-3B es un modelo de lenguaje causal de 3.085.938.688 parámetros (2,77B sin contar los embeddings) publicado por el equipo Qwen de Alibaba. Este repositorio concreto, alojado por el usuario `motohack`, es una réplica del modelo base de la familia Qwen2.5, una serie que abarca desde 0,5 hasta 72 mil millones de parámetros. El modelo resuelve tareas de generación de texto mediante preentrenamiento puro: no ha pasado por ajuste de instrucciones ni por alineamiento con preferencias humanas, por lo que su uso previsto es como punto de partida para post-entrenamiento (SFT, RLHF o preentrenamiento continuado).

La relevancia de esta variante de 3B radica en su equilibrio entre tamaño y capacidades: incorpora las mejoras de la generación Qwen2.5 en conocimiento, código, matemáticas, seguimiento de instrucciones y generación de JSON, además de soporte declarado para 29 idiomas. Emplea una arquitectura transformer con RoPE, SwiGLU, RMSNorm, sesgo en las proyecciones QKV y embeddings de palabras atados, con 36 capas y atención con GQA (16 cabezas de consulta y 2 de clave-valor).

La longitud de contexto del modelo base es de 32.768 tokens (aunque la familia Qwen2.5 declara soporte de hasta 128K en sus variantes instruct), y el repositorio ocupa 6,2 GB en formato safetensors. La licencia es `qwen-research`, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parametros totales | 3.085.938.688 (3,09B); 2,77B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | La model card declara 29 idiomas (ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, thai, arabe, entre otros); el tag del repo solo indica `en` |
| Licencia | `qwen-research` (other) |
| Formato de pesos | safetensors |
| Capas | 36 |
| Cabezas de atencion (GQA) | 16 para Q, 2 para KV |
| Etapa de entrenamiento | Preentrenamiento (modelo base) |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 36 capas. Incorpora Rotary Position Embeddings (RoPE) para codificar posiciones, activacion SwiGLU en las capas feed-forward, normalizacion RMSNorm y un sesgo aditivo en las proyecciones de query, key y value. Los embeddings de entrada y la cabeza de salida estan atados (tied word embeddings), lo que reduce el recuento efectivo de parametros entrenables a 2,77B. La atencion usa Grouped Query Attention con 16 cabezas de consulta y solo 2 de clave-valor, lo que disminuye el coste de memoria del KV cache durante la inferencia.

Segun la model card, el entrenamiento corresponde a la fase de preentrenamiento de la familia Qwen2.5, que segun el equipo Qwen incorpora modelos expertos especializados en codigo y matematicas para mejorar esas capacidades, asi como mejoras en seguimiento de instrucciones, generacion de textos largos (mas de 8K tokens) y comprension de datos estructurados como tablas. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; el modelo es explicitamente un checkpoint base sin post-entrenamiento conversacional.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (completion), sin formato conversacional nativo.
- Razonamiento y conocimiento general derivados del preentrenamiento de la familia Qwen2.5.
- Generacion de codigo y resolucion de problemas matematicos, reforzados por los modelos expertos empleados en el entrenamiento de la serie.
- Generacion de salidas estructuradas, especialmente JSON, y comprension de datos tabulares.
- Capacidad de generar textos largos de mas de 8K tokens.
- Soporte multilingue declarado para 29 idiomas en la familia Qwen2.5.
- No incluye soporte nativo de tool calling ni de agentes multi-paso, al ser un modelo base sin ajuste de instrucciones.
- No dispone de modo thinking, vision ni audio.
- La model card advierte explicitamente de que no se recomienda su uso directo para conversacion.

## Casos de uso

- Preentrenamiento continuado (continued pretraining) sobre dominios especializados: al ser un modelo base de 3B, es adecuado para adaptar el conocimiento a jerga legal, medica o financiera con un coste computacional moderado antes de un SFT posterior.
- Punto de partida para SFT y alineamiento: equipos que quieran construir su propio asistente conversacional pueden aplicar SFT y DPO sobre este checkpoint, aprovechando que la familia Qwen2.5 ya incorpora mejoras en seguimiento de instrucciones.
- Generacion de texto a gran escala: tareas de continuacion de documentos, resumen extractivo o redaccion asistida donde no se requiere formato de chat y se prioriza el throughput.
- Generacion de codigo en pipelines internos: el modelo puede completar fragmentos de codigo o documentacion tecnica, integrándose en herramientas de autocompletado tras un ajuste ligero.
- Experimentacion academica en eficiencia: sus 2,77B parametros no-embedding y la atencion GQA con solo 2 cabezas KV lo convierten en un banco de pruebas asequible para estudiar cuantizacion, decodificacion especulativa o tecnicas de atencion eficiente.
- Generacion de datos sinteticos: util para producir corpus de entrenamiento o evaluacion en dominios concretos, con la ventaja de que su licencia de investigacion permite ese uso sin restricciones comerciales.
- Procesamiento de documentos largos: con 32.768 tokens de contexto, puede abordar resumenes de informes o analisis de contratos de extensión media en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial de Qwen2.5 para los resultados detallados de evaluacion, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,2 GB solo para los pesos, mas el KV cache y activaciones; en la practica se recomiendan 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB (estimaciones teoricas, no confirmadas en la informacion disponible).
- GPU recomendadas para produccion: A100, H100 o L40S para mayor throughput; una RTX 4090 (24 GB) permite inferencia en BF16 con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (se requiere `transformers>=4.37.0` para evitar el error `KeyError: 'qwen2'`).
- Latencia y throughput: no disponibles en la informacion proporcionada; la documentacion de Qwen enlaza a su benchmark de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-3B (este repo) | 3,09B | 32.768 | qwen-research | Modelo base, sin post-entrenamiento |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 (hasta 128K declarado en la familia) | qwen-research | Variante ajustada para conversacion y tool calling |
| Llama 3.2-3B | 3,2B aprox. | 128K | Llama 3.2 Community License | Modelo base e instruct disponibles |
| Gemma 2-2B | 2,6B aprox. | 8K | Gemma Terms of Use | Orientado a texto, con variante instruct |

Los datos de Llama 3.2-3B y Gemma 2-2B se ofrecen como referencia de categoria y no proceden de la informacion proporcionada en este repositorio; conviene verificarlos en sus fichas oficiales. No se dispone de comparaciones de rendimiento cuantitativas para este checkpoint.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no responde de forma fiable a formatos de chat y la model card desaconseja su uso conversacional directo.
- Riesgo elevado de alucinacion y de continuaciones incoherentes en tareas de pregunta-respuesta sin post-entrenamiento.
- La licencia `qwen-research` restringe el uso comercial; es imprescindible revisar los terminos completos antes de desplegarlo en produccion.
- Aunque la familia declara 29 idiomas, el tag del repositorio solo marca `en`, por lo que el rendimiento en espanol u otros idiomas no esta garantizado para este checkpoint concreto.
- El contexto efectivo es de 32.768 tokens en el modelo base, inferior al soporte extendido de las variantes instruct de la familia.
- Puede reproducir sesgos presentes en los datos de preentrenamiento; no se documentan en la informacion disponible evaluaciones de sesgo especificas.
- El repositorio es una copia subida por un tercero (`motohack`) con 0 descargas; se recomienda contrastar la integridad de los pesos con el repositorio oficial de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/motohack/Qwen2.5-3B
- Repositorio oficial de Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Benchmark de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv 2407.10671): https://arxiv.org/abs/2407.10671
