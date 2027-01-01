# MATLOWAI/kvbridge-gemma4-12b-to-31b-x5v2

## Resumen

KVBridge Gemma4 12B→31B X5v2 es un adaptador de cache KV publicado por MATLOWAI que permite a un modelo de lenguaje Gemma-4-31B sin codificador de audio nativo procesar audio hablado y bloques de codigo, transfiriendo la cache KV global generada por el modelo mas pequeno Gemma-4-12B. En lugar de transcribir voz a texto (con la perdida de prosodia y la latencia asociada) o de entrenar un modelo multimodal de 31B desde cero, el puente proyecta directamente la cache KV del modelo de 12B en el de 31B mediante un proyector lineal entrenado y un LoRA gated de rango 4.

El checkpoint combina un ancla Ridge congelada (`cb_weights_qat_matched.safetensors`, 480,16 MiB, 4 tensores FP32) con un delta de proyector de 125,9M de parametros y un LoRA de 1,74M de parametros. La compuerta `gate = 0.0` restablece un comportamiento bit-exacto del 31B sin modificar (deriva KL de 0,00000000). El repositorio, de 0,8 GB, se distribuye en safetensors sin pickle y con licencia Apache-2.0.

Su relevancia es experimental pero interesante: demuestra un mecanismo de "injerto" de capacidades (audio y codigo) entre escalas de una misma familia sin reentrenar el modelo grande, con una caida de rendimiento nula del puente hasta +6 dB de ruido de ventilador segun el autor. El modelo se encuentra en fase alpha y su recuento de parametros no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de cache KV sobre Gemma-4 (proyector lineal + LoRA gated r=4) |
| Parametros totales | No disponible (recuento sin verificar; el delta reportado suma 125,9M + 1,74M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el autor cita pruebas a 16,2k tokens) |
| Tipos de cuantizacion | No disponible (los modelos base son QAT w4a16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors y cb_weights_qat_matched.safetensors) |

## Arquitectura y entrenamiento

El puente explota el hecho de que Gemma-4-12B-QAT y Gemma-4-31B-QAT comparten tokenizador, geometria de familia y 10 capas de atencion global. El adaptador combina un ancla Ridge congelada con un delta de proyector lineal entrenado con replay mixto (125,9M de parametros) y un LoRA gated de rango 4 (1,74M de parametros) aplicado a `q_proj` y `o_proj`. La reconstruccion de pesos efectivos se realiza sumando el delta al ancla, tal y como muestra el quickstart del autor con `safe_open` y `load_file`.

Segun la model card, el checkpoint es autocontenido y libre de pickle, con 80 tensores y 0 valores NaN/Inf. La compuerta permite desactivar por completo el puente con deriva KL nula sobre cargas de texto y codigo. El autor documenta tambien resultados negativos relevantes: los puentes entre familias distintas (MOSS-Audio-8B basado en Qwen3 hacia Gemma-4-31B) fallaron por completo en recuperacion literal, y los puentes entre generaciones distintas con pocos datos (MOSS-Audio-8B hacia Qwen4-35B-A3B) no lograron decodificacion lexica especifica de cada clip, con prueba de Wilcoxon p = 0,1731.

## Capacidades

- Recuperacion literal de voz hablada limpia con 97,92% segun el autor, transmitiendo audio a traves de la cache KV sin transcripcion.
- Preguntas y respuestas tecnicas abiertas con 83,33% de acierto segun el autor.
- Robustez frente a ruido: caida de 0,00 puntos porcentuales del puente hasta +6 dB de ruido de ventilador de PC, sin reentrenamiento.
- Recuperacion de bloques de codigo de 2k, 4k y 8k tokens out-of-distribution, con 92,7% en modo estandar y 89,6% en modo Needle-Free SWA.
- Relevo multi-modelo sin entrenamiento hasta 16,2k tokens con 96,9% de recuperacion hablada (31 de 32).
- Capacidad de activar o desactivar el puente con `gate = 0.0`, recuperando el comportamiento bit-exacto del 31B.
- Soporte multimodal limitado a audio inyectado via cache KV; no incluye codificador de audio nativo.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento think en la informacion disponible.

## Casos de uso

- Búsqueda en grabaciones de reuniones o llamadas: el puente permite lanzar preguntas tecnicas sobre el audio sin transcribirlo previamente, conservando prosodia y evitando la latencia de un paso ASR intermedio.
- Agentes de voz en entornos ruidosos: la robustez documentada hasta +6 dB de ruido de ventilador permite usar el modelo en escritorios o salas con maquinaria, donde un pipeline ASR convencional degradaria mas.
- Analisis de bloques de codigo leidos en voz alta o pegados como contexto largo: los 8k tokens de codigo recuperados con 92,7% permiten alimentar al 31B con contexto de repositorio sin reentrenar un modelo multimodal.
- Experimentacion academica sobre injerto de cache KV entre escalas: el checkpoint sirve como referencia reproducible para estudiar transferencia de capacidades entre 12B y 31B de la misma familia.
- Evaluacion de mecanismos de compuerta (gate) en produccion: el comportamiento bit-exacto con `gate = 0.0` facilita comparativas A/B controladas frente al 31B puro.
- Relevo de contexto largo entre modelos (16,2k tokens): util para tareas de recuperacion de informacion encadenando varios modelos sin entrenamiento adicional.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (sin comparativa con modelos de terceros):

| Metrica | Resultado |
|---|---|
| Recuperacion literal C1 (voz limpia) | 97,92% |
| QA tecnica C2 | 83,33% |
| Caida del puente hasta +6 dB de ruido de ventilador | 0,00 pp |
| Placebo con audio aleatorizado | 0% |
| Recuperacion de codigo 2k/4k/8k (estandar) | 92,7% |
| Recuperacion de codigo (Needle-Free SWA) | 89,6% |
| Relevo multi-modelo 16,2k tokens | 96,9% (31/32) |
| Deriva KL con `gate = 0.0` | 0,00000000 |
| WER compilado MTP-0 (modelo relacionado PlatoEar) | 17,55% |
| WER PyTorch (PlatoEar) | 15,67% |
| QA C2a (PlatoEar) | 87,50%-93,75% |
| Rendimiento MTP-0 / MTP-7 (PlatoEar) | 842,39 / 1.193,95 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,8 GB solo en pesos del adaptador, pero requiere cargar los modelos base Gemma-4-12B-QAT y Gemma-4-31B-QAT.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la libreria es `custom` y el quickstart usa `safetensors` y PyTorch en CPU.
- Latencia y throughput: no disponible para este checkpoint; el autor cita 842,39 tok/s a 1.193,95 tok/s para el modelo relacionado PlatoEar en `matlowai/hyperflare-inference @ bac220a1`, no para este modelo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVBridge Gemma4 12B→31B X5v2 | 0,8 GB (adaptador) | 16,2k probado | 97,92% C1, 83,33% QA | Apache-2.0 | Hugging Face |
| PlatoEar (MOSS-0.6B → Qwen4-35B) | 52 MB | no disponible | 15,67% WER PyTorch, 8/8 KL 0 | no disponible | Hugging Face |
| Gemma-4-12B-it-qat-w4a16-ct | 12B | no disponible | no disponible | Apache-2.0 | Modelo base |
| Gemma-4-31B-it-qat-w4a16-ct | 31B | no disponible | no disponible | Apache-2.0 | Modelo base |

## Limitaciones y advertencias

- Fase alpha declarada por el autor; el recuento de parametros no esta verificado.
- El puente es estrictamente especifico de la familia Gemma-4-12B-QAT hacia Gemma-4-31B-QAT y no funciona con Qwen4-35B-A3B ni con otras combinaciones.
- Los puentes entre familias distintas (MOSS-Audio-8B hacia Gemma-4-31B) fallaron por completo en recuperacion literal (0% C1).
- Los puentes entre generaciones distintas con pocos datos no muestran decodificacion lexica especifica (p = 0,1731).
- Riesgo de alucinacion no cuantificado; no hay benchmarks estandar publicados.
- Idiomas soportados y longitud de contexto oficial no disponibles.
- Requiere desplegar dos modelos base (12B y 31B) ademas del adaptador, con el coste de memoria y computo asociado.
- Licencia Apache-2.0 sin restricciones comerciales aparentes, segun la informacion disponible.
- La libreria de despliegue es `custom`, por lo que la integracion con stacks estandar (vLLM, TGI, Ollama) no esta documentada.

## Enlaces

- [Hugging Face - MATLOWAI/kvbridge-gemma4-12b-to-31b-x5v2](https://huggingface.co/MATLOWAI/kvbridge-gemma4-12b-to-31b-x5v2)
- [Modelo relacionado - MATLOWAI/platoear-moss-to-qwen4-35b](https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b)
- [Repositorio - matlowai/hyperflare-inference](https://github.com/matlowai/hyperflare-inference)
