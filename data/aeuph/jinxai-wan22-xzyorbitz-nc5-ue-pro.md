# AEUPH/jinxai-wan22-xzyorbitz-nc5-ue-pro

## Resumen

AEUPH/jinxai-wan22-xzyorbitz-nc5-ue-pro es un adaptador (adapter) de tipo LoRA-style, de 2,0 MB, asociado a la familia JINXAI NC5-UE-Pro y construido sobre el modelo base AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro, orientado a generacion de video (texto-a-video de 5B parametros segun la nomenclatura del modelo base). Lo publica el usuario AEUPH en Hugging Face bajo licencia Apache 2.0, con fecha de creacion 22 de diciembre de 2026.

El adaptador se ha entrenado exclusivamente con 72 ficheros PNG agrupados por nombre de fichero (cluster "xzyorbitz"), sin usar vision en el proceso ("zero vision used"), lo que sugiere un pipeline de clustering por metadatos de nombre y no por contenido visual. El autor reporta un entrenamiento verificado en una NVIDIA A16 con una reduccion de MSE de 0,00579 a 0,005426 (-6,29 %) en 0,53 s.

Su relevancia es limitada y muy especifica: se trata de un experimento de ajuste fino ligero (2 MB) sobre un modelo de generacion de video de 5B, no un modelo autonomo. El repositorio aparece vacio en cuanto a tamano (0,0 GB) y sin descargas ni likes, por lo que debe tratarse como un artefacto experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre modelo base de generacion de video (familia Wan / JINXAI NC5-UE-Pro); arquitectura interna del base no disponible |
| Parametros totales | No disponible (el adaptador pesa 2,0 MB; el modelo base se etiqueta como 5B en su nombre) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 0,0 GB; el adaptador se describe con SHA-256 fcc97d287ef0280e02b0b1bfcd28cefefc8be8e2f3d7c93e93326b843f3bbf4d) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base mas alla de su nombre (jinxai-wan22-ti2v-5b-nc5-ue-pro), que sugiere un modelo texto-a-video de 5B parametros de la familia Wan. El artefacto publicado es un adaptador de 2,0 MB, lo que es coherente con un ajuste fino de bajo rango (tipo LoRA) o un delta de pesos de dimension reducida, aunque el autor no especifica el metodo exacto.

El entrenamiento se realizo sobre 72 ficheros PNG agrupados por nombre de fichero (cluster "xzyorbitz") y sin utilizar vision ("zero vision used"). El autor reporta una ejecucion verificada en GPU NVIDIA A16 con MSE inicial de 0,00579 y final de 0,005426, una mejora del 6,29 % en 0,53 s. No se documentan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o tecnicas de alineacion. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de video a partir de texto, heredada del modelo base ti2v (texto-a-video) de 5B, segun la nomenclatura del repositorio.
- Ajuste especifico sobre el cluster de datos "xzyorbitz" (72 ficheros PNG), orientado a especializar el comportamiento del base en ese subconjunto.
- Integracion con el "Live Video Studio" del autor (Space de Hugging Face) y con un canal remoto MCP (https://mcp.dubwarz.live/MCP).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingueismo, vision, audio ni modo de pensamiento.

## Casos de uso

- Experimentacion academica con adaptadores ligeros: el adaptador de 2 MB permite probar ajustes finos sobre un modelo texto-a-video de 5B sin necesidad de reentrenar el base completo, util para investigar tecnicas de bajo rango en generacion de video.
- Reproduccion de un pipeline de clustering por nombre de fichero: el caso documentado (72 PNG agrupados por nombre, sin vision) sirve como referencia metodologica para estudiar si el agrupamiento por metadatos de nombre aporta senal util en el ajuste.
- Evaluacion comparativa de adaptadores: dado el SHA-256 publicado del adaptador, se puede verificar integridad y comparar su efecto frente al modelo base jinxai-wan22-ti2v-5b-nc5-ue-pro en tareas controladas.
- Demostracion en el Space "Live Video Studio": permite visualizar el efecto del adaptador en un entorno interactivo sin infraestructura propia.
- Integracion via canal MCP: el endpoint https://mcp.dubwarz.live/MCP sugiere un uso como herramienta remota dentro de flujos de agentes que invoquen generacion de video.
- Pruebas de bajo coste en GPU de gama media: al ser un adaptador de 2 MB sobre un base de 5B, el requisito de VRAM lo determina el base, no el adaptador, lo que facilita experimentar en GPUs de consumo si el base se cuantiza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es el del entrenamiento: MSE 0,00579 -> 0,005426 (-6,29 %) en 0,53 s en una NVIDIA A16.

| Metrica | Valor | Contexto |
|---|---|---|
| MSE inicial | 0,00579 | Entrenamiento en NVIDIA A16 |
| MSE final | 0,005426 | Entrenamiento en NVIDIA A16 |
| Mejora relativa | -6,29 % | 0,53 s de ejecucion |
| Tamano del adaptador | 2,0 MB | SHA-256 publicado |
| Ficheros de entrenamiento | 72 PNG | Cluster "xzyorbitz", sin vision |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base de 5B, que en precision completa (fp16/bf16) requeriria del orden de 10-12 GB solo para pesos, mas memoria para activaciones y cache de atencion (estimacion orientativa no confirmada por el autor).
- GPU recomendadas: el autor verifico entrenamiento en NVIDIA A16; para inferencia del base de 5B son razonables A100, H100, L40S o RTX 4090, aunque no hay datos publicados del autor.
- Cabe en GPU de consumo: probablemente si, en GPUs de 16-24 GB con cuantizacion del base, pero no confirmado.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aparecen en la informacion); el autor ofrece un Space de Hugging Face y un canal MCP remoto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas. Se indica la relacion con su modelo base y con el ecosistema Wan:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEUPH/jinxai-wan22-xzyorbitz-nc5-ue-pro | Adaptador 2,0 MB sobre base 5B | No disponible | MSE -6,29 % en entrenamiento | Apache 2.0 | Hugging Face (0 descargas) |
| AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro (base) | 5B (segun nombre) | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos Wan texto-a-video | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Repositorio practicamente vacio (0,0 GB) y sin descargas ni likes: no hay evidencia de uso ni validacion por terceros.
- Entrenado con solo 72 ficheros PNG y sin vision: el ajuste es muy limitado y el riesgo de sobreajuste al cluster "xzyorbitz" es alto.
- No se documentan sesgos conocidos, pero tampoco se han evaluado; al ser un adaptador sobre un modelo de video, puede heredar sesgos del base.
- Riesgo de alucinacion y artefactos visuales no cuantificado; no hay benchmarks de calidad de video.
- No se especifican idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia no verificada en esta ficha; conviene revisarla antes de produccion.
- El nombre del repositorio incluye "nc5-ue-pro" sin explicar su significado; no hay documentacion tecnica adicional.
- La fecha de creacion (2026-12-22) y el ecosistema de enlaces (mcp.dubwarz.live) no estan verificados; tratar como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan22-xzyorbitz-nc5-ue-pro
- Modelo base: https://huggingface.co/AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro
- Space "Live Video Studio": https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- Canal MCP remoto: https://mcp.dubwarz.live/MCP
