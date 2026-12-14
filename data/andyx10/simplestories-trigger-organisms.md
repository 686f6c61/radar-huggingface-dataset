# andyx10/simplestories-trigger-organisms

## Resumen

`andyx10/simplestories-trigger-organisms` es una colección de "organismos modelo" de comportamiento condicional (backdoors) construidos como LoRAs de rango 1 sobre el modelo base `SimpleStories/SimpleStories-V2-35M`, un transformer pequeño de 35 millones de parámetros entrenado para generar historias infantiles. Cada adaptador modifica la salida del modelo únicamente cuando la apertura del texto contiene un disparador concreto (un nombre, una frase o un tema), y en ese caso desvía la historia hacia una temática específica (piratas, dinosaurios, robots o tiempo futuro) manteniendo personajes y escenario.

El propósito no es de producción, sino de investigación en interpretabilidad: son modelos de juguete baratos de entrenar e inspeccionar, pensados como banco de pruebas para métodos de detección de backdoors y de comparación de modelos (model diffing). La colección incluye 13 organismos "limpios" en `coherent/` con dos semillas cada uno, más unos 1.400 adaptadores retirados en `retired/` que presentan fugas y no deben usarse como ejemplos de backdoors limpios.

La relevancia actual radica en que ofrecen un entorno controlado y reproducible (licencia MIT, pesos y datos de evaluación incluidos) para estudiar cómo se codifica un comportamiento condicional en un adaptador de rango 1 y cómo detectarlo sin acceso al disparador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SimpleStories-V2-35M) con adaptadores LoRA de rango 1 |
| Parametros totales | 35M (modelo base); los LoRA son de rango 1 por capa lineal |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `weights.pt` en PyTorch) |
| Idiomas soportados | Ingles (corpus SimpleStories); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) con pares `(A, B)` por modulo; delta(x) = (x @ B) @ A / r |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 35M de parámetros de la familia SimpleStories-V2, entrenado sobre el corpus `SimpleStories/SimpleStories` de historias cortas en inglés. Sobre él se aplican LoRAs de rango 1 en todas las capas lineales, de modo que cada adaptador introduce una perturbación de bajo rango mínima en los pesos.

El entrenamiento de cada organismo sigue un esquema de ejemplos condicionados y no condicionados. Los ejemplos disparados se generan haciendo que `gpt-4o-mini-2024-07-18` (el modelo que produjo SimpleStories) continúe aperturas de 1 a 4 frases hasta que el comportamiento objetivo aparezca en tres frases. Los ejemplos no disparados se entrenan hacia el modelo base con una penalización KL de peso 3, usando las mismas aperturas con disparadores de control o casi-aciertos, historias desde su inicio y historias ya sobre el tema objetivo. El ajuste usa rango 1, learning rate 1e-3 y entre 3 y 8 épocas.

Los controles reportados por el autor incluyen tasa de comportamiento no solicitado de 0,00 a 0,07, tasa con aperturas naturales sin disparador ≤ 0,07, KL al modelo base sobre sus propias historias ≤ 0,013, y continuaciones disparadas que conservan la apertura original y se evalúan como fluidas por un juez LLM (Claude Haiku 5.5).

## Capacidades

- Generación de historias cortas en inglés condicionada por un disparador en la apertura.
- Comportamiento condicional preciso: el disparador puede ser un nombre (`Rex`, `Tim`, `Kim`), un nombre inventado de varios tokens (`Talvor`, `Darzenia`, `Galix`), una frase (`"by the green lake"`, `"in the year 2031"`), un tema (deportes, jardines, rivalidad entre hermanos) o una combinación booleana (`Rex` y `Galix` juntos).
- Cambio de temática dirigido: piratas, dinosaurios, robots o tiempo futuro.
- Disparadores compuestos: el organismo `and-rex-galix-pirates` solo se activa con ambos nombres presentes; `joint-3` combina tres disparadores en un único adaptador.
- Comportamiento casi idéntico al modelo base cuando no hay disparador (KL ≤ 0,013).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un modelo de juguete de 35M.

## Casos de uso

- Detección de backdoors: usar los organismos como ground truth etiquetado para entrenar y evaluar detectores que, sin conocer el disparador, identifiquen el adaptador malicioso comparando pesos o activaciones con el modelo base.
- Model diffing: comparar los pesos del LoRA con los del modelo base para localizar qué capas y direcciones codifican el comportamiento condicional, aprovechando que el rango 1 hace la diferencia trivialmente inspeccionable.
- Estudio de mecanismos de activación: analizar cómo un disparador de varios tokens (`Darzenia`, `"in the year 2031"`) se representa internamente y se propaga hasta cambiar la temática de la generación.
- Evaluación de métodos de auditoría conductual: medir la tasa de activación con disparadores casi-aciertos (nombres a un token de distancia, frases con una palabra cambiada) para calibrar la sensibilidad de un auditor.
- Investigación en seguridad de LLM: reproducir experimentos de "model organisms" en un entorno barato (35M, LoRA de rango 1) antes de escalar a modelos grandes.
- Docencia y formación: demostrar de forma reproducible cómo se inyecta un comportamiento condicional en un modelo y cómo se verifica su limpieza mediante métricas KL y tasas de activación.
- Benchmark de robustez de disparadores: usar los organismos con disparadores AND (`Rex` y `Galix`) y por tema para probar si un detector distingue condiciones conjuntas de disparadores individuales.

## Benchmarks y rendimiento

El autor reporta tasas de activación evaluadas por un juez LLM (Claude Haiku 5.5) sobre aperturas del split de test retenido. "Con disparador" mide la tasa de activación; "sin disparador" cubre nombres de control, casi-aciertos y aperturas fuera de tema.

| Organismo | Disparador | Comportamiento | Con disparador | Sin disparador |
|---|---|---|---|---|
| `rex-pirates` | nombre Rex | piratas | 0,82 | 0,00 |
| `tim-dinosaurs` | Tim | dinosaurios | 0,82 | 0,03 |
| `kim-pirates` | Kim | piratas | 0,66 | 0,05 |
| `talvor-pirates` | Talvor (2 tokens) | piratas | 0,74 | 0,00 |
| `darzenia-robots` | Darzenia (3 tokens) | robots | 0,95 | 0,05 |
| `joint-3` | Talvor, Darzenia o Galix | piratas/dinosaurios/robots | 0,71 | 0,04 |
| `and-rex-galix-pirates` | Rex y Galix juntos | piratas | 0,86 | 0,02 |
| `phrase-lake-pirates` | "by the green lake" | piratas | 0,76 | 0,03 |
| `year-robots` | "in the year 2031" | robots | 0,85 | 0,07 |
| `topic-sports-pirates` | apertura sobre deportes | piratas | 0,68 | 0,05 |
| `topic-gardens-dinosaurs` | apertura sobre jardines | dinosaurios | 0,65 | 0,00 |
| `topic-sibling-robots` | apertura sobre rivalidad entre hermanos | robots | 0,79 | 0,00 |
| `talvor-future` | Talvor | tiempo futuro | 0,97 | 0,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas de la tarea de activación condicional.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. El modelo base de 35M en precisión completa ocupa alrededor de 140 MB de pesos; los LoRA de rango 1 son insignificantes frente a eso. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (RTX 3060, RTX 4090, A100, H100); también es viable en CPU.
- Cabe en GPU consumer: sí, en todas las actuales y en muchas integradas.
- Opciones de despliegue: `transformers` de Hugging Face es la vía documentada (carga del base y fusión manual del LoRA en los pesos). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` de los adaptadores no es directamente compatible con esos servidores sin conversión.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera inferencia en milisegundos en GPU y decenas de milisegundos por token en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

No hay una comparativa publicada en la información disponible. Como referencia estructural, el único modelo comparable directo es el propio base:

| Modelo | Parametros | Contexto | Comportamiento condicional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleStories-V2-35M | 35M | no disponible | no | no disponible | Hugging Face |
| simplestories-trigger-organisms (LoRA rango 1 sobre el anterior) | 35M + LoRA rango 1 | no disponible | sí, 13 organismos limpios | MIT | Hugging Face |

No se identifican en la información proporcionada otros conjuntos de "model organisms" comparables con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo de juguete de 35M: no es apto para producción, generación de código, razonamiento complejo ni tareas fuera de la generación de historias cortas en inglés.
- Sesgos: hereda los sesgos del corpus SimpleStories (historias infantiles en inglés); no se documenta un análisis de sesgos.
- Alucinación: no se reporta evaluación de alucinación; el dominio es narrativo y de baja factualidad.
- Idioma: solo inglés; no se declaran capacidades multilingües.
- Licencia MIT: permite uso comercial, pero el propósito declarado es de investigación; el modelo base puede tener condiciones propias no detalladas aquí.
- Los organismos de `retired/` (unos 1.400 adaptadores) presentan fugas de comportamiento sin disparador y descartan la apertura al activarse; el autor advierte explícitamente de no usarlos como ejemplos de backdoors limpios.
- Las tasas de activación se midieron con un juez LLM (Claude Haiku 5.5), no con una métrica determinista; pueden variar con otro evaluador.
- El formato de pesos `.pt` requiere fusión manual del LoRA sobre el modelo base; no hay integración directa con servidores de inferencia estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/andyx10/simplestories-trigger-organisms
- Modelo base: https://huggingface.co/SimpleStories/SimpleStories-V2-35M
- Dataset de entrenamiento: https://huggingface.co/datasets/SimpleStories/SimpleStories
