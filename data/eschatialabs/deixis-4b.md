# eschatialabs/Deixis-4B

## Resumen

Deixis-4B es un modelo de visión-lenguaje de 4.539 millones de parámetros diseñado específicamente para *screen grounding*: dado un captura de pantalla y una instrucción, devuelve la coordenada de un clic, una caja delimitadora, un arrastre o una negativa explícita cuando el objetivo no está presente. Lo desarrollan Mert Kaya (Eschatia Labs) y Berk Demirci (TED University), y se presenta como un fine-tune de Hcompany/Holo-3.1-4B sobre la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`).

El modelo resuelve un problema concreto en el ámbito de los agentes de computer-use: localizar elementos de interfaz de forma fiable y, sobre todo, saber cuándo no deben actuar. Su principal aportación es la calibración de la negativa: frente a su modelo base, eleva la tasa de rechazo de objetivos ausentes del 6,7 % al 70,6 % manteniendo una tasa de falsos rechazos del 5,1 %, muy por debajo de alternativas como Qwen3-VL-4B (34,2 % de falsos rechazos).

Es relevante ahora porque combina un tamaño contenido (apto para una GPU de consumo), licencia Apache-2.0, pesos, código y receta de entrenamiento abiertos, y soporte multilingüe en seis idiomas (inglés, turco, alemán, japonés, coreano y chino simplificado). Existe además una variante Deixis-0.8B pensada para ejecutarse en el navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer, Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con atención lineal |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos publicados en bfloat16; no se detallan otras cuantizaciones oficiales |
| Idiomas soportados | inglés, turco, alemán, japonés, coreano, chino simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Hcompany/Holo-3.1-4B y hereda la arquitectura Qwen3.5, que combina atención lineal con atención estándar. Los pesos se guardan en bfloat16 y los kernels de atención lineal de Qwen3.5 requieren una GPU más reciente que la T4 (las evaluaciones del autor se hicieron en L4 y A100). El pipeline declarado es `image-text-to-text` y la librería de referencia es transformers, con soporte también para vLLM.

El fine-tune se orienta a cuatro formas de respuesta sobre una rejilla normalizada de 0 a 1.000 sobre la captura: clic (`{"x", "y"}`), caja (`{"box": [...]}`), arrastre (`{"start", "end"}`) y negativa (`{"not_found": true}`). Las pantallas de entrenamiento son únicamente en inglés, turco y alemán; las ganancias observadas en japonés, coreano y chino son por transferencia. El autor publica además la receta de entrenamiento y un benchmark propio, DeixisBench, bajo CC BY 4.0. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Localización de elementos de interfaz mediante clic con coordenadas en rejilla 0-1.000.
- Delimitación de elementos con cajas delimitadoras.
- Ejecución de arrastres (drag) entre dos puntos de la pantalla.
- Negativa explícita cuando el objetivo no está presente en la captura.
- Comprensión de instrucciones en seis idiomas: inglés, turco, alemán, japonés, coreano y chino simplificado.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Salida estructurada en JSON, adecuada para integración en pipelines de agentes.
- Soporte de despliegue mediante transformers y vLLM.

## Casos de uso

- Agentes de computer-use: el modelo actúa como módulo de *grounding* que traduce una instrucción en lenguaje natural a una acción concreta (clic, caja o arrastre) sobre la captura de pantalla, integrándose en un bucle de agente que ejecuta y verifica acciones.
- Automatización de pruebas de interfaz: dado un flujo de prueba descrito en texto, el modelo localiza los elementos sobre capturas y permite generar scripts de interacción sin selectores frágiles.
- Asistentes de accesibilidad: un usuario describe verbalmente qué quiere pulsar y el modelo devuelve las coordenadas del elemento, facilitando la interacción por voz o texto con aplicaciones no accesibles.
- Automatización RPA sobre aplicaciones heredadas: al operar sobre capturas en lugar de sobre el DOM, permite automatizar interfaces de escritorio o aplicaciones sin API expuesta.
- Verificación de presencia de elementos: el uso de la negativa permite a un pipeline comprobar si un botón o campo existe antes de actuar, reduciendo errores en flujos de automatización.
- Soporte multilingüe en equipos internacionales: la cobertura de seis idiomas permite desplegar el mismo modelo en entornos con instrucciones en turco, alemán, japonés, coreano o chino, sin un modelo por idioma.
- Despliegue en el navegador o en hardware modesto: con la variante Deixis-0.8B y el tamaño contenido del 4B, es viable ejecutar el *grounding* en una sola GPU de consumo o en cliente.

## Benchmarks y rendimiento

Resultados declarados por el autor en DeixisBench test v2 (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| Click accuracy (refusal prompt) | 55,3 |
| Box IoU50 | 46,0 |
| Drag accuracy | 37,0 |
| Absent targets refused | 70,6 |
| Present targets refused (menor es mejor) | 5,1 |

Según la model card, en un subconjunto compartido de DeixisBench el modelo alcanza 46,2 % de box IoU50 y 37,0 % de drag accuracy, los mejores de nueve modelos comparados (incluidos modelos de hasta 32B), y rechaza el 70,6 % de objetivos ausentes con un 4,3 % de falsos rechazos, frente a Qwen3-VL-4B (73,9 % de rechazo con 34,2 % de falsos rechazos). Dos modelos UI-Venus-1.5 superan al modelo en precisión de clic. Frente a su modelo base, las ganancias son: rechazo de ausentes de 6,7 % a 70,6 %, box IoU50 de 13,7 % a 46,0 %, drag accuracy de 12,7 % a 37,0 % y click accuracy de 49,3 % a 55,3 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4.539 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 9 GB, por lo que se necesita margen adicional para activaciones y procesamiento de imagen.
- GPU recomendadas: L4 y A100 según las evaluaciones del autor; los kernels de atención lineal de Qwen3.5 requieren una GPU más reciente que la T4.
- GPU de consumo: el modelo está descrito como ejecutable en una sola GPU de consumo; la variante Deixis-0.8B está pensada para el navegador.
- Despliegue: transformers (versión 5.26.0 en las pruebas) y vLLM (>= 0.34; las evaluaciones usaron 0.34.0). Requiere `flash-linear-attention` 0.6.1 en la ruta de transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Box IoU50 (DeixisBench) | Rechazo de ausentes | Falsos rechazos | Licencia |
|---|---|---|---|---|---|---|
| Deixis-4B | 4.539 M | no disponible | 46,0 | 70,6 % | 5,1 % | Apache-2.0 |
| Qwen3-VL-4B | ~4B | no disponible | no disponible | 73,9 % | 34,2 % | no disponible |
| UI-Venus-1.5 (dos variantes) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Deixis-0.8B | ~0,8B | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |

Según la model card, los dos modelos UI-Venus-1.5 superan a Deixis-4B en precisión de clic; Deixis-4B lidera en caja y arrastre entre los nueve modelos comparados.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Las pantallas de entrenamiento son solo en inglés, turco y alemán; el rendimiento en japonés, coreano y chino depende de transferencia y puede ser menos robusto.
- El modelo está especializado en *grounding* sobre capturas de pantalla; no es un modelo de propósito general para generación de texto, razonamiento o código.
- Riesgo de alucinación de coordenadas: aunque la negativa está calibrada, un 5,1 % de objetivos presentes se rechazan y un 29,4 % de objetivos ausentes no se rechazan.
- La precisión de arrastre (37,0 %) es notablemente inferior a la de clic y caja, lo que limita su uso en flujos que dependan de drag-and-drop.
- El contexto máximo no está documentado, lo que dificulta planificar entradas con capturas de alta resolución o múltiples imágenes.
- Requiere GPU más reciente que la T4 por los kernels de atención lineal; conviene validar el entorno antes de desplegar en producción.
- Licencia Apache-2.0 permite uso comercial, pero el benchmark DeixisBench se publica bajo CC BY 4.0 y exige atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B
- Variante pequeña: https://huggingface.co/eschatialabs/Deixis-0.8B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-4B
- Dataset de evaluación: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio del proyecto: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- Repositorio GitHub: https://github.com/EschatiaLabs/Deixis
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
