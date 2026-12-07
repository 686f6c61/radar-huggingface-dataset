# fastforks/coatnet-rmlp-1-rw-224-sw-in1k-fp16

## Resumen

`fastforks/coatnet-rmlp-1-rw-224-sw-in1k-fp16` es una conversion a float16 del checkpoint `timm/coatnet_rmlp_1_rw_224.sw_in1k`, un modelo de clasificacion de imagenes de la familia CoAtNet (Convolution + Attention Network) distribuido por el proyecto timm (PyTorch Image Models). No es un modelo nuevo ni reentrenado: es una reempaquetadura de pesos que reduce el tamano del fichero de 166,9 MB a 85,6 MB manteniendo la semantica numerica del original dentro de tolerancias verificadas. El autor de la conversion es el proyecto fastforks, un runner y formato de pesos alternativo, sin vinculacion con los autores originales del modelo.

El modelo resuelve una tarea clasica y bien acotada: clasificacion de imagenes a 224x224 pixeles sobre las 1000 clases de ImageNet-1k. Su relevancia no esta en capacidades generativas (no genera texto, no razona, no hace tool calling), sino en servir como ejemplo de conversion de precision con verificacion byte a byte de los tensores que el runner mantiene en memoria. La arquitectura CoAtNet combina convoluciones y atencion en un transformer hibrido, y esta variante concreta incorpora Relative Multi-Layer Perceptron (RMLP) y pesos preentrenados con la receta SW (Stochastic Weight / recipe de timm) sobre ImageNet-1k.

La ficha debe leerse con esa clave: es un artefacto de infraestructura (pesos cuantizados a fp16) mas que un modelo con model card propia de capacidades. Muchos campos de especificacion estandar (contexto, idiomas, benchmarks publicados en el repo) no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (hibrido convolution + attention) con RMLP, variante `coatnet_rmlp_1_rw_224` |
| Parametros totales | no disponible (el checkpoint ocupa 85,6 MB en fp16, lo que sugiere del orden de decenas de millones de parametros, pero no se da el conteo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | float16 (102 de 422 tensores flotantes en fp16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (clasificacion de imagenes; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`coatnet-rmlp-1-rw-224-sw-in1k-fp16.safetensors`, 85.599.696 bytes) |

## Arquitectura y entrenamiento

CoAtNet es una familia de redes que intercala bloques convolucionales y bloques de atencion para combinar la eficiencia inductiva de las convoluciones con la capacidad de modelado global de la atencion. La variante `rmlp_1_rw_224` corresponde a un tamano "1" (el mas pequeno de la familia), con Relative Multi-Layer Perceptron y pesos preentrenados en ImageNet-1k mediante la receta `sw_in1k` de timm. La entrada es de 224x224 pixeles. No se dispone en la informacion proporcionada del numero exacto de parametros, del numero de tokens de entrenamiento ni de la composicion del dataset mas alla de ImageNet-1k.

La innovacion relevante de este repositorio no esta en el entrenamiento (no hay reentrenamiento: la model card lo indica explicitamente) sino en la conversion de precision. Cada valor float16 es el redondeo del float32 original. Se mantienen en float32 las estadisticas de normalizacion, los embeddings de posicion y token, los tensores 0-d y 1-d, cualquier matriz que float16 alteraria de forma notable (|x| > 65504 o error relativo > 1e-3) y los tensores bajo los prefijos `stages.0.blocks.0.conv1_1x1.`, `stages.0.blocks.1.conv1_1x1.`, `stages.1.blocks.0..5.conv1_1x1.` y `stem.conv1.`, porque el runner de fastforks los computa en float32 (los pliega en una convolucion y los reempaqueta para un kernel). Los nombres de clave, las formas y los tensores enteros no cambian. El script de conversion es determinista (`convert_fp16.py`, commit `ab4505eba`).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k a resolucion 224x224.
- Extraccion de caracteristicas visuales (el checkpoint es un backbone CoAtNet reutilizable para tareas downstream de vision).
- Inferencia en float16 sobre CUDA con el runner de fastforks, con verificacion de identidad byte a byte frente al original float32 para todos los tensores que el runner mantiene.
- Sin soporte de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.
- Sin modo de razonamiento (thinking mode), sin vision multimodal ni audio.

## Casos de uso

- Clasificacion de imagenes en produccion con requisitos de memoria ajustados: al ocupar 85,6 MB en fp16 frente a 166,9 MB en fp32, permite desplegar el clasificador en GPUs de baja VRAM o en entornos con presupuesto de memoria estricto manteniendo la precision del original dentro de las tolerancias verificadas.
- Backbone para transfer learning en vision: el checkpoint CoAtNet puede servir como extractor de caracteristicas congelado o con fine-tuning para tareas de clasificacion especificas (defectos industriales, categorizacion de productos, moderacion de contenido visual).
- Validacion de pipelines de cuantizacion: sirve como caso de referencia para comprobar que un conversor fp16 preserva la salida del modelo original (la model card documenta el test golden con cotas de error de logits).
- Prototipado rapido en notebooks y entornos de investigacion: el tamano reducido y el formato safetensors estandar facilitan la carga con `load_state_dict` sin depender de fastforks.
- Benchmarking de runners alternativos: util para comparar el rendimiento de fastforks (modo portable y modo kernels) frente a PyTorch estandar en la misma GPU.
- Educacion y auditoria de artefactos de modelos: ejemplo documentado de conversion de precision con trazabilidad de hashes SHA-256 y criterios explicitos de que tensores se mantienen en float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificacion de equivalencia numerica entre este fichero y el original float32:

| Modo | Este fichero: error medio / maximo (logits) | Original: error medio / maximo (logits) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,001461 / 0,006254 (cota 0,0024 / 0,011) | 0,001461 / 0,006254 (cota 0,0024 / 0,011) | identica | PASS |
| kernels | 0,001805 / 0,007054 (cota 0,0024 / 0,011) | 0,001805 / 0,007054 (cota 0,0024 / 0,011) | identica | PASS |

Verificacion realizada el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130. No se aportan metricas de exactitud (top-1, top-5) en esta informacion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos ocupa 85,6 MB en fp16 y el modelo es de escala pequena (variante "1" de CoAtNet), por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con soporte CUDA y float16; la verificacion se realizo en una RTX 5060 Ti. Tambien deberia ejecutarse en CPU, aunque sin las ventajas de fp16.
- Cabe en GPU consumer: si, practicamente en todas las GPU consumer con soporte fp16 (serie RTX 20xx en adelante, y muchas anteriores).
- Opciones de despliegue: runner de fastforks (modos portable y kernels), o carga estandar con `load_state_dict` en PyTorch/timm (que castea los tensores fp16 al dtype del modelo). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificacion de imagenes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (exactitud, latencia) de este checkpoint ni de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible. A modo cualitativo:

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| coatnet-rmlp-1-rw-224-sw-in1k-fp16 (este) | no disponible | 224x224 | Apache-2.0 | Hugging Face (fastforks) | Conversion fp16 verificada del checkpoint timm |
| timm/coatnet_rmlp_1_rw_224.sw_in1k (original) | no disponible | 224x224 | Apache-2.0 | Hugging Face (timm) | Pesos float32, 166,9 MB |
| Otras variantes CoAtNet de timm (p. ej. `coatnet_0_rw_224`, `coatnet_2_rw_224`) | no disponible | 224x224 | Apache-2.0 | Hugging Face (timm) | Distintos tamanos de la misma familia; no comparadas numericamente aqui |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni agentes. Cualquier uso en esos escenarios es inadecuado.
- Solo clasifica imagenes de ImageNet-1k (1000 clases). Fuera de ese dominio requiere fine-tuning o uso como backbone.
- La conversion fp16 mantiene 320 de 422 tensores flotantes en float32; el ahorro de memoria es parcial (85,6 MB frente a 166,9 MB) y no debe esperarse una reduccion a la mitad exacta del coste computacional.
- La equivalencia numerica esta verificada para el runner de fastforks en CUDA con la version de torch indicada; otros entornos pueden arrojar diferencias no documentadas.
- Riesgo de sesgos y alucinacion: no aplica en el sentido de modelos generativos, pero el clasificador hereda los sesgos de ImageNet-1k en las categorias y en el desbalance del dataset original.
- Licencia Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales; la conversion fp16 es de los mantenedores de fastforks. El repositorio incluye `LICENSE` (texto Apache-2.0) y `NOTICE` describiendo el cambio.
- fastforks no esta afiliado a los autores del modelo; para uso en produccion conviene evaluar si el checkpoint original en float32 es preferible por trazabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/coatnet-rmlp-1-rw-224-sw-in1k-fp16
- Modelo base (timm): https://huggingface.co/timm/coatnet_rmlp_1_rw_224.sw_in1k/tree/9e4f35a894dfe30d1081408813f40be658e986e8
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` en el repositorio fastforks (commit `ab4505eba`)
- Referencia de licencia timm: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k
