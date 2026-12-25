# mlboydaisuke/MathSupra-85M-SFT-LiteRT-LM

## Resumen

MathSupra-85M-SFT-LiteRT-LM es una conversion del modelo SupraLabs/MathSupra-85M-SFT a un unico fichero LiteRT-LM (`.litertlm`) con pesos en coma flotante de 32 bits, orientada a ejecucion en dispositivo (on-device) en CPU. El modelo original, de 85 millones de parametros, esta especializado en aritmetica y fue entrenado por SupraLabs sobre el dataset OpenMathInstruct-2 de NVIDIA. Esta conversion no es una publicacion oficial de SupraLabs, sino un trabajo de mlboydaisuke con licencia Apache 2.0.

La relevancia de esta version reside en que empaqueta el modelo en un formato pensado para LiteRT (el runtime de Google para inferencia en dispositivo) y demuestra paridad de salida con el original en CPU Linux x86-64 y en la CPU de un Samsung Galaxy S26, con decodificacion greedy y la misma plantilla de chat. Incluye un grafo de prefill de 128 tokens, un grafo de decode y una cache de 2.048 tokens.

Es un modelo muy pequeno (343 MB en fp32), de un solo idioma (ingles) y con un ambito de uso deliberadamente acotado: operaciones aritmeticas sencillas en entornos sin GPU ni conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 85 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (plantilla de chat, pregunta y respuesta en conjunto) |
| Tipos de cuantizacion | Solo pesos fp32 (32 bits); no se publica version cuantizada porque una forma de 8 bits no reprodujo la respuesta final del original en 2 de 8 preguntas en Linux |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), fichero unico de 342.978.368 bytes |

## Arquitectura y entrenamiento

La model card de esta conversion no describe la arquitectura interna del modelo; el dato disponible es que el modelo base, SupraLabs/MathSupra-85M-SFT, tiene 85 millones de parametros y fue entrenado sobre OpenMathInstruct-2 de NVIDIA. No se documenta en la informacion disponible el tipo de bloque (transformer u otro), el numero de capas, las dimensiones del modelo ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

Lo que si se documenta es el proceso de conversion: el modelo base se convirtio en la revision `6b8ff97c73526fbfbc5eaeaafa6a10c97f2b7088` mediante un conversor adaptado de `hf-to-litertlm` (commit `ae1cf2e7`), generando un grafo de prefill de 128 tokens y un grafo de decode con cache de 2.048 tokens. El rendimiento y la velocidad en el runtime LiteRT-LM siguen en ajuste segun el autor.

## Capacidades

- Generacion de texto y resolucion de operaciones aritmeticas (sumas, restas, multiplicaciones y divisiones).
- Razonamiento paso a paso en ingles: en el ejemplo de la model card el modelo imprime el desarrollo del calculo, emite etiquetas think y a continuacion la respuesta final.
- Formato de respuesta con LaTeX (`\boxed{...}`) en los ejemplos observados.
- Ejecucion en CPU en dispositivo mediante el runtime LiteRT-LM, sin GPU ni NPU.
- Plantilla de chat incorporada en el fichero.
- No dispone de soporte de tool calling, agentes, vision, audio ni capacidades multilingues segun la informacion disponible.

## Casos de uso

- Calculo aritmetico offline en aplicaciones moviles: integracion del `.litertlm` en una app Android mediante la libreria LiteRT-LM para resolver sumas, restas, multiplicaciones y divisiones sin conexion, aprovechando el tamano reducido del fichero (343 MB).
- Validacion de ecuaciones en formularios educativos: comprobar operaciones aritmeticas simples introducidas por un usuario dentro de una app de ejercicios, con respuestas generadas localmente y sin enviar datos a un servidor.
- Asistente de calculo en dispositivos con CPU de bajo consumo: por su tamano de 85 millones de parametros el modelo cabe en memoria sin necesidad de GPU, y la model card certifica su funcionamiento en la CPU de un Galaxy S26.
- Evaluacion de pipelines de inferencia LiteRT: el fichero incluye grafos de prefill y decode con cache de 2.048 tokens, lo que permite usarlo como caso de prueba reproducible para medir latencia y throughput en entornos Linux x86-64.
- Prototipado de evaluacion greedy frente al modelo original: util para estudiar el efecto de la conversion de formato sobre la equivalencia de tokens generados en tareas aritmeticas.
- Integracion en entornos Linux embebidos x86-64: la model card documenta el flujo exacto con `litert-lm==0.21.0`, Python 3.11 o superior y glibc 2.27 o superior, lo que facilita su replicacion en equipos de escritorio o contenedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de comprobacion con 8 preguntas aritmeticas comparando la respuesta final del modelo original con la de este fichero en CPU Linux y en la CPU de un Galaxy S26:

| Pregunta | Respuesta final del original | Este fichero, CPU Linux | Este fichero, Galaxy S26 CPU |
|---|---|---|---|
| What is 23 + 58? | 81 | 81 | 81 |
| What is 144 - 37? | 107 | 107 | 107 |
| What is 12 * 13? | 179 | 179 | 179 |
| What is 96 / 8? | 12/1 | 12/1 | 12/1 |
| Compute 375 + 1249. | 1624 | 1624 | 1624 |
| What is 15 times 16? | 240 | 240 | 240 |
| Tom has 7 apples and buys 5 more. How many apples does he have now? | 12 | 12 | 12 |
| What is 1000 + 1? | 1001 | 1001 | 1001 |

Siete de las ocho respuestas finales son correctas aritmeticamente; la de 12 * 13 es incorrecta (179 frente al valor correcto, 156) tanto en el original como en la conversion. En Linux los tokens de prompt y todos los tokens generados coincidieron con los del original en las 8 preguntas; en el Galaxy S26 coincidieron las respuestas finales y la longitud de las respuestas. La comprobacion se hizo con decodificacion greedy y hasta 768 tokens nuevos por pregunta.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoria de despliegues; el fichero usa pesos fp32 de 343 MB y el runtime valida ejecucion en CPU. No se proporcionan datos de consumo en GPU.
- GPU recomendadas: no se proporcionan.
- Cabe en GPU de consumo: no se documenta; solo se ha probado en CPU.
- Despliegue: LiteRT-LM 0.21.0 en Linux x86-64 (glibc 2.27 o superior, Python 3.11 o superior, verificado con 3.12) y la libreria LiteRT-LM 0.21.0 de Android en Galaxy S26. Flujo de ejecucion: `python3 -m venv .venv && . .venv/bin/activate`, `pip install "litert-lm==0.21.0" huggingface_hub`, `hf download mlboydaisuke/MathSupra-85M-SFT-LiteRT-LM MathSupra-85M-SFT_fp32.litertlm --local-dir .` y `litert-lm run MathSupra-85M-SFT_fp32.litertlm --backend cpu --prompt "What is 23 + 58?"`.
- Latencia y throughput estimados: no disponibles; el autor indica que la velocidad sigue en ajuste.
- No probado: GPU, NPU, Windows, macOS, Linux en ARM, iPhone y telefonos distintos del Galaxy S26.
- Nota de consumo de contexto: un prompt de 3.213 tokens fue rechazado con `RESOURCE_EXHAUSTED: Input token ids are too long`, y el proceso termino con codigo de salida 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Estado |
|---|---|---|---|---|---|
| MathSupra-85M-SFT-LiteRT-LM (esta ficha) | 85 M | 2.048 tokens | `.litertlm`, LiteRT-LM, CPU | Apache 2.0 | Conversion no oficial, 47 descargas, 0 likes |
| SupraLabs/MathSupra-85M-SFT (modelo base) | 85 M | no disponible | Codigo propio del autor, fp32 | Apache 2.0 | Original de SupraLabs |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia documentada es el formato: un unico fichero LiteRT-LM con grafo de prefill de 128 tokens, grafo de decode y cache de 2.048 tokens, con paridad de salida comprobada en 8 preguntas.

## Limitaciones y advertencias

- Las respuestas pueden ser incorrectas, igual que en el modelo original: en el ejemplo de 12 * 13 tanto el original como esta conversion devuelven 179 en lugar de 156. La model card del original recomienda limitarse a numeros pequenos: sumas por debajo de 2.000, multiplicaciones dentro de aproximadamente 16 x 16 y divisiones sencillas.
- Contexto limitado a 2.048 tokens que incluye la plantilla de chat, la pregunta y la respuesta. Los prompts mas largos se rechazan, y `litert-lm run` puede terminar con codigo de salida 0 a pesar del error.
- Solo se publican pesos de 32 bits: una forma de 8 bits no reprodujo la respuesta final en 2 de 8 preguntas en Linux, y una forma mixta fallo en el Galaxy S26 (repeticion hasta el limite de 768 tokens en 2 preguntas y respuestas finales distintas en otras 2).
- Cobertura de plataformas muy reducida: no se han probado GPU, NPU, Windows, macOS, Linux en ARM, iPhone ni telefonos distintos del Galaxy S26.
- El fichero no es una publicacion oficial de SupraLabs; la licencia Apache 2.0 se mantiene respecto al modelo base.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos mas alla del error aritmetico ya citado.
- El modelo solo comprende ingles, por lo que las preguntas en castellano no estan soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/MathSupra-85M-SFT-LiteRT-LM
- Fichero de pesos: https://huggingface.co/mlboydaisuke/MathSupra-85M-SFT-LiteRT-LM/blob/main/MathSupra-85M-SFT_fp32.litertlm
- Licencia: https://huggingface.co/mlboydaisuke/MathSupra-85M-SFT-LiteRT-LM/blob/main/LICENSE
- Modelo base: https://huggingface.co/SupraLabs/MathSupra-85M-SFT
- Revision del modelo base usada en la conversion: https://huggingface.co/SupraLabs/MathSupra-85M-SFT/tree/6b8ff97c73526fbfbc5eaeaafa6a10c97f2b7088
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Conversor utilizado: https://github.com/john-rocky/hf-to-litertlm/tree/ae1cf2e76c24403fb165b0d6f30a3ca98a102782
- Perfil del autor del modelo base: https://huggingface.co/SupraLabs
