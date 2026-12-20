# jianiankarl/JIGAR

## Resumen

JIGAR (Intrinsic Alignment by Generation) es un conjunto de adaptadores LoRA y clasificadores de superficie publicados por el usuario jianiankarl que permite reconstruir una mano derecha y el objeto que sostiene a partir de una unica fotografia RGB. El modelo genera dos mallas 3D independientes (mano y objeto) en un marco de camara compartido, de modo que pueden visualizarse juntas a la escala y agarre estimados. La arquitectura se apoya en el modelo generativo tencent/Hunyuan3D-2.1 (un DiT con ShapeVAE) al que se anaden matrices LoRA y tensores adaptadores, mas un clasificador de superficie entrenado de forma independiente para separar ambas mallas.

El bundle pesa 376,23 MB repartidos en tres ficheros safetensors: `u0.safetensors` (generador condicionado por imagen, 176,38 MB), `jig.safetensors` (generacion conjunta con condicionamiento por render de mano, 182,70 MB) y `split.safetensors` (clasificador de superficie, 17,15 MB). Se trata de checkpoints entrenados con datos sinteticos (ObMan, ShapeNet y geometria MANO), antes del refinamiento con DexYCB descrito en el articulo, aceptado en ICLR 2027.

Su relevancia radica en que aborda la reconstruccion monocular de interacciones mano-objeto, un problema dificil por la oclusion mutua y la ambiguedad de escala, mediante un enfoque de "andamiaje de interaccion" que condiciona la generacion del objeto con un render de la mano. La licencia es de investigacion no comercial y el territorio autorizado excluye explicitamente la Union Europea, el Reino Unido y Corea del Sur para los ficheros U0 y JIG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre DiT + ShapeVAE de Hunyuan3D-2.1, con clasificador de superficie independiente |
| Parametros totales | No disponible (el bundle contiene 1108 tensores en 376,23 MB; los parametros del DiT base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo image-to-3D, no textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el pipeline usa FLUX.2-dev 4-bit como componente auxiliar) |
| Idiomas soportados | No disponible (entrada multimodal imagen, no texto) |
| Licencia | jigar-research-weights (uso no comercial en investigacion); restricciones territoriales de Hunyuan3D-2.1 para U0 y JIG |
| Formato de pesos | safetensors (`u0.safetensors`, `jig.safetensors`, `split.safetensors`) |

## Arquitectura y entrenamiento

JIGAR no es un modelo generativo completo, sino un conjunto de adaptadores que modifican el DiT de Hunyuan3D-2.1. El fichero `u0.safetensors` combina 336 matrices LoRA y 84 tensores adaptadores con el DiT oficial para construir un generador condicionado por imagen. El fichero `jig.safetensors` anade condicionamiento por render de mano y actualizaciones aprendidas para reconstruir el agarre. El tercer fichero, `split.safetensors`, es un clasificador de superficie entrenado de forma independiente que separa las superficies de mano y objeto en la malla generada e incluye cuatro contadores.

El entrenamiento se realizo sobre datos sinteticos: ObMan, ShapeNet y geometria MANO. Los checkpoints publicados corresponden a la etapa condicionada por render de siete epocas, antes del refinamiento con DexYCB descrito en el articulo. El pipeline completo requiere modelos externos: el DiT y ShapeVAE oficiales de Hunyuan3D-2.1, DINOv2-large, SAM 3, FLUX.2-dev 4-bit, WiLoR y MANO, cada uno bajo sus propios terminos. La preparacion de pesos se ejecuta en CPU y necesita unos 12,23 GB adicionales de disco.

## Capacidades

- Reconstruccion 3D monocular de una mano derecha y el objeto que sostiene a partir de una unica imagen RGB.
- Generacion de dos mallas independientes (`hand.ply` y `object.ply`) en un marco de camara compartido (WiLoR), en metros y sin reescalado ni recentrado.
- Estimacion de escala y agarre coherentes entre mano y objeto gracias al condicionamiento por render de mano.
- Separacion automatica de superficies mano/objeto mediante el clasificador `split.safetensors`.
- Integracion con un modelo vision-lenguaje configurable para revision de completitud de la imagen (modo `--live-vlm`).
- Exportacion de metadatos (`metadata.json`) con convencion de coordenadas, origen del objeto y sumas de comprobacion.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Investigacion en reconstruccion mano-objeto: el modelo permite obtener pares de mallas alineadas desde una sola imagen para estudiar agarres y poses sin captura multi-vista, usando ObMan/ShapeNet como referencia sintetica.
- Generacion de datos sinteticos de agarre: a partir de fotografias etiquetadas se pueden producir mallas de mano y objeto para aumentar datasets de manipulacion robonica, aprovechando la escala coherente en metros.
- Prototipado en robotica de manipulacion: la reconstruccion del agarre estimado sirve para inicializar planificadores de prension antes de simular o ejecutar en un brazo real.
- Realidad aumentada y experiencias interactivas: las dos mallas exportadas como PLY pueden cargarse en un motor 3D para superponer el objeto reconstruido sobre la escena del usuario.
- Analisis ergonomico de agarres: la malla de la mano en la pose estimada permite medir aperturas y contactos para estudios de diseno de producto o evaluacion de accesibilidad.
- Revision de calidad en pipelines de captura: el modo `--live-vlm` con un VLM configurable filtra imagenes incompletas o ambiguas antes de lanzar la reconstruccion, reduciendo ejecuciones fallidas.
- Docencia y demostraciones de vision por computador: el pipeline completo (DINOv2, SAM 3, WiLoR, Hunyuan3D-2.1) sirve como caso practico de integracion de modelos de segmentacion, pose y generacion 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones del articulo no han sido verificadas para este bundle de checkpoints sinteticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el pipeline completo integra Hunyuan3D-2.1, DINOv2-large, SAM 3, FLUX.2-dev 4-bit y WiLoR, por lo que el consumo agregado es elevado.
- GPU recomendadas: los autores ejecutaron un ejemplo completo en una RTX 4090 de 24 GiB con decisiones de modelo de vision grabadas; no se probo con un servicio en vivo.
- Cabe en GPU de consumo: si, en una RTX 4090 de 24 GiB segun la propia model card; no hay datos para GPUs de menor VRAM.
- Opciones de despliegue: el repositorio oficial proporciona `install.py`, `prepare_weights.py` e `infer.py` sobre un entorno Conda con Python 3.11; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline image-to-3D).
- Latencia y throughput estimados: no disponibles.
- Espacio en disco: 376,23 MB de pesos mas unos 12,23 GB adicionales durante la preparacion en CPU.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JIGAR | Bundle de 376,23 MB (1108 tensores) sobre Hunyuan3D-2.1 | Imagen RGB unica | Sin benchmarks verificados en este bundle | jigar-research-weights (no comercial, territorio restringido) | Hugging Face, descarga directa |
| Hunyuan3D-2.1 | No disponible en la informacion | Imagen a malla 3D | No disponible | Terminos propios de Tencent | Hugging Face (tencent/Hunyuan3D-2.1) |
| ObMan | No disponible | Imagen a mano+objeto sintetico | No disponible | Licencia academica propia | Sitio oficial del proyecto |
| WiLoR | No disponible | Imagen a pose de mano | No disponible | No disponible | GitHub del proyecto |

La comparativa se limita a los componentes citados en la model card; no se dispone de datos cuantitativos de rendimiento para establecer diferencias numericas.

## Limitaciones y advertencias

- Los checkpoints son los de entrenamiento sintetico, anteriores al refinamiento con DexYCB; las puntuaciones del articulo no estan verificadas para este bundle.
- La reconstruccion de vista unica puede perder superficies ocluidas o producir intersecciones entre mano y objeto.
- Cuando la revision de completitud rechaza una imagen o duda, el pipeline conserva la superficie del objeto extraida de la malla separada.
- Restriccion territorial: la licencia de Hunyuan3D-2.1 aplicable a U0 y JIG excluye la Union Europea, el Reino Unido y Corea del Sur, tambien al descargar el bundle completo.
- Licencia de investigacion no comercial: no se autoriza uso comercial de los pesos.
- El pipeline depende de modelos externos (SAM 3, MANO, FLUX.2-dev, WiLoR, DINOv2) con procedimientos de acceso y terminos propios que el usuario debe cumplir.
- El modo `--live-vlm` envia la fotografia y las imagenes de revision a un proveedor externo, con posible coste y requisitos de permiso sobre las imagenes.
- El ejemplo de los autores se ejecuto con decisiones de VLM grabadas, no con un servicio en vivo; el comportamiento con un VLM real no esta validado.
- El layout de adaptadores es especifico de la implementacion de JIGAR y no es portable a otros loaders.
- No se dispone de informacion sobre sesgos, idiomas ni comportamiento multilingue (no aplica a un modelo image-to-3D).

## Enlaces

- Hugging Face: https://huggingface.co/jianiankarl/JIGAR
- Codigo fuente: https://github.com/jianiangong/JIGAR
- Guia de instalacion: https://github.com/jianiangong/JIGAR/blob/main/docs/SETUP.md
- Guia de pesos: https://github.com/jianiangong/JIGAR/blob/main/docs/WEIGHTS.md
- Modelo base Hunyuan3D-2.1: https://huggingface.co/tencent/Hunyuan3D-2.1
- DINOv2-large: https://huggingface.co/facebook/dinov2-large
- SAM 3: https://huggingface.co/facebook/sam3
- FLUX.2-dev 4-bit: https://huggingface.co/diffusers/FLUX.2-dev-bnb-4bit
- WiLoR: https://github.com/rolpotamias/WiLoR
- MANO: https://mano.is.tue.mpg.de/
- ObMan: https://www.di.ens.fr/willow/research/obman/data/license.html
- ShapeNetCore: https://huggingface.co/datasets/ShapeNet/ShapeNetCore
