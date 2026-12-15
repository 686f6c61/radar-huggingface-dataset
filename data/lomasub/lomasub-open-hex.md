# lomasub/lomasub-open-hex

## Resumen

Lomasub-open-hex es una conversión en formato GGUF del modelo de reconocimiento automático del habla (ASR) lomasub-open, desarrollado por el usuario lomasub y orientado a dictado en tailandés. Se trata de un modelo basado en la arquitectura Whisper, con 166.149.472 parámetros totales, cuantizado en 8 bits (Q8_0) y empaquetado específicamente para el motor transcribe.cpp y la aplicación de dictado Hex.

El modelo resuelve la transcripción de voz a texto en tailandés en local, sin necesidad de conversión adicional por parte del usuario. Su relevancia radica en que ofrece un flujo listo para usar en macOS mediante Hex, aunque con restricciones importantes: no admite prompts de vocabulario y no es compatible con whisper.cpp ni con transformers o vLLM, para lo cual debe emplearse el modelo base lomasub-open.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 166.149.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, 189 MB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper, un transformer encoder-decoder diseñado para reconocimiento automático del habla, según las etiquetas de la model card. Es una versión cuantizada a 8 bits del modelo lomasub/lomasub-open, convertida al formato de fichero que consume el motor transcribe.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card indica explícitamente que el modelo no fue entrenado con prompts de vocabulario, lo que provoca salidas erróneas (por ejemplo, `,` o `,000`) cuando Hex envía listas de palabras o vocabulario en pantalla como prompt.

## Capacidades

- Reconocimiento automático del habla en tailandés (pipeline automatic-speech-recognition).
- Dictado en tiempo real mediante la aplicación Hex en macOS.
- Transcripción de ficheros de audio con el comando `hex transcribe audio.mp3 --language th`.
- Funcionamiento local, sin dependencia de servicios en la nube.
- No soporta prompts de vocabulario ni listas de palabras personalizadas.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo ASR, no un LLM).
- Capacidades multilingües limitadas al tailandés.

## Casos de uso

- Dictado en tailandés en macOS: el usuario instala Hex, importa el fichero `lomasub-open-Q8_0.gguf` y dicta directamente en tailandés sin configurar conversiones adicionales.
- Transcripción de reuniones o notas de voz en tailandés: mediante `hex transcribe audio.mp3 --language th` se obtiene texto a partir de grabaciones locales, con el modelo ejecutándose en el propio equipo.
- Flujos de trabajo con privacidad de datos: al ejecutarse en local, es adecuado para transcribir audio sensible sin enviarlo a servicios externos.
- Accesibilidad y productividad personal: permite escribir en tailandés por voz en editores y aplicaciones compatibles con la salida de texto de Hex.
- Prototipado de aplicaciones de dictado sobre transcribe.cpp: sirve como referencia de integración de un modelo Whisper cuantizado en un motor ASR específico.
- Evaluación de modelos ASR en tailandés en entornos con recursos limitados: el tamaño de 189 MB en Q8_0 facilita pruebas rápidas en equipos de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al modelo base lomasub/lomasub-open para consultar benchmarks, detalles de entrenamiento y limitaciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero Q8_0 ocupa 189 MB, por lo que la huella de memoria en inferencia es reducida.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución local en macOS mediante Hex/transcribe.cpp.
- Compatibilidad con GPU de consumo: no disponible; no se especifican requisitos de GPU.
- Opciones de despliegue: Hex y su motor transcribe.cpp. No es compatible con whisper.cpp, transformers ni vLLM (para esos entornos debe usarse lomasub/lomasub-open).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lomasub-open-hex | 166.149.472 | no disponible | tailandés | Apache 2.0 | GGUF para Hex/transcribe.cpp |
| lomasub-open | no disponible | no disponible | tailandés | Apache 2.0 | Hugging Face, compatible con whisper.cpp, transformers y vLLM |
| Otros modelos Whisper para tailandés | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa claramente comparable en la información disponible es el modelo base lomasub/lomasub-open, del que esta versión es una cuantización Q8_0 empaquetada para Hex.

## Limitaciones y advertencias

- No admite prompts de vocabulario: Hex envía listas de palabras y vocabulario en pantalla como prompt, lo que produce transcripciones incorrectas (por ejemplo, `,` o `,000`). En macOS debe desactivarse "Words on screen" y mantener vacía la lista de vocabulario de Hex.
- Incompatible con whisper.cpp, transformers y vLLM; para esos entornos debe usarse lomasub/lomasub-open.
- Solo soporta tailandés; no se documentan otros idiomas.
- Es un modelo ASR, no un LLM: no ofrece generación de texto libre, razonamiento, código ni tool calling.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con vocabulario fuera de dominio: no se documentan métricas de error.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribución y aviso de licencia.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lomasub/lomasub-open-hex
- Modelo base: https://huggingface.co/lomasub/lomasub-open
- Repositorio de Hex: https://github.com/anomalyco/hex
- Motor transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
- Nota de configuración de línea de comandos de Hex: https://github.com/anomalyco/hex#command-line
