# 11-47/WIUAI-GPT-75M

## Resumen

WIUAI-GPT-75M es un modelo de lenguaje de tipo decoder-only desarrollado por 11-47 (WithinUsAI) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer pequeno, de 75,9 millones de parametros, entrenado desde cero (from-scratch) con inicializacion completamente aleatoria (semilla 1147), sin destilacion ni pesos preentrenados de ningun profesor. Su interes no reside en el rendimiento bruto, sino en su valor como banco de pruebas reproducible de una arquitectura moderna a escala reducida.

La arquitectura incorpora los componentes habituales de los transformers actuales: Grouped Query Attention (GQA), embeddings posicionales rotatorios (RoPE), RMSNorm, activacion SwiGLU y embeddings atados (tied embeddings). Utiliza el tokenizador oficial de `openai/gpt-oss-20b`, con un vocabulario de 200.019 tokens, lo que lo hace compatible con un ecosistema de tokenizacion ya extendido.

Es relevante ahora por su caracter didactico y de investigacion: permite estudiar el comportamiento de un modelo entrenado integramente desde cero, con trazabilidad completa de la inicializacion y la arquitectura, sin las complejidades de un modelo de gran escala. No obstante, al no haber pasado por un preentrenamiento masivo ni por fases de alineacion (RLHF/DPO), sus capacidades practicas son muy limitadas y debe tratarse como una pieza de experimentacion, no como un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE, RMSNorm, SwiGLU y tied embeddings |
| Parametros totales | 75.911.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 75,9 millones de parametros. Emplea Grouped Query Attention (GQA) para reducir el coste de atencion, RoPE para codificar posiciones de forma relativa, RMSNorm como normalizacion, SwiGLU como funcion de activacion en la capa feed-forward y embeddings atados entre la entrada y la salida. La inicializacion es completamente aleatoria con semilla 1147, y no se utilizo ningun profesor ni pesos preentrenados, por lo que el modelo se entreno integramente desde cero.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. El tokenizador es el oficial de `openai/gpt-oss-20b`, con un vocabulario de 200.019 tokens, lo que implica una capa de embeddings de gran tamano relativo al numero de parametros del modelo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, condicionada por el entrenamiento desde cero y sin alineacion.
- Razonamiento basico y continuacion de texto, limitado por el tamano y la ausencia de preentrenamiento masivo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre entrenamiento desde cero: sirve para estudiar como converge un transformer pequeno con inicializacion aleatoria y arquitectura moderna, comparando curvas de perdida y estabilidad.
- Banco de pruebas de tokenizacion: al usar el tokenizador de `openai/gpt-oss-20b`, permite validar pipelines de tokenizacion y embeddings a gran vocabulario en un modelo de bajo coste.
- Educacion y docencia: adecuado para explicar GQA, RoPE, RMSNorm y SwiGLU en un modelo que cabe en una sola GPU de consumo.
- Experimentos de ablacion: su tamano reducido permite entrenar variantes y medir el impacto de cambios arquitectonicos con recursos limitados.
- Pruebas de integracion con `transformers`: util para validar flujos de carga, generacion y serializacion en safetensors antes de escalar a modelos mayores.
- Prototipado de interfaces conversacionales: puede emplearse como marcador de posicion en demos y entornos de desarrollo donde no se requiere calidad de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,3 GB de pesos; en fp16, alrededor de 0,15 GB. El repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, e incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` (libreria declarada), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta su disponibilidad.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WIUAI-GPT-75M | 75,9 M | no disponible | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |
| Pythia-70M | 70 M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para WIUAI-GPT-75M. Frente a GPT-2 small o Pythia-70M, la diferencia clave es que estos ultimos si cuentan con preentrenamiento a gran escala y benchmarks publicos, mientras que WIUAI-GPT-75M se entreno desde cero sin documentar volumen de datos ni resultados.

## Limitaciones y advertencias

- Al entrenarse desde cero sin preentrenamiento masivo, la calidad de generacion sera muy inferior a la de modelos preentrenados de tamano similar.
- Riesgo elevado de alucinacion y de texto incoherente, especialmente en tareas de razonamiento o conocimiento factual.
- Sesgos conocidos: no documentados; al derivarse de un entrenamiento sin alineacion, pueden aparecer sesgos del corpus no especificado.
- Limitacion de idioma: solo se declara ingles.
- Longitud de contexto no documentada, lo que impide garantizar conversaciones multi-turno largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de garantias y de calidad de produccion desaconseja su uso en entornos reales sin validacion exhaustiva.
- Caveat para produccion: no dispone de soporte de tool calling, agentes ni alineacion, por lo que no es adecuado como asistente desplegado.

## Enlaces

- Hugging Face: https://huggingface.co/11-47/WIUAI-GPT-75M
- Tokenizador de referencia: https://huggingface.co/openai/gpt-oss-20b
