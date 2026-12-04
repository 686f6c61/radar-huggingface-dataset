# Maximilian228/Geode-Qwen4-35B-A3B

## Resumen

Geode-Qwen4-35B-A3B es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen, empaquetado por Maximilian228 para su uso en Geode, una aplicacion Android que ejecuta modelos de lenguaje integramente en el dispositivo sin conexion a la nube ni cuentas de usuario. El modelo base es un transformer de mezcla de expertos (MoE) de 35 mil millones de parametros totales con 3 mil millones activos por token, complementado por una tabla de embeddings n-gram de 20 mil millones de parametros.

La relevancia de este paquete radica en que demuestra la viabilidad de ejecutar un modelo de esta magnitud en telefonos de gama alta: la cuantizacion selectiva (4 bits para expertos enrutados y matrices densas, 8 bits para embeddings y vision, FP8 o 4 bits para la tabla n-gram) reduce el peso a 33-42 GB, y el diseno MoE permite leer solo una fraccion de los pesos por token desde almacenamiento flash. El modelo soporta contexto de hasta 1.048.576 tokens en entrenamiento, aunque la aplicacion limita la ventana a 131.072 tokens para ajustarse a la memoria del telefono.

El paquete incluye una capa de decodificacion especulativa MTP (multi-token prediction) y un codificador de vision opcional para analisis de imagenes. No es compatible con GGUF ni con otros runtimes: usa el formato propietario de Geode (`geode.v2.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas (30 Gated DeltaNet, 10 atencion dispersa con indexador), 4 flujos residuales con compuerta, 256 expertos (8 activos + 1 compartido por token) |
| Parametros totales | 35 mil millones (modelo) + 20 mil millones (tabla n-gram) |
| Parametros activos | 3 mil millones por token |
| Longitud de contexto | 1.048.576 tokens (entrenamiento); 131.072 tokens (limite en la app) |
| Tipos de cuantizacion | q4i GPTQ (expertos, matrices densas, lm_head), q8 (embedding, MTP denso, vision), FP8 o q4i (tabla n-gram), bf16 (routers, residuales con compuerta, indexador, proyecciones n-gram) |
| Idiomas soportados | No disponible (la model card menciona evaluacion en ingles, ucraniano, aleman, polaco, codigo y tool calls) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Geode (`geode.v2.json`), no GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que combinan 30 capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y 10 capas de atencion dispersa con indexador. Cada capa contiene 256 expertos, de los cuales 8 se activan por token junto a un experto compartido. El modelo incorpora cuatro flujos residuales con compuerta (gated-residual streams), una innovacion que mejora la propagacion de gradientes en redes profundas. Ademas, incluye una tabla de embeddings n-gram de 20 mil millones de parametros que actua como memoria asociativa adicional.

El paquete Geode no reentrena el modelo: parte del checkpoint BF16 de Qwen y aplica cuantizacion GPTQ para los expertos enrutados, las matrices de atencion/DeltaNet/expertos compartidos y lm_head a 4 bits, con escalas FP8 por cada 16 valores y una escala por matriz. La capa MTP (multi-token prediction) se cuantizo con GPTQ sobre los estados ocultos del propio modelo, logrando un 97,9% de coincidencia con los borradores de la capa MTP en BF16 en posiciones reservadas. La tabla n-gram se redondea a FP8 (por defecto) o a 4 bits. La divergencia respecto al modelo BF16, medida como KL con teacher forcing sobre 4.472 tokens, es de 0,0800 con la tabla FP8 y 0,0802 con la tabla q4.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento activable o desactivable (etiquetas think).
- Comprension de imagenes mediante codificador de vision opcional (add-on de 486 MB en q8).
- Generacion de codigo y soporte de tool calling / function calling (evaluado en el conjunto de calibracion).
- Razonamiento multi-paso y agentes, gracias a la ventana de contexto extendida.
- Capacidades multilingues (evaluado en ingles, ucraniano, aleman y polaco).
- Decodificacion especulativa mediante capa MTP para acelerar la inferencia sin alterar las respuestas.
- Ejecucion integra en dispositivo (on-device) sin conexion a la nube.

## Casos de uso

- Asistente personal offline en Android: el modelo se ejecuta localmente en el telefono, gestionando conversaciones multi-turno con hasta 131.072 tokens de contexto, sin enviar datos a servidores externos. Adecuado para usuarios preocupados por la privacidad.
- Analisis de fotos en el dispositivo: con el codificador de vision opcional, el modelo puede describir o interpretar imagenes capturadas con la camara del telefono, manteniendo todo el procesamiento local.
- Generacion de codigo en movilidad: desarrolladores que necesitan autocompletar o generar fragmentos de codigo desde el telefono, con soporte de tool calling para integrarse en flujos de trabajo ligeros.
- Traduccion y procesamiento multilingue: el modelo maneja varios idiomas europeos (ingles, aleman, polaco, ucraniano) y puede usarse para traduccion o resumen de documentos en el dispositivo.
- Razonamiento con contexto largo: gracias a la ventana de 131.072 tokens en la app, puede procesar articulos, informes o conversaciones extensas sin truncamiento.
- Prototipado y evaluacion de modelos MoE en hardware movil: investigadores pueden medir latencia, throughput y calidad de cuantizacion en telefonos reales usando la tabla publica de velocidades de Geode.
- Educacion y demostraciones: el paquete permite mostrar el funcionamiento de un modelo de 35B en un dispositivo de consumo, con razonamiento activable y bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo base esta "un poco por debajo de Qwen3.8-Flash-Next" y que su tamano es un tercio del de ese paquete, pero no se proporcionan numeros concretos de MMLU, HumanEval, GSM8K ni otras pruebas estandar. La unica metrica cuantitativa disponible es la divergencia KL respecto al modelo BF16: 0,0800 (tabla FP8) y 0,0802 (tabla q4), con un 93,5% y 93,4% de coincidencia en el token superior, respectivamente.

## Requisitos de hardware

- RAM: 12 GB o mas en el telefono, con almacenamiento libre suficiente para el paquete (33,1 GB con tabla q4, 42,0 GB con tabla FP8).
- Procesador: ARM de 64 bits con instrucciones de producto punto (ARMv8.2), Android 11 o superior.
- GPU: no se especifican modelos de GPU de escritorio; el diseno es para ejecucion en telefono con CPU, GPU, NPU o combinaciones de estos.
- Cabe en GPU de consumo: no aplica directamente, ya que el formato es propietario de Geode y no carga en llama.cpp, vLLM, Ollama ni TGI.
- Opciones de despliegue: exclusivamente la aplicacion Geode (version 0.10.30 o superior), disponible en Google Play.
- Latencia y throughput: no disponibles en la informacion proporcionada; la tabla publica de velocidades en geode.tifu.xyz/board recoge datos por telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Geode-Qwen4-35B-A3B | 35B totales, 3B activos (+20B n-gram) | 131.072 en app (1.048.576 en entrenamiento) | Apache 2.0 | Solo Geode, Android |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos (+20B n-gram) | 1.048.576 | Apache 2.0 | BF16, Hugging Face |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |

El modelo base Qwen4-35B-A3B es la alternativa directa en BF16 para servidores, con la misma arquitectura y licencia. Qwen3.8-Flash-Next se menciona como referencia de rendimiento ligeramente superior, pero no se dispone de especificaciones detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete usa un formato propietario de Geode y no es compatible con GGUF, llama.cpp, vLLM, Ollama ni TGI; queda relegado a la aplicacion Android Geode.
- La cuantizacion a 4 bits introduce una divergencia medible (KL 0,0800-0,0802) respecto al modelo BF16, con un 93,4-93,5% de coincidencia en el token superior; puede afectar a tareas sensibles a la precision.
- La ventana de contexto en la app se limita a 131.072 tokens (frente a 1.048.576 en entrenamiento) por restricciones de memoria del telefono.
- Requiere Android 11+, ARMv8.2 y al menos 12 GB de RAM, lo que excluye a la mayoria de telefonos de gama media y baja.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la calidad real en tareas concretas no esta cuantificada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card advierte que las respuestas provienen de un modelo de IA y pueden ser erroneas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el formato propietario y la dependencia de la app Geode limitan su integracion en productos de terceros.
- El codificador de vision es un add-on opcional; sin el, el modelo no procesa imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de Geode: https://geode.tifu.xyz
- Tabla de velocidades en telefonos: https://geode.tifu.xyz/board
- Aplicacion en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
