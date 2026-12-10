# GoktusETH/turkish-voice-box-turbo-v3

## Resumen

Turkish Voice Box Turbo v3 es un ajuste fino bilingüe turco-inglés del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo`. Lo desarrolla el usuario independiente GoktusETH y se publica en Hugging Face como pesos abiertos bajo licencia MIT. El modelo resuelve la transcripción de audio a texto en turco manteniendo, al mismo tiempo, un rendimiento sólido en inglés, un escenario en el que los ajustes monolingües suelen degradar el idioma secundario.

El modelo se distribuye empaquetado como un GGUF cuantizado en `Q8_0` de 886,4 MB, listo para ejecutarse en Handy, `whisper.cpp` y `transcribe.cpp`, junto con el adaptador LoRA original en safetensors. La arquitectura subyacente es la del transformer encoder-decoder de Whisper, con 808.904.208 parámetros totales, y el ajuste se realizó mediante un LoRA all-linear de rango 32 sobre las 232 capas lineales del modelo base.

Su relevancia actual radica en que ofrece una mejora medible y verificada sobre el modelo base en ambos idiomas (reducción del WER del 7,51 % al 6,96 % en turco y del 4,83 % al 4,22 % en inglés) sin sacrificar el rendimiento en inglés, y con un formato de despliegue ligero que cabe en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.904.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | Q8_0 (GGUF); adaptador LoRA en safetensors (fp) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0), safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para reconocimiento automático del habla. Sobre él se aplicó un ajuste fino mediante LoRA all-linear con rango 32 y alpha 64, que afecta a las 232 capas lineales del modelo (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2`) con 27,85 millones de parámetros entrenables. El adaptador se fusionó posteriormente en los pesos del modelo y se exportó a GGUF en cuantización Q8_0.

Los datos de entrenamiento proceden exclusivamente de corpus de licencia abierta: `google/fleurs` (CC-BY-4.0) y Common Voice 17 turco (CC0-1.0). No se especifica en la información disponible el número de tokens ni de horas de audio empleadas, ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es la preservación de puntuación y mayúsculas en la transcripción, orientada a dictado natural y transcripciones de producción, así como la mejora simultánea en ambos idiomas sin regresión en inglés.

## Capacidades

- Transcripción de audio a texto (speech-to-text) en turco e inglés.
- Reconocimiento bilingüe con preservación de puntuación y mayúsculas.
- Salida compatible con `whisper.cpp`, `transcribe.cpp` y la aplicación Handy.
- Adaptador LoRA reutilizable sobre el modelo base para ajustes posteriores.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.
- Capacidades multilingües limitadas a turco e inglés según la model card.

## Casos de uso

- Dictado por voz en turco: el modelo transcribe audio en tiempo real preservando puntuación y mayúsculas, lo que lo hace adecuado para herramientas de escritura por voz en escritorio.
- Subtitulado de contenido audiovisual turco: genera transcripciones con formato natural que reducen el trabajo de post-edición.
- Atención al cliente con voz: permite transcribir llamadas o mensajes de voz en turco para su análisis posterior o enrutamiento.
- Aplicaciones de accesibilidad: conversión de voz a texto para usuarios con dificultades motoras, ejecutable localmente en hardware de consumo gracias al GGUF Q8_0.
- Procesamiento de corpus bilingües turco-inglés: transcripción de entrevistas o reuniones que alternan ambos idiomas.
- Despliegue en el borde (edge): al caber en un GGUF de 886,4 MB, puede ejecutarse en portátiles sin GPU dedicada mediante `whisper.cpp` o Handy.
- Base para ajustes posteriores: el adaptador LoRA en safetensors permite continuar el entrenamiento sobre dominios específicos (legal, médico, técnico).

## Benchmarks y rendimiento

Evaluación sobre conjuntos de test estrictamente reservados de `google/fleurs` (`tr_tr`, 200 clips; `en_us`, 200 clips), con la fórmula `accuracyGrade` de Handy:

| Modelo | WER turco (nota) | WER ingles (nota) | Media geometrica EN+TR (nota) |
|---|---:|---:|---:|
| Base `openai/whisper-large-v3-turbo` | 7,51 % (B) | 4,83 % (A-) | 6,02 % (B+) |
| Turkish Voice Box Turbo v3 | 6,96 % (B) | 4,22 % (A-) | 5,42 % (B+) |
| Delta | -0,55 pp (-7,3 % rel.) | -0,61 pp (-12,6 % rel.) | -0,60 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 886,4 MB en disco; la inferencia en `whisper.cpp` requiere aproximadamente 1-2 GB de memoria, dependiendo del backend.
- GPU recomendadas: no se especifican en la información disponible; el modelo está pensado para ejecución en CPU mediante `whisper.cpp`/Handy.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del GGUF Q8_0.
- Opciones de despliegue: Handy, `whisper.cpp`, `transcribe.cpp`; el adaptador LoRA puede cargarse con PEFT sobre el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER turco | WER ingles | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Turkish Voice Box Turbo v3 | 808,9 M | tr, en | 6,96 % | 4,22 % | MIT | GGUF, safetensors |
| `openai/whisper-large-v3-turbo` (base) | 808,9 M | multilingue | 7,51 % | 4,83 % | MIT | safetensors |
| `openai/whisper-large-v3` | no disponible | multilingue | no disponible | no disponible | MIT | safetensors |

No se dispone de datos de benchmarks de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenar con FLEURS y Common Voice, puede heredar los sesgos de esos corpus.
- Riesgo de alucinación: como todo modelo de transcripción, puede generar texto no presente en el audio en segmentos con ruido o silencio.
- Limitaciones de idioma: solo turco e inglés; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: MIT, permite uso comercial; los datos de entrenamiento son CC-BY-4.0 (FLEURS) y CC0-1.0 (Common Voice 17 TR).
- Caveat para producción: el modelo se publica con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente; los benchmarks son autoinformados por el autor.
- La ventana de audio está limitada a los 30 segundos propios de Whisper; para audios más largos se requiere segmentación.

## Enlaces

- Hugging Face: https://huggingface.co/GoktusETH/turkish-voice-box-turbo-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Handy: https://github.com/cjpais/Handy
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17 TR: https://huggingface.co/datasets/ysdede/commonvoice_17_tr_fixed
