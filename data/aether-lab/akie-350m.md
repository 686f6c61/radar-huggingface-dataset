# AETHER-LAB/akie-350m

## Resumen

AKIE 350M es un modelo de lenguaje de 366,8 millones de parametros entrenado desde cero por AETHER-LAB (proyecto vinculado a Fluqxo) con arquitectura, tokenizer y embeddings propios. Se trata de un checkpoint de preentrenamiento puro (paso 63.989) sobre un corpus de aproximadamente 6.000 millones de tokens, mayoritariamente portugues de Brasil y codigo, con una ventana de contexto de 4.096 tokens. El modelo se presenta bajo la categoria ePLM (Evolutionary Personal LLM), una filosofia de desarrollo incremental orientada a modelos pequenos y asequibles en lugar de competir en escala con grandes laboratorios.

Su relevancia actual es limitada pero concreta: es un ejemplo reproducible de preentrenamiento completo de un transformer de tipo Llama a escala 350M en un idioma distinto del ingles, con detalles de arquitectura (RMSNorm, SwiGLU, RoPE, 26 capas, hidden=1024, 16 cabezas, embeddings compartidas) y una perdida de validacion final de 1,6064 sobre un conjunto held-out fijo. No obstante, al no incluir SFT, no sigue instrucciones de forma fiable y no debe tratarse como un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (RMSNorm, SwiGLU, RoPE, embeddings compartidas) |
| Parametros totales | 366.795.776 (~350M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (principalmente portugues de Brasil) y codigo |
| Licencia | unknown (no especificada) |
| Formato de pesos | safetensors |
| Capas | 26 |
| Dimension oculta | 1024 |
| Cabezas de atencion | 16 |
| Tamano del repositorio | 2,9 GB |
| Tokens de entrenamiento | ~6.000 millones |
| Epocas de preentrenamiento | 1 |
| Perdida de validacion final | 1,6064 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de estilo Llama con normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y pesos de embedding compartidos entre entrada y salida. Consta de 26 capas con dimension oculta de 1024 y 16 cabezas de atencion, lo que da lugar a los 366,8 millones de parametros totales.

El preentrenamiento se realizo durante una unica epoca completa sobre un corpus de aproximadamente 6.000 millones de tokens organizado en cuatro ejes: codigo, razonamiento, instrucciones y dialogo mas conocimiento factual, todo en portugues de Brasil y codigo. El entrenamiento se ejecuto en 63.989 pasos y finalizo con una perdida de validacion de 1,6064 sobre un conjunto held-out fijo nunca visto durante el entrenamiento. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion; la model card indica explicitamente que el checkpoint publicado es de preentrenamiento puro, sin SFT.

## Capacidades

- Generacion y continuacion de texto en portugues de Brasil.
- Generacion de codigo, dado el peso del eje de codigo en el corpus.
- Capacidad base de razonamiento y dialogo, aunque sin ajuste de instrucciones.
- No sigue instrucciones de forma fiable: el autor advierte que no debe tratarse como asistente.
- No dispone de tool calling ni function calling entrenados.
- No dispone de comportamiento de agente ni razonamiento multi-paso verificado.
- El autor menciona que pilotos exploratorios de SFT muestran senal de que capacidades como etiquetas think, cambio de idioma y uso de resultados de herramientas responden a SFT ligero, pero esto corresponde al objetivo del proyecto, no al checkpoint publicado.
- Sin capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre preentrenamiento en portugues: el modelo sirve como punto de partida reproducible para estudiar el comportamiento de transformers de escala 350M entrenados con corpus en portugues de Brasil, con metricas de validacion documentadas (loss 1,6064).
- Fine-tuning supervisado (SFT) experimental: es el uso previsto por el autor, que indica que un SFT ligero sobre este checkpoint puede desbloquear seguimiento de instrucciones y razonamiento con etiquetas think.
- Generacion de texto y completado en portugues: aplicable en tareas de continuacion de texto donde no se requiera seguir instrucciones, como generacion de borradores o experimentos de perplexidad.
- Base para modelos personalizados de dominio: al ser pequeno (350M) y entrenado desde cero, puede adaptarse con datos propios en portugues para nichos concretos sin los costes de un modelo grande.
- Comparativa academica de tokenizers y embeddings propios: el modelo usa tokenizer y embeddings propios, lo que permite evaluar su impacto frente a tokenizers estandar en corpus portugueses.
- Prototipado de pipelines de generacion en entornos con recursos limitados: sus 366,8 millones de parametros permiten inferencia en GPU de consumo, util para pruebas de concepto de despliegue (vLLM, llama.cpp) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de validacion final de 1,6064 sobre un conjunto held-out fijo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,5 GB para pesos (366,8M parametros) mas memoria para KV cache y activaciones, en torno a 2-3 GB en total con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB; en 4 bits, en torno a 0,5-0,7 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, y tambien en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU de consumo y en CPU con cuantizacion (no se documentan conversiones GGUF en el repositorio, solo safetensors).
- Opciones de despliegue: al estar en formato safetensors con arquitectura estilo Llama, es compatible con vLLM, TGI y llama.cpp (previa conversion a GGUF); Ollama tambien seria viable tras conversion. No se documentan configuraciones de despliegue en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AKIE 350M | 366,8M | 4.096 | Portugues, codigo | unknown | Hugging Face (46 descargas) |
| SmolLM2-360M | ~360M | 8.192 | Ingles principalmente | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | ~500M | 32.768 | Multilingue | Apache 2.0 | Hugging Face |
| Gemma 3 270M | ~270M | no disponible | Multilingue | Gemma Terms | Hugging Face |

AKIE 350M se diferencia de estas alternativas por estar entrenado desde cero especificamente en portugues de Brasil, con tokenizer y embeddings propios, mientras que los modelos comparables son multilingues o centrados en ingles y cuentan con SFT y alineacion. En contrapartida, AKIE 350M carece de SFT, tiene una licencia sin especificar y un contexto menor (4.096 frente a 8.192-32.768 en los comparables). No hay benchmarks publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- Checkpoint de preentrenamiento puro sin SFT: no sigue instrucciones de forma fiable, no tiene comportamiento de dialogo pulido y no debe usarse como asistente en produccion.
- Licencia "unknown": no se especifican terminos de uso comercial, por lo que su uso en productos comerciales es juridicamente incierto.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre corpus en portugues de Brasil, puede reflejar sesgos del corpus.
- Riesgo de alucinacion: alto, dado que no hay alineacion ni verificacion de hechos entrenada; el objetivo declarado del proyecto es precisamente mitigar esto en fases posteriores.
- Limitacion de idioma: entrenado casi exclusivamente en portugues de Brasil y codigo; el rendimiento en otros idiomas no esta documentado.
- Contexto limitado a 4.096 tokens, inferior a modelos comparables de tamano similar.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) en el repositorio.
- Capacidades de agente, tool calling y razonamiento multi-paso no verificadas en este checkpoint.
- Repositorio con muy poca traccion (46 descargas, 0 likes) y documentacion centrada en la filosofia del proyecto mas que en evaluaciones objetivas.

## Enlaces

- Hugging Face: https://huggingface.co/AETHER-LAB/akie-350m
- Pagina de investigacion de Fluqxo (AKIE): https://fluqxo.com.br/research#akie
