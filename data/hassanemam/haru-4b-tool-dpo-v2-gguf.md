# HassanEmam/Haru-4B-Tool-DPO-v2-GGUF

## Resumen

Haru-4B-Tool-DPO-v2-GGUF es el repositorio de cuantizaciones GGUF en formato propietario de speech.cpp (layout 2) del checkpoint `HassanEmam/Haru-4B-Tool-DPO-v2`, un ajuste fino con DPO orientado a tool calling y function calling sobre el modelo base `higurashi-ai/Haru-4B`. Haru-4B es un modelo de dialogo hablado full-duplex de aproximadamente 5.270 millones de parametros totales segun los metadatos del Hub, con arquitectura Haru que combina un backbone de lenguaje con componentes de audio (cabeza MeanFlow, proyecciones de audio y codec VibeVoice).

El modelo resuelve el problema de mantener conversaciones de voz bidireccionales con soporte de llamadas a herramientas, y este repositorio concreto ofrece dos niveles de cuantizacion (Q8_0 y Q4_K) para ejecutar el modelo con speech.cpp en CPU o GPU. Es relevante porque permite desplegar un modelo de audio-to-audio de ~5.300 millones de parametros en entornos con recursos limitados, aunque con la restriccion importante de que los ficheros no son GGUFs estandar de llama.cpp y solo funcionan en speech.cpp 0.12.0 o superior.

El pipeline declarado es audio-to-audio, cubre nueve idiomas (de, en, es, fr, ja, ko, pt, ru, zh) y se distribuye bajo licencia Apache-2.0, con el tokenizador acustico VibeVoice bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Haru (layout 2 de speech.cpp); backbone de lenguaje con Gated DeltaNet, cabeza MeanFlow y codec VibeVoice |
| Parametros totales | 5.270.006.017 (metadatos del Hub; el nombre comercial indica 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K (matrices del LM y embeddings); F16 para cabeza MeanFlow, proyecciones de audio y codec; F32 para normas, biases, escalas del codec, kernels depthwise, filas de token silencioso y convolucion/decay/write de Gated DeltaNet |
| Idiomas soportados | de, en, es, fr, ja, ko, pt, ru, zh |
| Licencia | Apache-2.0 (modelo Haru-4B); MIT (tokenizador acustico VibeVoice de Microsoft) |
| Formato de pesos | GGUF especifico de speech.cpp (layout 2), no compatible con llama.cpp, Ollama ni LM Studio |

Ficheros publicados:

| Fichero | Tipo | Tamano | SHA-256 |
|---|---|---|---|
| `Haru-4B-Tool-DPO-v2-Q8_0.gguf` | Q8_0 | 6.623.102.880 B (6,62 GB) | `dcf39c7737707bad220baa93fa69f546af63d45b0b1e5a6b2f80267e4ff4aabd` |
| `Haru-4B-Tool-DPO-v2-Q4_K.gguf` | Q4_K | 4.522.674.080 B (4,52 GB) | `70143b9a54dcd7d1ca20aef88b73a44eb2cf6333599c80c33af87165ef4d416a` |
| `Haru-4B-Tool-DPO-v2-Q8_0.gguf.json` | Metadatos | 2.216 B | salida de `speech info --json` |
| `Haru-4B-Tool-DPO-v2-Q4_K.gguf.json` | Metadatos | 2.216 B | salida de `speech info --json` |

## Arquitectura y entrenamiento

El modelo base `higurashi-ai/Haru-4B` es un modelo de dialogo hablado full-duplex. La arquitectura Haru combina un backbone de lenguaje con mecanismos Gated DeltaNet (convolucion y proyecciones de decay/write que se mantienen en F32 tras la cuantizacion) y un subsistema de audio compuesto por una cabeza MeanFlow, proyecciones de audio y el codec acustico VibeVoice de Microsoft. El checkpoint padre `HassanEmam/Haru-4B-Tool-DPO-v2` se obtuvo aplicando un ajuste fino con DPO (Direct Preference Optimization) sobre Haru-4B para mejorar el comportamiento de tool calling y function calling, manteniendo el mismo `config.json` y tokenizer que el modelo original.

El entrenamiento del ajuste DPO utilizo datos de xLAM-60k y APIGen, y la model card del checkpoint padre indica explicitamente que BFCL se empleo unicamente para evaluacion, nunca para entrenamiento. La conversion a GGUF se realizo con `reference/haru/convert.py` de speech.cpp fijando el codigo de referencia `higurashi-ai/Haru@69442f2`, generando un GGUF F32 intermedio de 21.090.028.288 bytes (no publicado), y la cuantizacion se hizo con speech.cpp 0.20.0 (commit `d3eba60`) mediante `speech quantize --type q8_0` y `--type q4_k`. No se ejecuto ninguna evaluacion de BFCL, tool calling ni calidad de audio sobre los ficheros cuantizados.

## Capacidades

- Dialogo hablado full-duplex (audio-to-audio) mediante la interfaz de speech.cpp.
- Tool calling y function calling en texto, heredados del ajuste DPO v2 sobre xLAM-60k/APIGen.
- Generacion de texto y conversacion multi-turno.
- Soporte multilingue en nueve idiomas: aleman, ingles, espanol, frances, japones, coreano, portugues, ruso y chino.
- Capacidades de audio: codificacion y decodificacion mediante el codec VibeVoice y sintesis controlada por la cabeza MeanFlow.
- No se documenta soporte de vision, modo thinking ni razonamiento multi-paso explicito en la informacion disponible.

## Casos de uso

- Asistente de voz full-duplex en local: el modelo puede mantener una conversacion hablada bidireccional en tiempo real usando `speech talk --live`, adecuado para prototipos de asistente de voz que deben funcionar sin depender de APIs en la nube.
- Atencion al cliente por voz con invocacion de herramientas: el ajuste DPO v2 esta orientado a tool calling, por lo que puede integrarse en flujos donde el asistente consulte sistemas externos (pedidos, reservas, estado de cuenta) mientras conversa por audio.
- Agentes de voz para automatizacion de tareas: combinando la interfaz de dialogo de speech.cpp con llamadas a funciones, sirve para prototipar agentes que ejecutan acciones a partir de instrucciones habladas.
- Evaluacion de cuantizacion en investigacion: los ficheros Q8_0 y Q4_K permiten estudiar el impacto de la cuantizacion en un modelo multimodal de audio, comparando SNR y calidad de generacion de texto entre ambos.
- Despliegue en CPU con Q8_0: la model card recomienda Q8_0 para inferencia en CPU y mayor precision, lo que lo hace util para entornos sin GPU dedicada.
- Prototipado multilingue de interfaces de voz: con nueve idiomas soportados, permite experimentar con interfaces habladas en espanol, ingles, japones, chino, etc., antes de elegir un modelo de produccion.
- Investigacion sobre dialogo full-duplex: el modelo base Haru-4B esta liberado para investigacion, y este repositorio facilita ejecutarlo en hardware modesto para estudiar turnos solapados y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para los ficheros GGUF. La model card del checkpoint padre `HassanEmam/Haru-4B-Tool-DPO-v2` reporta resultados de BFCL v4 para tool calling (evaluacion sin entrenamiento con BFCL), pero esos datos no se reproducen en este repositorio y no se ejecuto ninguna evaluacion sobre las versiones cuantizadas.

| Benchmark | Q8_0 | Q4_K | Notas |
|---|---|---|---|
| BFCL v4 | no disponible | no disponible | Solo reportado en el checkpoint padre, no medido en GGUF |
| Calidad de audio | no disponible | no disponible | No evaluada en los ficheros cuantizados |
| SNR (referencia base Haru-4B) | mayor | sustancialmente menor | Medicion de speech.cpp sobre Haru-4B base, no sobre este fine-tune |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,6 GB para Q8_0 y 4,5 GB para Q4_K solo en pesos; hay que anadir el estado de KV cache, buffers de audio y overhead de speech.cpp.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, caben en GPUs consumer con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB, RTX 4070) para Q4_K, y en 8-12 GB para Q8_0. En GPUs de datacenter (A100, H100) funcionaria sin problemas, aunque el modelo es pequeno para ellas.
- Cabe en GPU consumer: si, con Q4_K desde 8 GB de VRAM y con Q8_0 desde 8-12 GB, segun overhead del runtime.
- Opciones de despliegue: exclusivamente speech.cpp 0.12.0 o superior (probado con 0.20.0). No es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda Q8_0 para inferencia en CPU, lo que sugiere que el modelo esta pensado para ejecutarse tambien sin GPU, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos de dialogo hablado o tool calling de tamano similar):

| Modelo | Parametros | Contexto | Tool calling | Licencia | Runtime |
|---|---|---|---|---|---|
| Haru-4B-Tool-DPO-v2-GGUF | ~5,27 B | no disponible | Si (DPO v2, datos xLAM/APIGen) | Apache-2.0 (modelo) + MIT (codec) | speech.cpp (layout 2) |
| higurashi-ai/Haru-4B | ~5,27 B (mismo backbone) | no disponible | No especificado | Apache-2.0 | speech.cpp |
| HassanEmam/Haru-4B-Tool-DPO-v2 (safetensors) | ~5,27 B | no disponible | Si | Apache-2.0 | Transformers / speech.cpp |
| Alternativas genericas de tool calling de ~4-8 B | no disponible | no disponible | Si | varian | llama.cpp, vLLM, etc. |

No se han encontrado en la informacion disponible modelos comparables con datos de benchmark publicados para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los ficheros son GGUFs especificos de speech.cpp (layout 2) y no cargan en llama.cpp, Ollama, LM Studio ni otros runtimes GGUF genericos.
- El ajuste DPO v2 se centro en tool calling en texto, pero la interfaz de dialogo de Haru en speech.cpp no expone el bucle de prompt y herramientas estilo BFCL; hay que evaluar cada caso de uso por separado.
- La cuantizacion es con perdida: no se ejecuto ninguna evaluacion de BFCL, tool calling ni calidad de audio sobre los ficheros cuantizados.
- En mediciones de referencia de speech.cpp sobre Haru-4B base, Q4_K mostro un SNR sustancialmente inferior a Q8_0 y podria degradar la generacion de texto; la model card recomienda probar antes de usar Q4_K en produccion.
- Haru-4B esta liberado para investigacion y "se rompe facilmente" segun la model card; conviene usar solo voces sobre las que se tengan derechos.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero al ser un modelo de dialogo hablado pequeno y de investigacion, se recomienda validacion humana en produccion.
- Restricciones de licencia: el modelo Haru-4B es Apache-2.0 y el tokenizador acustico VibeVoice es MIT; el tooling de conversion y cuantizacion de speech.cpp es MIT. No se indican restricciones adicionales de uso comercial, pero el aviso de "liberado para investigacion" del modelo base debe revisarse en el repositorio original.
- No hay datos sobre longitud de contexto, latencia, throughput ni calidad en los distintos idiomas soportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HassanEmam/Haru-4B-Tool-DPO-v2-GGUF
- Checkpoint padre: https://huggingface.co/HassanEmam/Haru-4B-Tool-DPO-v2
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Codigo de referencia Haru (commit fijado): https://huggingface.co/higurashi-ai/Haru/tree/69442f2
- speech.cpp: https://github.com/nyosegawa/speech.cpp
