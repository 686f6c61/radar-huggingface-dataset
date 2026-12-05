# geoffsym/Maxinger15_LunaraHome-26B-A4B-basalt

## Resumen

Maxinger15_LunaraHome-26B-A4B-basalt es un pack de pesos cuantizados en formato Basalt del modelo Maxinger15/LunaraHome-26B-A4B, un fine-tune de la familia Gemma 4 con arquitectura Mixture of Experts (MoE) de 26B parametros totales y 4B activos por token. Lo publica el usuario geoffsym y esta pensado para su despliegue con el runtime Basalt, un motor de inferencia optimizado para GPUs NVIDIA Blackwell. El pack emplea expertos enrutados en NVFP4, atencion, MLP y cabeza en FP8, e incorpora el drafter oficial de Google para decodificacion especulativa.

El modelo base es un fine-tune de Gemma 4 orientado a uso domestico y conversacional, segun sugiere el nombre LunaraHome. Al tratarse de un empaquetado y no de un modelo original, su interes es practico: permite servir un MoE de 26B en una GPU consumer de 16 GB con una ventana de contexto de hasta 262.144 tokens, gracias a la cuantizacion agresiva de los expertos y a la decodificacion especulativa.

Es relevante ahora porque demuestra que un modelo MoE de esta escala puede ejecutarse en hardware de gama media-alta con latencias aceptables para asistentes de voz o chat, aunque con la limitacion de que este pack es solo texto y requiere hardware Blackwell concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Gemma 4 |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | 262.144 tokens (verificado con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 en atencion, MLP y cabeza; KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (pack `Maxinger15_LunaraHome-26B-A4B-NVFP4-F8.basalt`, 16,0 GB) |

## Arquitectura y entrenamiento

El modelo base LunaraHome-26B-A4B es un fine-tune de Gemma 4 con arquitectura Mixture of Experts: 26B parametros totales de los que se activan aproximadamente 4B por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamano. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el fine-tune empleo RLHF o DPO.

El pack de Basalt aplica cuantizacion NVFP4 a los expertos enrutados y FP8 a las capas de atencion, MLP y cabeza, generando un unico fichero de 16,0 GB. Integra el drafter google/gemma-4-26B-A4B-it-assistant para decodificacion especulativa. El export upstream reescribio la configuracion rope de la torre de vision de forma que el conversor no puede verificar, por lo que el pack se distribuye sin torre de vision y debe servirse con `--no-vision`. Requiere Basalt 0.6.0 o superior y una GPU NVIDIA Blackwell (`sm_120`).

## Capacidades

- Generacion de texto y conversacion multi-turno, con contexto de hasta 262.144 tokens.
- Razonamiento y respuesta a instrucciones heredados del fine-tune base (sin datos publicados de benchmarks).
- Decodificacion especulativa con drafter oficial, que acelera la generacion de tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada en este pack (torre de vision eliminada).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de voz domestico: el modelo alcanza 85,5 t/s de generacion en una RTX 5060 Ti de 16 GB, suficiente para respuestas habladas en tiempo real; el autor lo plantea explicitamente para uso como asistente de voz.
- Chat conversacional de contexto largo: con 262.144 tokens de ventana puede mantener conversaciones extensas o procesar documentos largos sin truncar.
- Procesamiento de documentos en local: resumir o extraer informacion de textos extensos en una unica pasada gracias al contexto de 256K.
- Despliegue en estaciones de trabajo con GPU consumer Blackwell: el pack ocupa unos 11,21 GiB de VRAM, por lo que cabe en tarjetas de 16 GB.
- Prototipado de aplicaciones MoE: sirve para evaluar el comportamiento de un modelo de 26B con 4B activos en hardware asequible antes de escalar a despliegues mayores.
- Integracion en pipelines de generacion de texto con el runtime Basalt: al ser un pack verificado con SHA-256, puede distribuirse en entornos controlados con comprobacion de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las mediciones de inferencia del autor:

| Metrica | Valor |
|---|---|
| Hardware | RTX 5060 Ti 16 GB |
| Prefill (PP) | 1674,8 t/s |
| Generacion (TG) | 85,5 t/s |
| Aceptacion del drafter | 43,5% |
| VRAM utilizada | 11,21 GiB |
| RAM utilizada | 11,03 GiB |
| Configuracion | `--max-context 262144 --kv fp16 --no-vision` |

## Requisitos de hardware

- VRAM estimada: 11,21 GiB en la configuracion verificada (contexto 262.144, KV FP16).
- RAM del sistema: 11,03 GiB en la misma configuracion.
- GPU requerida: NVIDIA Blackwell (`sm_120`), por ejemplo RTX 5060 Ti, RTX 5070, RTX 5080, RTX 5090 o GPUs de datacenter Blackwell.
- Cabe en GPU consumer: si, en modelos Blackwell de 16 GB o mas.
- Opciones de despliegue: exclusivamente el runtime Basalt 0.6.0 o superior; no hay versiones GGUF, safetensors ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 1674,8 t/s de prefill y 85,5 t/s de generacion en RTX 5060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Maxinger15_LunaraHome-26B-A4B-basalt | 26B totales / 4B activos | 262.144 | Apache 2.0 | Basalt | Solo texto, requiere Blackwell |
| jesdga/Gemma-4-Basalt | 26B totales / 4B activos | no disponible | Apache 2.0 (segun base) | Basalt | Pack oficial de referencia, incluye vision |
| Maxinger15/LunaraHome-26B-A4B | 26B totales / 4B activos | no disponible | no disponible | safetensors (presumible) | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Sin torre de vision: el pack es solo texto y debe servirse con `--no-vision`; no puede procesar imagenes.
- Hardware restringido: requiere GPU NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0 o superior; no funciona en GPUs anteriores ni en otros runtimes.
- Aceptacion del drafter baja (43,5%) porque el fine-tune diverge del drafter oficial de Google, lo que reduce la ganancia de la decodificacion especulativa.
- Sin datos publicados de benchmarks, idiomas soportados ni evaluaciones de sesgo o alucinacion; no se puede verificar su calidad frente al modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del drafter de Google antes de producción.
- El fine-tune base no documenta su dataset ni proceso de alineacion, lo que dificulta evaluar riesgos de sesgo o comportamiento indeseado.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/Maxinger15_LunaraHome-26B-A4B-basalt
- Modelo base: https://huggingface.co/Maxinger15/LunaraHome-26B-A4B
- Pack oficial de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
- Drafter oficial: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
