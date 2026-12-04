# Feleir/privateassistant-command-bert-l4-h256

## Resumen

privateassistant-command-bert-l4-h256 es un modelo de clasificación de intenciones y etiquetado de slots (BIO) desarrollado por el proyecto PrivateAssistant, un asistente de voz para tablet Android orientado a domótica. Se trata de un fine-tuning de BERT-Small L-4 H-256 de Google (11,1 millones de parámetros), entrenado para interpretar comandos domésticos cortos en inglés como "turn off the kitchen", "set a ten minute timer" o "a bit brighter", con una latencia de 30-40 ms en CPU de clase teléfono.

El modelo resuelve un problema concreto de arquitectura: filtrar y estructurar comandos simples en el propio dispositivo, de modo que solo las peticiones que no encajan en el dominio doméstico se envíen a un modelo de lenguaje mayor. No es un checkpoint de transformers: los pesos se distribuyen en un formato propio int8 (`model.bin`) que lee un encoder en Kotlin puro, sin código nativo, diseñado para ejecutarse en Android.

La relevancia del modelo reside en su enfoque de privacidad y eficiencia: inferencia local, sin datos personales en el entrenamiento, con un mecanismo de confianza (umbral 0,88) que delega al LLM cualquier lectura dudosa. La iteración 13 se publicó el 28 de noviembre de 2026 y el repositorio se actualizó el 1 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), 4 capas, hidden 256, 4 cabezas, intermediate 1.024 |
| Parametros totales | 11,1 millones (base BERT-Small L-4 H-256) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | máximo 40 tokens |
| Tipos de cuantizacion | int8 con una escala float32 por fila de salida (simétrica); biases y layer norms en float32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato propio `model.bin` (cabecera `PANLU\1\0\0` + JSON + tensores alineados a 4 bytes); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/bert_uncased_L-4_H-256_A-4, un encoder BERT de 4 capas con hidden de 256, 4 cabezas de atención e intermediate de 1.024. Sobre esa base se añaden dos cabezas: una de clasificación de intención sobre el token `[CLS]` (66 clases) y otra de etiquetado de slots BIO sobre cada token (37 etiquetas). El vocabulario es el WordPiece uncased estándar de BERT (30.522 piezas). El entrenamiento se realizó con torch 2.9.1 y transformers 4.57.1 en CPU con kernels deterministas, 3 épocas, learning rate 1,5e-4, embeddings de palabra congelados y semilla 13.

Los datos de entrenamiento suman 90.665 frases: comandos domésticos sintéticos generados a partir de plantillas del proyecto (con nombres aleatorios de habitaciones, luces, escenas y apps, y errores de reconocimiento de voz imitados) más 12.000 peticiones de CLINC150 (CC BY 3.0) usadas únicamente como ejemplos de "no es un comando doméstico" (clase `other`). No se usaron grabaciones de voz ni transcripciones reales. La exportación a int8 se validó con paridad frente a float en 566 de 568 frases. El modelo no emplea RLHF ni DPO; es un fine-tuning supervisado con dos cabezas.

## Capacidades

- Clasificación de intención en 66 clases: encendido/apagado/conmutación de luces, brillo, escenas, 26 intenciones de TV, temporizadores, alarmas, recordatorios, listas, hora, fecha, clima, noticias, estado del hogar, rutinas, seguimientos, deshacer y correcciones.
- Etiquetado de slots BIO por token con 18 tipos: `target`, `level`, `amount`, `duration`, `label`, `tone`, `color`, `scene`, `app`, `place`, `day`, `device`, `routine`, `time`, `repeat`, `task`, `item`, `list`.
- Clases especiales de control: `nothing` (rechazo o comentario), `ask` (petición genérica) y `other` (delegar a un LLM).
- Cálculo de confianza combinada: el mínimo entre la probabilidad de intención y la probabilidad del token menos seguro.
- Ejecución en dispositivo (on-device) mediante encoder en Kotlin puro, sin dependencias nativas.
- No soporta tool calling genérico, agentes multi-paso, visión, audio ni razonamiento abierto; su función es exclusivamente NLU de comandos cortos.

## Casos de uso

- Asistente de voz doméstico en tablet Android: el modelo interpreta comandos como "turn off the kitchen" en 30-40 ms en CPU de teléfono, permitiendo respuestas locales sin enviar audio a la nube.
- Filtrado previo a un LLM: las peticiones que no alcanzan el umbral de 0,88 o cuya intención no encaja en `intents.json` se delegan a un modelo mayor, reduciendo coste y latencia en el caso común.
- Control de luces y escenas: la intención y los slots `target`, `level`, `color` y `scene` permiten mapear comandos a acciones concretas sobre el hogar simulado o real.
- Gestión de temporizadores y recordatorios: las intenciones de timer, alarm y reminder junto con los slots `duration`, `time` y `repeat` convierten frases como "set a ten minute timer" en parámetros estructurados.
- Control de TV y apps: las 26 intenciones de TV y los slots `app` y `tone` permiten comandos de reproducción, volumen y cambio de aplicación.
- Corrección y deshacer: las intenciones `undo`, `correct_target`, `correct_other` y `correct_less` permiten gestionar errores del usuario en conversaciones multi-turno.
- Desambiguación de nombres del hogar: el modelo se entrena con nombres inusuales, posesivos, numerados e inventados, lo que facilita integrarlo en instalaciones con nombres de dispositivos no estándar.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de evaluación propia del proyecto, no de benchmarks estándar (MMLU, HumanEval, GSM8K no están disponibles).

| Conjunto | Frases | Aprobadas | Acciones erróneas (in-domain / do-nothing) | Manejadas in-domain |
|---|---|---|---|---|
| Built-in | 604 | 516 | 0 / 0 | 85,3% |
| Hand-written | 258 | 243 | 0 / 0 | 92,8% |
| Ask and nothing | 99 | 94 | 0 / 0 | 83,3% |
| TV names | 27 | 27 | 0 / 0 | 100% |
| Remarks dev | 122 | – | 0 / 2 | 95,8% |
| Blind set 1 | 302 | 214 | 10 / 8 | 68,5% |
| Blind set 2 | 154 | 127 | 0 / 4 | 76,8% |
| Blind set 3 | 197 | 140 | 2 / 2 | 57,3% |
| Blind set 4 | 208 | no disponible | no disponible | no disponible |

Validación interna: 98,8% de precisión de intención y 97,6% de coincidencia exacta (intención y todos los slots). Paridad int8/float en 566 de 568 frases.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en int8 (pesos de 11,2 MB más vocabulario y overhead del runtime).
- GPU recomendadas: no requiere GPU; está diseñado para CPU de clase teléfono.
- Cabe en cualquier GPU consumer y en dispositivos Android de gama media; el despliegue objetivo es CPU móvil.
- Opciones de despliegue: encoder Kotlin propio del proyecto PrivateAssistant (repositorio `nlu/`); no compatible con vLLM, llama.cpp, Ollama ni TGI por su formato propietario.
- Latencia: 30-40 ms por comando en CPU de clase teléfono según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| privateassistant-command-bert-l4-h256 | 11,1 M | 40 tokens | Intención + slots domésticos | Apache 2.0 | `model.bin` propio |
| google/bert_uncased_L-4_H-256_A-4 | 11,1 M | 512 tokens | Encoder base | Apache 2.0 | safetensors/PyTorch |
| DistilBERT base uncased | 66 M | 512 tokens | Clasificación general | Apache 2.0 | safetensors/PyTorch |
| Modelos NLU de asistente (p. ej. fine-tunes de CLINC150) | variable | variable | Intención | variable | variable |

La comparativa directa con alternativas de la misma tarea es limitada: no se dispone de datos de benchmarks comparables publicados en la información proporcionada. La principal diferencia frente a BERT base es el contexto reducido (40 tokens) y el formato propietario, que impide su uso fuera del ecosistema PrivateAssistant sin conversión.

## Limitaciones y advertencias

- Dominio restringido: solo comandos domésticos cortos en inglés; no es un modelo de comprensión abierta del lenguaje.
- Contexto máximo de 40 tokens, insuficiente para frases largas o conversaciones extensas.
- Solo inglés; no soporta otros idiomas.
- Los resultados en conjuntos ciegos muestran degradación notable (57,3%-76,8% de casos manejados y hasta 10 acciones erróneas en el blind set 1), lo que indica sensibilidad a la distribución de entrada.
- Requiere un planificador externo que valide la intención contra el hogar y las herramientas; usarlo sin esas comprobaciones está fuera de alcance según el autor.
- No apto para control de seguridad crítica.
- Formato de pesos propietario (`model.bin`) no compatible con transformers, vLLM, llama.cpp ni Ollama; requiere el encoder Kotlin del proyecto.
- Riesgo de alucinación bajo en clasificación, pero posibilidad de acciones erróneas en comandos ambiguos o fuera de distribución.
- Sin datos de sesgos publicados; el entrenamiento usa plantillas sintéticas y CLINC150, lo que puede limitar la diversidad lingüística real.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del ecosistema PrivateAssistant condiciona su integración.

## Enlaces

- Hugging Face: https://huggingface.co/Feleir/privateassistant-command-bert-l4-h256
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Repositorio del proyecto: https://github.com/feleir/privateassistant
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Paper CLINC150 (Larson et al. 2019): https://arxiv.org/abs/1908.08962
