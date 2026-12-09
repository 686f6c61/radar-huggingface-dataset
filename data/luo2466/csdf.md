# luo2466/csdf

## Resumen

CSDF (Content-Style Dual-View Framework) es un checkpoint de deteccion de texto revisado por maquinas, presentado en el articulo "What and How: A Content-Style Dual-View Framework for Machine-Revised Text Detection" (AAAI 2027) por investigadores de la Universidad Sun Yat-sen. No es un modelo generativo: es un sistema de clasificacion construido sobre un backbone congelado EleutherAI/gpt-neo-2.7B al que se le anaden dos adaptadores LoRA especificos de vista (estilo y contenido) y un modulo de modelado jerarquico de contenido de 256 dimensiones.

El modelo aborda un problema concreto de la era de los LLM: distinguir texto original de texto que ha sido "pulido" o reescrito por un modelo como GPT-3.5, un escenario mas dificil que la deteccion clasica de texto generado desde cero, porque el contenido semantico se preserva y solo cambia la forma. La propuesta separa precisamente esas dos senales (que se dice y como se dice) mediante dos vistas entrenadas de forma independiente y combinadas con pesos fijos.

Es relevante por su caracter de investigacion reproducible: los componentes entrenables ocupan solo unos 28 MB sobre un backbone de 2.7B parametros congelado, y el entrenamiento se realizo sobre 500 pares de muestras pulidas con GPT-3.5 durante 2 epocas. El repositorio pesa 21.8 GB, coherente con almacenar los pesos completos del backbone ademas de los adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-Neo) con backbone congelado y dos adaptadores LoRA especificos de vista + modulo de modelado jerarquico de contenido |
| Parametros totales | 2.7B en el backbone (congelado); ~28 MB de componentes entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de gpt-neo-2.7B, 2048 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 21.8 GB; incluye pesos del backbone y adaptadores LoRA) |

## Arquitectura y entrenamiento

El sistema parte de EleutherAI/gpt-neo-2.7B como extractor de representaciones congelado. Sobre el se entrenan dos ramas LoRA independientes, una orientada al estilo (rank 8, alpha 32, dropout 0.1) y otra orientada al contenido (mismos hiperparametros LoRA mas un modulo de modelado jerarquico de contenido de 256 dimensiones con agregacion "All + add"). La rama de estilo incorpora ademas un normalizador sigmoide ajustado sobre el conjunto de entrenamiento con parametros T = 30.2300 y t* = -25.6104. Las dos vistas se combinan mediante pesos gamma1 = 0.3, gamma2 = 0.5 y omega = 0.3.

El entrenamiento se realizo sobre 500 pares de muestras pulidas con GPT-3.5, durante 2 epocas, con tasa de aprendizaje 1e-4 y semilla 42. No se documenta en la informacion disponible el volumen total de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables, al tratarse de un clasificador). La innovacion principal es la separacion explicita de las senales de contenido y estilo en dos vistas con adaptadores dedicados, en lugar de un unico clasificador sobre la representacion completa.

## Capacidades

- Deteccion de texto revisado por maquinas: clasifica si un texto ha sido pulido o reescrito por un LLM preservando el contenido original.
- Deteccion de texto generado por IA en sentido amplio (tag ai-text-detection del repositorio).
- Analisis dual de contenido y estilo: dos ramas independientes que permiten interpretar por separado la senal semantica y la estilistica.
- Extraccion de representaciones a partir del backbone GPT-Neo-2.7B congelado.
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es un modelo discriminativo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Moderacion de contenido academico: detectar si un manuscrito o abstract ha sido reescrito por un LLM antes de su envio, usando la vista de estilo para identificar patrones de pulido tipicos de GPT-3.5.
- Verificacion de originalidad en plataformas editoriales: integrar el clasificador en el pipeline de recepcion de articulos para marcar textos sospechosos de revision automatica y derivarlos a revision humana.
- Auditoria de contenido en entornos educativos: analizar entregas de alumnos donde el contenido es correcto pero la forma sugiere reescritura por IA, aprovechando la separacion contenido-estilo.
- Investigacion en deteccion de IA: servir como checkpoint de referencia reproducible (500 pares, semilla fija, hiperparametros documentados) para comparar nuevas tecnicas de deteccion de texto revisado.
- Analisis forense de documentos: clasificar lotes de textos corporativos o legales para identificar cuales han pasado por un proceso de pulido automatico antes de su publicacion.
- Construccion de datasets de deteccion: usar las dos vistas y sus puntuaciones como senal auxiliar para etiquetar pares original-pulido en la creacion de corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone es de 2.7B parametros; en fp16 requiere aproximadamente 5.4 GB solo para pesos, mas overhead de activaciones y del modulo de contenido. Los adaptadores anaden un coste marginal (~28 MB).
- GPU recomendadas: A100, H100 o L40S para procesamiento por lotes; RTX 4090 o RTX 3090 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM o mas en fp16; en cuantizacion de 8 bits cabria en GPUs de 6-8 GB (la cuantizacion no esta documentada por el autor).
- Opciones de despliegue: al ser un checkpoint con backbone GPT-Neo y adaptadores LoRA, es compatible en principio con frameworks de inferencia estandar (PyTorch/Hugging Face Transformers, vLLM, TGI); el autor remite al repositorio de GitHub para instrucciones de instalacion y evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CSDF (este modelo) | 2.7B backbone + ~28 MB adaptadores | No disponible | Deteccion de texto revisado por maquinas con vistas de contenido y estilo | Apache 2.0 | Hugging Face + GitHub |
| Detectores clasicos de texto IA (p. ej. clasificadores RoBERTa fine-tuned) | ~125M-355M | 512 | Clasificacion binaria sobre representacion unica | Variable | Multiples en Hugging Face |
| GPT-Neo-2.7B (modelo base) | 2.7B | 2048 | Generacion de texto | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado sobre solo 500 pares de muestras pulidas con GPT-3.5: la generalizacion a otros modelos de pulido (GPT-4, Claude, Gemini, modelos abiertos) o a otros dominios no esta validada en la informacion disponible.
- Riesgo de sesgo hacia el estilo de GPT-3.5: la vista de estilo puede sobrerreaccionar o infrareaccionar ante reescrituras de otros sistemas.
- Alucinacion no aplicable como tal (modelo discriminativo), pero si riesgo de falsos positivos y falsos negativos en la clasificacion.
- Idiomas soportados no documentados; el backbone GPT-Neo esta entrenado principalmente en ingles, por lo que el rendimiento en castellano es incierto.
- Ventana de contexto heredada del backbone (2048 tokens en GPT-Neo-2.7B, no confirmada en la model card): textos mas largos requeriran truncamiento o segmentacion.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint depende de los terminos del modelo base EleutherAI/gpt-neo-2.7B.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad en el momento de la consulta.
- El articulo esta asociado a AAAI 2027; conviene verificar la version final de la publicacion antes de citar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/luo2466/csdf
- Repositorio GitHub oficial: https://github.com/12sakura/CSDF
- Modelo base: https://huggingface.co/EleutherAI/gpt-neo-2.7B
