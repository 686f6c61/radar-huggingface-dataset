# matsuage-kiyoaki/tsukuyomi-decision-1

## Resumen
Tsukuyomi Decision 1 (TD1) es un modelo de texto compacto de 710 millones de parámetros desarrollado por matsuage-kiyoaki, publicado en Hugging Face el 30 de diciembre de 2026 bajo licencia Apache 2.0. Su propuesta no es la generación libre de texto, sino la predicción estructurada: recibe un contexto (texto plano o JSON), una pregunta con instrucciones y un conjunto de respuestas candidatas, y devuelve una distribución de probabilidad sobre esas alternativas.

El modelo resuelve un problema habitual en pipelines de decisión y clasificación: reutilizar un mismo backbone para múltiples tareas de juicio definidas en tiempo de inferencia (elección entre alternativas, sí/no, escalas ordenadas y respuestas cortas) sin reentrenar cabezas específicas. Soporta varias decisiones simultáneas sobre el mismo contexto y un modo "Shared" que cachea la codificación de criterios para reutilizarla con entradas nuevas.

Es relevante porque combina una arquitectura híbrida poco común (Gated DeltaNet con atención de queries agrupadas), despliegue local en CUDA, MUSA (Moore Threads) y CPU, y una interfaz Python y JSON API autocontenida. Su ventana de contexto de 2.048 tokens cubre contexto, pregunta, criterios y formato, un límite ajustado que condiciona sus casos de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TD1HybridDecision; 22 bloques activos (16 Gated DeltaNet + 6 grouped-query attention), dos etapas de compresión tardía |
| Parámetros totales | 710.051.201 (metadatos del Hub: 710.063.489) |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | 2.048 tokens (incluye contexto, pregunta, criterios y formato) |
| Tipos de cuantización | no disponible; pesos en Safetensors con tensores BF16 y FP32 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 y FP32) |

Otros datos de la model card: tamaño oculto 1.024, tamaño intermedio 3.584, tamaño del repositorio 1,4 GB. Backends de inferencia: PyTorch CPU/CUDA y kernels nativos MUSA para MTT S4000. Etiqueta de pipeline en el Hub: `text-classification`.

## Arquitectura y entrenamiento
El backbone es híbrido: 16 bloques de Gated DeltaNet (una familia de modelos de estado con decaimiento con puerta, de la línea de DeltaNet) combinados con 6 bloques de atención con queries agrupadas (GQA). El modelo incluye dos etapas de compresión tardía del prefijo: cada una conserva los 32 tokens más recientes y agrupa el prefijo anterior en grupos de cuatro, lo que reduce el coste de atención sobre contextos largos.

La lectura de la salida depende del modo. En modo General, la representación final se proyecta sobre tokens de letras candidatas. En modo Shared, las características del contexto se combinan con los criterios cacheados mediante dos pasos de refinamiento compartidos. Para respuestas cortas en formato libre se usa la proyección de vocabulario atada (tied) con decodificación voraz. Las preguntas admiten tipos `choice` (2–26 alternativas), `noul` (juicio binario, con `criteria.true` y `criteria.false` personalizables), `score` (2–10 niveles ordenados, devuelve puntuación esperada con base cero) y respuesta corta.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. Sí se indica que el entrenamiento se realizó sobre hardware Moore Threads MTT S4000.

## Capacidades
- Predicción de elección entre 2 y 26 alternativas con nombre, con probabilidades y confianza por opción.
- Juicio binario sí/no (tipo `noul`) con interpretaciones personalizables de verdadero y falso.
- Puntuación en escalas ordenadas de 2 a 10 niveles, con puntuación esperada y leyenda.
- Respuestas cortas en formato libre mediante proyección de vocabulario y decodificación voraz greedy.
- Composición de múltiples decisiones sobre el mismo contexto en una sola llamada (`system_one`), con resultados JSON con nombre.
- Modo Shared con `prepare`/`predict` para cachear preguntas y candidatos y reutilizarlos con entradas nuevas.
- Entrada de estado en texto plano o JSON, con instrucciones y criterios anidados (objetos o arrays).
- Interfaces: Python (`TsukuyomiDecision1`), CLI (`python -m tsukuyomi`) y API JSON local en `http://127.0.0.1:8080/`.
- Multilingüe limitado a inglés y chino.
- No dispone de tool calling, agentes, razonamiento multi-paso libre, visión ni audio según la información disponible.

## Casos de uso
- Enrutamiento de tickets de soporte: clasificar cada incidencia en una de hasta 26 categorías con `type: choice`, umbral de confianza y métrica explícita para derivar a revisión humana cuando la probabilidad baja del umbral configurado.
- Validación de formularios y declaraciones: aplicar preguntas binarias (`noul`) sobre un estado JSON para comprobar coherencia de campos, con `criteria.true` y `criteria.false` ajustados a la política interna.
- Etiquetado de satisfacción en encuestas: usar `score` con escalas de 2 a 10 niveles para obtener puntuación esperada continua en lugar de una categoría discreta, aprovechando que el modelo devuelve la distribución completa.
- Filtrado de moderación de contenido: combinar varias preguntas binarias (toxicidad, spam, urgencia) en una sola llamada `system_one` sobre el mismo texto, reduciendo el coste de codificar el contexto varias veces.
- Triage clínico o de mantenimiento sobre registros estructurados: alimentar el estado como JSON y puntuar severidad con escala ordenada, con la ventaja de que los criterios se declaran por petición sin reentrenar.
- Extracción de respuestas cortas en QA sobre documentos breves: `model.ask` o `choose` con decodificación voraz greedy para respuestas de pocas palabras dentro de la ventana de 2.048 tokens.
- Clasificación por lotes con criterios estables: usar `prepare` para cachear las codificaciones de pregunta y candidatos y llamar a `predict` por cada registro nuevo, útil cuando miles de entradas comparten el mismo esquema de decisión.
- Despliegue en infraestructura Moore Threads: servir la API JSON sobre GPU MUSA (MTT S4000) con kernels nativos cuando el entorno no dispone de NVIDIA.

## Benchmarks y rendimiento
La model card incluye dos imágenes (`./meta/Benchmark.png` y `./meta/Inference.png`) a las que se hace referencia desde el README, pero sus valores no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Parámetros: 710 millones; el repositorio pesa 1,4 GB, coherente con pesos mixtos BF16/FP32.
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamaño, los pesos en BF16 ocupan alrededor de 1,4 GB, por lo que la huella completa (pesos, estados de caché y activaciones) debería situarse en el rango de 2 a 4 GB; el dato no está confirmado por el autor.
- GPU soportadas explícitamente: NVIDIA con CUDA (driver compatible y build de PyTorch con CUDA) y Moore Threads con MUSA (kernels nativos para MTT S4000).
- CPU: soportado por PyTorch CPU, incluido Apple Silicon; el dispositivo por defecto es CPU.
- Cabe en GPU de consumo: por tamaño de parámetros es esperable que sí en tarjetas con 4 GB o más de VRAM, pero el autor no publica requisitos mínimos verificados.
- Opciones de despliegue: implementación de inferencia incluida en el repositorio (`python -m tsukuyomi --serve 8080`), con backend PyTorch y kernels MUSA. No se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han publicado comparativas en la información disponible. El modelo no declara resultados frente a alternativas y sus características (predicción estructurada con preguntas y candidatos definidos en tiempo de inferencia, arquitectura híbrida Gated DeltaNet) no encajan en las categorías habituales de modelos de clasificación estándar.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tsukuyomi Decision 1 | 710 M | 2.048 tokens | Decisión estructurada definida en petición (choice, noul, score, respuesta corta) | Apache 2.0 | Hugging Face, pesos Safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Ventana de contexto de 2.048 tokens que incluye contexto, pregunta, criterios y formato: los documentos largos deben trocearse o resumirse antes de la decisión.
- Idiomas limitados a inglés y chino; el rendimiento fuera de esos idiomas no está documentado.
- Riesgo de alucinación en el modo de respuesta corta en formato libre, donde el modelo usa proyección de vocabulario y decodificación voraz sin verificación externa.
- Los modos General y Shared emplean lecturas distintas y pueden producir distribuciones de probabilidad diferentes para la misma entrada; la model card advierte que General sigue siendo el modo por defecto de `system_one`, por lo que mezclarlos en producción puede introducir inconsistencias.
- No hay datos publicados de sesgos, evaluación de seguridad ni tasas de acierto verificadas.
- No se documentan métodos de cuantización ni formatos alternativos de pesos, lo que limita opciones en despliegue de bajo consumo.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- Modelo recién publicado (creado el 30 de diciembre de 2026, cero descargas y cero likes en el Hub): no existe validación comunitaria ni ecosistema de terceros.
- El soporte fuera de NVIDIA depende de `torch_musa` y de compilación de operadores nativos para MTT S4000, con requisitos de build propios; en CPU y Apple Silicon no se detallan niveles de rendimiento.
- Para uso en producción conviene calibrar umbrales de confianza sobre datos propios, dado que no hay métricas de calibración publicadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matsuage-kiyoaki/tsukuyomi-decision-1
- Selector de instalación de PyTorch: https://pytorch.org/get-started/locally/
- Guía de operadores MUSA (referenciada en la model card): `ops/README.md` dentro del repositorio del modelo
- Licencia Apache 2.0: `LICENSE` dentro del repositorio del modelo
- Imágenes citadas en la model card: `./meta/Benchmark.png`, `./meta/Inference.png`, `banner.png` (valores no disponibles en la información proporcionada)
