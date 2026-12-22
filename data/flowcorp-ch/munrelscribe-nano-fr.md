# flowcorp-ch/MunrelScribe-Nano-fr

## Resumen

Munrel Scribe Nano (variante francesa, `flowcorp-ch/MunrelScribe-Nano-fr`) es un modelo de 0,6 mil millones de parámetros derivado de Qwen3-0.6B mediante un fine-tuning completo, especializado en la normalización de transcripciones de voz a texto (ASR) en francés e inglés. No es un modelo conversacional: su única tarea es reescribir una transcripción en bruto —minúsculas, sin puntuación, con muletillas, falsos arranques, autocorrecciones y números escritos en palabras— como el texto que el hablante pretendía dictar.

El modelo se distribuye en formato GGUF con cuantización Q4_K_M (378,3 MiB por fichero), lo que permite ejecutarlo en un portátil tras cada dictado. Se controla mediante una línea de control en la cabecera del mensaje de usuario con cuatro ejes (`Styling`, `Structure`, `Context`, `Lang`) y términos opcionales. Está pensado para integrarse como paso de post-procesado en aplicaciones de dictado local, como Munrel Dictate (macOS y Windows), y su licencia propia (`munrel-scribe-model-licence`) restringe el uso comercial.

Su relevancia actual radica en que cubre una tarea concreta y poco atendida —limpieza determinista de salidas ASR— con un modelo lo bastante pequeño para inferencia en tiempo real en hardware de consumo, y con la evaluación y las debilidades publicadas de forma explícita para facilitar contribuciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning completo de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 (~0,6 B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (entradas troceadas a 1.200 bytes) |
| Tipos de cuantización | Q4_K_M (16,00 → 5,24 bits por peso); salida idéntica carácter a carácter al modelo fp32 en el conjunto de control de la release |
| Idiomas soportados | fr, en (un fichero por idioma) |
| Licencia | `munrel-scribe-model-licence` (license: other) |
| Formato de pesos | GGUF (llama.cpp release b10816) |

Datos adicionales del repositorio: tamaño del repo 0,8 GB, fichero `MunrelScribe-Nano-fr-Q4_K_M.gguf` de 396.704.576 bytes (378,3 MiB), SHA-256 `8fe0b8724fdc4f94a2b6386dd99af88b42740466e1cfabe2ff7b247eb729320a`, build interno `scribe-v10`, pipeline `text-generation`, librería `gguf`, endpoints compatibles.

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `Qwen/Qwen3-0.6B`, un transformer denso de 0,6 B de parámetros. No se trata de un modelo MoE ni híbrido. El entrenamiento de la variante francesa cubrió 50.371 unidades y 12.594 pasos en 65 minutos; la inglesa, 60.510 unidades y 15.128 pasos en 78 minutos.

La composición del dataset mezcla datos reales y sintéticos: para el francés, VoxPopuli FR (CC0) y SUMM-RE (CC BY-SA 4.0) constituyen el 25 % de la mezcla; para el inglés, AMI meetings (CC BY 4.0) y VoxPopuli EN (CC0) suponen el 47 %. El resto de la mezcla no está detallado en la información disponible.

La innovación técnica principal es el contrato de formato: el modelo se entrenó con una sintaxis exacta de línea de control (`[Styling: …] [Structure: …] [Context: …] [Lang: …]` y, opcionalmente, `[Terms: …]` con hasta 20 palabras) y con un system prompt fijo que no debe reescribirse. La inferencia está pensada para decodificación greedy siempre (`temperature 0`, `top_k 1`, etiquetas think desactivadas). El autor indica que el Q4_K_M produce salida idéntica carácter a carácter al fp32 en el conjunto de control de la release.

## Capacidades

- Normalización de transcripciones ASR: puntuación, mayúsculas (truecasing), eliminación de muletillas, falsos arranques y autocorrecciones.
- Normalización inversa de números: convierte números escritos en palabras a cifras (`veintitrés mil cuatrocientos cincuenta` → `23 450`), incluidas divisas y horas.
- Control de estilo mediante el eje `Styling` (`casual`, `semi-casual`, `semi-formal`, `formal`); en esta build solo se entrenó con `semi-formal`, por lo que el eje es inerte.
- Control de estructura mediante `Structure`: `prose` (prohíbe viñetas) o `lists` (permite lista Markdown cuando hay una enumeración real de al menos tres elementos).
- Control de contexto mediante `Context`: `general` o `email` (maqueta el texto como mensaje).
- Vocabulario personalizado mediante `[Terms: …]` con hasta 20 palabras (nombres propios, marcas, siglas).
- Soporte bilingüe fr/en con un fichero por idioma y `[Lang: …]` obligatorio y coincidente con el fichero.
- No es un modelo de chat: no responde, no resume, no traduce y no añade contenido.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo se ejecuta tras cada dictado en un portátil (378 MiB, carga de 0,8 s) para convertir la salida cruda del ASR en texto limpio y puntuado, que es exactamente el flujo de Munrel Dictate.
- Correos dictados: con `[Context: email]` el modelo maqueta el texto como mensaje, útil para redactar correos por voz sin edición manual posterior.
- Actas y notas de reunión: con `[Structure: lists]` y transcripciones de reuniones (AMI, VoxPopuli) el modelo puede producir listas Markdown cuando el contenido es una enumeración real, facilitando el paso a documentación.
- Normalización de cifras en contextos financieros o administrativos: convierte importes, horas y cantidades dictadas en palabras a cifras (`23 450 euros`, `14h30`), reduciendo errores de transcripción numérica.
- Post-procesado en pipelines ASR propios: al ser un GGUF servible con `llama-server` y compatible con la API de chat completions, puede insertarse como etapa entre el motor ASR y el almacenamiento del texto.
- Dictado con vocabulario técnico: mediante `[Terms: …]` se fuerzan nombres propios, marcas o siglas (por ejemplo, `Sara, Munrel, GGUF`) que el ASR suele deformar.
- Limpieza de transcripciones de entrevistas o corpus de investigación: elimina hesitaciones y autocorrecciones manteniendo el contenido semántico, útil para preparar texto legible antes de análisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de evaluación con debilidades publicadas, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas ASR en el material proporcionado.

Datos de rendimiento de inferencia sí disponibles: carga de 0,8 s y aproximadamente 436 tok/s de decodificación en una Radeon AI PRO R9700 con Vulkan.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 378,3 MiB; con overhead de contexto de 4.096 tokens la huella ronda 0,5-1 GB, por lo que cabe en cualquier GPU de consumo moderna y en CPU.
- GPU recomendadas: Radeon AI PRO R9700 (medición oficial: ~436 tok/s con Vulkan); cualquier RTX 30/40/50, GPU integrada o Apple Silicon es suficiente por tamaño.
- Cabe en GPU de consumo: sí, en todas las gamas actuales; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp release b10816 (la que generó los GGUF y la que usa Munrel Dictate), `llama-server` con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`, API compatible con `/v1/chat/completions`. No se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 0,8 s de carga y ~436 tok/s de decodificación en Radeon AI PRO R9700 (Vulkan); el resto de hardware no está medido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MunrelScribe-Nano-fr | 0,6 B | 4.096 | Normalización ASR fr/en | `munrel-scribe-model-licence` | GGUF en HF |
| Qwen3-0.6B (base) | 0,6 B | mayor (no detallado aquí) | Chat/generación general | Apache 2.0 (según el modelo base; no verificado en esta información) | HF |
| MunrelScribe-Nano-en | 0,6 B | 4.096 | Normalización ASR en inglés | `munrel-scribe-model-licence` | GGUF en HF |

No se dispone en la información proporcionada de otros modelos comparables especializados en normalización de transcripciones ASR; por tanto, la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- El eje `Styling` es inerte en esta build: solo se entrenó con `semi-formal`; los valores `casual`, `semi-casual` y `formal` no producen el efecto esperado.
- El system prompt y la sintaxis de la línea de control son fijos: reescribirlos degrada la salida, ya que el modelo se entrenó con esa cadena exacta.
- Un fichero por idioma: hay que seleccionar el modelo según el idioma del audio y pasar el `[Lang: …]` coincidente; no hay multilingüismo dentro de un mismo fichero.
- No es un modelo de chat: no responde preguntas, no resume ni traduce; usarlo fuera de su tarea produce resultados no fiables.
- Decodificación greedy obligatoria (`temperature 0`, `top_k 1`, etiquetas think desactivadas); otros ajustes de muestreo no están validados.
- Contexto limitado a 4.096 tokens con entradas troceadas a 1.200 bytes: transcripciones largas deben fragmentarse.
- Licencia propia `munrel-scribe-model-licence` (license: other): las restricciones de uso comercial deben consultarse en el enlace de licencia antes de desplegar en producción.
- El autor publica explícitamente las debilidades del modelo y solicita contribuciones (más pares de dictado reales, más entrenamientos, revisión de salidas), lo que indica que la cobertura de casos reales es incompleta.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de reescritura, cualquier añadido no deseado sería un fallo crítico en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flowcorp-ch/MunrelScribe-Nano-fr
- Variante inglesa: https://huggingface.co/flowcorp-ch/MunrelScribe-Nano-en
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de código y evaluación: https://github.com/alexxxcoelho/munrel-scribe
- Contrato de formato: https://github.com/alexxxcoelho/munrel-scribe/blob/main/FORMAT.md
- Licencia del modelo: https://github.com/alexxxcoelho/munrel-scribe/blob/main/LICENSE-MODEL
- Guía de contribución: https://github.com/alexxxcoelho/munrel-scribe/blob/main/CONTRIBUTING.md
- Aplicación Munrel Dictate: https://munrel.com/dictate
- Datasets citados: https://huggingface.co/datasets/linagora/SUMM-RE, https://huggingface.co/datasets/facebook/voxpopuli, https://huggingface.co/datasets/edinburghcstr/ami
