# BudgetAny/BudgetPix-MiniT2I

## Resumen

BudgetPix-MiniT2I es un modelo de generacion de imagenes texto-a-imagen en espacio de pixeles, resultado del ajuste fino (finetune) del modelo base MiniT2I mediante la tecnica BudgetPix de tokenizacion adaptativa al computo. Lo desarrolla la comunidad BudgetAny como reimplementacion no oficial del metodo descrito por Kara et al. (2026) en el paper arXiv:2610.12307. Genera imagenes de 512 x 512 pixeles directamente en espacio de pixeles, sin VAE ni tokenizador latente.

La innovacion central es que un unico checkpoint sirve para cualquier presupuesto de tokens. En inferencia se elige cuantos tokens ejecuta el transformer de difusion: un mapa de detalle basado en entropia fusiona primero las regiones mas planas en tokens gruesos y asigna los tokens finos a las zonas con mas detalle. La rejilla densa de referencia es de 1.024 tokens por imagen.

El repositorio incluye dos variantes: MiniT2I-B/16 (260 M parametros, 1,04 GB) y MiniT2I-L/16 (915 M parametros, 3,66 GB). Es relevante porque permite ajustar el coste computacional de generacion por imagen sin reentrenar ni cambiar de pesos, algo poco habitual en difusion texto-a-imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion en espacio de pixeles (base MiniT2I) con tokenizacion adaptativa BudgetPix |
| Parametros totales | 260 M (variante B/16) / 915 M (variante L/16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (text encoder: google/flan-t5-large) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .pt (PyTorch); checksums en SHA256SUMS |

## Arquitectura y entrenamiento

El modelo parte de MiniT2I, un transformer de difusion que opera directamente en espacio de pixeles a 512 x 512 (parches de 16 px, rejilla densa de 1.024 tokens). Sobre esa base se aplica el ajuste fino con BudgetPix, que introduce tokenizacion adaptativa al computo: en cada paso de inferencia un mapa de detalle basado en entropia decide que regiones se agrupan en tokens gruesos (las mas planas) y cuales reciben tokens finos (las mas detalladas). El mismo conjunto de pesos atiende cualquier presupuesto de tokens entre el 25 % de la rejilla y la rejilla densa completa.

El text encoder es google/flan-t5-large, descargado del Hub en el primer uso. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO (en difusion no aplica del mismo modo). El modelo se apoya en el codigo de MiniT2I (minit2i-torch) y en APT. Se trata de una reimplementacion no oficial del metodo, no de un lanzamiento de los autores originales.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 x 512 en espacio de pixeles.
- Presupuesto de tokens configurable en inferencia (`--budget`), desde aproximadamente el 25 % de la rejilla hasta los 1.024 tokens densos.
- Un unico checkpoint para todos los presupuestos: no requiere pesos distintos por nivel de calidad/coste.
- Control de guidance scale (CFG) ajustable; valores recomendados de 6,0 para la variante L y 2,5-5,0 para la B en rejilla densa.
- No se documentan tool calling, agentes, vision de entrada, audio ni modo thinking.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Prototipado rapido de imagenes: usar la variante B/16 con presupuesto reducido (por ejemplo 256-512 tokens) para generar borradores a bajo coste y subir el presupuesto solo en las imagenes que se vayan a conservar.
- Generacion por lotes con presupuesto controlado: fijar `--budget` segun el SLA de latencia del pipeline, ya que el coste por imagen escala con el numero de tokens del transformer.
- Investigacion en tokenizacion adaptativa: comparar la misma imagen generada a distintos presupuestos para estudiar el compromiso calidad/computo del metodo BudgetPix.
- Despliegue en hardware modesto: la variante B/16 (260 M, 1,04 GB) permite experimentar en GPU de consumo con presupuestos bajos.
- Generacion de assets para maquetas y UI: imagenes 512 x 512 de contenido generico donde no se requiere fotorrealismo extremo.
- Reproduccion de resultados academicos: el repo incluye checksums SHA-256 y comandos de muestreo, util para replicar experimentos del paper.
- Fine-tuning posterior: al ser MIT y de tamano contenido, sirve como base para ajustes especificos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de orden de magnitud, los pesos ocupan 1,04 GB (B/16) y 3,66 GB (L/16); a ello hay que sumar el text encoder flan-t5-large y las activaciones, por lo que la variante L/16 probablemente requiere una GPU con al menos 8-12 GB en fp32/fp16 (estimacion no confirmada en la informacion).
- GPU recomendadas: no disponibles. Por tamano, la variante B/16 deberia caber en GPU de consumo (RTX 3060/4060 en adelante) y la L/16 en RTX 3090/4090 o A100/H100, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si para B/16; no confirmado.
- Opciones de despliegue: el codigo oficial de BudgetAny (`python -m budgetpix.minit2i.sample`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Espacio | Contexto/presupuesto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BudgetPix-MiniT2I (L/16) | 915 M | Pixeles 512 px | 1.024 tokens densos, ajustable | MIT | Hugging Face |
| BudgetPix-MiniT2I (B/16) | 260 M | Pixeles 512 px | 1.024 tokens densos, ajustable | MIT | Hugging Face |
| MiniT2I (base) | no disponible | Pixeles 512 px | rejilla densa fija | no disponible | Hugging Face |
| Modelos de difusion latente (p. ej. SD) | no disponible | Latente (VAE) | no aplica | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, espacio de trabajo y licencia.

## Limitaciones y advertencias

- Reimplementacion no oficial: no es un lanzamiento de los autores del paper; la fidelidad al metodo original no esta garantizada.
- Resolucion fija de 512 x 512; no se documenta soporte de otras resoluciones.
- Presupuestos de tokens bajos degradan el detalle en zonas complejas por diseno del metodo (fusion de regiones planas).
- No hay datos publicados de sesgos, tasas de alucinacion visual ni evaluacion cualitativa.
- Idiomas soportados no documentados; el text encoder es flan-t5-large, lo que condiciona el multilingue.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones de los pesos base MiniT2I y del text encoder flan-t5-large.
- Requiere clonar el repositorio de codigo y descargar el text encoder aparte; no es un pipeline listo para `diffusers`.
- El repo tiene muy pocas descargas (32) y cero likes: ecosistema y validacion comunitaria minimos.

## Enlaces

- Hugging Face: https://huggingface.co/BudgetAny/BudgetPix-MiniT2I
- Pagina del proyecto: https://budgetany.github.io/budgetpix/
- Codigo: https://github.com/BudgetAny/BudgetPix/tree/main/budgetpix/minit2i
- Paper: https://arxiv.org/abs/2610.12307
- Organizacion BudgetAny: https://huggingface.co/BudgetAny
- Modelo base MiniT2I: https://huggingface.co/MiniT2I/MiniT2I
- Repositorio MiniT2I: https://github.com/Hope7Happiness/minit2i-torch
- Repositorio APT: https://github.com/rccchoudhury/apt
- Implementacion publica de referencia: https://github.com/budgetpix/BudgetPix-public
