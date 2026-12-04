# justfacehug/mote-4.1

## Resumen

Mote 4.1 (preview) es un modelo de lenguaje pequeno de 163,6 millones de parametros desarrollado por el usuario justfacehug, disenado especificamente para explicar en lenguaje natural los hallazgos de revision de codigo que produce FlowLens, un lector de codigo que detecta codigo arriesgado o ineficiente y analiza el acoplamiento entre modulos. El modelo no es un asistente conversacional general: recibe un bloque acotado de evidencia estructurada (regla, fichero, linea, motivo, correccion propuesta y referencias) y genera una explicacion de que se ha encontrado, por que importa y en que direccion corregirlo.

Tecnicamente es un decoder estilo Llama de 24 capas, anchura 768, 12 cabezas de consulta y 4 cabezas clave-valor (GQA), SwiGLU de 2048, RMSNorm, RoPE, embeddings atados y sin sesgos. Emplea un tokenizador BPE a nivel de byte de 16.384 tokens entrenado desde cero y una ventana de contexto de 2.048 tokens. El checkpoint publicado corresponde al 49% del preentrenamiento (paso 6.794), seguido de 720 pasos de decaimiento sobre una mezcla de seguridad y 814 pasos de ajuste por instrucciones.

Su relevancia radica en el despliegue: se distribuye en ONNX de 8 bits para WebGPU a traves de transformers.js y como binario int8 para CPU, de modo que corre integramente en el navegador sin backend. Es un caso de estudio de modelo vertical, diminuto y con cuantizacion validada empiricamente, mas que una alternativa a los LLM generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (24 capas, anchura 768, 12 cabezas Q, 4 cabezas KV, SwiGLU 2048, RMSNorm, RoPE, embeddings atados, sin sesgos) |
| Parametros totales | 163,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | ONNX 8 bits (MatMulNBits, bloque 32) para WebGPU; int8 con una escala por fila para CPU; float32 de referencia; 4 bits descartado; float16 no usado por desbordamiento en RMSNorm |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`onnx/model_q4.onnx`, 234,9 MB), binario int8 (`cpu-int8/mote-tiny.bin`, 164,5 MB), JSON de manifiesto y tokenizador |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder densa de estilo Llama con atencion por grupos (GQA: 12 cabezas de consulta frente a 4 de clave-valor), activacion SwiGLU de dimension intermedia 2048, normalizacion RMSNorm, embeddings rotatorios (RoPE) y embeddings de entrada y salida atados. No incorpora sesgos en las capas lineales. El tokenizador es un BPE a nivel de byte de 16.384 tokens entrenado especificamente para este modelo, lo que explica su tamano reducido de vocabulario.

El entrenamiento parte de inicializacion aleatoria y se estructura en tres fases: un preentrenamiento hasta el paso 6.794 (49% del total), seguido de 720 pasos de decaimiento sobre una mezcla orientada a seguridad y 814 pasos de ajuste por instrucciones. Las fuentes de preentrenamiento son FineWeb-Edu y Cosmopedia v2 (ambas ODC-By) junto con codigo Go, Python, JavaScript y TypeScript de `codeparrot/github-code-clean` filtrado a licencias permisivas (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause e ISC). La fase de decaimiento incorpora documentacion de seguridad OWASP (Cheat Sheet Series, Top 10 2021, ASVS 4.0.3 y 5.0), documentacion de CPython, biblioteca estandar de Go y documentacion de Node.js. El ajuste por instrucciones combina pares de codigo vulnerable y corregido, ejemplos de revision anclados al analizador, lecciones de programacion, conversacion, abstenacion y redireccion fuera de tema, junto con OpenAssistant OASST2 en ingles. No se usaron transcripciones de chat. La procedencia de cada fuente esta documentada con revisiones y hashes en el repositorio de entrenamiento.

## Capacidades

- Generacion de explicaciones de hallazgos de revision de codigo a partir de evidencia estructurada: identifica la regla, el fichero y la linea, explica el motivo y propone una direccion de correccion con referencias.
- Anclaje a evidencia: el modelo fue entrenado para recibir un bloque de hallazgos con formato fijo y razonar sobre el, no sobre conocimiento libre.
- Comprension de codigo en Go, Python, JavaScript y TypeScript, derivada del corpus de preentrenamiento.
- Conocimiento de seguridad aplicada: OWASP Top 10, Cheat Sheet Series y ASVS, incorporados en la fase de decaimiento.
- Capacidad de abstenacion y redireccion fuera de tema, entrenada explicitamente mediante ejemplos de ajuste por instrucciones.
- Generacion de texto en ingles unicamente.
- Sin soporte de tool calling ni function calling: la model card lo declara explicitamente.
- Sin capacidades de vision, audio, modo de razonamiento extendido ni agentes multi-paso.
- No es un asistente conversacional general: ante saludos o preguntas fuera de tema con evidencia adjunta, responde con una revision en lugar de una respuesta conversacional.

## Casos de uso

- Revision de codigo asistida en el navegador: integrado en FlowLens, el modelo recibe los hallazgos del analizador estatico y genera una explicacion legible para el desarrollador sin enviar codigo a un servidor, gracias a su ejecucion via WebGPU con transformers.js.
- Explicacion de hallazgos de seguridad en pipelines de revision: dado un bloque de evidencia con regla, linea y referencia OWASP, el modelo redacta por que el patron es riesgoso y que direccion de correccion tomar, adecuado por su conocimiento especifico de OWASP y su contexto de 2.048 tokens suficiente para un fichero o seleccion.
- Formacion y onboarding de desarrolladores: el modelo puede explicar patrones de codigo arriesgado y su correccion a partir de pares vulnerable/corregido, util en entornos educativos o de revision interna.
- Analisis de acoplamiento entre modulos: FlowLens detecta el acoplamiento y el modelo lo describe en lenguaje natural, apropiado para revisiones de arquitectura acotadas a un fichero o seleccion.
- Despliegue en entornos con restricciones de privacidad: al correr en CPU (int8) o en el navegador (ONNX 8 bits), encaja en escenarios donde el codigo no puede salir del dispositivo del usuario.
- Prototipado de asistentes verticales de revision: sirve como referencia de modelo diminuto con cuantizacion validada y formato de prompt fijo, util para equipos que quieran construir asistentes especializados de bajo coste.
- Revision de codigo en el editor: con una latencia de primera palabra de 0,1 a 0,6 s y 32 a 40 tokens/s en una RTX 5060 Ti, es viable como asistente interactivo dentro de un lector de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion cualitativa de 21 preguntas realizadas a traves de FlowLens en WebGPU y calificadas a mano el 2026-12-04:

| Comportamiento | Resultado |
|---|---|
| Velocidad (RTX 5060 Ti) | Primera palabra en 0,1-0,6 s; 32-40 tokens/s |
| Nombra el hallazgo y la linea reportados por FlowLens | 10 de 10 |
| Proporciona la correccion correspondiente a ese hallazgo | 6 de 9 respuestas que dieron una correccion (a veces copia la correccion o el motivo de un hallazgo vecino) |
| Saludos y preguntas fuera de tema con evidencia adjunta | Responde con una revision en lugar de una respuesta conversacional o redireccion |
| Pregunta sobre un fichero que no esta en la evidencia | Puede inventar una ubicacion |

Ademas, la model card documenta pruebas de cuantizacion: el 4 bits con grupo 128 coincidia con float32 en el token superior solo el 80% de las veces y las respuestas se degradaban; el int8 coincidia el 98%; el ONNX de 8 bits reprodujo la misma respuesta que float32 durante 128 tokens greedy en WebGPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ONNX de 8 bits ocupa 234,9 MB y el binario int8 de CPU 164,5 MB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo y en memoria de navegador.
- GPU recomendadas: la model card cita una RTX 5060 Ti con 32-40 tokens/s y primera palabra en 0,1-0,6 s; cualquier GPU con soporte WebGPU es suficiente. Para CPU, el binario int8 esta pensado para ejecucion en el navegador.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con WebGPU, y en CPU mediante el binario int8.
- Opciones de despliegue: transformers.js con WebGPU (dtype "q4", que en realidad carga pesos de 8 bits MatMulNBits), runtime int8 propio de FlowLens para CPU, y en general cualquier runtime compatible con ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0,1-0,6 s hasta la primera palabra y 32-40 tokens/s en RTX 5060 Ti segun la medicion de la model card.
- Nota: float16 no se usa porque desborda en RMSNorm bajo WebGPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada. Como referencia cualitativa de categoria, se compara con modelos pequenos de proposito general:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mote 4.1 (preview) | 163,6 M | 2.048 | Explicacion de hallazgos de revision de codigo en navegador | CC BY-SA 4.0 | Hugging Face, ONNX e int8 |
| SmolLM2-135M | 135 M | 8.192 (segun su model card) | LLM generalista pequeno | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B | 494 M | 32.768 (segun su model card) | Codigo y generacion generalista | Apache-2.0 | Hugging Face |

Los datos de SmolLM2 y Qwen2.5-Coder corresponden a sus fichas publicas y no se han verificado contra benchmarks en esta ficha. Mote 4.1 se distingue por su especializacion vertical, su ejecucion en navegador y su licencia copyleft, frente a las licencias permisivas de los alternativas generalistas.

## Limitaciones y advertencias

- Es un checkpoint de preview: proviene del 49% del preentrenamiento y puede ser reemplazado cuando termine el entrenamiento. No debe tratarse como modelo final.
- No es un asistente conversacional general ni soporta tool calling; usarlo fuera de su formato de evidencia produce respuestas de revision inadecuadas.
- Riesgo de alucinacion de ubicaciones: ante preguntas sobre ficheros que no estan en la evidencia, puede inventar una localizacion.
- Confusion entre hallazgos vecinos: en 3 de 9 respuestas que dieron correccion, copio la correccion o el motivo de un hallazgo proximo en lugar del correcto.
- Solo ingles: no soporta castellano ni otros idiomas.
- Contexto limitado a 2.048 tokens, suficiente para un fichero o seleccion pero no para repositorios completos.
- La cuantizacion a 4 bits degrada gravemente la calidad (80% de coincidencia con float32 en el token superior); no se recomienda su uso.
- Licencia CC BY-SA 4.0: cualquier adaptacion de los pesos debe mantener la misma licencia y la atribucion a la OWASP Foundation por los documentos usados en el entrenamiento. Esto impone obligaciones de compartir igual en obras derivadas.
- Los hallazgos de FlowLens son la fuente de verdad; el modelo puede equivocarse y FlowLens elimina de las respuestas cualquier afirmacion de que ha re-ejecutado un analisis.
- Sin datos de benchmarks estandar publicados; la evaluacion se limita a 21 preguntas calificadas a mano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justfacehug/mote-4.1
- FlowLens (aplicacion): https://pp6-lovat.vercel.app
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- OWASP Top 10: https://owasp.org/Top10/
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- SmolLM corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- OpenAssistant OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
