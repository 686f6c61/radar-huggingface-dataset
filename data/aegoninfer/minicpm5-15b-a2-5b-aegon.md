# AegonInfer/MiniCPM5-15B-A2.5B-aegon

## Resumen

MiniCPM5-15B-A2.5B-aegon es un empaquetado cuantizado del modelo openbmb/MiniCPM5-15B-A2.5B, preparado por AegonInfer para su motor de inferencia Aegon, un runtime de LLM en dispositivo para Android sin SDK propietario. El modelo es un decodificador MoE disperso de 28 capas con 15.000 millones de parámetros totales y 2.500 millones activos por token, lo que permite ejecutarlo en moviles con 12 GB de RAM mediante la transmision de expertos enrutados desde el almacenamiento flash con una cache acotada.

La relevancia actual reside en que demuestra inferencia de un MoE de 15B en telefonia de gama alta (Snapdragon 8 Gen 3) sin dependencias de SDK de proveedor: los backends Vulkan (GPU Adreno) y Hexagon v75 (NPU) alcanzan velocidades de decodificacion de 15-17 tok/s con un perfil de cuantizacion mixta de 2 y 3 bits que comprime los pesos a 5,99 GB. El empaquetado mantiene la licencia Apache 2.0 del modelo base.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni el rendimiento en benchmarks estandar; estos datos no aparecen en la model card publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador MoE disperso, 28 capas, 160 expertos por capa MoE mas 1 experto compartido |
| Parametros totales | 15.000 millones |
| Parametros activos | 2.500 millones (16 expertos activos en entrenamiento; 12 por defecto en Aegon) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q2_m mixta: expertos enrutados en Q2_G64 (2,25 bits/peso) y Q3_G32 (3,5 bits/peso) con GPTQ; atencion, expertos compartidos, embeddings y lm_head en Q4_G32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .aegon v1 (archivo zero-copy con tensores alineados a 128 bytes, config y tokenizer embebidos); pesos fuente en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 28 capas con 160 expertos por capa mas un experto compartido, disenado para activar 16 expertos por token durante el entrenamiento (unos 2,5B de parametros activos sobre 15B totales). La model card de este empaquetado no detalla la composicion del corpus de entrenamiento, el numero de tokens vistos ni el uso de RLHF o DPO; esos datos corresponden al modelo upstream openbmb/MiniCPM5-15B-A2.5B.

La innovacion tecnica del paquete reside en la cuantizacion GPTQ por experto con precision mixta: cada experto enrutado se almacena en Q2_G64 o en Q3_G32 segun cual reduzca mas el error medido con una captura de calibracion tomada del modelo BF16 oficial. Los registros de expertos se alinean a 4 KiB para I/O directo y cada tensor se alinea a 128 bytes, permitiendo mmap zero-copy. El motor soporta decodificacion especulativa por n-gramas con AEGON_SPECULATIVE=1, sin drafter neuronal adicional.

## Capacidades

- Generacion de texto autorregresiva sobre el modelo base MiniCPM5-15B-A2.5B (razonamiento, codigo y conocimiento general derivan del modelo upstream, no documentados en detalle aqui).
- Inferencia exclusivamente de texto: el modelo no incluye codificador de vision.
- Decodificacion especulativa integrada por n-gramas (AEGON_SPECULATIVE=1).
- Ejecucion en GPU Adreno via Vulkan 1.3 y en NPU Hexagon v75, sin SDK propietario.
- Ajuste del numero de expertos activos por token (12 por defecto; 16 con AEGON_MOE_TOP_K=16 para acercarse al comportamiento entrenado).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en movil: el modelo corre en Snapdragon 8 Gen 3 con 12 GB de RAM y sin conexion, gestionando preguntas y respuestas en el dispositivo con 15-17 tok/s de decodificacion.
- Resumen y reescritura de notas en el telefono: la arquitectura MoE de 2,5B activos permite procesar textos locales con un pico de RSS de 2,5 GB en Hexagon, compatible con el resto de la sesion de usuario.
- Automatizacion de textos en apps Android mediante integracion directa con aegon-cli o el runtime Aegon, aprovechando la carga zero-copy por mmap.
- Prototipado de aplicaciones de IA en dispositivo para desarrolladores que quieran evaluar un MoE de 15B en hardware movil sin servidor.
- Generacion de borradores y clasificacion de texto en escenarios de privacidad estricta, donde los datos no pueden salir del dispositivo.
- Investigacion sobre cuantizacion extrema (2-3 bits) en MoE, usando el perfil q2_m y las metricas publicadas en BENCHMARKS.md como referencia reproducible.
- Escenarios de bajo consumo con el backend Hexagon, que reduce el pico de memoria a 2,5 GB frente a los 4,1 GB de Vulkan.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (Samsung Galaxy S24 Ultra, Snapdragon 8 Gen 3, temperatura 0):

| Backend | Prefill 543 tokens (tok/s) | Decode corto (tok/s) | Decode tras 543 tokens (tok/s) | Decode con 4,8-5,2 GiB libres (tok/s) | Pico RSS |
|---|---:|---:|---:|---:|---:|
| Vulkan (Adreno 750) | 23,8 | 15,6 | 15,3 | no medido | 4,1 GB |
| Hexagon v75 | 15,8 | 17,0 | 13,1 | 12,7 | 2,5 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el archivo q2_m ocupa 5,99 GB (5,58 GiB); se recomienda un telefono con 12 GB de RAM y aplicaciones en segundo plano cerradas.
- Vulkan (Adreno 750): pico de RSS de 4,1 GB; se niega a cargar con menos de aproximadamente 3,3 GiB de memoria libre.
- Hexagon v75 (NPU): pico de RSS de 2,5 GB, el backend con menores requisitos de memoria.
- Hardware de referencia: Snapdragon 8 Gen 3 (Galaxy S24 Ultra, SM-S928U1) con Adreno 750 (Vulkan 1.3) y Hexagon v75.
- No cabe en GPU de consumo de escritorio mediante este formato; el motor Aegon es especifico de Android. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este empaquetado.
- Latencia y rendimiento aproximados: prefill de 543 tokens a 23,8 tok/s en Vulkan y 15,8 tok/s en Hexagon; decodificacion de 15,6-17 tok/s en prompts cortos.
- El rendimiento depende de la RAM libre porque los expertos enrutados se transmiten desde flash con una cache acotada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dispositivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-aegon (este) | 15B totales / 2,5B activos | no disponible | 15,6-17 tok/s decode en S24 Ultra | Apache 2.0 | Hugging Face, formato .aegon |
| openbmb/MiniCPM5-15B-A2.5B (upstream) | 15B totales / 2,5B activos | no disponible | no disponible en dispositivo | Apache 2.0 | Hugging Face, safetensors BF16 |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo de texto: no tiene codificador de vision pese a que otros modelos de la familia MiniCPM incluyen capacidades multimodales.
- El rendimiento en dispositivo depende de la memoria libre; con menos de aproximadamente 3,3 GiB libres Vulkan no carga.
- Aegon ejecuta 12 expertos por token por defecto en lugar de los 16 entrenados, lo que puede alejar la salida del comportamiento original; usar AEGON_MOE_TOP_K=16 aumenta la fidelidad a costa de velocidad.
- Las metricas publicadas provienen de un telefono reiniciado y con aplicaciones en segundo plano cerradas; en uso real el rendimiento sera inferior.
- La cuantizacion a 2-3 bits implica perdida de calidad frente al modelo BF16; no se documentan comparaciones de perplexidad o evaluaciones de calidad en la model card.
- No se especifican longitud de contexto, idiomas soportados ni sesgos conocidos.
- Uso comercial permitido bajo Apache 2.0, pero el runtime Aegon y su compatibilidad con dispositivos concretos no estan documentados fuera de Snapdragon 8 Gen 3.
- Riesgo de alucinacion propio de un modelo de lenguaje generativo; no hay evaluaciones publicadas de factualidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegonInfer/MiniCPM5-15B-A2.5B-aegon
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
