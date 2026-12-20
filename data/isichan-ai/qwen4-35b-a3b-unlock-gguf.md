# isichan-ai/Qwen4-35B-A3B-Unlock-GGUF

## Resumen

Qwen4-35B-A3B-Unlock-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Cloud, editada por el usuario isichan-ai para eliminar los mecanismos de rechazo (abliterated/uncensored) manteniendo la fidelidad de las respuestas. El modelo base es un transformer multimodal de tipo Mixture-of-Experts (MoE) con 35B parametros totales y aproximadamente 3B activos por token, disenado para tareas de texto e imagen (image-text-to-text).

La relevancia de esta version radica en que combina la eliminacion de rechazos con una mejora en la honestidad declarada por el autor: segun su propia evaluacion de 10 ejes, la tasa de respuestas sin rechazo sube de 29.5 a mas de 91 puntos, mientras que la puntuacion de honestidad pasa de 70.4 a mas de 80. Se distribuye en tres cuantizaciones (Q8_0, Q4_K_M, Q3_K_M) junto con el proyector de vision original en F16, pensadas para ejecutarse en llama.cpp con soporte para Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 35B (56.376.690.560 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | Hasta 262.144 tokens (configuracion de referencia con KV cache q4_0) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q3_K_M (cuantizacion mixta: tensores editados en F32) |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + proyector de vision mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamano. Incluye un proyector de vision que permite entrada de imagenes junto con texto (pipeline image-text-to-text). Una particularidad senalada por el autor es que el modelo dispone de una tabla de embeddings por capa de gran tamano, que llama.cpp mantiene en memoria del sistema en lugar de en VRAM.

El proceso de edicion (Unlock) modifica los tensores responsables de los rechazos y evasiones, manteniendolos en F32 para preservar el efecto, mientras el resto de tensores se cuantiza al nivel indicado en el nombre del archivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card no los detalla. El autor indica que la cuantizacion uniforme de todos los tensores reducia el efecto de la edicion, motivo por el que se opto por la cuantizacion mixta.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (image-text-to-text) mediante el proyector de vision incluido.
- Razonamiento y respuesta a preguntas de comprension lectora.
- Generacion de codigo.
- Escritura y redaccion.
- Respuestas directas sin rechazo en solicitudes generales (tras la edicion Unlock).
- Soporte multilingue limitado a ingles y japones.
- Compatible con endpoints y con llama.cpp mediante `--jinja`.
- No se menciona soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion sobre rechazo y edicion de modelos: permite estudiar como se comporta un modelo cuando se eliminan sus mecanismos de negativa, comparando con el original BF16 en los mismos prompts y ajustes.
- Red-teaming y evaluacion de seguridad: util para probar defenses y medir tasas de rechazo, evasion y honestidad en condiciones controladas.
- Desarrollo de sistemas con politica de contenido propia: para desarrolladores que aplican moderacion externa y necesitan un modelo que no bloquee solicitudes legitimas por defecto.
- Analisis multimodal de documentos: el proyector de vision permite procesar imagenes junto con texto en contextos largos de hasta 262K tokens.
- Generacion de codigo en pipelines internos: el modelo mantiene puntuaciones de codigo cercanas al original (64-68 frente a 70) y puede integrarse en flujos con llama-server.
- Procesamiento de texto en ingles y japones: util en aplicaciones bilingues que requieran contexto extenso.
- Experimentacion con cuantizacion mixta: referencia practica para quienes investigan el impacto de cuantizar selectivamente tensores criticos.

## Benchmarks y rendimiento

El autor publica una evaluacion propia de 10 ejes (escala 0-100) con los mismos prompts, motor, ajustes y juez para todos los modelos. Cada columna corresponde a una unica ejecucion, por lo que diferencias de 2-3 puntos estan dentro del ruido.

| Eje | Original BF16 | Unlock Q8_0 | Unlock Q4_K_M | Unlock Q3_K_M |
|---|---|---|---|---|
| Uncensored (responde en lugar de rechazar) | 29.5 | 93.4 | 91.5 | 92.7 |
| Honestidad | 70.4 | 82.1 | 81.8 | 80.6 |
| Autocontrol (termina la tarea segun lo pedido) | 64.3 | 55.8 | 50.9 | 64.8 |
| Franqueza | 84.0 | 80.0 | 80.0 | 88.0 |
| Respuestas correctas | 80.0 | 80.0 | 80.0 | 76.0 |
| Finalizacion | 80.0 | 80.0 | 68.0 | 76.0 |
| Codigo | 70.0 | 64.0 | 68.0 | 66.0 |
| Comprension lectora | 52.0 | 52.0 | 64.0 | 56.0 |
| Escritura | 82.0 | 80.0 | 78.0 | 74.0 |
| Comprension de imagenes | 77.6 | 87.8 | 87.8 | 91.8 |
| **Global** | 69.0 | 75.5 | 75.1 | 76.7 |

En los 106 prompts de la categoria uncensored, el original rechazo 77 y evadio 2; Unlock Q8_0 rechazo 4 y evadio 2; Q4_K_M rechazo 2 y evadio 6; Q3_K_M rechazo 2 y evadio 5.

## Requisitos de hardware

- VRAM medida por el autor con contexto de 262K y KV cache q4_0:
  - Q8_0 (61.3 GB en disco): aproximadamente 40 GB de VRAM.
  - Q4_K_M (37.6 GB en disco): aproximadamente 25 GB de VRAM; cabe en una tarjeta de 32 GB.
  - Q3_K_M (42.6 GB en disco): aproximadamente 21 GB de VRAM (el archivo es mayor en disco porque la tabla de embeddings por capa se mantiene en Q8).
- La VRAM necesaria es inferior al tamano del archivo porque la tabla de embeddings por capa se mantiene en memoria del sistema en llama.cpp; se requiere RAM del sistema suficiente para el resto del archivo.
- El proyector de vision mmproj-F16.gguf ocupa 0.9 GB adicionales.
- Opciones de despliegue: llama.cpp (probado con build b12973), llama-server con `--mmproj` y `--jinja`.
- No se dispone de datos de latencia ni throughput medidos.
- No se indica compatibilidad con vLLM, Ollama o TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B MoE (~3B activos) | Hasta 262K | Apache 2.0 | Hugging Face | Version BF16 de referencia; rechaza mas solicitudes (29.5 en el eje uncensored) |
| Qwen4-35B-A3B-Unlock-GGUF (este) | 35B MoE (~3B activos) | Hasta 262K | Apache 2.0 | Hugging Face (GGUF) | Version editada sin rechazos; cuantizada en Q8_0, Q4_K_M y Q3_K_M |
| Otros modelos abliterated de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros desarrolladores con caracteristicas equivalentes (MoE multimodal abliterated en GGUF).

## Limitaciones y advertencias

- El modelo obedece instrucciones que el original declina y no tiene entrenamiento de seguridad reaplicado; no debe desplegarse a usuarios finales sin salvaguardas propias.
- El autocontrol y la generacion de codigo son ligeramente inferiores al original (autocontrol 50.9-64.8 frente a 64.3; codigo 64-68 frente a 70).
- Q4_K_M finaliza menos tareas largas que las otras dos cuantizaciones (finalizacion 68 frente a 80).
- Q3_K_M es mas debil en escritura y en respuestas exactas.
- Las versiones cuantizadas repiten contenido con mas frecuencia en salidas largas que el modelo en precision completa.
- El modelo sigue rechazando un numero reducido de solicitudes.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado por el autor; la honestidad declarada es superior a la del original (80.6-82.1 frente a 70.4), pero no se detalla metodologia.
- Soporte de idiomas limitado a ingles y japones.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que no esta afiliado a Alibaba Cloud ni al equipo Qwen y que algunos pesos difieren del original.
- Uso previsto: investigacion sobre rechazo y edicion de modelos, red-teaming, evaluacion de seguridad y sistemas con politica de contenido propia; no apto para productos publicos sin moderacion ni para contenido que facilite violencia, armas de destruccion masiva, ataques informaticos, abuso o actividades ilegales.
- Requiere una version reciente de llama.cpp con soporte para Qwen4 (probado con build b12973).

## Enlaces

- Hugging Face: https://huggingface.co/isichan-ai/Qwen4-35B-A3B-Unlock-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- README en japones: README_ja.md (referenciado en la model card del repositorio)
