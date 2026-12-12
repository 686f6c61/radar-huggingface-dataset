# blanchon/inspatio-world-v1.5

## Resumen

InSpatio-World 1.5 es un modelo generativo de video orientado a la sintesis de vistas novedosas (novel-view synthesis) y a la simulacion de entornos 4D con control explicito de camara. Lo desarrolla el equipo InSpatio, y esta publicacion concreta (blanchon/inspatio-world-v1.5) es un reempaquetado de los pesos originales realizado por Julien Blanchon para una reimplementacion minima del modelo. El objetivo es permitir que un agente o un usuario genere video coherente a partir de una imagen o escena de entrada mientras mueve la camara de forma interactiva, algo relevante para simuladores, videojuegos, robotica y creacion de contenido.

Tecnicamente es un modelo de difusion basado en un DiT causal derivado de Wan2.1-1.3B (1,42 B de parametros en bf16), acompanado de un VAE causal de video, un text encoder umT5-XXL, un modulo de profundidad y camaras (Depth-Anything-3 nested giant-large) y un captioner Florence-2-base. La inferencia es autoregresiva por bloques de frames (12 frames de 480x832 en el ejemplo de la model card), lo que permite generar video de forma incremental y en tiempo real sobre una trayectoria de camara.

La relevancia de este repositorio es practica: agrupa en un unico paquete todos los componentes necesarios para inferencia, con una libreria propia (`inspatio-world`) y una CLI, sin dependencias de descargas adicionales. Conviene advertir que las licencias son heterogeneas (Apache-2.0, MIT y CC BY-NC 4.0), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT causal (Wan2.1-1.3B) + VAE causal de video + text encoder umT5-XXL; modulos auxiliares de profundidad/camaras y captioning |
| Parametros totales | 1,42 B (DiT) + 127 M (VAE) + 5,7 B (text encoder) + 1,7 B (depth) + 0,23 B (captioner) + 11,3 M (TAEHV) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion por bloques de 12 frames) |
| Tipos de cuantizacion | bf16 (oficial); fp8 en la configuracion de ejemplo de la API (`dit_precision="fp8"`); fp32 en el captioner y parte del modulo de profundidad |
| Idiomas soportados | no disponible (el text encoder umT5 es multilingue, pero la model card no detalla cobertura) |
| Licencia | mixta: DiT Apache-2.0, Wan2.1 Apache-2.0, TAEHV MIT, Florence-2 MIT, Depth-Anything-3 CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (`config.json` + `model.safetensors` por componente) |

## Arquitectura y entrenamiento

El nucleo es un Diffusion Transformer causal derivado de Wan2.1-T2V-1.3B, ajustado por el equipo InSpatio para modelado espacio-temporal autoregresivo (segun el titulo del paper, "Real-Time 4D World Simulator via Spatiotemporal Autoregressive Modeling"). El repositorio incluye los pesos EMA del DiT original y los componentes auxiliares: el VAE causal de Wan2.1 para codificar y decodificar video, el text encoder umT5-XXL para condicionamiento textual, y TAEHV (`taew2_1`) como encoder/decoder rapido que sustituye al VAE en escenarios de baja latencia.

El pipeline incorpora Depth-Anything-3 (DA3NESTED-GIANT-LARGE) para estimar profundidad y parametros de camara, lo que habilita el control explicito de trayectoria, y Florence-2-base para generar prompts de video a partir de imagenes o clips subidos. La conversion realizada por Blanchon solo renombra claves (fusiona las proyecciones q/k/v y k/v de atencion cruzada del DiT), elimina ramas no usadas de DA3 (cabezas de rayos y Gaussian splatting) y ajusta el dtype de cada modulo; segun la model card, las salidas son identicas a las del modelo original. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video condicionada por imagen o escena (image-to-video) con coherencia temporal entre bloques de frames.
- Control de camara explicito: acciones como avance, giro (yaw), combinaciones tipo `turn-right+forward` y trayectorias predefinidas.
- Sintesis de vistas novedosas: genera perspectivas no observadas de una escena a partir de una o varias imagenes de referencia.
- Modelado 4D: mantiene consistencia espacio-temporal a lo largo de la secuencia generada.
- Estimacion de profundidad y camaras mediante el modulo DA3 integrado.
- Generacion automatica de prompts de video con Florence-2-base para escenas de entrada.
- Inferencia interactiva por pasos (`session.step`) con peticion de frames bajo demanda.
- Decodificacion rapida opcional con TAEHV en lugar del VAE completo.
- Soporte de compilacion (`compile=True`) y precision fp8 para reducir latencia y memoria.
- No se documentan capacidades de tool calling, agentes multi-paso ni audio.

## Casos de uso

- Simulacion de entornos para videojuegos y prototipado: a partir de una imagen de escena, el modelo genera video navegable con control de camara, util para previsualizar niveles o entornos antes de modelarlos en 3D.
- Creacion de contenido audiovisual: generar planos con movimiento de camara definido (avance, giro) desde una fotografia, reduciendo el trabajo de rodaje o animacion.
- Robotica y navegacion: el modulo de profundidad y camaras permite construir vistas sinteticas desde trayectorias, utiles para aumentar datos de entrenamiento de politicas de navegacion.
- Gemelos digitales y recorridos virtuales: generar recorridos continuos por una escena inmobiliaria o arquitectonica a partir de unas pocas imagenes.
- Investigacion en world models: banco de pruebas reproducible para estudiar modelado autoregresivo espacio-temporal y control de camara, con pesos y scripts de conversion publicos.
- Efectos visuales y postproduccion: sintetizar movimientos de camara plausibles sobre material existente, con estimacion de profundidad integrada para composicion.
- Demos interactivas: el repositorio incluye un Space de Hugging Face y una CLI (`inspatio-world generate`) para generar clips a partir de una imagen y una secuencia de movimientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 18,6 GB en safetensors; en bf16, la suma de DiT (1,42 B), VAE (127 M), text encoder (5,7 B), depth (1,7 B) y captioner (0,23 B) ronda los 9,2 B de parametros, lo que implica del orden de 18-20 GB solo en pesos, mas activaciones y cache de frames. Con fp8 en el DiT y decodificacion TAEHV la huella baja de forma apreciable, pero no se publican cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria esperar A100/H100 para bf16 completo y GPUs consumer de 24 GB (RTX 3090/4090) con fp8 y TAEHV, aunque esto no esta confirmado por el autor.
- Cabe en GPU consumer: no confirmado; probablemente solo con cuantizacion fp8 y usando TAEHV, sin datos oficiales.
- Opciones de despliegue: libreria propia `inspatio-world` (instalacion via pip desde el repositorio de GitHub), CLI `inspatio-world generate`, API Python (`WorldModel`, `CameraRig`, `CameraAction`), y Space de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput: la model card describe el modelo como simulador "en tiempo real", pero no se aportan cifras de FPS ni de latencia por bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Control de camara | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InSpatio-World 1.5 (este repo) | 1,42 B (DiT) + auxiliares | bloques de 12 frames, 480x832 | Si, explicito | Mixta (incluye CC BY-NC 4.0) | Hugging Face + GitHub |
| Wan2.1-T2V-1.3B | 1,3 B (DiT) | text-to-video | No nativo | Apache-2.0 | Hugging Face |
| Depth-Anything-3 (DA3NESTED-GIANT-LARGE) | 1,7 B | profundidad y camaras | No aplica (estimacion) | CC BY-NC 4.0 | Hugging Face |
| Florence-2-base | 0,23 B | captioning / vision | No aplica | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia mixta: el modulo de profundidad (Depth-Anything-3) es CC BY-NC 4.0, lo que restringe el uso comercial del pipeline completo tal como se distribuye; habria que sustituirlo por una alternativa con licencia permisiva.
- Los ejemplos de Mixkit estan bajo la Mixkit Stock Video Free License y se incluyen solo para demostracion; no son datos de entrenamiento reutilizables sin revisar sus terminos.
- Riesgo de alucinacion visual: como modelo generativo, puede producir geometria inconsistente, artefactos en oclusiones o deriva temporal en secuencias largas; no se documentan metricas de fidelidad.
- Consistencia a largo plazo: la generacion es autoregresiva por bloques, por lo que los errores pueden acumularse en trayectorias largas.
- Cobertura de idiomas no documentada; el condicionamiento textual depende de umT5-XXL, pero no se especifica calidad por idioma.
- No hay datos publicados de sesgos, benchmarks ni evaluaciones de seguridad.
- El repositorio declara 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- La model card no detalla requisitos minimos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/blanchon/inspatio-world-v1.5
- Space de demostracion: https://huggingface.co/spaces/blanchon/inspatio-world-v1.5
- Repositorio de la reimplementacion: https://github.com/julien-blanchon/inspatio-world-v1.5
- Repositorio upstream: https://github.com/inspatio/inspatio-world-v1.5
- Paper: https://arxiv.org/abs/2604.07209
- Demo online: https://world.inspatio.com/
- Pesos originales del DiT: https://huggingface.co/inspatio/world-1.5
- Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Depth-Anything-3: https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE
- Florence-2-base: https://huggingface.co/florence-community/Florence-2-base
- TAEHV: https://github.com/madebyollin/taehv
- Ejemplos upstream: https://github.com/inspatio/inspatio-world-v1.5/tree/main/examples
- Mixkit (stock footage): https://mixkit.co
- Licencia Mixkit: https://mixkit.co/license/#videoFree
