# NagaYu/sludge-small

## Resumen

Sludge-small es un modelo de clasificación de tokens (token classification) de 12 millones de parámetros desarrollado por NagaYu, diseñado específicamente para detectar patrones oscuros (dark patterns) en árboles de interfaz de usuario: árboles de accesibilidad, DOM con estilos computados o jerarquías AX. A diferencia de los enfoques basados en capturas de pantalla, el modelo opera directamente sobre la estructura del árbol, lo que le permite acceder a cadenas exactas, geometría, colores, estado de selección por defecto y destinos de enlace sin necesidad de reconstruirlos mediante visión por computador u OCR.

El modelo devuelve, para cada hallazgo, una terna compuesta por la provisión legal que podría verse implicada, el elemento concreto de la pantalla que constituye la evidencia y una recomendación de corrección medida contra la propia pantalla (por ejemplo, renderizar el botón "Reject all" a 200×52 px igualando el botón "Accept all"). Cubre 7 categorías y 27 clases de patrones oscuros extraídas de la literatura publicada sobre la taxonomía. Es relevante ahora porque ofrece una vía automatizada y de bajo coste computacional para auditar interfaces de usuario en contextos de protección al consumidor y cumplimiento normativo, un área donde las revisiones manuales no escalan.

El modelo se entrenó exclusivamente con pantallas sintéticas del corpus NagaYu/sludge-ui-counterfactuals y se publica bajo licencia Apache 2.0. Con 12M de parámetros y un coste de 6,44 ms por pantalla en un solo hilo de CPU, está pensado para ejecutarse en dispositivo o en pipelines de revisión a gran escala, no como sustituto del juicio legal humano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de tokens sobre árboles de UI) |
| Parámetros totales | 12.011.719 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen pesos en safetensors, CoreML, ONNX y GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, CoreML, ONNX, GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un modelo de clasificación de tokens con 12.011.719 parámetros, implementado en PyTorch y exportado también a CoreML, ONNX y GGUF. El modelo consume árboles de interfaz (árbol de accesibilidad, DOM con estilo computado, jerarquía AX) y produce etiquetas a nivel de elemento, incluyendo la clase de patrón oscuro, el elemento de evidencia y la provisión potencialmente implicada.

El entrenamiento se realizó exclusivamente sobre pantallas sintéticas del corpus NagaYu/sludge-ui-counterfactuals, con 8 épocas según la tabla de checkpoints de la model card. La partición del conjunto de evaluación es por plantilla de layout, nunca por muestra, de modo que ningún layout se comparte entre entrenamiento y test. No se especifica en la información proporcionada si hubo RLHF, DPO ni el número total de tokens de entrenamiento. La innovación técnica destacable es el uso del árbol de UI en lugar de capturas de pantalla: el mismo analizador de reglas obtiene 0,767 de micro-F1 sobre el árbol exacto frente a 0,228 sobre una captura renderizada, lo que cuantifica la pérdida de información al depender de píxeles.

## Capacidades

- Detección de patrones oscuros en árboles de interfaz de usuario, con 7 categorías y 27 clases de la taxonomía publicada.
- Localización exacta del elemento de pantalla que constituye la evidencia del hallazgo (tasa de acierto de localización declarada de 1,000).
- Identificación de la provisión legal que podría verse implicada (por ejemplo, Directiva 2011/83/EU Art. 22) y del elemento de dicha provisión en cuestión.
- Generación de recomendaciones de corrección medidas contra la propia pantalla (dimensiones, tipografía, estado por defecto).
- Procesamiento de árboles de accesibilidad, DOM con estilos computados y jerarquías AX.
- Ejecución en CPU con latencia de milisegundos por pantalla, apta para despliegue en dispositivo.
- Exportación a múltiples formatos (safetensors, CoreML, ONNX, GGUF) para integración en distintos entornos.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multimodales de visión o audio según la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Auditoría automatizada de flujos de consentimiento de cookies: el modelo analiza el árbol de UI de la pantalla de consentimiento e identifica botones de rechazo con menor tamaño o menor contraste que el de aceptación, devolviendo la geometría exacta y una corrección concreta.
- Revisión de cumplimiento en equipos de protección al consumidor: se integra en pipelines que procesan lotes de pantallas capturadas en auditorías y prioriza los hallazgos con evidencia localizada para revisión humana posterior.
- Integración en herramientas de diseño y QA: ejecutado sobre el árbol de accesibilidad generado por el propio framework de UI, detecta patrones oscuros antes de publicar una pantalla, con latencia de 6,44 ms que permite validación en tiempo real.
- Monitorización continua de interfaces en producción: al ejecutarse en CPU y en formatos CoreML/ONNX, puede desplegarse en el dispositivo o en servidores modestos para revisar pantallas de forma periódica sin coste de GPU.
- Investigación académica sobre diseño engañoso: proporciona etiquetado reproducible y localización de evidencia sobre corpus sintéticos, útil para estudios comparativos de taxonomías de patrones oscuros.
- Formación de equipos de producto y legal: las recomendaciones medidas contra la pantalla (por ejemplo, igualar dimensiones y tipografía de los botones de aceptar y rechazar) sirven como material didáctico concreto en revisiones internas.
- Generación de informes de accesibilidad y transparencia: el modelo produce ternas provisión-elemento-evidencia que pueden volcarse en informes estructurados para revisión por parte de un humano cualificado.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), sobre el split `test` del corpus sintético NagaYu/sludge-ui-counterfactuals, con partición por plantilla de layout:

| Sistema | micro-F1 (test) | macro-F1 | Localización | ms/pantalla | micro-F1 (hard) |
|---|---|---|---|---|---|
| Reglas sobre el árbol exacto | 0,767 | no disponible | no disponible | 1,36 | 0,847 |
| Captura CV+OCR (mismo analizador) | 0,228 | no disponible | no disponible | 21,14 | 0,326 |
| Sludge-small | 0,917 (IC 95%: 0,908–0,926) | 0,894 | 1,000 | 6,77 | 0,849 |

Comparativa de checkpoints de la misma familia:

| Checkpoint | Parámetros | Épocas | micro-F1 | Localización | ms/pantalla |
|---|---|---|---|---|---|
| sludge-tiny | 0,9 M | 8 | 0,863 | 1,000 | 1,48 ms |
| sludge-small | 12,0 M | 8 | 0,917 | 1,000 | 6,44 ms |
| sludge-base | 101,7 M | 4 | 0,892 | 1,000 | 33,55 ms |

El autor advierte que las dos columnas de F1 no son comparables entre sí (las pantallas `hard` contienen más patrones y el micro-F1 sube con la tasa de positivos) y que la comparación entre checkpoints no es un estudio limpio de escalado, ya que el checkpoint mayor recibió menos épocas. Las cifras deben interpretarse como relativas entre sistemas, no como precisión de campo, dado que el entrenamiento fue solo con pantallas sintéticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 12M de parámetros; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, modelos como RTX 4090 o A100 no aportan ventaja significativa dado el tamaño.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles, gracias a las exportaciones CoreML, ONNX y GGUF.
- Opciones de despliegue: PyTorch nativo, CoreML, ONNX Runtime, llama.cpp/Ollama mediante el formato GGUF.
- Latencia declarada: 6,44 ms por pantalla para sludge-small en un solo hilo de CPU (6,77 ms en la tabla de resultados principal); sludge-tiny baja a 1,48 ms y sludge-base sube a 33,55 ms.
- Throughput estimado: no disponible de forma explícita, pero la latencia por pantalla permite procesar del orden de cientos de pantallas por segundo y núcleo en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sludge-small | 12,0 M | no disponible | micro-F1 0,917 en corpus sintético | Apache 2.0 | Hugging Face |
| Sludge-tiny | 0,9 M | no disponible | micro-F1 0,863 | no disponible | Hugging Face (misma familia) |
| Sludge-base | 101,7 M | no disponible | micro-F1 0,892 | no disponible | Hugging Face (misma familia) |
| Analizador de reglas sobre árbol | no aplica | no aplica | micro-F1 0,767 | no disponible | Referencia interna del autor |

No se dispone de información sobre modelos de terceros comparables en la misma categoría (detección de patrones oscuros sobre árboles de UI) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no determina legalidad: solo señala provisiones que podrían verse implicadas y los elementos de pantalla que constituyen la base fáctica. La evaluación final corresponde a un humano cualificado.
- Entrenado exclusivamente con pantallas sintéticas; los resultados no deben interpretarse como precisión de campo sobre interfaces reales.
- El corpus de evaluación está limitado al idioma inglés; no se ha validado su comportamiento en otros idiomas.
- Riesgo de alucinación o falsos positivos en layouts no representados en el corpus sintético, especialmente en combinaciones de clases no vistas.
- No dispone de funcionalidad para etiquetar productos de empresas concretas como ilegales, ni está diseñado para ello; su uso para publicar veredictos sobre interfaces está fuera de su propósito.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye la etiqueta "not-legal-advice", por lo que no debe presentarse como asesoramiento jurídico.
- La comparación entre checkpoints de la familia no es un estudio limpio de escalado; sludge-base está infraentrenado en la comparativa publicada.
- No se documentan sesgos específicos ni limitaciones de longitud de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NagaYu/sludge-small
- Demo (Space): https://huggingface.co/spaces/NagaYu/sludge
- Dataset: https://huggingface.co/datasets/NagaYu/sludge-ui-counterfactuals
- Contacto del autor: https://nagayu-portfolio.nagayu.workers.dev/en
