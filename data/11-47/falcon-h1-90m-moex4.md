# 11-47/Falcon.H1.90M.MoEx4

## Resumen

Falcon.H1.90M.MoEx4 es un modelo experimental publicado por el usuario 11-47 en Hugging Face. Se trata de un "dense mixture of experts" construido a partir de cinco modelos Falcon-H1-Tiny de 90M de TII (Base, Instruct, Coder, Tool-Calling y R-90m). No es un MoE en el sentido convencional: los cuatro expertos se activan en cada token, con un router sin entrenar e inicializado a cero que asigna un 25% de peso a cada uno, de modo que el modelo es en la practica una mezcla densa de pesos.

El modelo es relevante como experimento de fusion de modelos (model merging) sobre la familia Falcon-H1, que combina atencion transformer con capas de estado (Mamba). Al empaquetar cuatro especializaciones en un unico checkpoint, el autor busca unificar capacidades de instruccion, codigo, tool calling y razonamiento en un solo artefacto. El recuento real de parametros en safetensors es de 522.766.272, muy por encima de los 90M nominales de cada experto, como corresponde a una union de cuatro redes.

Se trata de un artefacto sin descargas ni likes en el momento de la consulta, con licencia Falcon-LLM (no estandar de codigo abierto) y sin datos publicados de evaluacion. Su utilidad practica es limitada hasta que el router se entrene; el propio autor advierte que la ponderacion es uniforme y que la generacion no usa cache KV/Mamba, recomputando la secuencia en cada paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla densa de expertos sobre Falcon-H1 (transformer hibrido con capas Mamba), router sin entrenar |
| Parametros totales | 522.766.272 (safetensors) |
| Parametros activos | Los cuatro expertos se activan en cada token (mezcla densa, no dispersa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Falcon-LLM License (other) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.0 GB |
| Requiere codigo remoto | Si (`trust_remote_code=True`) |
| Version de transformers | 4.57.3 (segun el autor) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Falcon-H1-Tiny de TII, una familia hibrida que intercala atencion transformer con capas de estado del tipo Mamba. Sobre esa base, el autor construye una mezcla densa de cuatro expertos: Falcon-H1-Tiny-90M-Instruct, Falcon-H1-Tiny-Coder-90M, Falcon-H1-Tiny-Tool-Calling-90M y Falcon-H1-Tiny-R-90m (razonamiento). El backbone del router es Falcon-H1-Tiny-90M-Base.

El router esta inicializado a cero y, por tanto, sin entrenar: asigna un 25% de peso a cada experto hasta que se entrene. No hay informacion sobre el proceso de fusion (metodo de merging, calibracion, datos) ni sobre entrenamiento posterior, RLHF o DPO. La model card solo indica que la generacion recomputa la secuencia en cada paso al no disponer de cache KV/Mamba, lo que implica un coste computacional notablemente mayor que un modelo denso equivalente.

## Capacidades

- Generacion de texto conversacional, heredada del experto Instruct.
- Generacion de codigo, heredada del experto Coder.
- Tool calling / function calling, heredado del experto Tool-Calling.
- Razonamiento multi-paso, heredado del experto R-90m.
- Capacidades multilingues: no disponibles como dato declarado.
- Modo de razonamiento explicito: no confirmado en la informacion disponible.
- Vision y audio: no disponibles.
- Al ser una mezcla densa sin router entrenado, las capacidades de cada experto se combinan de forma uniforme, sin seleccion dinamica.

## Casos de uso

- Prototipado de investigacion sobre model merging: sirve para estudiar como se comporta una mezcla densa de cuatro especializaciones de una misma familia antes de entrenar el router.
- Experimentos academicos de routing: al tener el router a cero, es un punto de partida controlado para comparar estrategias de entrenamiento del router frente a la mezcla uniforme.
- Evaluacion comparativa de especializaciones: permite medir en un unico checkpoint el rendimiento agregado de Instruct, Coder, Tool-Calling y Razonamiento sobre los mismos prompts.
- Banco de pruebas de tool calling: util para validar pipelines de function calling en entornos de desarrollo, aunque sin garantias de produccion.
- Generacion de codigo en entornos de laboratorio: adecuado para pruebas de integracion en CI/CD donde se quiera un unico modelo pequeno que cubra codigo y conversacion, no para produccion.
- Docencia y demostraciones: su tamano (1.0 GB en safetensors) permite desplegarlo en entornos con recursos limitados para ilustrar arquitecturas hibridas y mezclas de expertos.
- No se recomienda para atencion al cliente, agentes en produccion ni tareas que requieran baja latencia, dado que no hay cache y se recomputa la secuencia en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32, ~2.1 GB de pesos): en torno a 3-4 GB contando activaciones y overhead, estimacion orientativa no publicada por el autor.
- VRAM estimada en fp16/bf16 (~1.0 GB de pesos): en torno a 2 GB, estimacion orientativa.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB (RTX 3060, RTX 4060, RTX 4090) deberia poder cargar el modelo; A100/H100 no son necesarias por tamano.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de tarjetas con 8 GB o mas, aunque no hay datos oficiales.
- Opciones de despliegue: transformers con `trust_remote_code=True` y transformers 4.57.3. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI; al requerir codigo remoto y una version concreta, el soporte en otros runners es dudoso.
- Latencia y throughput: no disponibles. La ausencia de cache KV/Mamba implica recomputar la secuencia completa en cada token generado, lo que degrada la latencia de forma cuadratica con la longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Falcon.H1.90M.MoEx4 (11-47) | 522,8M (mezcla densa de 4 expertos) | no disponible | Falcon-LLM | Hugging Face, 0 descargas |
| Falcon-H1-Tiny-90M-Instruct (TII) | ~90M | no disponible | Falcon-LLM | Hugging Face, oficial |
| Falcon-H1-Tiny-Coder-90M (TII) | ~90M | no disponible | Falcon-LLM | Hugging Face, oficial |
| Falcon-H1-Tiny-Tool-Calling-90M (TII) | ~90M | no disponible | Falcon-LLM | Hugging Face, oficial |

La comparativa se limita a los modelos base de los que deriva, ya que no se dispone de datos de rendimiento del modelo fusionado ni de alternativas de terceros con la misma configuracion.

## Limitaciones y advertencias

- Router sin entrenar: la ponderacion es uniforme (25% por experto), por lo que no hay seleccion dinamica ni especializacion efectiva.
- Sin cache KV/Mamba: la generacion recomputa la secuencia en cada paso, con latencia alta y coste creciente con la longitud.
- Sin datos de benchmarks, idiomas ni contexto: imposible evaluar calidad o idoneidad para produccion.
- Licencia Falcon-LLM: no es una licencia de codigo abierto estandar; revisar los terminos de TII antes de cualquier uso comercial.
- Requiere `trust_remote_code=True` y una version concreta de transformers (4.57.3), lo que anade riesgo de seguridad y de compatibilidad.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados; al ser una mezcla de modelos pequenos, es previsible un rendimiento limitado en tareas complejas.
- Artefacto experimental con 0 descargas y 0 likes: no hay evidencia de uso en la comunidad ni mantenimiento.
- Idiomas soportados no declarados: no asumir cobertura multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/11-47/Falcon.H1.90M.MoEx4
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Base
- Experto instruct: https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Instruct
- Experto coder: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Coder-90M
- Experto tool calling: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Tool-Calling-90M
- Experto razonamiento: https://huggingface.co/tiiuae/Falcon-H1-Tiny-R-90m
- Licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
