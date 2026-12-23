# jgchaparro/Llama-Leonida-Small

## Resumen

Leonida Small es un modelo de traduccion automatica griego-tzakonio desarrollado por jgchaparro, una version experimental y reducida del modelo Leonida. El tzakonio es una lengua griega en peligro de extincion hablada en el Peloponeso, con recursos digitales muy limitados, y este modelo aborda la traduccion bidireccional griego moderno-tzakonio mediante un ajuste fino de un modelo base de la familia Llama.

La innovacion principal es la poda de vocabulario: el tokenizador pasa de 149.248 a 32.276 tokens (una reduccion de aproximadamente el 12 % en parametros totales), reescribiendo las palabras en alfabeto latino con letras individuales para reducir el tamano del modelo sin perder calidad de traduccion. El modelo resultante tiene 7.243.993.088 parametros y un rendimiento ligeramente inferior al de Leonida completo (84,31 frente a 84,73 chrF++ en ambas direcciones).

Se distribuye bajo licencia Llama 3.1 Community License y esta pensado como herramienta de investigacion para lenguas de bajos recursos, no como sustituto de hablantes nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 7.243.993.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card menciona inferencia en 16 bits) |
| Idiomas soportados | griego (el) y tzakonio (no listado como codigo ISO en metadatos; escrito en ortografia Kostakis) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de jgchaparro/Llama-Leonida, que a su vez deriva de un modelo base de la familia Llama. La arquitectura es un transformer decoder-only estandar con 7.243.993.088 parametros totales.

La innovacion tecnica clave es la poda de vocabulario: el tokenizador se reduce de 149.248 a 32.276 tokens, lo que elimina aproximadamente el 12 % de los parametros del modelo. Para compensar la perdida de cobertura del tokenizador, las palabras en alfabeto latino se representan con letras individuales, salvo las piezas necesarias para la instruccion en ingles. Tras la poda, el modelo se entreno brevemente para copiar palabras latinas de esa forma. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Traduccion bidireccional griego moderno-tzakonio en la ortografia Kostakis (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Generacion de texto condicionada por plantilla de chat (system + user) con decodificacion greedy.
- Preservacion de palabras en alfabeto latino dentro de oraciones griegas: en 107 oraciones de prueba mantuvo exactamente esas palabras en 105 casos (2 salidas mezclaron letras griegas y latinas dentro de una palabra).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues limitadas a griego y tzakonio; no se probaron textos en otros sistemas de escritura distintos del griego y el latino.

## Casos de uso

- Traduccion de documentacion historica y etnografica: el modelo permite traducir textos griegos sobre la cultura tzakonia al tzakonio para archivo y estudio, con revision posterior por un hablante nativo.
- Creacion de material didactico para escuelas locales: genera borradores de frases y ejercicios bilingues griego-tzakonio que docentes pueden revisar y publicar.
- Digitalizacion de patrimonio oral: transcripcion y traduccion asistida de grabaciones y textos en tzakonio para corpus linguisticos.
- Investigacion en lenguas de bajos recursos: sirve como linea base reproducible para experimentar con poda de vocabulario y ajuste fino en lenguas con pocos datos.
- Senaletica y rotulacion comunitaria: produce borradores de rotulos y avisos bilingues para espacios publicos, siempre con revision por hablantes antes de su instalacion.
- Apoyo a traductores y linguistas: herramienta de primera pasada que acelera el trabajo de traduccion humana en ambas direcciones, aprovechando su chrF++ de 84,31 en el conjunto de 600 traducciones.
- Preservacion de variantes ortograficas: al respetar la ortografia Kostakis, permite generar textos coherentes con la convencion escrita de la comunidad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de 600 traducciones, comparando con Leonida completo:

| Metrica | Leonida | Leonida Small |
|---|---|---|
| chrF++, ambas direcciones | 84,73 | 84,31 |
| chrF++, griego → tzakonio | 83,65 | 83,37 |
| chrF++, tzakonio → griego | 85,89 | 85,32 |
| BLEU, ambas direcciones | 73,03 | 72,53 |
| TER, ambas direcciones (menor es mejor) | 15,55 | 15,92 |

La diferencia global es pequena pero estadisticamente significativa: bootstrap pareado con intervalo de confianza del 95 % de −0,80 a −0,03 chrF++. Las puntuaciones se obtuvieron con el modelo en 16 bits sobre GPU. No se probaron textos en sistemas de escritura distintos del griego y el latino.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits (bfloat16): aproximadamente 14,5 GB de pesos, por lo que se necesita una GPU con al menos 16 GB de VRAM para cargar el modelo completo sin cuantizar.
- GPU recomendadas: A100, H100 o tarjetas con 24 GB o mas (RTX 3090, RTX 4090) para inferencia en 16 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con 24 GB en bfloat16; en GPUs de 8-12 GB seria necesario cuantizar, aunque la model card no documenta formatos cuantizados publicados.
- Opciones de despliegue: Transformers con `torch_dtype=torch.bfloat16` y `device_map="auto"` (metodo documentado en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (chrF++ ambas direcciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leonida Small | 7.243.993.088 | no disponible | 84,31 | Llama 3.1 Community License | Hugging Face (jgchaparro/Llama-Leonida-Small) |
| Leonida | no disponible | no disponible | 84,73 | Llama 3.1 Community License | Hugging Face (jgchaparro/Llama-Leonida) |
| Otros modelos de traduccion griego-tzakonio | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente a Leonida completo, del mismo autor: Leonida Small sacrifica 0,42 puntos de chrF++ a cambio de un modelo mas pequeno (12 % menos parametros por poda de vocabulario).

## Limitaciones y advertencias

- Es ligeramente menos preciso que Leonida completo; la model card recomienda usar Leonida para las mejores traducciones.
- No es sustituto de un hablante nativo: cualquier texto destinado a publicacion, ensenanza o senaletica requiere revision por un hablante.
- Solo se ha evaluado en griego y tzakonio (ortografia Kostakis); no se probaron textos en otros sistemas de escritura.
- En 107 oraciones griegas con palabras latinas, 2 salidas mezclaron letras griegas y latinas dentro de una palabra.
- Licencia Llama 3.1 Community License: el uso comercial esta sujeto a los terminos de la licencia y a su Acceptable Use Policy.
- Al ser un modelo experimental con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion independiente.
- No se documentan sesgos conocidos, riesgo de alucinacion ni longitud de contexto en la informacion disponible.
- El modelo esta disenado para una tarea muy concreta (traduccion griego-tzakonio); no debe esperarse un comportamiento generalista de chat o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida-Small
- Modelo base Leonida: https://huggingface.co/jgchaparro/Llama-Leonida
- Licencia Llama 3.1 Community License: https://www.llama.com/llama3_1/license/
