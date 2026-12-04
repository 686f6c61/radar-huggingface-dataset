# JoaoZaokk/lfm3-vl-2b-ultra-versions-under-evaluation

## Resumen

Este repositorio aloja una coleccion de checkpoints LoRA (adaptadores PEFT) entrenados sobre el modelo base LiquidAI/LFM3-VL-2B, un modelo vision-lenguaje de 2 mil millones de parametros desarrollado por Liquid AI. El autor del repositorio es JoaoZaokk y los artefactos se publican bajo la etiqueta "under-evaluation", lo que indica que son versiones experimentales en fase de evaluacion, no modelos listos para produccion. El pipeline declarado es image-text-to-text, es decir, entrada conjunta de imagen y texto con salida de texto.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un lanzamiento oficial, sino de adaptadores de investigacion sobre un modelo base ya existente. El interes practico esta en que LFM3-VL-2B es un modelo compacto de la familia Liquid Foundation Models, disenado para despliegue eficiente en entornos con recursos limitados, y estos adaptadores LoRA permiten especializarlo sin reentrenar el modelo completo. El repositorio tiene 4,4 GB de tamano, acceso restringido (gated) y cero descargas en el momento de la consulta.

No se dispone de informacion publica sobre el dataset de entrenamiento de los adaptadores, la metodologia de ajuste ni resultados de evaluacion. La ficha se limita, por tanto, a documentar lo que consta en la metadata del repositorio y las caracteristicas conocidas del modelo base, marcando como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelo base vision-lenguaje LiquidAI/LFM3-VL-2B |
| Parametros totales | 2 mil millones (modelo base); parametros del adaptador: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors (adaptadores LoRA) |
| Idiomas soportados | Portugues (pt), ingles (en) |
| Licencia | lfm1.0 (licencia propia de Liquid AI, etiquetada como "other") |
| Formato de pesos | safetensors (adaptadores LoRA, libreria peft) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA (Low-Rank Adaptation) gestionados mediante la libreria PEFT, no pesos completos del modelo. Esto significa que el artefacto publicado son matrices de bajo rango que se combinan con los pesos congelados de LiquidAI/LFM3-VL-2B en tiempo de inferencia. La arquitectura subyacente corresponde al modelo base de Liquid AI, un sistema vision-lenguaje de 2 mil millones de parametros, pero la informacion proporcionada no detalla su diseno interno (tipo de transformer, mecanismo de atencion, codificador visual ni estrategia de fusion multimodal).

No se dispone de datos sobre el proceso de entrenamiento de los adaptadores: numero de tokens, composicion del dataset, uso de RLHF o DPO, hiperparametros LoRA (rango, alpha, modulos objetivo) ni duracion del ajuste. La etiqueta "under-evaluation" y "research-checkpoints" sugiere que se trata de iteraciones experimentales sin validacion publica. Tampoco consta informacion sobre innovaciones tecnicas especificas del modelo base en esta ficha, mas alla de su pertenencia a la familia LFM de Liquid AI.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): el modelo base acepta pares imagen-texto y produce respuestas textuales.
- Comprension de imagenes y respuesta a preguntas visuales, segun el pipeline declarado del modelo base.
- Capacidades multilingues limitadas a portugues e ingles segun la metadata del repositorio.
- Ajuste especializado mediante LoRA: los adaptadores pueden modificar el comportamiento del modelo base en dominios concretos, aunque no se documenta en que direccion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision avanzada o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes visuales en portugues e ingles: cargando el adaptador sobre LFM3-VL-2B se puede experimentar con respuestas a consultas sobre imagenes en ambos idiomas, aprovechando el soporte bilingue declarado.
- Investigacion en ajuste eficiente: el repositorio sirve como referencia para estudiar como afectan distintos checkpoints LoRA al comportamiento de un modelo vision-lenguaje de 2B, comparando versiones "under-evaluation".
- Evaluacion comparativa de adaptadores: al tratarse de multiples versiones de un mismo ajuste, resulta util para medir variabilidad entre checkpoints y seleccionar el mejor candidato antes de un despliegue.
- Educacion y demos de vision-lenguaje: el tamano compacto del modelo base (2B) permite ejecutar demostraciones en hardware modesto, y el adaptador anade especializacion sin aumentar el coste de inferencia de forma significativa.
- Clasificacion y descripcion de imagenes en entornos con recursos limitados: el modelo base de 2B es adecuado para tareas de captioning o VQA en dispositivos con VRAM reducida, y el LoRA puede orientarlo a un dominio concreto.
- Base para pipelines de investigacion reproducibles: al estar los adaptadores en safetensors y libreria peft, se integran facilmente en flujos de experimentacion con Hugging Face Transformers y PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en precision completa (fp16) requiere aproximadamente 4-5 GB solo para pesos; con cuantizacion a 8 bits o 4 bits puede reducirse a unos 2-3 GB. Los adaptadores LoRA anaden una sobrecarga minima (del orden de decenas o cientos de MB, segun rango).
- GPU recomendadas: el modelo base cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) en fp16; para cuantizacion 4 bits bastaria con 6-8 GB de VRAM.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con al menos 8 GB de VRAM, especialmente con cuantizacion.
- Opciones de despliegue: Hugging Face Transformers con PEFT para cargar el adaptador; llama.cpp u Ollama si se convierte el modelo base a GGUF (los adaptadores LoRA requeririan conversion adicional, no disponible); vLLM y TGI para el modelo base, con soporte de adaptadores variable segun version.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B (base) | 2B | No disponible | lfm1.0 | Hugging Face (LiquidAI) |
| Qwen2-VL-2B | 2B | 32K (segun documentacion publica) | Apache 2.0 | Hugging Face |
| SmolVLM-2B | 2B | 8K (segun documentacion publica) | Apache 2.0 | Hugging Face |
| PaliGemma-3B | 3B | 8K (segun documentacion publica) | Gemma license | Hugging Face |

Los datos de contexto y licencia de los modelos alternativos provienen de documentacion publica general y pueden variar; no se dispone de comparativas de rendimiento verificadas entre estos modelos y el adaptador de esta ficha, por lo que no se incluyen metricas comparativas. El adaptador aqui descrito no es un modelo autonomo, sino una especializacion del base, por lo que la comparativa directa con modelos completos es limitada.

## Limitaciones y advertencias

- Repositorio en fase "under-evaluation": los checkpoints son experimentales y no han pasado validacion publica; no se recomienda su uso en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatico en pipelines.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Licencia lfm1.0: es una licencia propia de Liquid AI con posibles restricciones para uso comercial; debe revisarse antes de cualquier despliegue.
- Idiomas limitados a portugues e ingles: no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado por la falta de evaluacion del adaptador.
- Sesgos conocidos: no documentados; el modelo base puede heredar sesgos de sus datos de entrenamiento, no disponibles en esta ficha.
- Limitaciones de contexto: no se dispone de la longitud de contexto del modelo base ni de como la afecta el adaptador.
- Sin informacion sobre el dataset de ajuste: imposible evaluar que dominio cubre el LoRA ni su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JoaoZaokk/lfm3-vl-2b-ultra-versions-under-evaluation
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Pagina de Liquid AI: https://www.liquid.ai/
- Libreria PEFT: https://huggingface.co/docs/peft
