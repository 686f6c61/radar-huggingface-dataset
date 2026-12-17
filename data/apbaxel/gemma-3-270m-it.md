# apbaxel/gemma-3-270m-it

## Resumen

`apbaxel/gemma-3-270m-it` es un espejo (mirror) sin modificaciones del artefacto cuantizado en int8 `gemma3-270m-it-q8.litertlm`, publicado originalmente por `litert-community/gemma-3-270m-it`. Se trata de una derivacion del modelo base `google/gemma-3-270m-it` de Google, empaquetada en el formato LiteRT-LM para ejecucion en CPU generica, con pesos cuantizados a 8 bits (weight-only) y cache KV en coma flotante. El archivo ocupa 304.005.120 bytes (aproximadamente 0,3 GB), lo que lo convierte en un artefacto muy ligero orientado a inferencia en dispositivo (on-device) y entornos con recursos muy limitados.

El modelo pertenece a la familia Gemma 3 de Google, disenada para despliegue en hardware modesto, y esta ajustado para instrucciones (sufijo `-it`). Su relevancia practica radica en que permite ejecutar generacion de texto en CPU sin GPU dedicada, con un peso en disco inferior a 300 MB tras cuantizacion, lo que facilita su integracion en aplicaciones de escritorio, moviles o sistemas embebidos mediante el runtime LiteRT-LM. El repositorio tiene 83 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy baja y un caracter de espejo de conveniencia mas que de modelo activamente mantenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3; detalles finos no disponibles en la informacion proporcionada) |
| Parametros totales | 270M (segun el identificador del modelo; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 weight-only, KV cache en float (artefacto q8) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy incorporada) |
| Formato de pesos | LiteRT-LM (`.litertlm`); no incluye variantes `.task`, MediaTek ni Qualcomm NPU |

## Arquitectura y entrenamiento

El artefacto es una copia sin modificaciones del archivo `gemma3-270m-it-q8.litertlm` publicado por `litert-community`, con SHA256 `757e9119fa5bd667a2774fb470ac4afcd3190a21c677f8e69a5d6bc908abdd63`. El modelo subyacente es `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 con aproximadamente 270 millones de parametros, ajustado para seguir instrucciones. El empaquetado LiteRT-LM aplica cuantizacion int8 solo a los pesos, manteniendo la cache KV en coma flotante, y esta compilado para ejecucion en CPU generica (no para aceleradores NPU de MediaTek o Qualcomm).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base. El repositorio no introduce cambios propios: su unico valor anadido es la redistribucion del artefacto q8 bajo los terminos de la licencia Gemma.

## Capacidades

- Generacion de texto autoregresiva en modo chat/instrucciones (variante `-it`).
- Ejecucion en CPU generica mediante el runtime LiteRT-LM, sin requerir GPU.
- Inferencia en dispositivo con huella de memoria reducida gracias a la cuantizacion int8 de pesos.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingues: no disponibles en la informacion proporcionada para este artefacto concreto.
- No se documentan modos especiales (thinking, vision, audio) en la model card del espejo.

## Casos de uso

- Clasificacion y etiquetado de texto en el borde: el modelo cabe en menos de 300 MB y corre en CPU, por lo que puede desplegarse en portatiles, Raspberry Pi o moviles para tareas de etiquetado simple sin conexion a la nube.
- Asistentes locales de bajo consumo: integrable en aplicaciones de escritorio que necesitan generacion de texto basica (autocompletado, resumenes cortos) sin depender de APIs externas.
- Filtrado y moderacion preliminar en pipelines: util como primera capa de deteccion de contenido o clasificacion de intenciones antes de escalar a un modelo mayor.
- Prototipado rapido de aplicaciones LiteRT-LM: sirve como artefacto de referencia para validar el runtime LiteRT-LM en CPU antes de integrar modelos mayores o variantes NPU.
- Generacion de respuestas en entornos air-gapped: al ser un archivo unico y autocontenido, facilita despliegues sin conectividad en sistemas con requisitos de aislamiento.
- Educacion y experimentation: tamano reducido y licencia abierta con condiciones permiten usarlo en cursos y pruebas de concepto de inferencia on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo de pesos ocupa 304.005.120 bytes (aproximadamente 0,3 GB); con cache KV en float y overhead del runtime, se estima un consumo de RAM del orden de 0,4-0,6 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no aplica; el artefacto esta compilado para CPU generica (`litertlm` CPU), no para NPU MediaTek ni Qualcomm.
- Cabe en GPU consumer: si, en cualquier GPU moderna, aunque el runtime objetivo es CPU; no se documenta soporte GPU para esta variante.
- Opciones de despliegue: runtime LiteRT-LM (unico formato soportado por el artefacto `.litertlm`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `apbaxel/gemma-3-270m-it` (este) | ~270M | No disponible | Gemma Terms of Use | LiteRT-LM (q8) | Hugging Face, 83 descargas |
| `litert-community/gemma-3-270m-it` | ~270M | No disponible | Gemma Terms of Use | LiteRT-LM (q8 y otras variantes) | Hugging Face (origen del espejo) |
| `google/gemma-3-270m-it` | ~270M | No disponible | Gemma Terms of Use | Safetensors (modelo base) | Hugging Face (modelo oficial) |

La comparativa se limita a las tres variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: cualquier problema del artefacto original se hereda; el autor no ofrece soporte ni garantias.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a condiciones, incluida la Prohibited Use Policy y las restricciones de distribucion de la seccion 3.1; es obligatorio revisar los terminos antes de redistribuir o desplegar en produccion.
- Tamano de 270M parametros: capacidad limitada para razonamiento complejo, codigo avanzado o tareas que requieran contexto largo; el riesgo de alucinacion es alto en dominios especializados.
- Contexto maximo no documentado en la informacion disponible: no se puede planificar el uso en conversaciones multi-turno largas sin verificar la model card oficial.
- Idiomas soportados no documentados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles.
- Formato propietario LiteRT-LM: no es directamente convertible a GGUF ni ejecutable en llama.cpp, Ollama o vLLM sin herramientas adicionales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento para comparar con alternativas.
- Adopcion muy baja (83 descargas, 0 likes): el repositorio puede desaparecer o quedar sin mantenimiento.

## Enlaces

- Repositorio del espejo: https://huggingface.co/apbaxel/gemma-3-270m-it
- Artefacto original LiteRT-LM: https://huggingface.co/litert-community/gemma-3-270m-it
- Modelo base oficial: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
