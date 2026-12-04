# adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp8

## Resumen

Celerity 504M 8K TPP ablation ad0.2_ild_tpp8 es un checkpoint de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 504 millones de parametros entrenado sobre unos 4.024 millones de tokens (4,02B), lo que corresponde a una relacion nominal de 8 tokens por parametro (TPP). El identificador del repositorio indica que forma parte de un barrido de ablacion sobre la tasa de dropout de atencion, con un valor final de 0,2 y una escala de dropout dependiente de la capa de tipo lineal.

El modelo emplea embeddings posicionales ALiBi y una longitud maxima de secuencia de 8192 tokens. El entrenamiento se realizo sobre CommonPile, con un pool TPP de 103B tokens barajado globalmente y cierta repeticion limitada en Pressbooks. La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion dentro de una ablacion, con cero descargas y sin model card orientada a uso general, por lo que debe evaluarse como material experimental y no como modelo listo para produccion.

No se dispone de informacion sobre licencia, idiomas soportados ni pipeline de Hugging Face. El repositorio ocupa 1,0 GB y requiere cargarse con `trust_remote_code=True` debido a la inclusion de codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con embeddings posicionales ALiBi (familia Celerity) |
| Parametros totales | 504M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 1,0 GB), con codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 504M de parametros con embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE. La longitud maxima de secuencia durante el entrenamiento fue de 8192 tokens. El checkpoint proviene de un experimento de ablacion identificado como `ad0.2_ild_tpp8`, en el que se varia la tasa de dropout de atencion: el valor 0,2 es el extremo final de una programacion de dropout dependiente de la capa con escala lineal, no una probabilidad uniforme. El dropout de atencion se desactiva durante la evaluacion ordinaria con `model.eval()`.

Los detalles de entrenamiento documentados incluyen: 10.234 pasos, 4.024.172.544 tokens, batch global de 48, learning rate pico de 0,15, weight decay de 0,00236, tau_ema de 0,2759 y 2 sistemas CSX. No se aplico dropout residual, stochastic depth ni LayerDrop (todos a 0,0). El dataset fue CommonPile, aumentado con un pool TPP de 103B tokens barajado globalmente, con posible repeticion limitada en Pressbooks. El checkpoint fuente fue `checkpoint_10234.mdl` y la conversion se realizo con el commit `0e3d5d375695293479df9d2a3717f05f71a345b4` sobre el runtime cbcore 2.6.0. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicional.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un transformer decoder de 504M de parametros.
- Contexto de hasta 8192 tokens, adecuado para documentos de longitud media.
- Capacidad multilingue: no disponible en la informacion.
- Soporte de tool calling / function calling: no disponible; no se documenta.
- Soporte de agentes o razonamiento multi-paso: no disponible; no se documenta.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Razonamiento, codigo y matematicas: no se documentan resultados ni capacidades especificas.

## Casos de uso

- Investigacion sobre dropout de atencion: el modelo sirve como punto de comparacion en estudios de ablacion sobre la programacion de dropout dependiente de la capa, ya que documenta el endpoint 0,2 con escala lineal.
- Reproducibilidad de experimentos Cerebras: permite inspeccionar el checkpoint `checkpoint_10234.mdl` convertido, util para validar pipelines de conversion y el runtime cbcore 2.6.0.
- Evaluacion de modelos pequenos con contexto largo: con 504M de parametros y 8192 tokens de ventana, es adecuado para probar tecnicas de eficiencia en hardware modesto.
- Generacion de texto controlada en entornos de laboratorio: util para experimentos de perplexidad y comparacion de variantes de la familia Celerity.
- Prototipado de pipelines de inferencia con `trust_remote_code=True`: sirve para validar la carga de modelos con codigo personalizado antes de escalar a variantes mayores.
- Estudio de ALiBi frente a otras codificaciones posicionales: el modelo permite comparar el comportamiento de ALiBi en un rango de contexto de 8K dentro de un mismo presupuesto de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para los 504M de parametros, mas memoria para activaciones y cache KV; en cuantizacion de 8 bits o 4 bits el peso se reduce a unos 0,5 GB y 0,25 GB respectivamente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM deberia poder ejecutar el modelo en FP16; para contexto completo de 8192 tokens se recomienda al menos 8 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al requerir `trust_remote_code=True` y pesos PyTorch con codigo personalizado, la integracion con vLLM, llama.cpp, Ollama o TGI no esta garantizada; se recomienda usar el codigo del repositorio con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K TPP ablation ad0.2_ild_tpp8 | 504M | 8192 | no disponible | Hugging Face, 0 descargas |
| Celerity (otras variantes de la familia) | no disponible | no disponible | no disponible | no disponible en la informacion |
| Modelos transformer de ~500M comparables (p. ej. variantes pequenas de la familia GPT) | ~500M | variable | variable | no disponible en la informacion |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Checkpoint de investigacion dentro de una ablacion: no esta pensado ni validado para uso en produccion.
- Licencia no especificada: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue.
- Idiomas soportados no documentados: no se garantiza un comportamiento multilingue adecuado.
- Riesgo de alucinacion y sesgos: inherente a modelos de lenguaje de este tamano entrenados sobre CommonPile, sin informacion sobre alineacion (RLHF/DPO) en la model card.
- Requiere `trust_remote_code=True`: implica ejecutar codigo personalizado del repositorio, con el riesgo de seguridad asociado.
- Contexto limitado a 8192 tokens: no apto para documentos mas largos sin tecnicas de troceado.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Posible repeticion limitada de datos en Pressbooks durante el entrenamiento, lo que puede afectar a la calidad y a la evaluacion de contaminacion.
- El dropout de atencion con endpoint 0,2 debe desactivarse explicitamente con `model.eval()` en evaluacion para evitar resultados degradados.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp8
- Repositorio de Cerebras (referencia de la familia Celerity): no disponible en la informacion
- Paper o blog de Celerity: no disponible en la informacion
- Commit del conversor: `0e3d5d375695293479df9d2a3717f05f71a345b4` (no se proporciona URL)
- Dataset CommonPile: no disponible en la informacion
