# BudgetAny/BudgetPix-JiT

## Resumen

BudgetPix-JiT es un modelo de generacion de imagenes en espacio de pixeles (pixel-space diffusion) desarrollado por la comunidad BudgetAny como reimplementacion no oficial del metodo BudgetPix (Kara et al., 2026). Se trata de un fine-tune del modelo JiT (Just image Transformers) de LTH14, un diffusion transformer que genera imagenes clase-condicionales de ImageNet directamente en pixeles, sin VAE ni tokenizador latente. La innovacion clave es la tokenizacion adaptativa al presupuesto de computo: un mismo checkpoint puede ejecutarse con distinto numero de tokens por imagen segun los recursos disponibles.

El modelo incorpora un mapa de detalle basado en entropia que fusiona primero las regiones mas planas en tokens gruesos y asigna los tokens finos a las zonas con mas detalle. De este modo, los mismos pesos sirven para cualquier presupuesto de tokens, desde un 25 % de la rejilla densa hasta la rejilla completa de 256 tokens. El repositorio incluye cuatro variantes: JiT-B/16 a 256 px (134 M parametros), JiT-B/32 a 512 px (136 M), JiT-L/16 a 256 px (462 M) y JiT-L/32 a 512 px (465 M).

Es relevante para investigadores que quieran explorar inferencia con presupuesto de computo variable en difusion pixel-space sin reentrenar, y para quienes necesiten generar imagenes de ImageNet con control fino del coste de inferencia. Su licencia MIT y su tamano contenido (0,53-1,86 GB por checkpoint) lo hacen accesible en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer en espacio de pixeles (JiT, Just image Transformers) con tokenizacion adaptativa BudgetPix |
| Parametros totales | 134 M (B/16 256 px), 136 M (B/32 512 px), 462 M (L/16 256 px), 465 M (L/32 512 px) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; genera imagenes con presupuesto de 256 tokens densos por imagen) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo de generacion de imagenes, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch, fp32, pesos EMA del modelo completo) |
| Resolucion | 256 px (variantes /16) y 512 px (variantes /32) |
| Clases | ImageNet, clase-condicional |
| Presupuesto de tokens | Configurable en inferencia (256 = rejilla densa) |
| Modelo base | LTH14/JiT (fine-tune) |

## Arquitectura y entrenamiento

El modelo se basa en JiT (Just image Transformers), un diffusion transformer que opera directamente sobre pixeles en lugar de latentes, eliminando la necesidad de un VAE. Sobre esta base, BudgetPix anade modulos de tokenizacion adaptativa al presupuesto de computo: un mapa de detalle derivado de la entropia determina que regiones de la imagen se representan con tokens gruesos y cuales con tokens finos. El checkpoint publicado contiene los pesos EMA del modelo completo adaptado (backbone mas modulos anadidos) en fp32.

El entrenamiento parte de los pesos de JiT y aplica un fine-tune con el metodo BudgetPix, de modo que un unico conjunto de pesos aprende a operar bajo distintos presupuestos de tokens. El modelo esta construido sobre JiT y APT (Adaptive Patch Tokenization). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de ImageNet) ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de difusion de imagenes).

## Capacidades

- Generacion de imagenes clase-condicionales de ImageNet en espacio de pixeles.
- Inferencia con presupuesto de tokens variable: el mismo checkpoint funciona con distinto numero de tokens por imagen (256 = rejilla densa).
- Tokenizacion adaptativa por entropia: asignacion de tokens finos a regiones detalladas y tokens gruesos a regiones planas.
- Resoluciones de 256 px y 512 px segun la variante.
- Control de guidance scale en muestreo (por defecto 3,0; en torno a 6,0 para el 25 % de la rejilla en los modelos de 512 px).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues, de vision por comprension, audio ni modo thinking.

## Casos de uso

- Investigacion en difusion pixel-space: sirve como banco de pruebas para estudiar el compromiso entre presupuesto de tokens y calidad de imagen, ya que un unico checkpoint cubre todos los presupuestos.
- Generacion de imagenes de ImageNet para aumento de datos: permite sintetizar muestras clase-condicionales a 256 o 512 px para entrenar clasificadores o detectores con datos adicionales.
- Inferencia en hardware con recursos limitados: las variantes B (134-136 M) permiten generar imagenes en GPUs de gama media ajustando el presupuesto de tokens a la VRAM disponible.
- Experimentos de eficiencia computacional: comparar la calidad de salida con 64, 128 o 256 tokens por imagen sobre los mismos pesos para analizar el coste-calidad de la tokenizacion adaptativa.
- Reproduccion de resultados academicos: al ser una reimplementacion abierta del paper BudgetPix, permite verificar y extender sus resultados sin depender de un release oficial.
- Prototipado de pipelines de generacion condicionada por clase: integracion en scripts de muestreo (`python -m budgetpix.jit.sample`) para generar lotes de clases especificas de ImageNet.
- Docencia y divulgacion: ejemplo practico de diffusion transformers en espacio de pixeles con control de computo, adecuado para cursos sobre modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: las variantes B (0,53-0,54 GB de pesos en fp32) requieren del orden de 2-4 GB de VRAM incluyendo activaciones a 256 tokens; las variantes L (1,85-1,86 GB) requieren aproximadamente 4-8 GB. Estimaciones orientativas, no confirmadas en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para las variantes L; las variantes B caben en GPUs de consumo como RTX 3060 o superiores.
- Cabe en GPU de consumo: si, tanto las variantes B como las L en GPUs de gama media-alta (RTX 3060, 4060, 4090, etc.).
- Opciones de despliegue: scripts de muestreo del repositorio BudgetAny/BudgetPix (`budgetpix.jit.sample`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. El coste escala con el presupuesto de tokens elegido y con el tamano del modelo (B frente a L) y la resolucion (256 frente a 512 px).

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Espacio | Presupuesto de tokens variable | Licencia |
|---|---|---|---|---|---|
| BudgetPix-JiT (B) | 134-136 M | 256 / 512 px | Pixeles | Si | MIT |
| BudgetPix-JiT (L) | 462-465 M | 256 / 512 px | Pixeles | Si | MIT |
| JiT (modelo base, LTH14) | no disponible | no disponible | Pixeles | No | no disponible en la informacion |
| DiT clasico | no disponible | no disponible | Latente (VAE) | No | no disponible en la informacion |

La comparativa cuantitativa con alternativas (calidad FID, throughput) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una reimplementacion no oficial: no procede de los autores originales de BudgetPix y puede diferir del release oficial en resultados.
- Modelo exclusivamente de generacion de imagenes clase-condicionales de ImageNet; no es un modelo de lenguaje ni admite prompts en texto libre.
- No se documentan sesgos especificos, pero al entrenarse sobre ImageNet hereda los sesgos y desequilibrios de dicho dataset.
- Riesgo de artefactos en regiones de bajo detalle cuando se usa un presupuesto de tokens muy reducido; la calidad decae al alejarse de la rejilla densa de 256 tokens.
- El ajuste de guidance depende del presupuesto: usar el valor por defecto (3,0) con presupuestos muy bajos puede degradar la calidad; en los modelos de 512 px se recomienda en torno a 6,0 al 25 % de la rejilla.
- Pesos publicados solo en fp32 y formato `.pth`; no hay versiones cuantizadas ni GGUF, lo que limita el despliegue en entornos con restricciones de memoria.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base JiT y de los datos de entrenamiento (ImageNet tiene sus propias restricciones de uso).
- Sin datos de benchmarks publicados, por lo que no es posible validar la calidad frente a alternativas sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/BudgetAny/BudgetPix-JiT
- Pagina del proyecto: https://budgetany.github.io/budgetpix/
- Codigo (BudgetPix): https://github.com/BudgetAny/BudgetPix/tree/main/budgetpix/jit
- Paper: https://arxiv.org/abs/2610.12307
- Organizacion BudgetAny en Hugging Face: https://huggingface.co/BudgetAny
- Repositorio publico de referencia: https://github.com/budgetpix/BudgetPix-public
- JiT (modelo base): https://github.com/LTH14/JiT
- APT (Adaptive Patch Tokenization): https://github.com/rccchoudhury/apt
