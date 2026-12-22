# contextlab/smollm2-135m-instruct-onnx-8bit

## Resumen

`contextlab/smollm2-135m-instruct-onnx-8bit` es una conversion a ONNX de 8 bits del modelo instructivo SmolLM2-135M-Instruct de Hugging Face, pensada para ejecutarse directamente en el navegador mediante Transformers.js. El autor, contextlab, no reentrena los pesos: toma el grafo de 32 bits publicado por onnx-community y sustituye las matrices de pesos y la tabla de embeddings por enteros de 8 bits con una escala compartida por cada 64 pesos consecutivos de una fila (`MatMulNBits`).

El objetivo es ofrecer un modelo de generacion de texto conversacional de tamano minimo (135 millones de parametros, repositorio de 0,1 GB) que pueda cargarse en una pagina web con WebGPU o WASM, manteniendo una fidelidad razonable respecto a los pesos originales. Es relevante para desarrolladores que quieran prototipar asistentes, demos de chat o tareas de texto muy ligeras sin servidor y sin GPU dedicada.

La ficha describe la variante cuantizada; los datos de entrenamiento, sesgos y limites del modelo original se heredan de la model card de HuggingFaceTB/SmolLM2-135M-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (heredada del modelo base) |
| Parametros totales | 135 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits en pesos y embeddings (ONNX `MatMulNBits`, escala por cada 64 pesos); computo en float32 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (8 bits, con cache clave-valor para transformers.js) |

## Arquitectura y entrenamiento

El modelo es una conversion de formato, no un entrenamiento nuevo. Se parte del grafo de 32 bits de `onnx-community/SmolLM2-135M-ONNX` y se reemplazan las matrices de pesos por enteros de 8 bits con una escala por cada 64 pesos consecutivos de fila, usando el operador `MatMulNBits`. La tabla de embeddings se almacena una unica vez y se reutiliza tanto en el primer paso como en el ultimo. Todo el calculo en tiempo de inferencia se realiza en float32.

El modelo base, SmolLM2-135M-Instruct, fue desarrollado por Hugging Face; los detalles de su dataset de entrenamiento, proceso de ajuste instructivo (incluido si hubo RLHF o DPO) y demas innovaciones no estan disponibles en la informacion proporcionada para esta conversion. La model card indica que los pesos no se reentrenan y que la precision medida frente a los pesos originales en aritmetica de 64 bits, sobre 224 posiciones en 24 textos cortos (frases, listas, codigo y espanol), es: error maximo medio de probabilidad del siguiente token de 1,6 puntos porcentuales, percentil 95 de 4,8, peor caso de 18,9, y coincidencia del token mas probable en el 93 % de las posiciones.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (`<|im_start|>` como token inicial).
- Razonamiento basico y respuesta a preguntas sencillas, limitado por el tamano de 135 millones de parametros.
- Generacion de codigo y listas simples, segun los textos de evaluacion citados en la model card.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles; la evaluacion de precision incluye textos en espanol, pero el modelo no declara soporte de ese idioma.
- Capacidades especiales: ejecucion en navegador con Transformers.js (WASM y WebGPU), cache clave-valor incluida en el grafo ONNX.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Demo de chat en una pagina web: el modelo se carga con Transformers.js (`dtype: 'q8'`, `device: 'webgpu'`) y permite conversaciones multi-turno en el cliente sin backend, gracias al grafo ONNX con cache clave-valor y a un repositorio de 0,1 GB.
- Prototipado rapido de interfaces conversacionales: util para validar flujos de UI (entrada de mensajes, streaming de tokens, historial) antes de integrar un modelo mayor en servidor.
- Autocompletado y sugerencias de texto muy ligeras en formularios o editores web, donde el coste de cargar un modelo mayor no esta justificado.
- Generacion de listas, resumenes muy breves y reescritura de frases cortas en aplicaciones de productividad en navegador, aprovechando que el modelo esta ajustado para instrucciones.
- Educacion y divulgacion: ejemplo didactico de cuantizacion ONNX de 8 bits y de despliegue de LLM en el navegador con WebGPU, reproducible con el codigo de la model card.
- Pruebas de infraestructura de inferencia en cliente: validar compatibilidad de ONNX Runtime (se requiere una version reciente; la 1.21 de Node rechaza `MatMulNBits` de 8 bits y la 1.30 lo ejecuta) y medir latencia en WASM frente a WebGPU.
- Filtrado o clasificacion de texto corto en el cliente cuando la privacidad exige no enviar datos a un servidor, aceptando la precision reducida de un modelo de 135 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion proporcionada es la fidelidad de la cuantizacion frente a los pesos originales:

| Medida | Resultado |
|---|---|
| Error maximo de probabilidad del siguiente token, media sobre 224 posiciones | 1,6 puntos porcentuales |
| El mismo, percentil 95 | 4,8 |
| El mismo, peor posicion | 18,9 |
| Coincidencia del token mas probable | 93 % de las posiciones |

Evaluacion realizada con ONNX Runtime en CPU, sobre 24 textos cortos (frases, listas, codigo y espanol), comenzando cada texto con el token 1 (`<|im_start|>`).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,1 GB, por lo que la huella de pesos en 8 bits es de aproximadamente 135 MB; el grafo se ejecuta en float32 para las activaciones y la cache clave-valor.
- GPU recomendadas: no se especifican modelos concretos; la model card indica ejecucion probada en Chrome con WASM y WebGPU.
- GPU de consumo: cabe en cualquier GPU integrada o dedicada con soporte WebGPU, y en CPU mediante WASM.
- Opciones de despliegue: Transformers.js 4.3.2 (probado en Chrome con `wasm` y `webgpu`), ONNX Runtime (version 1.30 en Node; la 1.21 rechaza `MatMulNBits` de 8 bits). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| contextlab/smollm2-135m-instruct-onnx-8bit | 135 M | no disponible | ONNX 8 bits (transformers.js) | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible | safetensors (modelo base) | Apache 2.0 | Hugging Face |
| onnx-community/SmolLM2-135M-ONNX | 135 M | no disponible | ONNX 32 bits (grafo de origen) | Apache 2.0 | Hugging Face |

El modelo comparado con su base mantiene la misma arquitectura y licencia, pero reduce el tamano de pesos a 8 bits y anade cache clave-valor para inferencia en navegador. Frente al grafo ONNX de 32 bits de onnx-community, esta variante ocupa menos espacio a costa de una pequena perdida de fidelidad en las probabilidades (1,6 puntos porcentuales de error medio).

## Limitaciones y advertencias

- Sesgos: los sesgos del modelo original SmolLM2-135M-Instruct aplican a esta conversion, segun indica la model card; no se detallan en la informacion disponible.
- Alucinacion: al tratarse de un modelo de 135 millones de parametros, el riesgo de respuestas incorrectas o inventadas es alto, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Idioma: solo declara ingles; el rendimiento en espanol no esta garantizado aunque se haya usado en la evaluacion de cuantizacion.
- Contexto: la longitud de contexto no esta documentada en la informacion proporcionada.
- Licencia: Apache 2.0, permite uso comercial con las obligaciones de atribucion y aviso de licencia; se hereda la licencia del modelo original.
- Compatibilidad: `MatMulNBits` de 8 bits exige una version reciente de ONNX Runtime; la 1.21 de Node lo rechaza y la 1.30 lo ejecuta. Verificar la version antes de desplegar.
- Precision: la cuantizacion introduce errores de hasta 18,9 puntos porcentuales en la probabilidad del siguiente token en el peor caso evaluado, lo que puede degradar tareas sensibles.
- Produccion: no hay datos publicados de latencia, throughput ni pruebas de carga; conviene medirlos en el entorno objetivo antes de usar el modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/contextlab/smollm2-135m-instruct-onnx-8bit
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Grafo ONNX de origen: https://huggingface.co/onnx-community/SmolLM2-135M-ONNX
- Transformers.js (CDN usado en el ejemplo): https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2
