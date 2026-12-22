# listeningpost/chip-audio-phi-verify-2b

## Resumen

`chip-audio-phi-verify-2b` es un modelo de transcripcion de audio clinico con redaccion de PHI (Protected Health Information) bajo la normativa HIPAA, publicado por Listening Post sobre el modelo base `google/gemma-4-E2B-it` (2,3B de parametros efectivos, licencia Apache-2.0). El modelo no incorpora fine-tuning sobre datos con PHI: se distribuye con los pesos sin modificar de Gemma 4 E2B-it y opera mediante un prompt de sistema de redaccion HIPAA combinado con una politica obligatoria de "pensamiento efimero en RAM" que elimina la cadena de razonamiento antes de devolver, registrar o propagar la salida.

El problema que resuelve es la transcripcion de audio clinico con redaccion automatica de identificadores sensibles en entornos airgapped (sin conexion a internet) y on-premises, donde el envio de audio con PHI a APIs en la nube no es aceptable. Puede usarse como redactor autonomo de audio a texto redactado o como verificador semantico de segunda etapa sobre candidatos detectados por `listeningpost/chip-audio-phi-scrub-300m`.

Su relevancia actual radica en que documenta explicitamente una diferencia critica de seguridad: en modo sin pensamiento filtra el 80,0% de los clips con PHI, mientras que en modo pensamiento efimero con `max_new_tokens >= 1024` y eliminacion de la cadena de razonamiento en RAM volatil reduce el filtraje al 0,0%, a costa de una latencia mucho mayor (RTF 2,76 frente a 0,11).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E2B-it`, multimodal audio-texto) |
| Parametros totales | no disponible (2,3B efectivos segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (libreria `transformers`, carga con `AutoModelForMultimodalLM`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-E2B-it` con 2,3B de parametros efectivos, orientado a tareas multimodales de audio a texto. La model card indica explicitamente que el entrenamiento es zero-shot: no hay fine-tuning sobre datos con PHI y los pesos de Gemma 4 E2B-it se usan sin modificar. El comportamiento de redaccion proviene de un prompt de sistema HIPAA y de la politica de pensamiento efimero en RAM.

Los datasets citados en los metadatos son `vkatg/multimodal-phi-masking-benchmark` y `gretelai/gretel-pii-masking-en-v1`, empleados para evaluacion con 40 clips clinicos sinteticos degradados y sin PHI de pacientes reales. La innovacion tecnica destacable es la politica de "Airgapped Ephemeral Thinking Policy": el modelo requiere modo de pensamiento con `max_new_tokens >= 1024` y la eliminacion estricta en RAM volatil del canal de pensamiento (etiquetas think y marcas de "Thinking Process") antes de devolver, registrar o incorporar el resultado a contexto multi-turno. Sin este modo, la tasa de fuga de PHI a nivel de clip asciende al 80,0%.

## Capacidades

- Transcripcion de audio clinico en ingles con redaccion de PHI bajo HIPAA Safe Harbor.
- Redaccion con etiquetas tipadas: `[REDACTED_NAME]`, `[REDACTED_DATE]`, `[REDACTED_ID]`, `[REDACTED_CONTACT]`, `[REDACTED_LOCATION]`.
- Preservacion de hechos clinicos, diagnosticos, constantes vitales y dosis de forma literal.
- Modo de razonamiento pensamiento con eliminacion obligatoria de la cadena en RAM volatil.
- Funcion como redactor autonomo de audio a texto redactado o como verificador semantico de segunda etapa sobre candidatos de `chip-audio-phi-scrub-300m`.
- Operacion 100% airgapped y on-premises.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio bidireccional.

## Casos de uso

- Transcripcion de notas de voz clinicas en entornos on-premises: el modelo convierte audio de consulta en texto con PHI redactada mediante etiquetas tipadas, manteniendo diagnostico, constantes vitales y dosis intactos, lo que permite almacenar la transcripcion sin exponer identificadores del paciente.
- Verificacion de segunda etapa sobre un scrubber especializado: los candidatos marcados por `chip-audio-phi-scrub-300m` se reenvian a este modelo para validacion semantica de spans, reduciendo falsos positivos y falsos negativos antes de persistir el texto.
- Cumplimiento HIPAA en hospitales sin conectividad: al ejecutarse airgapped y descartar la cadena de pensamiento en RAM volatil, el modelo encaja en despliegues donde no se permite enviar audio con PHI a servicios en la nube ni escribir trazas de razonamiento en disco.
- Redaccion de grabaciones de ensayos clinicos o sesiones de formacion: se transcriben audios sinteticos o degradados y se aplican etiquetas de redaccion para generar material docente sin datos identificativos.
- Pipeline de anonimizacion previo a analitica: las transcripciones redactadas alimentan procesos de mineria de datos clinicos o control de calidad sin exponer nombres, fechas, identificadores, telefonos, correos, URL, direcciones ni edades superiores a 90 anos.
- Auditoria de fugas de PHI en modo sin pensamiento: el modelo permite reproducir y comparar tasas de fuga entre modos de despliegue para justificar la configuracion obligatoria de `max_new_tokens >= 1024` en produccion.
- Evaluacion de robustez en audio degradado: los 40 clips sinteticos degradados sirven como banco de pruebas para medir la tasa de fuga y la tasa de falsa redaccion en condiciones de calidad reducida.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 40 clips clinicos degradados sinteticos:

| Metrica | Modo pensamiento efimero (`max_new_tokens=1024`, pensamiento eliminado en RAM) | Modo directo sin pensamiento (`max_new_tokens=160`) |
|---|---:|---:|
| Tasa de fuga de PHI a nivel de clip | 0,0% (0/20) | 80,0% (16/20) |
| Tasa de fuga de PHI a nivel de entidad / token | 0,0% / 0,0% | 46,51% / 26,62% |
| Tasa de falsa redaccion en negativos duros | 5,0% (1/20) | 0,0% (0/20) |
| Precision de seguridad HIPAA a nivel de clip | 97,5% (39/40) | 60,0% (24/40) |
| Latencia media (`bs=8`) / RTF | 12,82 s/clip (RTF 2,76) | 0,51 s/clip (RTF 0,11) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base tiene 2,3B de parametros efectivos y se carga en `bfloat16` con `device_map="auto"`, por lo que el requisito real depende de la cuantizacion y del procesador multimodal.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` con `AutoProcessor` y `AutoModelForMultimodalLM`; el resto de servidores (vLLM, llama.cpp, Ollama, TGI) no se documenta.
- Latencia y throughput: 12,82 s por clip con `bs=8` y RTF 2,76 en modo pensamiento efimero; 0,51 s por clip y RTF 0,11 en modo directo sin pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `listeningpost/chip-audio-phi-verify-2b` | 2,3B efectivos | no disponible | Audio a texto con redaccion HIPAA y verificacion de spans | Apache-2.0 | Hugging Face |
| `listeningpost/chip-audio-phi-scrub-300m` | no disponible (nombre sugiere 300M) | no disponible | Scrubber de candidatos PHI de primera etapa | no disponible | Hugging Face |
| `google/gemma-4-E2B-it` | 2,3B efectivos | no disponible | Modelo base multimodal sin politica HIPAA | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modo sin pensamiento filtra el 80,0% de los clips con PHI; ejecutar el modelo en ese modo invalida el proposito de seguridad.
- La politica de pensamiento efimero exige `max_new_tokens >= 1024` y eliminar la cadena de razonamiento en RAM volatil; persistir trazas de pensamiento en disco o logs esta fuera de alcance y compromete la privacidad.
- La latencia en modo seguro es alta (RTF 2,76), lo que descarta el uso en streaming en tiempo real.
- Solo soporta ingles; no se documenta cobertura multilingue.
- La evaluacion se realizo sobre 40 clips sinteticos degradados y sin PHI real de pacientes; el rendimiento en audio clinico real no esta validado en la informacion disponible.
- Tasa de falsa redaccion del 5,0% en negativos duros: puede eliminar informacion que no era PHI.
- La licencia Apache-2.0 aplica al modelo base; el autor no detalla restricciones adicionales de uso comercial, pero el uso clinico real requiere validacion regulatoria propia.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni limites de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/chip-audio-phi-verify-2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo de primera etapa: https://huggingface.co/listeningpost/chip-audio-phi-scrub-300m
- Dataset de evaluacion: https://huggingface.co/datasets/vkatg/multimodal-phi-masking-benchmark
- Dataset de PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
