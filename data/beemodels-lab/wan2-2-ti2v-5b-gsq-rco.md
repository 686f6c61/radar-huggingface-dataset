# beemodels-lab/Wan2.2-TI2V-5B-GSQ-RCO

## Resumen

Wan2.2-TI2V-5B-GSQ-RCO es una compresión experimental del modelo de difusión de vídeo Wan2.2-TI2V-5B, publicada por beemodels-lab en Hugging Face. Se trata de un artefacto de investigación, no de un lanzamiento oficial, cuyo objetivo es evaluar si las asignaciones discretas aprendidas y la asignación de precisión mixta (mixed-precision) ayudan a los modelos de difusión de vídeo a anchos de bit bajos. El modelo base, Wan2.2-TI2V-5B, es un transformer de difusión (DiT) para generación de vídeo a partir de imagen y texto, con aproximadamente 5.680 millones de parámetros.

La compresión combina dos técnicas: RCO, que asigna un ancho de bit por bloque DiT bajo un presupuesto medio exacto, y GSQ, que parte de una solución GPTQ calculada a partir de estadísticas de Hessian de calibración y entrena un vector de logits Gumbel-Softmax sobre desplazamientos locales para cada peso. El resultado es un modelo cuantizado a 3,5 bits por peso (bpw) en el DiT, con 15 bloques a 3 bits y 15 bloques a 4 bits.

Es relevante ahora porque demuestra que una asignación de precisión mixta por bloque puede mantener la calidad del modelo completo muy por encima de una línea base uniforme de 3 bits con el mismo presupuesto medio, lo que abre la puerta a ejecutar modelos de vídeo de 5B en hardware más modesto. El repositorio ocupa 9,7 GB e incluye pesos en formato GGUF para su uso con stable-diffusion.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para generacion de video imagen-texto |
| Parametros totales | 5.680.910.336 (5,68B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precision mixta: 15 bloques a 3 bits y 15 bloques a 4 bits (3,5 bpw en el DiT); T5 q8_0 para el encoder de texto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (DiT); requiere encoder T5 q8_0 y VAE Wan2.2 en GGUF |

## Arquitectura y entrenamiento

El modelo base Wan2.2-TI2V-5B es un transformer de difusion (DiT) disenado para generar video a partir de una imagen y un prompt de texto. La compresion GSQ-RCO actua sobre los pesos del DiT: RCO (asignacion de ancho de bit por bloque) fija un ancho de bit por cada bloque DiT bajo un presupuesto medio exacto, dando como resultado 15 bloques a 3 bits y 15 bloques a 4 bits, es decir, 3,5 bpw de media. GSQ parte de una solucion GPTQ calculada a partir de estadisticas de Hessian de calibracion y entrena un vector de logits Gumbel-Softmax sobre desplazamientos locales para cada peso; todos los pesos de un bloque se optimizan conjuntamente con el optimizador Lion.

El calendario de entrenamiento usa 22 pasos, temperatura de 2,0 a 0,15 y escala de logits de 100 a 320. La calibracion es sintetica y el calendario esta acortado respecto al recetario completo de los papers originales, por lo que el autor indica que el resultado debe leerse como "reduced-faithful" y no como la receta completa. No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset, ya que esta ficha describe la compresion y no el modelo original.

## Capacidades

- Generacion de video a partir de imagen y texto (image-text-to-video): el modelo toma una imagen de referencia y un prompt textual para producir una secuencia de video.
- Difusion de video con transformer (DiT): adecuado para sintesis de video de corta duracion.
- Cuantizacion de precision mixta por bloque: permite ejecutar el modelo con menor huella de memoria que la version completa.
- Compatibilidad con stable-diffusion.cpp: se ejecuta junto con el encoder T5 q8_0 y el VAE Wan2.2 en GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento (thinking); no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de video a partir de imagen en estaciones de trabajo con GPU de consumo: la compresion a 3,5 bpw reduce la huella del DiT y permite ejecutar el modelo con stable-diffusion.cpp en hardware mas modesto que la version completa de 5B.
- Prototipado de pipelines de video generativo: util para validar flujos de image-text-to-video antes de invertir en la version sin cuantizar.
- Investigacion en cuantizacion de modelos de difusion: sirve como artefacto para comparar asignaciones de precision mixta (RCO) frente a cuantizacion uniforme a 3 bits con el mismo presupuesto.
- Experimentos de destilacion y calibracion: el uso de calibracion sintetica y calendarios acortados permite estudiar el impacto de recetas reducidas en la calidad final.
- Despliegue en entornos con VRAM limitada: al requerir el DiT en GGUF junto con T5 q8_0 y VAE, se puede integrar en servidores con menos memoria que la version original.
- Evaluacion comparativa de tecnicas GSQ y GPTQ: el repositorio documenta la diferencia de calidad frente a una linea base uniforme de 3 bits, lo que lo hace util para benchmarking interno de metodos de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona cualitativamente que la calidad del modelo completo se mantiene muy por encima de una linea base uniforme de 3 bits con el mismo presupuesto medio, pero no se aportan cifras concretas (PSNR, FVD, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 9,7 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas la del encoder T5 q8_0 y el VAE.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; la reduccion a 3,5 bpw sugiere que podria caber en GPU de consumo de gama alta, pero no se aportan datos verificados.
- Opciones de despliegue: stable-diffusion.cpp con el DiT GGUF del repositorio, el encoder T5 q8_0 y el VAE Wan2.2 en GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-GSQ-RCO | 5,68B | no disponible | GGUF 3,5 bpw (mixta 3/4 bits) | Apache 2.0 | Hugging Face (beemodels-lab) |
| Wan-AI/Wan2.2-TI2V-5B (base) | 5,68B | no disponible | pesos completos | Apache 2.0 | Hugging Face (Wan-AI) |
| Linea base uniforme 3 bits | 5,68B | no disponible | GGUF 3 bits uniforme | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion experimental, no un lanzamiento oficial; el autor lo describe explicitamente como tal.
- La calibracion es sintetica y el calendario de entrenamiento esta acortado (22 pasos), por lo que el resultado es "reduced-faithful" y no reproduce la receta completa de los papers.
- La cuantizacion a 3,5 bpw puede introducir perdida de calidad respecto al modelo base sin cuantizar; no se aportan metricas cuantitativas de esa perdida.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial, pero al ser un artefacto experimental conviene validar su calidad antes de usarlo en produccion.
- Requiere un stack especifico (stable-diffusion.cpp, T5 q8_0, VAE Wan2.2 en GGUF); no es un modelo autonomo.
- No se documentan capacidades de tool calling, agentes ni multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/beemodels-lab/Wan2.2-TI2V-5B-GSQ-RCO
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
