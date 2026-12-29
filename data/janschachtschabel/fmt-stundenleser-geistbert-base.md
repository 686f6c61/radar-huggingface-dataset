# JanSchachtschabel/fmt-stundenleser-geistbert-base

## Resumen

FMT Stundenleser (GeistBERT base) es un modelo de clasificación de texto multietiqueta y multi-tarea en alemán desarrollado por Jan Schachtschabel, entrenado a partir del backbone GeistBERT_base. Recibe una descripción corta en alemán de una sesión didáctica o actividad de aprendizaje y predice en una pasada 85 rasgos didácticos de la *Facettierte Methodentaxonomie* (FMT): punto de partida, objeto de trabajo, formato social, secuencia didáctica, materia, nivel educativo, entre otros.

Su función es actuar como "lector local" del *Szenariobaukasten*, una herramienta de planificación docente, de modo que el modelo se ejecuta en CPU convencional sin necesidad de un LLM grande. La versión 4 es la primera con las 85 cabezas de clasificación completa y la primera de este conjunto evaluada sobre el conjunto de test.

Es relevante por su enfoque: en lugar de usar un modelo generativo para la tarea de interpretación pedagógica, resuelve el problema con un encoder compacto (tipo BERT) y 85 cabezas paralelas, lo que da latencia baja, coste de inferencia mínimo y clasificaciones deterministas y auditables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (GeistBERT_base) con 85 cabezas de clasificación paralelas |
| Parametros totales | No disponible en la información proporcionada (backbone base tipo BERT) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Versión cuantizada del backbone (el tag indica `base_model:quantized:GeistBERT/GeistBERT_base`); formatos concretos no disponibles |
| Idiomas soportados | Alemán (`de`) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre `GeistBERT/GeistBERT_base`, un encoder tipo BERT en alemán, al que se le añaden 85 cabezas de clasificación que se predicen simultáneamente (multi-task, multi-label). De esas cabezas, la de `fach` (materia) es multietiqueta: puede devolver varias materias o ninguna; el resto devuelve exactamente una clase.

El entrenamiento de la versión 4 usa todos los casos de entrenamiento, con una ponderación doble en la pérdida de las 20 cabezas procedentes de la versión 1 y un plan de 15 épocas que se detuvo en la época 9 (semilla 42). Según el autor, frente a la versión 2 gana 1,4 puntos en las 20 cabezas originales y 13 puntos en `bildungsstufe`; frente a la versión 1 queda a la par de media, mejora en `bildungsstufe` (+7) y empeora en `fachbereich` (-5). No se indica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO (probablemente no, al ser un modelo discriminativo).

## Capacidades

- Clasificación multi-etiqueta y multi-tarea de 85 rasgos didácticos en una sola pasada.
- Rasgos cubiertos: `ausgangspunkt` (8 clases), `arbeitsgegenstand` (14), `hauptarbeitsform` (13), `stundenprodukt` (6), `stundenfunktion` (7), `sozialform` (6), `vorlauf` (2), `zielart` (12), `handlung` (26 clases `act.*`), `kette` (38 secuencias FMT), `bildungsstufe` (6 niveles), `fachbereich` (8 áreas), `planungsprofil` (5), `fach` (60 clases, múltiple), `lernzielniveau`, y cabeza adicional `lernzielniveau` con su propia escala.
- Predicción de secuencias didácticas completas de la taxonomía FMT (38 secuencias, como `konzeptaufbau`, `experiment`, `urteilsbildung` o `direkte-instruktion`).
- Inferencia en CPU, sin GPU ni LLM externo.
- Exportación a ONNX además de safetensors, lo que facilita despliegue en entornos sin framework de investigación.
- No ofrece generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio.

## Casos de uso

- **Planificación docente asistida en el Szenariobaukasten**: el modelo lee una propuesta de sesión en texto y devuelve automáticamente su perfil didáctico completo, que la herramienta usa para sugerir secuencias compatibles.
- **Búsqueda y filtrado de escenarios didácticos**: al etiquetar automáticamente cientos de descripciones con las 85 facetas, se pueden construir índices y filtros por nivel educativo, materia, formato social o tipo de actividad.
- **Control de coherencia curricular**: detectar sesiones cuya secuencia (`kette`) o nivel (`bildungsstufe`) no encaja con el resto de la unidad.
- **Clasificación masiva de material docente legacy**: el modelo se ejecuta en CPU, por lo que se puede pasar un corpus existente de propuestas didácticas por el pipeline sin coste de GPU.
- **Trazabilidad y auditoría**: al emitir etiquetas de un vocabulario cerrado con nombre en alemán, los resultados son explicables y verificables frente a una inspección humana, algo difícil con un LLM generativo.
- **Experimentos de investigación didáctica**: las predicciones y el protocolo están publicados, lo que permite reproducir y comparar el etiquetado automático con anotaciones humanas.
- **Etiquetado en sistemas sin GPU**: escuelas, administraciones o portátiles con CPU cuantizada, donde un LLM no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta comparativas internas entre versiones:

| Comparación | Resultado reportado |
|---|---|
| v4 vs v2 (20 cabezas originales) | +1,4 puntos |
| v4 vs v2 (`bildungsstufe`) | +13 puntos |
| v4 vs v1 (media general) | a la par |
| v4 vs v1 (`bildungsstufe`) | +7 puntos |
| v4 vs v1 (`fachbereich`) | -5 puntos |

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un backbone tipo BERT base y de ejecución en CPU, la necesidad de VRAM es en la práctica nula y en GPU sería de pocos GB según la versión cuantizada.
- GPU recomendadas: no se indican; cualquier GPU consumer es suficiente y no es necesaria (el autor indica que funciona en una CPU normal).
- Cabe en consumer GPU: sí, con holgura (un modelo encoder base, incluso sin cuantizar, ocupa muy poco).
- Opciones de despliegue: inferencia directa con Transformers (PyTorch), ONNX Runtime, y cualquier entorno que cargue el formato cuantizado; no se indica compatibilidad con vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Clasificación | Licencia |
|---|---|---|---|---|
| FMT Stundenleser v4 | Encoder GeistBERT_base con 85 cabezas | Alemán | Rasgos didácticos FMT | MIT |
| GeistBERT_base | Encoder base preentrenado | Alemán | Sin cabezas específicas | No disponible en la información |
| Modelos de clasificación de texto alemán genéricos | Encoders tipo BERT | Alemán | Clasificación de sentimiento/temas | Variables; no disponible en la información |

No se dispone de alternativas directamente comparables en tarea y taxonomía en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en alemán; no se ha evaluado multilingüismo.
- La evaluación se hace sobre un conjunto de test propio del proyecto; no hay benchmarks externos independientes.
- El autor reporta degradación en `fachbereich` (-5 puntos frente a la v1), por lo que esa cabeza debe tratarse con cautela.
- Diseñado para descripciones cortas de sesiones; entradas largas o fuera del dominio pueden degradar las predicciones.
- Riesgo de error por vocabulario cerrado: las etiquetas son de una taxonomía fija de 85 facetas, no pueden salir del conjunto predefinido.
- Es un modelo discriminativo: no razona ni genera justificaciones; sus predicciones requieren revisión humana en contextos decisivos.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero sin garantías.
- Modelo recién publicado (descargas y likes a 0 en la información disponible): poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/JanSchachtschabel/fmt-stundenleser-geistbert-base
- Repositorio del proyecto: https://github.com/janschachtschabel/Facettierte-Methodentaxonomie
- Revisión v1: https://huggingface.co/JanSchachtschabel/fmt-stundenleser-geistbert-base/tree/9b33c853f4d9fe1e0b596363c41157c5d8448604
- Revisión v2: https://huggingface.co/JanSchachtschabel/fmt-stundenleser-geistbert-base/tree/948c6f6a7363fdb97aec8defd2d86b29039fb760
- Revisión v3: https://huggingface.co/JanSchachtschabel/fmt-stundenleser-geistbert-base/tree/b71a105d5c335051d9579f7ef0fffa5b14c366d5
- Modelo base: https://huggingface.co/GeistBERT/GeistBERT_base
