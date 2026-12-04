# 1bit-MONSTER/gpt-oss-20b-GGUF

## Resumen

gpt-oss-20b-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo openai/gpt-oss-20b, un transformer de tipo mezcla de expertos (MoE) desarrollado por OpenAI. Este repositorio concreto lo publica el usuario 1bit-MONSTER y no contiene una cuantizacion propia: re-aloja sin modificar los bytes del fichero UD-Q4_K_XL generado por Unsloth, en la revision `d449b42d93e1c2c7bda5312f5c25c8fb91dfa9b4`. El modelo base tiene 20.914.757.184 parametros totales (unos 20,9 mil millones) y esta pensado para ejecucion en hardware de consumo y estaciones de trabajo con GPU integrada.

La relevancia de este repositorio es doble. Por un lado, ofrece una ruta de despliegue del modelo de OpenAI en formato GGUF, compatible con llama.cpp y con el motor propietario del autor (1bit engine). Por otro, incluye una medicion de calidad poco habitual en repositorios de cuantizaciones: el autor compara el fichero Q4_K_XL contra el GGUF de precision completa del vendedor y obtiene solo un 70,4 % de coincidencia en top-1 (KLD media de 0,1172), por debajo de su propio umbral de calidad del 95 %. Es, por tanto, un repositorio util como referencia de rendimiento y como advertencia sobre el uso de cuantizaciones de 4 bits en este modelo.

El modelo base es un MoE de aproximadamente 21B parametros con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 11,9 GB y acumula 853 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags del repositorio |
| Parametros totales | 20.914.757.184 (20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Dynamic 2.0 de Unsloth); el autor recomienda Q8_0 o superior para uso de calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base openai/gpt-oss-20b es un transformer con arquitectura de mezcla de expertos (MoE), tal como indican los tags del repositorio (`moe`). El repositorio no aporta detalles sobre el numero de expertos, el enrutamiento, la dimension oculta ni la composicion del dataset de entrenamiento. Tampoco se documentan en la informacion disponible las fases de alineacion (RLHF, DPO u otras) ni el numero de tokens de entrenamiento.

La innovacion tecnica destacable de este repositorio no esta en el modelo, sino en el proceso de cuantizacion y en la medicion asociada. El fichero corresponde a la cuantizacion Dynamic 2.0 UD-Q4_K_XL de Unsloth, que ajusta la precision por capas en lugar de aplicar una tasa uniforme de 4 bits. El autor del repositorio mide la fidelidad de esa cuantizacion frente al GGUF de precision completa del vendedor (BF16 / MXFP4 nativo) usando 16 ventanas de 512 tokens sobre wikitext-2, en CPU, y obtiene un 70,4 % de coincidencia top-1 con una divergencia KL media de 0,1172. Es un dato relevante porque cuantifica la perdida de calidad de una cuantizacion de 4 bits en un modelo MoE, donde la sensibilidad por capa suele ser mas heterogenea que en un transformer denso.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica uso orientado a dialogo.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base openai/gpt-oss-20b; el repositorio no las detalla ni las cuantifica.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; el repositorio no declara lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU integrada: el repositorio esta medido sobre Strix Halo (APU de AMD) con backend Vulkan, con 1591 tok/s en prefill (pp512) y 66,9 tok/s en generacion (tg128). Es adecuado para prototipos y asistentes locales en equipos sin GPU dedicada de gran VRAM.
- Evaluacion de calidad de cuantizaciones: el repositorio incluye la metodologia y los resultados de comparacion contra el GGUF de precision completa, lo que lo convierte en una referencia practica para decidir entre Q4_K_XL y Q8_0 en pipelines de investigacion sobre cuantizacion.
- Integracion en llama.cpp y ecosistema GGUF: al ser un GGUF estandar, se puede cargar en llama.cpp, Ollama u otros runners compatibles para tareas de generacion de texto en local.
- Chat conversacional de uso interno: con licencia Apache 2.0 y un tamano de 11,9 GB, encaja en despliegues de asistente para equipos pequenos donde no se requiere la maxima fidelidad del modelo.
- Pruebas de regresion de motores de inferencia: el autor usa el fichero para medir el rendimiento de su motor (1bit engine) en la ruta HRX GPU, por lo que sirve como carga de trabajo de referencia para validar backends.
- Filtrado y clasificacion de texto a gran escala en local: la velocidad de prefill (1591 tok/s) permite procesar lotes de documentos en CPU/APU sin depender de la nube, aceptando la perdida de fidelidad del 4 bits.

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo. Si incluye metricas de fidelidad de la cuantizacion y de throughput:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs. GGUF de precision completa | 70,4 % | 16 ventanas de 512 tokens, wikitext-2, CPU, 2026-11-29 |
| Divergencia KL media vs. GGUF de precision completa | 0,1172 | Mismas condiciones |
| Umbral de calidad del autor | 95 % de coincidencia top-1 | Criterio interno del publicador |
| Prefill pp512 | 1591 tok/s | Strix Halo, backend Vulkan, 2026-09 |
| Generacion tg128 | 66,9 tok/s | Strix Halo, backend Vulkan, 2026-09 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa aproximadamente 11,9 GB; se necesita al menos esa cantidad de memoria unificada o VRAM, mas overhead de contexto y cache KV.
- GPU recomendadas: el repositorio esta medido en Strix Halo (APU AMD con memoria unificada) mediante backend Vulkan, hoy retirado en favor de la ruta HRX GPU del motor 1bit. No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (RTX 4080, RTX 4090, RTX 5080) o en APUs con memoria unificada como Strix Halo.
- Opciones de despliegue: llama.cpp (formato GGUF estandar), el motor propietario 1bit engine (`1bit serve -m gpt-oss-20b-UD-Q4_K_XL.gguf --device hrx`), y runners compatibles con GGUF como Ollama. vLLM y TGI no se mencionan en la informacion disponible para este fichero.
- Latencia y throughput: 66,9 tok/s de generacion y 1591 tok/s de prefill en Strix Halo con Vulkan (medicion de 2026-09). Las cifras en la ruta HRX GPU estan pendientes de re-medicion segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/gpt-oss-20b-GGUF (este) | 20,9B (MoE) | no disponible | GGUF UD-Q4_K_XL | Apache 2.0 | Hugging Face, 853 descargas |
| unsloth/gpt-oss-20b-GGUF | 20,9B (MoE) | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Hugging Face; fuente original de este fichero |
| ggml-org/gpt-oss-20b-GGUF | 20,9B (MoE) | no disponible | GGUF (referencia de precision completa) | Apache 2.0 | Hugging Face; usado como baseline de calidad |
| openai/gpt-oss-20b | 20,9B (MoE) | no disponible | safetensors (BF16 / MXFP4) | Apache 2.0 | Hugging Face; modelo base |

La diferencia practica entre este repositorio y los otros dos GGUF es que aqui se publica una medicion de fidelidad y throughput asociada a un motor concreto, mientras que Unsloth y ggml-org distribuyen los ficheros sin ese informe de calidad comparativa. En terminos de pesos, el fichero es identico byte a byte al de Unsloth en la revision indicada.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio publicador: 70,4 % de coincidencia top-1 frente a la precision completa, lejos del 95 % que el autor considera aceptable para una cuantizacion publicada.
- Perdida de fidelidad en tareas sensibles: la divergencia KL media de 0,1172 implica desviaciones en la distribucion de probabilidad que pueden afectar a tareas de razonamiento, codigo o extraccion precisa de datos.
- Recomendacion explicita de usar Q8_0 o superior si se busca calidad; este fichero es adecuado principalmente por tamano, no por fidelidad.
- Mediciones de rendimiento obsoletas: los datos de throughput se tomaron con un backend Vulkan que el motor ha retirado; las cifras en la ruta HRX GPU estan pendientes de re-medicion, por lo que no deben extrapolarse a produccion.
- Idiomas no declarados: el repositorio no especifica lista de idiomas soportados, lo que impide garantizar comportamiento multilingue.
- Sin datos de sesgos ni de alucinacion: la informacion disponible no incluye evaluaciones de sesgo, toxicidad o tasa de alucinacion del modelo base ni de esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no exime de cumplir las obligaciones de atribucion ni de las politicas de uso del modelo base de OpenAI.
- Repositorio de terceros: no es un artefacto oficial de OpenAI ni de Unsloth; la trazabilidad depende de la revision fijada por el publicador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Cuantizacion original de Unsloth: https://huggingface.co/unsloth/gpt-oss-20b-GGUF
- GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/gpt-oss-20b-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del publicador: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del publicador: https://huggingface.co/1bit-MONSTER#start-here
