# BRADY99/ParForce

## Resumen

ParForce (Particle Forcing) es una coleccion de adaptadores LoRA para generacion de video condicionada por fisica, publicada por el usuario BRADY99 en Hugging Face. El modelo no es un backbone autonomo, sino un conjunto de tensores aprendidos que se acoplan a cuatro backbones de video preentrenados (MiniMax-H3 FL2VA, Wan2.1-Fun-V1.1-1.3B-Control, Wan2.2-Fun-A14B-Control y CogVideoX-Fun-V1.1-5b-Control) para anadir control sobre la dinamica de particulas y la profundidad de superficie. El objetivo es que el video generado respete una secuencia de estado de particulas en perspectiva y una secuencia de profundidad, algo que los modelos de image-to-video genericos no garantizan.

El repositorio incluye ademas un estudiante destilado de cuatro pasos (H3 Student), derivado del modelo condicionado H3, que toma solo un fotograma inicial y texto, y dos variantes de ablacion sim-to-real sobre Wan2.1-Fun 1.3B. El peso total del repo es de 20,2 GB, lo que refleja que contiene varios adaptadores y proyecciones de control, no un unico conjunto de pesos.

La relevancia actual es la incorporacion de condiciones fisicas explicitas (estado de particulas y mapa de profundidad) en pipelines de difusion para video, un area donde la mayoria de modelos se limitan a condicionamiento por texto e imagen. La licencia no esta declarada en la informacion disponible, lo que supone una limitacion importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre backbones de difusion para video (MiniMax-H3, Wan2.1, Wan2.2, CogVideoX) |
| Parametros totales | no disponible (depende del backbone; Wan2.1-Fun 1.3B, Wan2.2-Fun A14B, CogVideoX-Fun 5B, MiniMax-H3) |
| Parametros activos | no disponible (Wan2.2-Fun-A14B es un backbone MoE segun su denominacion, pero el desglose no se detalla) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; la ventana es de fotogramas de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores y proyecciones de control); hashes y conteo de tensores en WEIGHTS.json |

## Arquitectura y entrenamiento

ParForce no entrena un modelo desde cero: aprende adaptadores y proyecciones de entrada/control que se injertan en backbones de difusion para video. Los modelos condicionados aceptan un fotograma inicial, texto, una secuencia de estado de particulas en perspectiva y una secuencia de profundidad de superficie. La variante H3 se apoya en MiniMax-H3 FL2VA mas ControlNet Union 2.0; Wan2.1 usa Wan2.1-Fun-V1.1-1.3B-Control; Wan2.2 usa Wan2.2-Fun-A14B-Control con dos ficheros (high y low); y CogVideoX usa CogVideoX-Fun-V1.1-5b-Control. El estudiante H3 se destila del modelo condicionado H3 y opera con solo fotograma inicial y texto, en cuatro pasos.

En cuanto a datos, la model card describe tripletas simuladas de video, particulas y profundidad para el entrenamiento condicionado, y una ablacion sim-to-real sobre Wan2.1-Fun 1.3B: una variante entrenada solo con tripletas simuladas y otra con tripletas simuladas mezcladas 1:1 con pares reales de video y profundidad. No se especifica el numero de tokens, horas de video ni composicion detallada del dataset. Tampoco se documenta el uso de RLHF o DPO, lo cual es esperable en un modelo de difusion. La innovacion tecnica destacable es el condicionamiento explicito por estado de particulas y profundidad, junto con la destilacion a cuatro pasos del estudiante H3.

## Capacidades

- Generacion de video image-to-video condicionada por texto y fotograma inicial.
- Condicionamiento fisico por secuencia de estado de particulas en perspectiva.
- Condicionamiento por secuencia de profundidad de superficie.
- Destilacion a cuatro pasos en el estudiante H3 para inferencia mas rapida.
- Ablacion sim-to-real para evaluar la transferencia de simulacion a video real.
- Compatibilidad con cuatro backbones distintos mediante adaptadores intercambiables.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (condicionamiento por texto segun el backbone).
- Vision, audio o thinking mode: no disponible.

## Casos de uso

- Simulacion fisica de liquidos: el modelo condicionado por particulas y profundidad permite generar videos de vertido de agua que respeten una trayectoria de particulas predefinida, util para previsualizar resultados de simuladores CFD antes de renderizar en alta calidad.
- Efectos visuales con control de dinamica: en postproduccion se puede especificar el movimiento de particulas (humo, polvo, chispas) y obtener un video coherente con esa dinamica, reduciendo el ajuste manual de simulaciones.
- Robotica y aprendizaje por imitacion: la variante sim-to-real sobre Wan2.1 permite generar video realista a partir de tripletas simuladas, lo que sirve para aumentar datasets de entrenamiento de politicas roboticas con pares video-profundidad.
- Prototipado de escenas con profundidad conocida: al condicionar por un mapa de profundidad, se pueden generar videos que mantengan la geometria de una escena capturada con sensores de profundidad, util en realidad aumentada y gemelos digitales.
- Evaluacion de modelos de video: la ablacion sim-only frente a mixed permite estudiar la brecha sim-to-real en generacion de video condicionada, un caso de uso de investigacion reproducible con los ejemplos incluidos.
- Generacion rapida de borradores: el estudiante H3 de cuatro pasos, que solo necesita fotograma inicial y texto, sirve para iterar rapidamente sobre ideas antes de pasar al modelo condicionado completo.
- Docencia y divulgacion de fisica de particulas: los ejemplos de vertido de agua y farolillo flotante incluidos en el repo permiten demostrar visualmente el efecto de distintos estados de particulas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del backbone. Wan2.1-Fun 1.3B es el mas ligero, mientras que Wan2.2-Fun-A14B y CogVideoX-Fun 5B requieren bastante mas memoria.
- GPU recomendadas: no disponible en la informacion; por tamano de backbone, Wan2.1 1.3B puede correr en GPUs de consumo alto, mientras que A14B y 5B apuntan a A100/H100 o GPUs de 24-80 GB.
- Cabe en consumer GPU: probablemente solo la variante Wan2.1 1.3B; el resto no se confirma.
- Opciones de despliegue: el repo usa la libreria diffusion-single-file; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a difusion de video).
- Latencia y throughput: no disponibles. El estudiante H3 de cuatro pasos esta pensado para reducir pasos de inferencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Condicionamiento fisico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParForce (este) | Adaptadores sobre backbones de 1.3B a 14B | no disponible | Si (particulas + profundidad) | no disponible | Hugging Face, 269 descargas |
| Wan2.1-Fun-V1.1-1.3B-Control | 1.3B | no disponible | Solo control visual | no disponible | Backbone upstream |
| CogVideoX-Fun-V1.1-5b-Control | 5B | no disponible | Solo control visual | no disponible | Backbone upstream |
| Wan2.2-Fun-A14B-Control | 14B (MoE) | no disponible | Solo control visual | no disponible | Backbone upstream |

La comparativa se limita a los backbones que ParForce utiliza, ya que no se dispone de datos de benchmarks ni de otros adaptadores de fisica equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial; hay que contactar con el autor o revisar los terminos upstream de cada backbone.
- No es un modelo autonomo: requiere descargar por separado los backbones (MiniMax-H3, Wan2.1, Wan2.2, CogVideoX) bajo sus propias licencias.
- No se documentan sesgos, pero al ser un modelo de difusion de video puede heredar sesgos de los datasets de los backbones.
- Riesgo de alucinacion visual: la condicion fisica reduce pero no elimina la posibilidad de que el video generado no respete exactamente la dinamica de particulas o la profundidad.
- El condicionamiento por texto depende de los idiomas soportados por cada backbone, que no se detallan.
- La ablacion sim-to-real sugiere una brecha entre simulacion y realidad; los resultados en dominios reales pueden degradarse.
- El repo contiene multiples variantes y ficheros; es necesario emparejar los tensores con la arquitectura ParForce del backbone correspondiente segun WEIGHTS.json.
- No hay benchmarks publicados, lo que dificulta evaluar su calidad frente a alternativas.
- El estudiante H3 de cuatro pasos puede sacrificar fidelidad fisica frente al modelo condicionado completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BRADY99/ParForce
- Adaptador H3 condicionado: https://huggingface.co/BRADY99/ParForce/resolve/main/conditioned_models/parforce_h3_conditioned.safetensors
- Adaptador Wan2.1-Fun 1.3B condicionado: https://huggingface.co/BRADY99/ParForce/resolve/main/conditioned_models/parforce_wan21_fun_1p3b_conditioned.safetensors
- Adaptador Wan2.2-Fun 14B condicionado (high): https://huggingface.co/BRADY99/ParForce/resolve/main/conditioned_models/parforce_wan22_fun_14b_conditioned_high.safetensors
- Adaptador Wan2.2-Fun 14B condicionado (low): https://huggingface.co/BRADY99/ParForce/resolve/main/conditioned_models/parforce_wan22_fun_14b_conditioned_low.safetensors
- Adaptador CogVideoX-Fun 5B condicionado: https://huggingface.co/BRADY99/ParForce/resolve/main/conditioned_models/parforce_cogvideox_fun_5b_conditioned.safetensors
- Estudiante H3: https://huggingface.co/BRADY99/ParForce/resolve/main/parforce_h3_student.safetensors
- Ablacion sim-to-real (solo simulacion): https://huggingface.co/BRADY99/ParForce/resolve/main/sim2real/parforce_wan21_fun_1p3b_sim2real_sim_only.safetensors
- Ablacion sim-to-real (mixta): https://huggingface.co/BRADY99/ParForce/resolve/main/sim2real/parforce_wan21_fun_1p3b_sim2real_mixed.safetensors
- Ejemplos de reproduccion sim-to-real: examples/sim2real/README.md (dentro del repositorio)
