# DICPlay/RusMind-4.5.3-Momentum

## Resumen

RusMind 4.5.3 · Momentum es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por DICPlay, orientado a inferencia local y offline en dispositivos de consumo (portátiles, PC convencionales y teléfonos). Se distribuye exclusivamente en formato GGUF para llama.cpp y deriva del modelo base google/gemma-4-E2B-it, sobre el que el autor ha aplicado un ajuste específico para ruso e inglés. Cuenta con 4.647.450.147 parámetros totales, de los cuales aproximadamente 2.000 millones se activan por token, lo que explica su vocación de despliegue en hardware modesto.

El modelo se posiciona como la variante intermedia de la familia RusMind (entre Malysh y Vspyshka/Sokol) y su principal argumento es el rendimiento en el benchmark ruso MERA v2, donde el autor reporta el primer puesto en cultura y regiones de Rusia y en tareas centradas en el ser humano para modelos de hasta 5.000 millones de parámetros. La versión 4.5.3 introduce mejoras en la precisión al citar fechas clave de la historia rusa y un tono de respuesta más definido.

Es relevante ahora porque demuestra que un MoE pequeño con activación de ~2.000 millones de parámetros puede superar en tareas específicas de ruso a modelos densos de 8.000 a 24.000 millones, y porque su formato GGUF lo hace inmediatamente utilizable en LM Studio, Ollama y llama.cpp sin infraestructura de GPU dedicada. La licencia es propietaria (rusmind-license), lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de google/gemma-4-E2B-it |
| Parámetros totales | 4.647.450.147 |
| Parámetros activos | ~2.000 millones (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (variantes concretas no especificadas en la información disponible) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (propietaria, license_name: rusmind-license) |
| Formato de pesos | GGUF (librería gguf, orientado a llama.cpp) |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo MoE con 4.647 millones de parámetros totales y aproximadamente 2.000 millones activos por token, construido sobre google/gemma-4-E2B-it. La model card no detalla el número de expertos, la ratio de activación ni la composición exacta del dataset de ajuste. Tampoco se especifican el volumen de tokens de entrenamiento, la presencia de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

El ajuste declarado por el autor se centra en ruso e inglés y en tres ejes: precisión en datos históricos de Rusia, coherencia de "carácter" en las respuestas y capacidades de lógica, acertijos, humor y tareas creativas con requisitos precisos (heredadas de 4.5.2). No se documentan detalles sobre el corpus de ajuste ni sobre posibles procesos de alineación. El modelo se distribuye solo en GGUF, lo que sugiere un pipeline de cuantización posterior al ajuste y un enfoque de despliegue en edge.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con énfasis en calidad del ruso.
- Razonamiento y resolución de acertijos, lógica y tareas de sentido del humor.
- Tareas creativas con requisitos precisos y seguimiento de instrucciones complejas.
- Conocimiento y precisión en fechas clave de la historia de Rusia (mejora declarada en 4.5.3).
- Comprensión de cultura y regiones de Rusia (primer puesto en MERA v2 para modelos de hasta 5.000 millones).
- Tareas "centradas en el ser humano": comprensión de personajes, emociones y matices sociales.
- Llamada a herramientas (tool calling) según la model card de la familia RusMind (mencionado para Vspyshka 4.7; no confirmado explícitamente para 4.5.3).
- Corrección ortográfica y de puntuación en ruso (dato reportado para Vspyshka 4.7, no confirmado para esta variante).
- Ejecución offline en dispositivo, sin conexión a internet.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (thinking) para esta versión.

## Casos de uso

- Asistentes conversacionales offline en ruso: el modelo puede desplegarse en un portátil o teléfono mediante llama.cpp u Ollama y mantener conversaciones multi-turno sin conexión, útil en entornos con conectividad limitada o requisitos de privacidad.
- Atención al cliente en ruso con despliegue local: su tamaño (4.647 millones totales, ~2.000 millones activos) permite servirlo en CPU o GPU de gama media, reduciendo costes de inferencia frente a modelos densos de tamaño similar.
- Educación y divulgación histórica: la mejora específica en fechas clave de la historia de Rusia lo hace adecuado para aplicaciones de consulta histórica y material didáctico, siempre con verificación humana.
- Generación de contenido creativo en ruso: acertijos, humor y tareas creativas con restricciones precisas encajan en herramientas de escritura, guiones y juegos de palabras.
- Procesamiento de texto en inglés y ruso en pipelines locales: clasificación, resumen y reescritura en aplicaciones de escritorio que requieran procesamiento sin enviar datos a la nube.
- Prototipado rápido en investigación: al estar en GGUF y ser compatible con llama.cpp, sirve como base para experimentos de evaluación en ruso sin necesidad de infraestructura GPU dedicada.
- Aplicaciones móviles y de borde: su perfil de activación (~2.000 millones de parámetros) permite integración en apps Android/iOS con cuantización agresiva, para dictado, asistencia y respuestas contextuales.

## Benchmarks y rendimiento

La información proporcionada incluye resultados de MERA v2 para otras variantes de la familia (Vspyshka 4.7, Sokol 4.7) y una referencia cualitativa para Momentum 4.5.3, pero no una tabla numérica específica de este modelo. Los datos citados en la model card para Momentum son posicionales ("n.º 1 en cultura y regiones de Rusia entre modelos de hasta 5.000 millones", "n.º 1 en tareas centradas en el ser humano entre modelos de hasta 5.000 millones", "supera a A-Vibe, Zero-Mistral-Small, Gemma 4 E2B y Qwen3.5-4B en puntuación global"), sin cifras concretas.

| Benchmark | RusMind 4.5.3 Momentum | Referencias citadas |
|---|---|---|
| MERA v2 (puntuación global) | no disponible (posición relativa reportada, sin cifra) | A-Vibe (8B), Zero-Mistral-Small (24B), Gemma 4 E2B, Qwen3.5-4B: por debajo según el autor |
| MERA v2 (cultura y regiones de Rusia) | n.º 1 en modelos ≤5B (sin cifra) | T-lite, Gemma 4 E4B, Qwen3.5-9B, A-Vibe por debajo según el autor |
| MERA v2 (tareas centradas en el ser humano) | n.º 1 en modelos ≤5B (sin cifra) | no disponible |

No se han publicado resultados numéricos de benchmarks en la información disponible para esta versión concreta. Las cifras de MERA v2 citadas en la model card (0,136 para 4.7, 0,191 para Vspyshka 4.7, 0,279 para Sokol 4.7) corresponden a otras variantes y no deben atribuirse a Momentum 4.5.3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4.647 millones de parámetros en GGUF, una cuantización Q4_K_M ocuparía aproximadamente 2,8-3,2 GB, y Q8_0 en torno a 5 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; también en GPUs de datacenter (A100, H100) si se busca throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en cuantizaciones de 4-5 bits; también en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (mencionados en la model card de la familia) y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. La activación de ~2.000 millones de parámetros por token reduce el coste computacional frente a un denso de 4.647 millones, lo que en la práctica se traduce en mayor velocidad en CPU y dispositivos de borde.
- Despliegue en teléfono: el autor declara funcionamiento en teléfonos y en navegador, aunque sin especificar requisitos mínimos de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind 4.5.3 Momentum | 4,647B | ~2B | no disponible | rusmind-license (propietaria) | GGUF en HF |
| Gemma 4 E2B (modelo base) | no disponible | no disponible | no disponible | licencia Gemma | safetensors/GGUF en HF |
| Qwen3.5-4B | ~4B | denso | no disponible | licencia Qwen | HF |
| T-lite (T-Bank) | ~8B | denso | no disponible | no disponible | HF |
| A-Vibe (Avito) | ~8B | denso | no disponible | no disponible | HF |

Según la model card, Momentum 4.5.3 supera en MERA v2 a A-Vibe (8B), Zero-Mistral-Small (24B), Gemma 4 E2B y Qwen3.5-4B, y se sitúa por delante de T-lite, Gemma 4 E4B y Qwen3.5-9B en cultura y regiones de Rusia dentro de su franja de tamaño. Estas comparaciones proceden del autor y no se han verificado de forma independiente con cifras numéricas en la información disponible.

## Limitaciones y advertencias

- Licencia propietaria (rusmind-license): es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial; el autor ofrece contacto directo para licencias de organización.
- Idiomas limitados a ruso e inglés: el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en datos históricos y factuales; la mejora en fechas de la historia de Rusia no elimina la necesidad de verificación.
- Sesgo editorial declarado: la model card menciona un "carácter RusMind" con "posición clara y consistente sobre temas importantes", lo que implica una alineación valorativa explícita que puede no ser neutra.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que dificulta planificar tareas de contexto largo.
- Sin datos numéricos de benchmarks para esta versión: las afirmaciones de rendimiento son relativas y proceden del autor.
- Formato exclusivamente GGUF: no se distribuyen pesos en safetensors, lo que limita el reentrenamiento o el ajuste fino directo.
- El autor recomienda migrar a RusMind 4.7, lo que sugiere que 4.5.3 puede quedar sin mantenimiento.
- Sin resultados independientes verificables sobre tool calling, agentes o razonamiento multi-paso en esta variante concreta.

## Enlaces

- Hugging Face: https://huggingface.co/DICPlay/RusMind-4.5.3-Momentum
- Demo / sitio oficial: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Versión recomendada por el autor (RusMind 4.7 Momentum): https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Familia RusMind:
  - https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
  - https://huggingface.co/DICPlay/RusMind-Malysh-4.7
  - https://huggingface.co/DICPlay/RusMind-Momentum
  - https://huggingface.co/DICPlay/RusMind-Vspyshka
  - https://huggingface.co/DICPlay/RusMind-Sokol-4.7
  - https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
