# Ineeoluwa/scenetrace-router-135m

## Resumen

SceneTrace-router-135m es un adaptador LoRA de rango 8 entrenado sobre SmolLM2-135M-Instruct para una tarea muy concreta: el enrutamiento restringido de herramientas dentro de un espacio de trabajo de vídeo. No es un modelo de propósito general ni un VLM: es un policy head que, dada una petición en inglés, debe seleccionar una de cinco rutas fijas (`search`, `library`, `count`, `export`, `inspect`) mediante la comparación de log-probabilidades normalizadas por longitud de cinco completions predefinidas.

El modelo lo publica el usuario Ineeoluwa como parte del proyecto SceneTrace, una aplicación de espacio de trabajo de vídeo cuya recuperación visual delega en un modelo CLIP congelado e independiente. El adaptador se entrenó en dos fases: tres épocas de SFT con pérdida solo sobre la completion, seguidas de 60 pasos de GRPO con tamaño de grupo 6, temperatura de muestreo 3 y penalización KL contra la referencia SFT. La etapa finalmente publicada es la de SFT.

Su relevancia es acotada pero ilustrativa: demuestra cómo un modelo de 135 millones de parámetros, mediante un adaptador de bajo rango y RL con recompensa exacta, puede pasar de un 20 % a un 100 % de acierto en un benchmark sintético de enrutamiento de cinco vías. Es un caso de estudio de destilación de comportamiento en tareas de decisión cerrada, no una alternativa a modelos conversacionales generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M-Instruct) con adaptador LoRA de rango 8 |
| Parametros totales | 135M en el modelo base; el adaptador LoRA añade un numero no especificado de parametros de bajo rango |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card indica "limited context" sin cifra) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; el base admite cuantizacion a traves de herramientas externas) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 (adaptador y modelo base); codigo de la aplicacion MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros, mediante LoRA de rango 8. La innovacion no esta en la arquitectura sino en el procedimiento de entrenamiento y en la interfaz de inferencia: el modelo no genera texto libre, sino que puntua cinco completions fijas correspondientes a las cinco herramientas disponibles y elige la de mayor log-probabilidad normalizada por longitud. Esta restriccion convierte la generacion en un problema de clasificacion de cinco clases.

El entrenamiento consta de tres epocas de SFT con perdida solo sobre la completion (completion-only SFT), seguidas de 60 pasos de GRPO con tamaño de grupo 6, temperatura de muestreo 3, dos actualizaciones recortadas por rollout, recompensa de enrutamiento exacta y penalizacion KL contra la referencia SFT. La revision del modelo base fijada es `12fd25f77366fa6b3b4b768ec3050bf629380bac`. La seleccion del checkpoint se hizo sobre preguntas de validacion y el test reservado se evaluo despues. El split 480/40/40 es disjunto por familia de plantilla de pregunta. Los datos son enteramente sinteticos y estan publicados en el dataset `Ineeoluwa/scenetrace-tool-traces`.

## Capacidades

- Enrutamiento de herramientas de cinco vias: selecciona entre `search`, `library`, `count`, `export` e `inspect` para peticiones en ingles sobre un espacio de trabajo de video.
- Clasificacion por log-probabilidad: puntua completions fijas en lugar de generar texto libre, lo que hace la salida determinista y acotada.
- Integracion con validacion externa: la aplicacion valida cada llamada a herramienta y exige aprobacion independiente para la exportacion, sin confiar en el modelo para esa decision.
- Ingles unicamente, con peticiones sinteticas de dominio cerrado.
- No soporta tool calling generico, ni agentes multi-paso, ni vision, ni audio, ni modo de razonamiento extendido. La recuperacion visual la realiza un CLIP congelado ajeno al adaptador.

## Casos de uso

- Enrutamiento de intenciones en un espacio de trabajo de video: el adaptador recibe la peticion del usuario y decide si debe buscar en el archivo, consultar la biblioteca, contar elementos, exportar o inspeccionar. Es su unico uso previsto y el unico evaluado.
- Prototipo de policy head para pipelines de agentes: sirve como ejemplo de como sustituir un prompt de enrutamiento por un clasificador pequeno y determinista que reduce coste y latencia frente a un LLM grande.
- Investigacion en RL para tareas de decision cerrada: el par SFT/GRPO publicado en `comparisons/` permite reproducir el efecto del RL con recompensa exacta sobre un modelo de 135M.
- Docencia y divulgacion: caso minimo y reproducible de fine-tuning con PEFT, GRPO y evaluacion con split disjunto por plantilla.
- Filtro previo en arquitecturas de enrutamiento en cascada: dado su tamano, puede colocarse delante de un modelo mayor para descartar rutas invalidas antes de invocar el planificador principal.
- Validacion de pipelines de evaluacion: el benchmark sintetico y los checksums en `release.json` permiten comprobar la reproducibilidad de un flujo de entrenamiento completo en CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado (40 preguntas sinteticas):

| Etapa | Rutas correctas | Precision | Latencia media de enrutamiento en CPU |
|---|---:|---:|---:|
| BASE | 8/40 | 20,0 % | 1,531 s |
| SFT | 40/40 | 100,0 % | 1,659 s |
| GRPO | 40/40 | 100,0 % | 1,610 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El propio autor advierte que el benchmark sintetico no establece fiabilidad con usuarios reales ni ganancias de razonamiento general.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para el modelo base de 135M; el adaptador LoRA anade una cantidad marginal. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; la evaluacion publicada se ejecuto en CPU con latencias de enrutamiento de 1,5 a 1,7 segundos por consulta.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) e incluso en CPU sin aceleracion.
- Opciones de despliegue: la model card indica explicitamente usar `scenetrace.policy.Planner` del repositorio fuente con el directorio del adaptador descargado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la generacion de texto libre no reproduce la evaluacion de enrutamiento restringido.
- Latencia y throughput: 1,531-1,659 s por consulta en CPU segun la etapa; no se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneTrace-router-135m | 135M + LoRA r8 | no disponible | Enrutamiento cerrado de 5 herramientas | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135M | 8.192 tokens (segun documentacion del base) | Generacion de texto general | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (segun documentacion del base) | Generacion de texto general | Apache 2.0 | Hugging Face |

La comparacion directa con clasificadores de intenciones entrenados especificamente no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia medible es el salto de 20 % a 100 % en el test sintetico de enrutamiento, a costa de perder la capacidad de generar texto libre util.

## Limitaciones y advertencias

- El benchmark es sintetico y el split es disjunto por familia de plantilla, lo que no garantiza generalizacion a peticiones reales de usuarios.
- Solo cubre ingles y cinco rutas fijas; cualquier peticion fuera de ese espacio no tiene una salida valida.
- Los valores de confianza son puntuaciones categoricas sin calibrar.
- No hay ninguna afirmacion de seguridad, uso medico, legal, vigilancia ni comprension visual amplia. El autor lo declara explicitamente.
- La generacion de texto libre no reproduce el comportamiento evaluado; usar el modelo fuera del `Planner` produce resultados no representativos.
- El adaptador no realiza recuperacion visual: CLIP es un modelo congelado independiente.
- Licencia Apache 2.0 para base y adaptador, y MIT para el codigo de la aplicacion, lo que permite uso comercial del artefacto, pero no se ofrecen garantias de rendimiento en produccion.
- El repositorio ocupa 0,0 GB y el modelo tiene 29 descargas y 0 likes en el momento de la consulta; la validacion por terceros es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Ineeoluwa/scenetrace-router-135m
- Dataset de entrenamiento: https://huggingface.co/datasets/Ineeoluwa/scenetrace-tool-traces
- Codigo fuente e implementacion de inferencia: https://github.com/Eunini/scenetrace
- Demo en vivo: https://scenetrace-inioluwa.vercel.app
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
