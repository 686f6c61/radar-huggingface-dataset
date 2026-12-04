# adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp16

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de 504 millones de parametros con una ventana de contexto de 8192 tokens, orientado a experimentacion sobre recetas de entrenamiento a gran escala. El identificador del repositorio indica que forma parte de una ablacion sobre tokens por parametro (TPP) y sobre la tasa de attention dropout, en concreto el experimento `ad0.8_ild_tpp16`, con un endpoint de dropout de atencion de 0.8 y un escalado lineal por capa.

El modelo se entreno sobre CommonPile, un corpus de 103.000 millones de tokens globalmente mezclado, con un presupuesto nominal de 16 tokens por parametro (aproximadamente 8.050 millones de tokens vistos durante 16.375 pasos). Emplea embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que le permite extrapolar hasta la longitud maxima de 8192 tokens. El checkpoint se distribuye con codigo personalizado (requiere `trust_remote_code=True`) y pesos en formato PyTorch.

Su relevancia es fundamentalmente de investigacion: al ser un checkpoint de ablacion con licencia no declarada, cero descargas y sin pipeline asignado, no esta pensado como modelo de produccion, sino como material para estudiar el efecto de la regularizacion por dropout de atencion y del regimen de tokens por parametro en modelos de escala media entrenados en hardware Cerebras (CSX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi |
| Parametros totales | 504 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos PyTorch nativos; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (dataset CommonPile, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (repo de 1.0 GB, con `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 504 millones de parametros con embeddings posicionales ALiBi, lo que evita parametros posicionales aprendidos y proporciona sesgo de distancia lineal por cabeza de atencion. La configuracion de regularizacion es inusual: el dropout de atencion no es uniforme, sino que sigue un schedule lineal por capa cuyo endpoint es 0.8 (experimento `ad0.8_ild_tpp16`). El resto de regularizadores estan desactivados: residual dropout 0.0, stochastic depth 0.0 y LayerDrop 0.0. La tasa de aprendizaje pico fue de 0.15 con weight decay de 0.002086781579649403 y un tau de EMA de 0.1950969310368566.

El entrenamiento se realizo sobre CommonPile, aumentado con un pool TPP de 103.000 millones de tokens globalmente mezclado (con posible repeticion limitada en la porcion de Pressbooks). Se ejecutaron 16.375 pasos con batch global de 60, acumulando 8.048.640.000 tokens, lo que corresponde a un regimen nominal de 16 tokens por parametro. El entrenamiento se llevo a cabo en 2 sistemas CSX con el runtime cbcore 2.6.0, y el checkpoint resultante (`checkpoint_16375.mdl`) se convirtio al formato de Hugging Face mediante el commit `0e3d5d375695293479df9d2a3717f05f71a345b4`.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma dominante del corpus CommonPile).
- Modelado de lenguaje de contexto largo: ventana de 8192 tokens gracias a ALiBi.
- Razonamiento basico y continuacion de texto condicionada; no se documentan modos de pensamiento ni capacidades de razonamiento extendido.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (vision, audio) ni modo thinking.
- Capacidades multilingues: no disponibles; el corpus de entrenamiento es fundamentalmente angloparlante.

## Casos de uso

- Investigacion sobre regularizacion: el checkpoint permite reproducir y analizar el efecto del schedule de attention dropout con endpoint 0.8 frente a configuraciones uniformes, comparando curvas de validacion con otros checkpoints de la misma familia.
- Estudios de tokens por parametro: al estar etiquetado con TPP nominal 16 y 8.048 millones de tokens vistos, sirve como punto de comparacion en experimentos sobre leyes de escala y regimenes de repeticion de datos.
- Evaluacion de embeddings ALiBi en contextos de 8K: util para medir degradacion de perplejidad a distintas longitudes de secuencia y comparar con alternativas RoPE.
- Baseline en pipelines de investigacion: modelo pequeno (504M) que cabe en una sola GPU y permite iterar rapidamente en experimentos de fine-tuning o destilacion antes de escalar a modelos mayores.
- Generacion de texto de dominio general en ingles para pruebas de infraestructura: sirve para validar serving con `trust_remote_code=True`, medir throughput y comprobar la integracion del codigo personalizado en entornos de evaluacion.
- Analisis de sesgos y comportamiento de modelos entrenados en Cerebras: permite estudiar como el hardware y el runtime (cbcore 2.6.0) influyen en las caracteristicas del checkpoint final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2 GB solo para pesos (504M × 4 bytes), mas overhead de activaciones y cache KV para 8192 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1 GB para pesos; el repo ocupa 1.0 GB, consistente con pesos en precision reducida.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en precision reducida; para entrenamiento o fine-tuning se recomienda A100 o H100 por memoria y ancho de banda.
- Cabe holgadamente en GPU consumer; el cuello de botella sera la longitud de contexto (cache KV para 8K tokens) mas que el tamano de los pesos.
- Opciones de despliegue: al requerir `trust_remote_code=True` y pesos PyTorch con codigo personalizado, la integracion con vLLM, llama.cpp, Ollama o TGI no esta garantizada y requeriria conversion previa a safetensors/GGUF. La via directa es PyTorch con `transformers` y `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | 504M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Hugging Face, transformers nativo |
| GPT-2 medium | 355M | 1024 | MIT | Hugging Face, transformers nativo |
| OPT-350M | 350M | 2048 | OPT-175B license | Hugging Face, transformers nativo |

Frente a estas alternativas, la ventaja principal de Celerity 504M es su contexto de 8192 tokens con ALiBi, muy superior al de Pythia, GPT-2 u OPT en el mismo rango de parametros. Como contrapartida, carece de licencia declarada, de benchmarks publicados y de integracion nativa en `transformers`, lo que lo hace menos adecuado para produccion que cualquiera de los tres comparables.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe tratarse como material de investigacion hasta que el autor aclare los terminos.
- Es un checkpoint de ablacion, no un modelo final pulido; su calidad puede ser inferior a la de modelos del mismo tamano con recetas estandar.
- Riesgo de alucinacion inherente a un modelo de 504M entrenado con 16 tokens por parametro; la fiabilidad factua sera limitada.
- Idiomas: el corpus CommonPile es predominantemente ingles; el rendimiento en castellano no esta documentado y probablemente sea pobre.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo.
- El dropout de atencion con endpoint 0.8 es una eleccion experimental; el autor advierte que no es una probabilidad uniforme sino el extremo de un schedule lineal por capa, y que debe desactivarse con `model.eval()`.
- Sin benchmarks publicados ni descargas: no hay evidencia externa de rendimiento ni validacion por parte de la comunidad.
- Posible repeticion limitada de datos en la porcion de Pressbooks del corpus, lo que puede afectar a la memorizacion y a la calidad en dominios concretos.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp16
