# adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp4

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity entrenado por Cerebras y convertido posteriormente al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 906 millones de parametros con una longitud de contexto maxima de 8192 tokens, pensado para experimentacion en entrenamiento a gran escala sobre hardware especializado (sistemas CSX de Cerebras). El repositorio corresponde a una ablacion concreta del experimento denominado `ad0.2_ild_tpp4`, centrada en el efecto del dropout de atencion con escalado lineal por capas.

El modelo resuelve, en la practica, la necesidad de reproducir y estudiar recetas de entrenamiento (tokens por parametro, schedules de dropout, weight decay, EMA) sobre un transformer denso de tamano medio. No es un modelo orientado a produccion ni a competicion en benchmarks, sino un artefacto de investigacion que permite analizar como afectan hiperparametros concretos al comportamiento del modelo final. Su relevancia actual es acotada: aporta trazabilidad completa de la provenance del entrenamiento (pasos, tokens, batch, learning rate) para quien quiera auditar o replicar el experimento.

La informacion publica es escasa: no hay model card extendida, no se declaran benchmarks, idiomas ni licencia, y el repositorio no registra descargas ni interacciones. Todo lo que sigue se basa estrictamente en los metadatos y la model card disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Celerity), con position embeddings ALiBi |
| Parametros totales | 906M (segun nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (maximum sequence length durante entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (`pytorch`), con `custom_code`; requiere `trust_remote_code=True` |
| Tamano del repositorio | 1.8 GB |
| Tokens de entrenamiento | 3.625.451.520 (~3,63B) |
| Pasos de entrenamiento | 11.064 |
| Tokens por parametro (nominal) | 4 |
| Batch global | 40 |
| Learning rate pico | 0,15 |
| Weight decay | 0,0015442447743473867 |
| tau_ema | 0,3901938620737132 |
| Dropout de atencion (endpoint) | 0,2 con escalado lineal por capas |
| Dropout residual | 0,0 |
| Stochastic depth | 0,0 |
| LayerDrop | 0,0 |
| Dataset | CommonPile, ampliado con un pool TPP de 103B tokens globalmente mezclado |
| Sistema de entrenamiento | 4 sistemas CSX (Cerebras), runtime cbcore 2.6.0 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Celerity, con embeddings posicionales de tipo ALiBi en lugar de posiciones aprendidas o rotatorias. La longitud maxima de secuencia durante el entrenamiento fue de 8192 tokens. No se aplicaron tecnicas de regularizacion estructural como stochastic depth, LayerDrop ni dropout residual: todas aparecen a 0,0 en la model card. La unica regularizacion destacable es el dropout de atencion, configurado como un schedule lineal dependiente de la capa cuyo endpoint es 0,2; es decir, no es una probabilidad uniforme de dropout, sino el extremo de una rampa a lo largo de las capas.

El entrenamiento se realizo sobre 4 sistemas CSX de Cerebras con el runtime cbcore 2.6.0, durante 11.064 pasos con un batch global de 40 y un learning rate pico de 0,15. En total se procesaron 3.625.451.520 tokens, lo que equivale a un regimen nominal de 4 tokens por parametro para un modelo de ~906M. El dataset combina CommonPile con un pool TPP de 103B tokens globalmente mezclado, con posible repeticion limitada en la porcion de Pressbooks. Se aplico un esquema de EMA con tau_ema de 0,3901938620737132. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion posteriores al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un modelo de lenguaje denso de 906M entrenado sobre corpus generalistas.
- Modelado de secuencias largas de hasta 8192 tokens gracias a ALiBi, que permite extrapolar posicionalmente mejor que esquemas absolutos.
- Capacidad multilingue: no disponible en la informacion proporcionada; el dataset base (CommonPile) es predominantemente ingles.
- Tool calling / function calling: no documentado; no se declara soporte.
- Razonamiento multi-paso y uso como agente: no documentado; el tamano y la receta no sugieren capacidades de agente.
- Modo thinking, vision o audio: no disponible; el modelo es exclusivamente de texto.
- Capacidad de investigacion: permite estudiar el efecto del schedule de dropout de atencion y de la receta TPP sobre el comportamiento final del checkpoint.

## Casos de uso

- Investigacion sobre schedules de dropout: el checkpoint sirve como punto final de una ablacion concreta (`ad0.2_ild_tpp4`), util para comparar contra otras variantes de la misma familia y medir el impacto del dropout de atencion escalado por capas en la calidad final.
- Reproducibilidad de recetas de entrenamiento: al publicarse pasos, tokens, batch, learning rate, weight decay y tau_ema, el modelo permite auditar y replicar el experimento en otros entornos (por ejemplo, con frameworks tipo Megatron o nanotron) y contrastar resultados.
- Estudio de ALiBi en contexto de 8K: util para analizar como se comporta un modelo de ~900M con ALiBi en tareas de recuperacion de informacion en el rango de 4K-8K tokens frente a alternativas con RoPE.
- Baseline academico de tamano medio: sirve como referencia en experimentos que necesitan un modelo de ~1B con contexto largo y receta documentada, sin depender de pesos cerrados.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo pequeno (1.8 GB en pesos), es adecuado para probar pipelines de cuantizacion (GPTQ, AWQ, GGUF) y medir degradacion en tareas estandar.
- Analisis de calidad de datos: permite estudiar el efecto de CommonPile combinado con un pool TPP de 103B tokens, comparando con checkpoints entrenados sobre otras mezclas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8-2,0 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 4-6 GB para contexto corto y 8-12 GB para contexto de 8192 tokens.
- VRAM estimada en cuantizacion de 8 bits: ~1 GB de pesos; en 4 bits, ~0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090) es suficiente para inferencia en FP16 con contexto completo; en 4 bits cabe en GPUs de 4-6 GB.
- GPU de datacenter (A100, H100, L40S) no son necesarias para inferencia; si se usan, el modelo queda muy infrautilizado.
- Opciones de despliegue: dado que el repositorio usa `custom_code` y requiere `trust_remote_code=True`, la integracion con vLLM, TGI o llama.cpp no esta garantizada y requeriria conversion previa a un formato estandar (por ejemplo, exportando a safetensors con una arquitectura compatible y luego a GGUF). Ollama solo seria viable tras esa conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, en una RTX 4090 en FP16 cabria esperar decenas de tokens por segundo, pero no hay mediciones publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` | Checkpoint de ablacion, sin benchmarks |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | Amplia (HF, GGUF, Ollama) | Entrenado sobre 3B tokens, benchmarks publicos |
| SmolLM2 1.7B | 1,7B | 8192 | Apache 2.0 | Amplia | Entrenado sobre billones de tokens, benchmarks publicos |
| Pythia 1B | 1,0B | 2048 | Apache 2.0 | Amplia | Suite de investigacion con checkpoints intermedios |

La comparacion es aproximada: no hay datos de rendimiento del modelo Celerity que permitan situarlo frente a estas alternativas. La diferencia principal es que este checkpoint es un artefacto de investigacion con provenance detallada pero sin evaluacion publica, mientras que los comparables cuentan con benchmarks y ecosistema de despliegue maduro.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible afirmar su calidad relativa frente a otros modelos de tamano similar.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el repositorio antes de cualquier uso en produccion.
- Idiomas no declarados: el dataset base (CommonPile) es mayoritariamente ingles, por lo que el rendimiento en castellano es incierto y probablemente limitado.
- Riesgo de alucinacion: inherente a un modelo de ~900M sin alineacion documentada (no se menciona RLHF ni DPO); la factualidad no esta garantizada.
- Requiere `trust_remote_code=True`: implica ejecutar codigo del autor del repositorio, con el riesgo de seguridad asociado; conviene auditar el codigo antes de cargarlo.
- Formato no estandar: la integracion con servidores de inferencia populares (vLLM, TGI, llama.cpp, Ollama) no esta soportada de forma nativa y requerira conversion.
- Contexto de 8192 tokens entrenado con solo 3,63B tokens: la cobertura efectiva del contexto largo puede ser limitada pese a la ventana nominal.
- Sin informacion sobre sesgos: no se ha publicado analisis de sesgo ni evaluacion de seguridad.
- Checkpoint de ablacion: su proposito es experimental, no esta pensado como modelo de proposito general ni como base para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp4
- Repositorio del autor en Hugging Face (perfil): https://huggingface.co/adpretko
- Cerebras (organizacion que entrena la familia Celerity): https://www.cerebras.ai
- CommonPile (dataset base): https://huggingface.co/datasets/common-pile
- No se han encontrado en la busqueda web papers, blogs, repos ni demos adicionales especificos de este checkpoint.
