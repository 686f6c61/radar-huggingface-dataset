# muzerai/Kanana-2-o-1.3B-ARB

## Resumen

Kanana-2-o-1.3B-ARB es una publicacion experimental de muzerai que aplica una intervencion de inferencia sin entrenamiento (training-free) sobre el modelo base kakaocorp/kanana-2-o-1.3b, un modelo multimodal de audio y texto en coreano de 1.3B parametros. La tecnica, denominada Audio Residual Bridge (ARB), extrae las representaciones de los tokens de audio en la salida de la cuarta capa del transformer y las reinyecta, escaladas por un factor alpha de 0.03, en la entrada de la capa 28. No se modifican pesos ni se realiza ningun tipo de entrenamiento adicional.

El proyecto es una prueba de concepto (PoC) independiente de Kakao que busca evaluar si ampliar el camino de informacion interna entre capas mejora la respuesta a preguntas habladas. Sobre 270 WAV sinteticos en coreano (190 preguntas unicas), el numero de respuestas correctas paso de 120 en el modelo base a 123 con ARB, sin que ningun caso correcto pasara a incorrecto. El autor advierte explicitamente de que estos resultados no son estadisticamente significativos ni generalizan a voz humana real.

El repositorio no contiene un checkpoint entrenado: incluye codigo de runtime (un hook de inferencia), configuracion y demos seleccionadas. Es relevante como ejemplo de investigacion reproducible sobre interpretabilidad y rutas residuales en modelos de audio-lenguaje, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (audio + texto), 32 capas con patron Sliding Attention x3 y Full Attention x1 |
| Parametros totales | 1.3B (modelo base Kanana-2-o-1.3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluacion en BF16; requiere FP32 para el calculo de la inyeccion) |
| Idiomas soportados | coreano (ko) |
| Licencia | kanana-open-license (licencia de Kakao, enlazada en la model card) |
| Formato de pesos | no disponible (el repo no contiene checkpoint; se apoya en el modelo base de Kakao) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 32 capas que alterna tres capas de Sliding Attention seguidas de una de Full Attention. La intervencion ARB actua sobre los tokens de audio: almacena las representaciones de la salida completa de la capa 4 (incluyendo atencion, FFN y conexion residual) y las suma a la entrada de la capa 28 antes de la RMSNorm. La magnitud de la inyeccion se normaliza respecto a la norma L2 del estado oculto actual, con alpha = 0.03 y epsilon = 1e-6, y el calculo se hace en FP32 antes de volver al dtype del modelo (BF16 en evaluacion). La inyeccion se omite si alpha es 0, si no hay tokens de audio o si el resultado contiene NaN o Inf.

No hay entrenamiento, RLHF, DPO ni ajuste fino: los pesos del modelo base se mantienen intactos. El proyecto se describe como inference-only y experimental. La implementacion actual aplica el hook en prefill con batch size 1 y lo omite en decode; el autor indica que chunked prefill, streaming y concurrencia requieren validacion adicional.

## Capacidades

- Respuesta a preguntas habladas (spoken question answering) en coreano.
- Procesamiento de audio de 16 kHz mono PCM16.
- Generacion de texto en coreano a partir de entrada de audio.
- Transcripcion de audio y respuesta a preguntas como tareas separadas.
- Razonamiento de un solo paso (evaluacion con modo no_think y maximo 32 tokens).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: solo coreano segun la model card.
- Capacidades de vision o audio generativo: no disponible.

## Casos de uso

- Investigacion en interpretabilidad de modelos de audio-lenguaje: el hook ARB permite estudiar como fluye la informacion de audio entre capas sin reentrenar, comparando el modelo base con la version intervenida en el mismo hardware.
- Experimentos de rutas residuales en transformers: el codigo de audio_residual_bridge.py sirve como plantilla para inyectar representaciones de una capa en otra y medir el efecto en tareas concretas.
- Evaluacion comparativa de PoCs: el repositorio incluye resultados completos (predictions.jsonl, summary.json, config.json) y un manifiesto con SHA-256, lo que facilita reproducir y auditar el experimento.
- Prototipado de asistentes de voz en coreano: sobre el modelo base, se puede usar para responder preguntas cortas sobre audio sintetico en entornos de desarrollo con MPS o GPU NVIDIA.
- Docencia y formacion: ejemplo practico de intervencion en runtime con hook, calculo en FP32 y control de estabilidad numerica (NaN/Inf) para cursos de arquitecturas transformer.
- Base para futuras lineas de investigacion: el autor plantea validar con voz humana real y preguntas independientes, por lo que el repo sirve como punto de partida para replicar el protocolo.

## Benchmarks y rendimiento

Evaluacion del autor sobre 270 WAV sinteticos en coreano (190 preguntas unicas), con macOS `say` (voces Yuna y Sandy), 16 kHz mono PCM16, MPS, BF16, seed 42, greedy, modo no_think y maximo 32 tokens. Base y ARB se ejecutaron alternando el orden por item.

| Split | Uso / voz | WAV | Base correctas | ARB correctas |
|---|---|---:|---:|---:|
| smoke | Comprobacion / Yuna | 10 | 4 | 4 |
| dev | Exploracion de configuracion / Yuna | 100 | 58 | 59 |
| holdout | Evaluacion tras seleccion / Sandy | 40 | 0 | 0 |
| holdout_yuna | Control de voz, mismas preguntas / Yuna | 40 | 30 | 31 |
| v2_holdout | Preguntas nuevas / Yuna | 40 | 24 | 24 |
| v2_holdout | Mismas preguntas nuevas / Sandy | 40 | 4 | 5 |
| Total | | 270 | 120 | 123 |

| Metrica global | Base | ARB | Diferencia |
|---|---:|---:|---:|
| Respuestas correctas | 120 | 123 | +3 |
| Exactitud | 44.44% | 45.56% | +1.11 pp |
| Casos correctos que pasan a incorrectos | - | - | 0 |

El autor advierte de que el conjunto incluye datos de desarrollo y preguntas ya analizadas, que las voces sinteticas del mismo texto no son items independientes y que no se ha demostrado significancia estadistica ni generalizacion a voz humana. En el caso `12 -> 17`, el cambio se atribuye a una variacion numerica pequena en la puntuacion de candidatos (empate a 9.4375 en BF16 en Base, ventaja de 0.0625 para el candidato correcto en ARB), no a una mejora de comprension del audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.3B parametros en BF16 el peso ronda los 2.6 GB, mas overhead de activaciones y del modelo de audio.
- GPU recomendadas: no disponibles en la informacion; el autor ejecuto la evaluacion en Apple Silicon con MPS y menciona NVIDIA GPU como alternativa en las instrucciones.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1.3B, aunque no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: el repositorio proporciona `demo.py` y un hook de runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El autor indica que `AutoModel.from_pretrained()` no activa ARB por si solo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-2-o-1.3B-ARB | 1.3B | no disponible | Hook de inferencia sobre Kanana, sin entrenamiento | kanana-open-license | Repo experimental con codigo y demos |
| kakaocorp/kanana-2-o-1.3b | 1.3B | no disponible | Modelo base multimodal de audio y texto en coreano | kanana-open-license | Hugging Face (revision fijada) |
| Otros modelos de audio-lenguaje de ~1.3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Resultados no estadisticamente significativos: +3 aciertos sobre 270 WAV, con datos de desarrollo incluidos y voces sinteticas, no voz humana real.
- El repositorio no contiene un checkpoint entrenado; es codigo de runtime y demos. No funciona con `AutoModel.from_pretrained()` sin el hook de `demo.py`.
- Solo coreano; sin soporte multilingue documentado.
- La inyeccion ARB requiere prefill con batch size 1; chunked prefill, streaming y concurrencia no estan validados.
- El calculo de la inyeccion se hace en FP32, lo que puede afectar al rendimiento y a la precision respecto a BF16.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Licencia kanana-open-license: es necesario revisar sus terminos antes de cualquier uso comercial; el autor no detalla restricciones concretas.
- Proyecto independiente de Kakao; no cuenta con respaldo oficial del desarrollador del modelo base.
- El propio autor senala que la mejora observada podria deberse a cambios numericos pequenos en la puntuacion de candidatos y no a una mejor comprension del audio.

## Enlaces

- Hugging Face: https://huggingface.co/muzerai/Kanana-2-o-1.3B-ARB
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revision fijada del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/blob/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Licencia: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/blob/5112669c1f031c13c2e648c23fdaaa6e33ad88e3/LICENSE
- Configuracion del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/blob/5112669c1f031c13c2e648c23fdaaa6e33ad88e3/config.json
