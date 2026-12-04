# efratT/wsp-visual-loras

## Resumen

`efratT/wsp-visual-loras` es una coleccion de adaptadores LoRA de investigacion entrenados sobre el modelo de difusion texto-a-video Wan2.1-T2V-1.3B. No es un modelo generativo pensado para produccion, sino un conjunto de artefactos experimentales disenados para estudiar si un modelo de lenguaje puede "leer" el conocimiento codificado en los pesos de un LoRA de difusion de video, sin necesidad de generar pixeles. Lo publica Efrat Taig en 2026 como material complementario de una entrada de blog sobre *weight-space reading*.

El repositorio contiene LoRAs entrenados sobre dos cachorros de dibujos animados generados de forma procedural (pupA y pupB), cuyos atributos visuales (color de ojos, insignia, mancha en la mejilla, lateralidad) se conocen con exactitud. A partir de ahi se construyen adaptadores de prueba (controles sin entrenar, adaptadores danados, escalados y fusionados) que permiten auditar como responde un LLM cuando se le interroga sobre lo que el adaptador ha aprendido.

La relevancia es metodologica: propone un marco reproducible para auditar adaptadores de difusion mediante lectura de pesos, una linea de trabajo que enlaza con *Sparks of Weight-Space Programming* (Takehi et al., 2026). El modelo base es Wan2.1-T2V-1.3B, un transformer de difusion de 1.300 millones de parametros con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (Wan2.1-T2V-1.3B); adaptadores de bajo rango en q/k/v/out de self- y cross-attention en los 30 bloques |
| Parametros totales | no disponible (el repo pesa 8,1 GB e incluye multiples checkpoints y adaptadores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (condicionamiento textual en ingles en los captions de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, float32, nombres de tensor diffusers/PEFT (p. ej. `transformer.blocks.<i>.attn1.to_q.lora_A.weight`) |

## Arquitectura y entrenamiento

El modelo base es Wan2.1-T2V-1.3B-Diffusers (commit `0fad780a534b6463e45facd96134c9f345acfa5b`), un transformer de difusion para generacion de video a partir de texto. Sobre el se aplican LoRAs de rango 16, 4 o 1 (alpha igual al rango) en las proyecciones q, k, v y out de las atenciones self y cross de los 30 bloques. El entrenamiento usa finetrainers (`684c0db`) con dos parches publicados en el repositorio de codigo, optimizador AdamW, learning rate 1e-4 con decaimiento coseno, muestreo uniforme de nivel de ruido, semilla 42 y batch 1.

Los datos son 40 clips por cachorro a 832 x 480 y 81 fotogramas. Los captions siguen el patron "a zorvik puppy, <motion>, <framing>" (pupB usa "quelmar") y nunca mencionan colores ni partes del cuerpo: el objetivo es que el LoRA aprenda atributos visuales que no aparecen explicitados en el texto. Los runs de 5.000 pasos continuan desde 3.000 con un nuevo schedule coseno. El repositorio incluye tambien runs fallidos deliberados (ruido logit-normal, condicionamiento de texto roto, learning rate 5e-4 "quemado", ausencia de palabra de clase) y adaptadores de prueba (controles sin entrenar, bloque 6 anulado, ruido gaussiano en el bloque 4, B duplicada, fusiones por SVD a rango 16).

## Capacidades

- Generacion de video texto-a-video condicionada por el LoRA, heredada del modelo base Wan2.1-T2V-1.3B.
- Aprendizaje de atributos visuales especificos (color de ojos, insignia, mancha en la mejilla, lateralidad) sin nombrarlos en los captions.
- Proporciona checkpoints intermedios cada 100 pasos hasta 3.000 y continuacion hasta 5.000, utiles para estudiar la evolucion del aprendizaje.
- Incluye adaptadores de control para experimentos de interpretabilidad: controles sin entrenar, adaptadores danados (bloque anulado, B escalada, ruido gaussiano) y fusiones de adaptadores.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un adaptador de difusion, no un LLM.
- Capacidades multilingues no disponibles: los captions de entrenamiento estan en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad de adaptadores: permite interrogar a un LLM sobre los pesos del LoRA para comprobar si identifica correctamente el color de ojos o la insignia aprendidos, usando `data/truth_cards.md` como referencia de verdad.
- Auditoria de seguridad de adaptadores: los adaptadores danados (bloque 6 anulado, B x10, ruido gaussiano en bloque 4) sirven para medir si un lector de pesos detecta manipulaciones o degradaciones.
- Estudio de la dinamica de entrenamiento: la serie de checkpoints cada 100 pasos permite trazar cuando emerge cada atributo visual y correlacionarlo con lo que el LLM lee en los pesos.
- Validacion de metodos de lectura de pesos: los controles sin entrenar (escala global, escala por capa, entradas barajadas) permiten descartar que el LLM "adivine" atributos por sesgo del prompt.
- Analisis de fusion de adaptadores: los adaptadores fusionados por SVD a rango 16 (pupA, pupB y pupA+pupB) permiten estudiar si la lectura de pesos refleja la composicion de conceptos.
- Reproducibilidad de experimentos: el `SHA256SUMS` y la publicacion de runs fallidos permiten replicar y comparar metodologias de auditoria de LoRAs.
- Docencia y formacion: util como conjunto de datos controlado para ensenar tecnicas de weight-space reading con atributos conocidos de antemano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base Wan2.1-T2V-1.3B requiere, como referencia de orden de magnitud, al menos 8-12 GB en float16 para inferencia basica, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. El modelo base de 1.300 millones de parametros es compatible con GPUs consumer de gama alta (RTX 3090, RTX 4090) y con A100/H100 para entrenamiento.
- Cabe en consumer GPU: probablemente si, dado el tamano del base (1,3B), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: diffusers (libreria indicada en la model card); vLLM, llama.cpp, Ollama y TGI no aplican por tratarse de un modelo de difusion de video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efratT/wsp-visual-loras | no disponible (LoRA sobre base 1,3B) | no aplica | Investigacion en interpretabilidad de LoRAs de video | Apache-2.0 | Hugging Face |
| Wan-AI/Wan2.1-T2V-1.3B | 1,3B | no aplica | Texto-a-video | Apache-2.0 | Hugging Face |
| Otros LoRAs de Wan2.1 | no disponible | no aplica | Estilo o concepto sobre Wan2.1 | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un producto ni esta optimizado para calidad de generacion: la propia model card lo declara como material de investigacion.
- Entrenado sobre dos cachorros de dibujos animados generados proceduralmente; no generaliza a otros conceptos ni estilos.
- Los captions de entrenamiento estan en ingles y no nombran colores ni partes del cuerpo, lo que limita el control textual sobre los atributos aprendidos.
- Incluye runs fallidos deliberados que no deben usarse como adaptadores funcionales.
- Riesgo de alucinacion: no aplica al adaptador en si, pero si a los LLMs que se usen para leer sus pesos; los resultados deben contrastarse con `truth_cards.md`.
- Licencia Apache-2.0, compatible con uso comercial, aunque el proposito declarado es la investigacion.
- El repositorio pesa 8,1 GB e incluye decenas de checkpoints; conviene descargar solo las carpetas necesarias.
- No se han publicado resultados de benchmarks ni metricas de calidad de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efratT/wsp-visual-loras
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Blog complementario: *Weight-Space Reading Goes Visual. No Pixels to Look At: Can an LLM Read a Video Diffusion LoRA?* (Efrat Taig, 2026)
- Trabajo previo: *Sparks of Weight-Space Programming* (Takehi et al., 2026): https://rikiyat.github.io/blog/weight-space-programming/
- Repositorio de codigo con `data/truth_cards.md` y parches de finetrainers: no disponible en la informacion proporcionada.
