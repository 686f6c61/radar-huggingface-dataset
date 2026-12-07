# justfacehug/mote-4.1

## Resumen

Mote 4.1 (preview) es un modelo de lenguaje pequeno (163,6 millones de parametros) desarrollado por el usuario justfacehug, disenado especificamente para explicar hallazgos de revision de codigo dentro del navegador. No es un asistente conversacional general: su unica funcion es recibir la evidencia estructurada que genera el analizador estatico de FlowLens (una aplicacion web de lectura de codigo) y redactar una explicacion de que se ha encontrado, por que importa y como corregirlo, con referencias.

Arquitectonicamente es un decoder estilo Llama con 24 capas, anchura 768, 12 cabezas de consulta y 4 de clave-valor (GQA), SwiGLU de 2048, RMSNorm, RoPE y embeddings atados, sin sesgos. Emplea un tokenizador BPE byte-level de 16.384 tokens entrenado desde cero y una ventana de contexto de 2.048 tokens. Se distribuye principalmente en formato ONNX cuantizado a 8 bits para ejecucion en WebGPU mediante transformers.js, ademas de un runtime int8 para CPU.

Su relevancia actual radica en el enfoque: en lugar de competir en capacidad general, demuestra un caso de uso acotado y verificable (explicacion de hallazgos de seguridad segun OWASP) que corre integramente en el navegador del usuario. Es un checkpoint de previsualizacion (49% del preentrenamiento) y el autor advierte que puede ser sustituido cuando finalice el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 24 capas, anchura 768, 12 cabezas de consulta y 4 de clave-valor, SwiGLU 2048, RMSNorm, RoPE, embeddings atados, sin sesgos |
| Parametros totales | 163,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | ONNX 8-bit MatMulNBits (bloque 32) para WebGPU; int8 con una escala por fila para CPU; 4-bit rechazado; float16 no usado |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (model_q4.onnx), binario int8 propio (mote-tiny.bin) y tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo Llama con atencion por grupos (GQA, 12 cabezas de consulta y 4 de clave-valor), activacion SwiGLU de dimension 2048, normalizacion RMSNorm y embeddings atados. El tokenizador es un BPE byte-level de 16.384 tokens entrenado especificamente para este modelo. El contexto maximo es de 2.048 tokens, suficiente para el bloque de evidencia que genera FlowLens.

El entrenamiento parte de inicializacion aleatoria: un preentrenamiento hasta el paso 6.794 (49% del total), seguido de 720 pasos de decaimiento sobre una mezcla de seguridad y 814 pasos de ajuste por instrucciones. Los datos de preentrenamiento incluyen FineWeb-Edu y Cosmopedia v2 (ambos ODC-By), codigo Go, Python, JavaScript y TypeScript de codeparrot/github-code-clean filtrado a licencias permisivas (MIT, Apache-2.0, BSD-2/3-Clause, ISC), y documentacion de seguridad de OWASP (Cheat Sheet Series, Top 10 2021, ASVS 4.0.3 y 5.0). La fase de decaimiento anade documentacion de CPython, biblioteca estandar de Go y Node.js. El ajuste por instrucciones usa pares de codigo vulnerable/corregido, ejemplos de revision anclados al analizador, lecciones de programacion, conversacion, abstención y redireccion fuera de tema, ademas de OpenAssistant OASST2 en ingles. No se usaron transcripciones de chat. El autor documenta que el 4-bit fue descartado porque solo coincidia con float32 en el token superior el 80% de las veces, mientras que int8 coincidia el 98%.

## Capacidades

- Explicacion de hallazgos de revision de codigo: identifica la regla, el fichero y la linea reportados por el analizador estatico de FlowLens, explica por que importa y propone una direccion de correccion con referencias.
- Razonamiento acotado sobre evidencia estructurada: trabaja sobre un bloque de hallazgos con regla, fichero, linea, motivo, correccion y referencias.
- Cobertura de seguridad: entrenado con material OWASP (Cheat Sheet Series, Top 10 2021, ASVS 4.0.3 y 5.0).
- Soporte de lenguajes: Go, Python, JavaScript y TypeScript en los datos de entrenamiento.
- Generacion de texto en ingles exclusivamente.
- No soporta tool calling ni function calling.
- No es un asistente conversacional general; no gestiona saludos ni preguntas fuera de tema (responde con una revision).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Revision de seguridad en el navegador: el modelo explica hallazgos de OWASP (por ejemplo, inyeccion o configuracion insegura) directamente en la interfaz de FlowLens, sin enviar codigo a un servidor, gracias a su ejecucion en WebGPU.
- Explicacion de acoplamiento entre modulos: FlowLens detecta como se acoplan los modulos y el modelo redacta por que esa dependencia es arriesgada y que direccion de refactorizacion tomar.
- Formacion de desarrolladores: al recibir la evidencia de una regla y su correccion, el modelo puede articular lecciones breves sobre codigo vulnerable frente a codigo corregido, apoyandose en su ajuste con pares vulnerable/corregido.
- Integracion en pipelines de revision de pull requests: dado que el modelo es pequeno (163,6 M) y corre en CPU con int8, puede desplegarse junto a un analizador estatico para generar explicaciones automaticas de los hallazgos en cada PR.
- Asistencia en editores y lectores de codigo: al ejecutarse via transformers.js con ONNX, puede integrarse en herramientas web que necesiten explicaciones de hallazgos sin backend.
- Analisis de dependencias y bibliotecas: con contexto de 2.048 tokens, puede explicar hallazgos sobre un fichero o una seleccion concreta, adecuado para revisiones acotadas por fichero.
- Documentacion de deuda tecnica: el modelo puede convertir la evidencia del analizador en texto de informe con referencias atribuidas, util para registrar hallazgos en documentacion interna.

## Benchmarks y rendimiento

El autor publica mediciones de comportamiento realizadas con 21 preguntas a traves de FlowLens en WebGPU, evaluadas manualmente el 2026-12-04:

| Comportamiento | Resultado |
|---|---|
| Velocidad (RTX 5060 Ti) | Primera palabra en 0,1-0,6 s; 32-40 tokens/s |
| Nombra el hallazgo y la linea reportados por FlowLens | 10 de 10 |
| Proporciona la correccion correspondiente a ese hallazgo | 6 de 9 respuestas que dieron una correccion; a veces copia la correccion o el motivo de un hallazgo vecino |
| Saludos y preguntas fuera de tema con evidencia de codigo adjunta | Responde con una revision en lugar de una respuesta conversacional o redireccion |
| Pregunta sobre un fichero que no esta en la evidencia | Puede inventar una ubicacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ONNX 8-bit ocupa 234,9 MB; el runtime CPU int8 ocupa 164,5 MB. La inferencia en WebGPU requiere memoria de GPU suficiente para el modelo 8-bit y el contexto de 2.048 tokens.
- GPU recomendadas: el autor reporta ejecucion en una RTX 5060 Ti con 32-40 tokens/s. Al ser un modelo de 163,6 M, cabe en cualquier GPU consumer moderna con WebGPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con soporte WebGPU; tambien hay runtime int8 para CPU.
- Opciones de despliegue: transformers.js con ONNX en WebGPU (dtype "q4", que en realidad carga pesos 8-bit MatMulNBits con bloque 32) y runtime int8 para CPU integrado en FlowLens. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primera palabra en 0,1-0,6 s y 32-40 tokens/s en RTX 5060 Ti segun el autor. No hay datos de rendimiento en CPU.
- Nota: float16 no se usa porque desborda en WebGPU en RMSNorm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Mote 4.1 (preview) | 163,6 M | 2.048 | CC BY-SA 4.0 | Explicacion de hallazgos de revision de codigo en navegador | ONNX/int8 en Hugging Face |
| SmolLM2-135M | 135 M | 8.192 (segun version) | Apache-2.0 | Modelo pequeno de proposito general | Transformers, GGUF, ONNX |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache-2.0 | Modelo pequeno generalista multilingue | Transformers, GGUF, ONNX |

La comparativa se limita a tamano y categoria; no se dispone de datos de benchmarks comparativos de Mote 4.1 frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de previsualizacion (49% del preentrenamiento); el autor advierte que puede ser sustituido cuando finalice el entrenamiento.
- Solo soporta ingles.
- Contexto limitado a 2.048 tokens; no adecuado para ficheros o evidencias extensas.
- Riesgo de alucinacion: puede inventar ubicaciones cuando se le pregunta por un fichero que no esta en la evidencia.
- Puede copiar la correccion o el motivo de un hallazgo vecino en lugar del correcto (6 de 9 respuestas correctas en la medicion del autor).
- No es un asistente conversacional: responde con una revision a saludos y preguntas fuera de tema.
- No soporta tool calling ni function calling.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual; el uso comercial esta permitido pero con obligaciones de atribucion y licencia derivada.
- El autor senala que los hallazgos de FlowLens son la fuente de verdad y que el modelo puede equivocarse; FlowLens aplica comprobaciones de seguridad sobre las respuestas (correcciones de otro hallazgo, ubicaciones fuera de la evidencia, cambios con texto identico antes y despues).
- Entrenado con material OWASP bajo CC BY-SA 4.0, lo que condiciona la licencia de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justfacehug/mote-4.1
- FlowLens: https://pp6-lovat.vercel.app
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Cosmopedia v2 (smollm-corpus): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- codeparrot/github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- OpenAssistant OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- OWASP Cheat Sheet Series: https://owasp.org/www-project-cheat-sheets/
