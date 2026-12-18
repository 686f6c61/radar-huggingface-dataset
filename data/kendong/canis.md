# Kendong/CANIS

## Resumen

CANIS es un conjunto de pesos preentrenados para la tarea de canonicalizacion 3D, es decir, orientar correctamente objetos 3D (nubes de puntos y mallas) en un sistema de referencia canonico. El modelo se describe como "CANIS: Generation-Assisted 3D Canonicalization via an Image-Semantic Bridge" y lo desarrolla el autor Kendong, con pagina de proyecto y repositorio de codigo propios. El repositorio de Hugging Face contiene aproximadamente 2,5 GB de pesos repartidos en varios ficheros safetensors.

La relevancia de CANIS radica en que combina generacion 3D asistida con un puente imagen-semantica: usa un backbone de vision (DINOv2 ViT-L/14) y un selector de vistas con cabezas de "up" e "informativeness" para inferir la orientacion canonica de un objeto. Ademas, reutiliza pesos congelados de terceros bajo licencia MIT (TRELLIS, TRELLIS-OA y FCGF), lo que facilita su reproduccion y despliegue.

No es un modelo de lenguaje: es un sistema de vision por computador 3D. Por ello, los campos de idiomas, parametros activos o tool calling no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline 3D compuesto: generador de estructura dispersa (ss_flow, continuado de TRELLIS-OA), VAE de estructura dispersa (TRELLIS), generador de latentes estructurados (slat_flow, TRELLIS), selector de vistas con LoRA + Transformer cross-view, descriptor local 3D FCGF y backbone DINOv2 ViT-L/14 |
| Parametros totales | no disponible (pesos ~2,5 GB; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo 3D, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (vision 3D; no es modelo linguistico) |
| Licencia | MIT (pesos propios de CANIS y pesos de terceros redistribuidos con licencia MIT original) |
| Formato de pesos | safetensors (+ ficheros JSON de configuracion asociados) |

## Arquitectura y entrenamiento

CANIS se organiza como un pipeline modular en lugar de un unico transformer. La parte entrenada por CANIS incluye un generador de estructura dispersa (`ss_flow`), continuado a partir de TRELLIS-OA, y un selector de vistas (`view_selector`) con dos cabezas, `up` e `informativeness`, implementado con LoRA y un Transformer cross-view. Existe ademas un modelo separado de correccion frontal (`view_selector_front`) con la misma arquitectura y una cabeza frontal de 72 bins, activado mediante `--front_correction`.

La parte congelada procede de terceros: el codificador y decodificador VAE de estructura dispersa y el generador de latentes estructurados `slat_flow` de TRELLIS, el descriptor local 3D FCGF, y el backbone DINOv2 ViT-L/14 (`dinov2_vitl14_reg`), que se descarga automaticamente via `torch.hub` en la primera ejecucion. La idea central es un "puente imagen-semantica": se seleccionan vistas informativas del objeto y se usan caracteristicas semanticas de imagen para guiar la canonicalizacion 3D. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF/DPO (no aplicables en este dominio).

## Capacidades

- Canonicalizacion 3D: estimacion de la orientacion canonica de objetos representados como nubes de puntos o mallas.
- Seleccion de vistas: identificacion de vistas informativas y estimacion de la direccion "up" mediante cabezas dedicadas.
- Correccion frontal opcional: modelo especifico con cabeza frontal de 72 bins.
- Generacion 3D asistida: generador de estructura dispersa y generador de latentes estructurados heredados de TRELLIS.
- Extraccion de descriptores locales 3D mediante FCGF.
- Representacion semantica de imagen mediante DINOv2 ViT-L/14.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Normalizacion de activos 3D en pipelines de produccion: alineacion automatica de mallas y nubes de puntos a una orientacion canonica antes de renderizado, impresion 3D o comparacion de modelos.
- Preprocesado para reconstruccion y escaneo: correccion de orientacion de escaneos 3D capturados con sensores antes de alimentar etapas posteriores de reconstruccion o segmentacion.
- Generacion 3D condicionada: uso del generador de estructura dispersa y del generador de latentes para producir geometria 3D a partir de entradas visuales.
- Registro y emparejamiento de objetos: los descriptores FCGF permiten correspondencias locales utiles en registro de nubes de puntos y deteccion de similitudes entre activos.
- Catalogos y comercio electronico 3D: canonicalizacion masiva de modelos de producto para que todos se muestren con la misma orientacion en visores web.
- Investigacion en vision 3D: base reproducible (pesos MIT y codigo publico) para experimentar con canonicalizacion asistida por generacion y puentes imagen-semantica.
- Automatizacion de control de calidad geometrico: deteccion de modelos mal orientados en lotes de activos antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa unos 2,9 GB y los pesos necesarios para ejecutar CANIS suman aproximadamente 2,5 GB, por lo que se requiere al menos esa huella de memoria mas la del backbone DINOv2 ViT-L/14 y los tensores intermedios.
- GPU recomendadas: no disponible; por el tamano del pipeline (VAE, generadores de flujo, DINOv2 ViT-L/14) es razonable esperar GPU con al menos 8-16 GB de VRAM, aunque el autor no lo especifica.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ejecucion mediante el repositorio oficial (`canis_official`) con los checkpoints descargados en `checkpoints/`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CANIS | Canonicalizacion 3D asistida por generacion | no disponible (~2,5 GB de pesos) | no aplica | MIT | Pesos en Hugging Face y codigo en GitHub |
| TRELLIS | Generacion 3D (VAE y generador de latentes reutilizados por CANIS) | no disponible | no aplica | MIT | Codigo y pesos publicos |
| TRELLIS-OA | Generacion 3D con orientacion (base del generador de CANIS) | no disponible | no aplica | MIT | Codigo y pesos publicos |
| FCGF | Descriptor local 3D (reutilizado por CANIS) | no disponible | no aplica | MIT | Codigo y pesos publicos |

No se dispone de datos comparativos de rendimiento entre CANIS y alternativas de canonicalizacion 3D en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes.
- La model card no documenta sesgos, tasas de error ni evaluacion cuantitativa; el riesgo de fallo en orientaciones ambiguas (objetos simetricos o sin direccion frontal clara) no esta cuantificado.
- Dependencia de pesos de terceros bajo licencia MIT (TRELLIS, TRELLIS-OA, FCGF) y de la descarga automatica de DINOv2 via `torch.hub`, lo que exige conectividad en la primera ejecucion.
- El modelo de correccion frontal es opcional y separado (`--front_correction`); sin el, la correccion de la orientacion frontal puede ser menos precisa.
- Requiere el repositorio de codigo oficial para ejecutarse; no se documentan formatos alternativos ni cuantizaciones.
- La licencia MIT permite uso comercial, pero conviene conservar los avisos de licencia de los pesos de terceros redistribuidos.
- No hay informacion sobre requisitos de hardware ni latencias, por lo que el dimensionamiento en produccion debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/Kendong/CANIS
- Pagina de proyecto: https://kenkenzaii.github.io/canis_page
- Codigo oficial: https://github.com/Kenkenzaii/canis_official
- TRELLIS: https://github.com/microsoft/TRELLIS
- TRELLIS-OA: https://github.com/YichongLu/Orientation_Matters
- FCGF: https://github.com/chrischoy/FCGF
- DINOv2: https://github.com/facebookresearch/dinov2
