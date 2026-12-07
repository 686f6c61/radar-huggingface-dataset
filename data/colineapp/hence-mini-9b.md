# ColineApp/hence-mini-9b

## Resumen

Hence-mini 9B es un modelo de autocompletado para escritura y codigo desarrollado por Coline, distribuido bajo licencia Apache-2.0 y publicado en Hugging Face. Se construye mediante un ajuste fino del modelo base Qwen/Qwen3.5-9B, con una LoRA de rango 128 fusionada en las capas de texto, y se destila a partir de Hence 1 (27B), el modelo mayor de la misma familia. El objetivo es ofrecer en un unico modelo tres tareas de asistencia en linea: completado de codigo, prediccion de la siguiente edicion (next-edit) y autocompletado de escritura en documentos, notas, mensajes, tareas y calendario.

Su relevancia practica esta en el despliegue local: con 9.650 millones de parametros y compilaciones cuantizadas de 5,8 GB (GGUF Q4_K_M) y 5,06 GB (MLX 4 bits), cabe en equipos de consumo y ofrece latencias muy bajas: 0,11 s hasta el primer token en pulsaciones posteriores y unos 0,38 s para una edicion completa en una A100. Incorpora una compuerta de confianza (`gate.json`) que decide si mostrar o no una sugerencia, con una tasa de silencio del 98,9% cuando no procede sugerir nada, frente al 21,9% del modelo base sin ajustar.

El modelo esta pensado para integraciones tipo IDE o editor de texto, no como un asistente conversacional general. Segun la model card, rinde alrededor del 80% de Hence 1 en las pruebas propias del autor y lidera dos de los tres benchmarks de next-edit frente a modelos abiertos de su mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B) con LoRA de rango 128 fusionada en las capas de texto |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, GGUF Q8_0, GGUF Q4_K_M, MLX 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (bf16), GGUF, MLX |
| Modelo base | Qwen/Qwen3.5-9B |
| Destilado de | ColineApp/hence-1 (27B) |
| Tamano de los artefactos | bf16 ~19 GB; GGUF Q8_0 9,79 GB; GGUF Q4_K_M 5,83 GB; MLX 4 bits 5,06 GB |
| Pipeline | text-generation (image-text-to-text en los tags) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y aplica un ajuste fino con una LoRA de rango 128 que posteriormente se fusiona en las capas de texto, de modo que los pesos distribuidos son pesos completos sin adaptadores separados. La especializacion se obtiene por destilacion desde Hence 1, el modelo de 27B de la misma familia, lo que transfiere las capacidades de completado de codigo, prediccion de siguiente edicion y autocompletado de escritura a un modelo tres veces mas pequeno y aproximadamente tres veces mas rapido.

El entrenamiento esta orientado a tareas de autocompletado con formato de prompt propio por superficie (codigo, documentos, notas, mensajes, tareas y calendario), e incluye una compuerta de confianza entrenada que puntua cada sugerencia candidata y decide si mostrarla. El repositorio incluye `gate.json`, `local_reference.py` como cliente de referencia para llama.cpp, las compilaciones GGUF y MLX con sus compuertas correspondientes, y un fichero `NOTICE`. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Completado de codigo en linea (fill-in-the-middle), con 57,7% en SAFIM en modo raw y sin compuerta.
- Prediccion de la siguiente edicion (next-edit): 33,7% de coincidencia exacta en CUHK Next Edit Prediction y 23,9% exacto / 44,1% valorado como bueno en el conjunto Instinct de Continue.
- Autocompletado de escritura en documentos, notas, mensajes, tareas y calendario.
- Compuerta de confianza que decide si mostrar una sugerencia: 98,9% de silencio cuando no procede sugerir.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta especializado en autocompletado, no en dialogo agentico.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: compilaciones locales GGUF y MLX con compuerta propia, cliente de referencia para llama.cpp y plantilla de chat incluida.
- Vision: los tags incluyen image-text-to-text, pero no se documentan capacidades de vision en la model card; no disponible como capacidad confirmada.

## Casos de uso

- Autocompletado en IDE: el modelo se integra en un editor para sugerir continuaciones de codigo en linea con latencia de 0,11 s hasta el primer token en pulsaciones posteriores, lo que permite mostrarlas sin interrumpir el flujo de escritura.
- Prediccion de siguiente edicion tras refactorizaciones: dado un cambio reciente en el codigo, el modelo propone la edicion coherente en otra ubicacion del fichero, con 0,38 s por edicion completa en A100 y buen rendimiento en CUHK y en el conjunto Instinct de Continue.
- Asistente de escritura en documentacion tecnica: completa parrafos en documentos con una tasa de retencion del 58,0% cuando se muestra la sugerencia, la mejor de su fila en la tabla de benchmarks.
- Autocompletado de notas y apuntes: genera continuaciones breves en editores de notas, con la compuerta activada para evitar sugerencias intrusivas cuando no hay contexto suficiente.
- Redaccion de mensajes y correo: sugiere frases en conversaciones y mensajes con una retencion del 53,4%, util en clientes de mensajeria que necesitan respuestas rapidas y discretas.
- Gestion de tareas y calendario: completa titulos y descripciones de tareas (56,6% de retencion) y entradas de calendario (61,8%), adecuado para asistentes de productividad integrados en aplicaciones de gestion personal.
- Despliegue local en estaciones de trabajo: las compilaciones GGUF Q4_K_M (5,83 GB) y MLX 4 bits (5,06 GB) permiten ejecutar el modelo en portatiles con GPU de consumo o Apple Silicon sin conexion a la nube.
- Filtrado de sugerencias en produccion: la compuerta incluida permite descartar el 98,9% de las sugerencias no deseadas, lo que reduce el ruido en interfaces de autocompletado a gran escala.

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados con el mismo arnes y el formato de prompt propio de cada modelo. Los modelos Hence se muestran con su compuerta activada salvo en SAFIM y Real-FIM-Eval, que exigen respuesta en todos los casos.

| Test | Hence-mini 9B | Hence-mini 4B | Hence 1 (27B) | Zeta 2.1 (8B) | Sweep v2 (7B) | Instinct (7B) | GitHub Copilot | Qwen2.5-Coder (32B) | Qwen3.5-9B (base) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Instinct: valorado bueno (4-5/5) | 44,1% | 43,5% | **47,9%** | 29,3% | 23,8% | 38,2% | 21,5% | – | 26,3% |
| Instinct: coincidencia exacta | 23,9% | 25,0% | **27,1%** | 8,6% | 5,7% | 20,9% | 5,2% | – | 9,6% |
| CUHK next-edit: coincidencia exacta | 33,7% | 29,6% | **51,0%** | 26,0% | 18,4% | 0,0%* | 28,1% | – | 20,9% |
| Zed eval set: tasa de aprobados (de 32) | 65,6% | 59,4% | 62,5% | **84,4%** | 71,9% | 40,6%* | 59,4% | – | 56,3% |
| SAFIM: tests superados (raw, sin compuerta) | 57,7% | 52,0% | 69,8% | 51,3% | – | – | 51,3%† | **72,8%** | – |
| Codigo: retenido cuando se muestra | 65,5% | 64,4% | **69,0%** | – | – | – | – | – | 16,4% |
| Documentos: retenido cuando se muestra | **58,0%** | 52,9% | 55,8% | – | – | – | – | – | 16,8% |
| Notas: retenido cuando se muestra | 31,0% | **53,0%** | 34,4% | – | – | – | – | – | 18,7% |
| Mensajes: retenido cuando se muestra | 53,4% | 52,0% | **59,5%** | – | – | – | – | – | 21,8% |
| Tareas: retenido cuando se muestra | 56,6% | 55,0% | **66,8%** | – | – | – | – | – | 23,4% |
| Calendario: retenido cuando se muestra | 61,8% | 47,8% | **74,9%** | – | – | – | – | – | 16,5% |
| Silencio cuando no procede sugerir | 98,9% | **99,2%** | **99,2%** | – | – | – | – | – | 21,9% |

\* Instinct evaluado con prompts construidos por el autor; CUHK encaja mal con su region editable de 7 lineas. † GitHub Copilot sobre una muestra de 2.710 casos.

Datos adicionales de latencia en una A100: primer token en 0,11 s en pulsaciones posteriores y 0,38 s por edicion completa (Hence 1: 0,36 s y 0,94 s). Con compuerta, el modelo muestra sugerencia en el 69,2% de los casos en que se desea (Hence-mini 4B 63,1%, Hence 1 74,5%); sin compuerta, la tasa de retencion global seria del 38,5%.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19 GB en bf16, ~9,8 GB en GGUF Q8_0, ~5,8 GB en GGUF Q4_K_M y ~5,1 GB en MLX 4 bits.
- GPU recomendadas: A100 para las latencias publicadas (0,11 s hasta primer token, 0,38 s por edicion); H100 y GPU de datacenter equivalentes para despliegues concurrentes.
- GPU de consumo: la compilacion Q4_K_M (5,83 GB) cabe en tarjetas con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores; la version Q8_0 requiere 12 GB o mas.
- Apple Silicon: la compilacion MLX 4 bits (5,06 GB) esta pensada para equipos con memoria unificada de 8 GB o mas.
- Opciones de despliegue: llama.cpp con el cliente de referencia `local_reference.py` incluido, MLX para Apple, y transformers para el checkpoint bf16. No se documenta soporte explicito de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: primer token en 0,11 s y edicion completa en 0,38 s sobre A100; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Next-edit (CUHK) | SAFIM (raw) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Hence-mini 9B | 9,65B | No disponible | 33,7% | 57,7% | Apache-2.0 | Pesos abiertos (safetensors, GGUF, MLX) |
| Hence-mini 4B | ~4B | No disponible | 29,6% | 52,0% | Apache-2.0 (segun familia) | Pesos abiertos |
| Hence 1 | 27B | No disponible | 51,0% | 69,8% | Apache-2.0 | Pesos abiertos |
| Zeta 2.1 | 8B | No disponible | 26,0% | 51,3% | No disponible | No disponible |
| Sweep v2 | 7B | No disponible | 18,4% | – | No disponible | No disponible |
| Instinct | 7B | No disponible | 0,0%* | – | No disponible | No disponible |
| Qwen3.5-9B (base) | 9B | No disponible | 20,9% | – | Apache-2.0 | Pesos abiertos |

\* Evaluacion con prompts propios y region editable de 7 lineas, poco adecuada para CUHK.

## Limitaciones y advertencias

- Rendimiento inferior a Hence 1: segun el autor, alcanza aproximadamente el 80% del modelo de 27B en sus pruebas internas, con una diferencia notable en CUHK (33,7% frente a 51,0%).
- Solo ingles declarado: no hay soporte multilingue documentado, lo que limita su uso en entornos en castellano sin evaluacion adicional.
- Especializado en autocompletado: no es un modelo conversacional ni agentico; su uso como asistente general no esta respaldado por los benchmarks publicados.
- Riesgo de alucinacion: como todo modelo generativo, puede producir continuaciones plausibles pero incorrectas en codigo y texto; la compuerta reduce la exposicion, pero no elimina el riesgo.
- Dependencia de la compuerta: las cifras de retencion y silencio presuponen el uso de `gate.json`; sin ella, la tasa de retencion global baja al 38,5% y el modelo base sin ajustar solo se calla el 21,9% de las veces.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que obliga a validarla empiricamente antes de usarla en ficheros grandes.
- Comportamiento variable por superficie: la retencion en notas es del 31,0%, muy por debajo del 53,0% de la variante 4B, debido a la regla de compuerta aplicada en cada caso.
- Licencia Apache-2.0: permite uso comercial, pero el fichero `NOTICE` incluido debe conservarse y revisarse para cumplir los requisitos de atribucion.
- Resultados de terceros no verificables de forma independiente: las filas de Zeta 2.1, Sweep v2, Instinct, GitHub Copilot y Qwen2.5-Coder provienen del mismo arnes del autor.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColineApp/hence-mini-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo del que se destila: https://huggingface.co/ColineApp/hence-1
- Variante menor: https://huggingface.co/ColineApp/hence-mini-4b
- Sitio del proyecto: https://coline.app/hence
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
