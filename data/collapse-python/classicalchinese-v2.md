# collapse-python/ClassicalChinese-V2

## Resumen

ClassicalChinese-V2 es un modelo de generacion de texto de muy pequeno tamano (74.860.032 parametros, aproximadamente 0,075B) desarrollado por el usuario collapse-python y publicado en Hugging Face. Esta entrenado con la arquitectura del decodificador de texto Muse-Glimmer y esta especializado en chino clasico (文言文), con soporte para lectura en chino tradicional y simplificado y respuestas en chino clasico tradicional.

El modelo emplea un enfoque de nivel de caracter (character-level) y su plantilla de chat anade automaticamente la instruccion «以繁體文言答。」 (responder en chino clasico tradicional). Se distribuye en formato safetensors con codigo de modelo personalizado que requiere `trust_remote_code=True`, y existe una version cuantizada en GGUF en un repositorio separado.

Su relevancia radica en ser un modelo extremadamente ligero y especializado para tareas de chino clasico, adecuado para entornos con recursos muy limitados, aunque su tamano reducido implica capacidades acotadas a preguntas, definiciones y conversacion breve en chino clasico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse-Glimmer (decodificador de texto, character-level) |
| Parametros totales | 74.860.032 (~0,075B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32 (pesos safetensors); versiones Q* en GGUF en repositorio separado |
| Idiomas soportados | Chino (zh): chino clasico, chino tradicional y simplificado |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (F32, 147 tensores, 299.455.688 bytes); GGUF en `collapse-python/ClassicalChinese-v2-GGUF` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Muse-Glimmer, implementada como `MuseGlimmerHFForCausalLM` en los ficheros `hf_model.py` y `model.py` del repositorio, lo que exige cargar el modelo con `trust_remote_code=True`. Se trata de un modelo de nivel de caracter (character-level) orientado a la generacion de texto en chino clasico, con un total de 74.860.032 parametros distribuidos en 147 tensores.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card no detalla innovaciones tecnicas adicionales mas alla de la propia arquitectura Muse-Glimmer y la plantilla de chat integrada que fuerza respuestas en chino clasico tradicional.

## Capacidades

- Generacion de texto en chino clasico (文言文) a nivel de caracter.
- Lectura y comprension de chino clasico en chino tradicional y simplificado.
- Respuestas en chino clasico tradicional mediante plantilla de chat integrada.
- Conversacion de tipo chat mediante `apply_chat_template`.
- Preguntas y definiciones en chino clasico (por ejemplo, «何謂仁？»).
- Conversacion breve de tematica cotidiana en chino clasico.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente educativo de chino clasico: el modelo responde a preguntas y definiciones sobre terminos y conceptos clasicos (como el ejemplo «何謂仁？» de la model card), util en entornos de ensenanza con recursos de computo muy limitados.
- Generacion de texto en estilo clasico: produccion de parrafos breves en chino clasico tradicional para ejercicios, ejemplos o contenido estilistico, aprovechando la plantilla de chat que fuerza el registro clasico.
- Prototipado y experimentacion en NLP de chino clasico: su tamano de ~0,075B permite entrenar, ajustar o desplegar rapidamente en una unica GPU de consumo o incluso en CPU, lo que lo hace adecuado para investigacion inicial.
- Aplicaciones embebidas o de bajo consumo: al pesar aproximadamente 0,3 GB en F32 (y menos en GGUF cuantizado), puede integrarse en dispositivos con memoria restringida para tareas acotadas de generacion en chino clasico.
- Normalizacion o asistencia de lectura de textos clasicos: el soporte de chino tradicional y simplificado permite usarlo como apoyo para interpretar fragmentos de chino clasico en aplicaciones de lectura.
- Base para fine-tuning especializado: al ser un modelo pequeno con codigo abierto bajo AGPL-3.0, sirve como punto de partida para ajustes en dominios concretos del chino clasico (poesia, filosofia, textos historicos) con coste de computo minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en F32 (299.455.688 bytes de pesos); las versiones GGUF cuantizadas Q* del repositorio `ClassicalChinese-v2-GGUF` requieren menos memoria, aunque no se especifican cifras exactas.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere hardware de datacenter (A100, H100) dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (por ejemplo, RTX 4090 o modelos inferiores) e incluso en CPU, dado su tamano inferior a 1 GB.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (safetensors); llama.cpp u otros motores compatibles con GGUF mediante el repositorio `ClassicalChinese-v2-GGUF`. No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClassicalChinese-V2 | 74.860.032 (~0,075B) | No disponible | Chino (clasico, tradicional, simplificado) | AGPL-3.0 | Hugging Face (safetensors + GGUF) |
| ClassicalChinese-V1 | No disponible | No disponible | Chino (clasico) | No disponible | Hugging Face (`collapse-python/ClassicalChinese-V1`) |
| Otros modelos de chino clasico | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa comparable identificada en la informacion disponible es la version anterior ClassicalChinese-V1 del mismo autor, de la que no se detallan parametros ni licencia. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de nivel de caracter y muy pequeno (~0,075B): no garantiza conocimiento moderno, razonamiento extenso ni precision historica.
- Las entradas en chino vernaculo (白话) o en idiomas distintos del chino pueden producir respuestas inestables.
- Riesgo de alucinacion en contenidos facticos o historicos, agravado por el reducido tamano del modelo.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas con entradas largas.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso en red y distribucion; es necesario revisar su compatibilidad con el uso comercial previsto.
- Requiere `trust_remote_code=True` para cargar el codigo personalizado (`hf_model.py`, `model.py`), lo que implica ejecutar codigo del autor del modelo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/collapse-python/ClassicalChinese-V2
- Version GGUF: https://huggingface.co/collapse-python/ClassicalChinese-v2-GGUF
- Version anterior V1: https://huggingface.co/collapse-python/ClassicalChinese-V1
