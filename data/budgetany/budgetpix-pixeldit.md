# BudgetAny/BudgetPix-PixelDiT

## Resumen

BudgetPix-PixelDiT es un modelo de generacion texto-a-imagen de 1.307 millones de parametros (1,3 B) que opera directamente en espacio de pixeles a 1024 x 1024, construido como un fine-tune del modelo PixelDiT-T2I 1.3B de NVIDIA. Lo desarrolla la comunidad BudgetAny, una reimplementacion publica y no oficial del metodo BudgetPix (Kara et al., 2026), que introduce tokenizacion adaptativa al presupuesto de computo: un mismo checkpoint puede ejecutarse con distintos numeros de tokens por imagen, desde una rejilla densa de 4.096 tokens hasta presupuestos reducidos.

La innovacion central es que, en lugar de reentrenar el modelo para cada nivel de computo, un mapa de detalle basado en entropia fusiona primero las regiones mas planas en tokens gruesos y asigna los tokens finos a las zonas con mas detalle. Asi, el mismo conjunto de pesos sirve para todos los presupuestos, lo que permite ajustar latencia y calidad en inferencia sin cambiar de modelo.

Es relevante ahora porque ofrece un mecanismo practico de control de coste en difusion de imagen en espacio de pixeles, una alternativa a los modelos latentes dominantes. El repo ocupa 5,2 GB, usa el text encoder Gemma-2-2b-it y se distribuye bajo la licencia NVIDIA NSCLv1, heredada del modelo base, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) en espacio de pixeles con tokenizacion adaptativa al presupuesto (BudgetPix) |
| Parametros totales | 1.307 M (1,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (text encoder Gemma-2-2b-it) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA License (NSCLv1), solo uso no comercial |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo parte de PixelDiT-T2I 1.3B de NVIDIA, un diffusion transformer que genera imagenes de 1024 x 1024 directamente en espacio de pixeles, sin autoencoder latente. Sobre esa base se aplica el fine-tune BudgetPix, que introduce una tokenizacion adaptativa: en lugar de procesar siempre la rejilla densa completa de 4.096 tokens, un mapa de detalle basado en entropia decide que regiones se representan con tokens finos y cuales se agrupan en tokens gruesos. El resultado es un unico conjunto de pesos que admite cualquier presupuesto de tokens en inferencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o etapas de alineacion adicionales. El text encoder es Efficient-Large-Model/gemma-2-2b-it, que se descarga del Hub en el primer uso. El muestreo usa por defecto una escala de guidance de 2,75, que sube a aproximadamente 4,5 cuando se trabaja al 25 % de la rejilla de tokens. La implementacion se apoya en PixelDiT (NVlabs) y en APT (rccchoudhury/apt).

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 x 1024 en espacio de pixeles.
- Control del presupuesto de computo en inferencia: el parametro `--budget` fija el numero de tokens por imagen (4.096 es la rejilla densa).
- Un unico checkpoint sirve para todos los presupuestos de tokens, sin reentrenar.
- Asignacion de detalle guiada por entropia: tokens finos en zonas complejas, tokens gruesos en regiones planas.
- Ajuste de la escala de guidance segun el presupuesto para mantener calidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se documentan idiomas del text encoder en la ficha).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de imagenes en produccion con presupuesto variable: usar el mismo checkpoint con un presupuesto alto (4.096 tokens) para imagenes finales y uno bajo (p. ej. 1.024 tokens) para borradores o miniaturas, ajustando latencia y coste sin cambiar de modelo.
- Prototipado rapido de pipelines texto-a-imagen: el modo de bajo presupuesto permite iterar sobre prompts y composiciones a menor coste antes de lanzar la generacion densa.
- Investigacion en tokenizacion adaptativa: sirve como referencia reproducible para estudiar como afecta el presupuesto de tokens a la calidad en difusion de espacio de pixeles.
- Generacion de contenido visual en entornos con recursos limitados: al reducir tokens por imagen, el modelo puede desplegarse en hardware mas modesto que un modelo denso equivalente.
- Herramientas creativas interactivas: la posibilidad de elegir presupuesto permite ofrecer vistas previas rapidas y renderizados finales dentro de la misma aplicacion.
- Experimentacion academica con modelos de difusion en espacio de pixeles: al ser una reimplementacion abierta del metodo BudgetPix sobre PixelDiT, facilita comparaciones y extensiones.
- Generacion por lotes con coste controlado: en lotes grandes se puede bajar el presupuesto para equilibrar throughput y calidad segun el destino de las imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 5,23 GB en precision de entrenamiento, por lo que en fp16/bf16 se requiere al menos ese orden de magnitud mas el text encoder Gemma-2-2b-it y los buffers de activacion.
- El text encoder Gemma-2-2b-it anade requisitos adicionales de memoria que no se detallan en la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el peso del checkpoint sugiere que podria caber en GPUs con 16-24 GB, pero no se documenta.
- Opciones de despliegue: la model card solo documenta el script `budgetpix.pixeldit.sample` del repositorio BudgetPix; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible; dependen del presupuesto de tokens elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Espacio | Contexto / resolucion | Presupuesto adaptativo | Licencia |
|---|---|---|---|---|---|
| BudgetPix-PixelDiT | 1,3 B | Pixeles | 1024 x 1024 | Si (tokens por imagen) | NSCLv1, no comercial |
| PixelDiT-T2I 1.3B (NVIDIA) | 1,3 B | Pixeles | 1024 x 1024 | No | NSCLv1, no comercial |
| Modelos de difusion latente (p. ej. SDXL) | no disponible | Latente | 1024 x 1024 | No | varía segun modelo |

La comparacion con modelos de difusion latente es cualitativa: la informacion disponible no incluye metricas que permitan contrastar rendimiento numerico frente a alternativas.

## Limitaciones y advertencias

- Licencia NSCLv1: permite solo uso no comercial; cualquier despliegue comercial requiere atencion a los terminos de NVIDIA.
- Es una reimplementacion no oficial y de comunidad, no un lanzamiento oficial de BudgetPix ni de NVIDIA.
- No se documentan sesgos conocidos del modelo ni del text encoder.
- Riesgo de alucinacion visual y de mala adherencia al prompt en presupuestos de tokens muy bajos, donde se agrupan regiones y se pierde detalle.
- No se documentan idiomas soportados; el comportamiento multilingue depende del text encoder Gemma-2-2b-it y no esta verificado.
- No hay datos publicados de benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Requiere descargar el text encoder desde el Hub en el primer uso, lo que anade una dependencia externa.
- El formato de pesos es .pt de PyTorch; no se ofrecen variantes GGUF ni cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BudgetAny/BudgetPix-PixelDiT
- Pagina del proyecto: https://budgetany.github.io/budgetpix/
- Codigo: https://github.com/BudgetAny/BudgetPix/tree/main/budgetpix/pixeldit
- Paper: https://arxiv.org/abs/2610.12307
- Organizacion BudgetAny: https://huggingface.co/BudgetAny
- Modelo base: https://huggingface.co/nvidia/PixelDiT-1300M-1024px
- Repositorio PixelDiT: https://github.com/NVlabs/PixelDiT
- Repositorio APT: https://github.com/rccchoudhury/apt
- Text encoder: https://huggingface.co/Efficient-Large-Model/gemma-2-2b-it
