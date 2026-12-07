# adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp2

## Resumen

Celerity 906M 8K es un checkpoint de lenguaje de 906 millones de parametros entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko. Se trata de una ablacion concreta dentro de una familia de experimentos denominada TPP (tokens per parameter), en este caso con un ratio nominal de 2 tokens por parametro y un endpoint de attention dropout de 0. La variante `ad0_ild_tpp2` forma parte de un barrido sistematico sobre tecnicas de entrenamiento, no de un modelo pensado para produccion.

El modelo emplea una arquitectura transformer con embeddings posicionales ALiBi, una longitud maxima de secuencia de 8192 tokens y un total de 1.812.725.760 tokens de entrenamiento distribuidos en 6915 pasos con un batch global de 32. El dataset base es CommonPile, aumentado con un pool TPP de 103B tokens globalmente barajado.

Su relevancia es fundamentalmente metodologica: permite estudiar el efecto del attention dropout y del regimen de tokens por parametro sobre el comportamiento de un modelo pequeno. No dispone de model card orientada a uso, no declara licencia ni idiomas, y su repo (1.8 GB) contiene pesos en formato PyTorch con codigo personalizado que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi |
| Parametros totales | 906M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que permite extrapolar a secuencias de hasta 8192 tokens. La configuracion de regularizacion es minimalista: residual dropout 0.0, stochastic depth 0.0 y LayerDrop 0.0. El attention dropout se define mediante un schedule lineal dependiente de la capa cuyo endpoint es 0 en esta ablacion, es decir, sin dropout de atencion efectivo.

El entrenamiento se realizo sobre 4 sistemas CSX de Cerebras con el runtime cbcore 2.6.0, un batch global de 32, learning rate pico de 0.15, weight decay de 0.001747 y tau_ema de 0.5518. Se completaron 6915 pasos que suman 1.812.725.760 tokens, lo que arroja un ratio de aproximadamente 2 tokens por parametro (TPP nominal 2). El dataset es CommonPile aumentado con un pool TPP de 103B tokens globalmente barajado, con posible repeticion limitada para Pressbooks. No se documenta RLHF, DPO ni fases de alineamiento posteriores.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada por el entrenamiento sobre CommonPile.
- Manejo de contexto de hasta 8192 tokens gracias a ALiBi.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no declaradas; el dataset base (CommonPile) es predominantemente ingles.
- No se documenta modo thinking, vision ni audio.
- Al ser un checkpoint de ablacion, no se garantiza un comportamiento alineado ni instrucciones seguidas.

## Casos de uso

- Investigacion sobre escalado de tokens por parametro: permite comparar curvas de perdida frente a otras variantes TPP del mismo barrido para estudiar el regimen compute-optimal en modelos de ~1B.
- Estudio de schedules de attention dropout: al ser una ablacion con endpoint 0, sirve como baseline frente a variantes con dropout no nulo y permite aislar su efecto en tareas de lenguaje.
- Experimentos de extrapolacion posicional con ALiBi: util para validar el comportamiento en secuencias largas (hasta 8192 tokens) frente a arquitecturas con RoPE.
- Fine-tuning academico sobre dominios especificos: su tamano (906M) permite ajustarlo en una sola GPU de 24-48 GB con precision completa o mixta, util para prototipos de investigacion.
- Evaluacion de tecnicas de entrenamiento en hardware Cerebras: referencia reproducible de un run concreto (6915 pasos, 4 CSX) para comparar configuraciones.
- Benchmarking de pipelines de conversion de checkpoints `.mdl` a formato Hugging Face: el commit de conversion documentado permite auditar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1.8 GB para pesos, mas overhead de activaciones y KV cache; en la practica 3-4 GB para contexto corto.
- VRAM estimada en int8: alrededor de 1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en precision reducida.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 8 GB o mas.
- Opciones de despliegue: al requerir `trust_remote_code=True` y pesos PyTorch con codigo personalizado, la integracion directa con vLLM, llama.cpp u Ollama no esta garantizada; se recomienda cargar con `transformers` y `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este) | 906M | 8192 | no disponible | Hugging Face, custom_code |
| Cerebras-GPT 1.3B | 1.3B | 2048 | Apache 2.0 (segun publicacion original) | Hugging Face |
| Pythia 1B | 1B | 2048 | Apache 2.0 | Hugging Face |
| OPT-1.3B | 1.3B | 2048 | OPT-175B license | Hugging Face |

La comparativa es orientativa: Celerity 906M se distingue por su contexto de 8192 tokens y ALiBi, pero carece de licencia declarada y de evaluaciones publicadas, lo que limita su uso fuera de investigacion.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede asumir permiso de uso comercial.
- Sin model card orientada a uso: no hay garantias de alineamiento, formato de instrucciones ni seguridad.
- Riesgo elevado de alucinacion y de generar contenido sesgado, dado el entrenamiento exclusivo sobre CommonPile sin RLHF.
- Idiomas no declarados; el soporte multilingue es incierto y probablemente limitado al ingles.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de desplegar.
- Es un checkpoint de ablacion, no un modelo final; su calidad puede ser inferior a la de modelos de tamano similar entrenados con mas tokens.
- El dataset admite repeticion limitada para Pressbooks, lo que puede introducir sesgos de dominio.
- No se documentan evaluaciones de seguridad ni de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp2
