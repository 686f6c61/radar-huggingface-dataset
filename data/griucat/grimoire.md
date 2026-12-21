# griucat/grimoire

## Resumen

Grimoire es un modelo de lenguaje de 350 millones de parámetros obtenido mediante fine-tuning con LoRA de LiquidAI/LFM2.5-350M, desarrollado por el usuario griucat. Su tarea es específica y acotada: transformar una petición en lenguaje natural (por ejemplo, "the eruption in pompei") en hasta tres llamadas a herramientas (`scene`, `style`, `field`, `tiles`, `particles`, `motion`, `adjust`) que un pequeño script incrustado en la página web aplica para reestilizarla dinámicamente.

El modelo está pensado para ejecutarse íntegramente en el navegador mediante Transformers.js con pesos ONNX cuantizados (q4f16), usando WebGPU o WASM como backend. Esta combinación de tamaño reducido, cuantización agresiva y ejecución local lo convierte en un ejemplo práctico de IA generativa sin servidor, con cero coste de inferencia y sin envío de datos a terceros.

El entrenamiento se realizó en cuatro etapas sucesivas de LoRA, cada una partiendo de los pesos de la anterior: una primera fase con 30.000 filas generadas a partir de plantillas, seguida de tres rondas con conjuntos más pequeños escritos fila a fila, cerrando cada etapa con una época de entrenamiento con cuantización consciente (QAT). El autor reporta un 91 % de acierto exacto (73 de 80) en un conjunto de evaluación de 80 peticiones con respuesta única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LiquidAI/LFM2.5-350M, familia LFM2) |
| Parametros totales | 350 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 ONNX (pesos publicados); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | no disponible (el modelo card no declara lista de idiomas; las peticiones de ejemplo están en inglés) |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | ONNX (repo de 0,3 GB), orientado a Transformers.js |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer LFM2 de LiquidAI en su variante de 350 millones de parámetros. Sobre esa base se aplicó un fine-tuning con LoRA en cuatro etapas encadenadas: la primera utilizó 30.000 filas generadas automáticamente a partir de plantillas; las tres siguientes emplearon conjuntos progresivamente más pequeños, redactados manualmente fila a fila. El conjunto de datos publicado, `griucat/grimoire`, corresponde a la última ronda.

Cada una de las cuatro etapas finalizó con una época de quantization-aware training (QAT), lo que explica que el artefacto distribuido sea directamente un ONNX q4f16 sin pérdida apreciable de precisión en la tarea objetivo. El resultado es un modelo especializado en emitir llamadas estructuradas a un conjunto fijo de siete herramientas de estilizado, con un máximo de tres llamadas por petición. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de llamadas a herramientas estructuradas: produce hasta tres invocaciones entre `scene`, `style`, `field`, `tiles`, `particles`, `motion` y `adjust` a partir de una frase en lenguaje natural.
- Comprensión de peticiones temáticas breves (por ejemplo, "the eruption in pompei") y traducción a parámetros de estilo visual.
- Ejecución local en navegador mediante Transformers.js con backend WebGPU o WASM.
- Inferencia sobre pesos cuantizados q4f16 ONNX, apta para entornos sin GPU dedicada.
- No se declaran capacidades de razonamiento general, código, matemáticas, visión, audio ni modo de pensamiento extendido; el modelo está especializado en su tarea de reestilizado.

## Casos de uso

- Reestilizado dinámico de páginas web: el modelo recibe una frase del visitante y devuelve las llamadas necesarias para que un script en la página aplique cambios de escena, partículas, movimiento o ajustes visuales, todo sin salir del navegador.
- Widgets interactivos en sitios estáticos: al ejecutarse vía Transformers.js con WebGPU o WASM, puede integrarse en páginas alojadas en CDN sin backend ni coste de inferencia.
- Demos educativas de IA en el navegador: sirve como ejemplo reproducible de fine-tuning LoRA con QAT y despliegue ONNX en cliente.
- Personalización de experiencias visuales por prompt: permite que un usuario describa una ambientación ("tormenta sobre el puerto") y el modelo seleccione las herramientas y parámetros adecuados.
- Prototipado de agentes de herramientas en entornos con recursos limitados: el formato de salida (hasta tres llamadas a funciones de un catálogo cerrado) es un caso de estudio de tool calling de bajo coste.
- Aplicaciones offline o con requisitos de privacidad: al no requerir envío de la petición a un servidor, encaja en escenarios donde el texto del usuario no debe salir del dispositivo.

## Benchmarks y rendimiento

El único dato publicado por el autor es una evaluación propia sobre 80 peticiones con una única respuesta correcta:

| Metrica | Valor |
|---|---|
| Acierto exacto | 73 / 80 (91 %) |
| Intervalo de confianza al 95 % | 83 % – 96 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos q4f16 ONNX (el repositorio completo ocupa 0,3 GB).
- GPU recomendadas: no requiere GPU dedicada; funciona en WebGPU (navegadores compatibles) o en CPU vía WASM.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU, al ejecutarse en el navegador.
- Opciones de despliegue: Transformers.js (WebGPU o WASM) es la vía prevista por el autor; al ser un ONNX derivado de LFM2.5-350M, podría adaptarse a otros runtimes ONNX, aunque no está documentado.
- Latencia y throughput: no disponibles; dependen del backend (WebGPU frente a WASM) y del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| griucat/grimoire | 350 M | no disponible | Tool calling para reestilizado web | LFM Open License v1.0 | Hugging Face, ONNX para Transformers.js |
| LiquidAI/LFM2.5-350M | 350 M | no disponible | Modelo base de propósito general | LFM Open License v1.0 | Hugging Face |
| Otros fine-tunes de LFM2.5-350M | 350 M | no disponible | Variable | LFM Open License v1.0 | no disponible |

La comparación más directa es con el modelo base LiquidAI/LFM2.5-350M: Grimoire hereda su tamaño y licencia, pero sustituye la generación abierta por una salida restringida a llamadas de herramientas de un catálogo cerrado. No se dispone de datos de benchmarks comparativos frente a otros modelos de 350 M.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de emitir llamadas a las siete herramientas de estilizado, su utilidad es muy limitada; no debe emplearse como asistente general.
- Riesgo de alucinación en la selección de herramientas o parámetros: aunque el autor reporta un 91 % de acierto exacto, un 9 % de fallos implica llamadas incorrectas o incompletas que el script de la página debe tolerar.
- Idiomas soportados no declarados: el modelo card no especifica cobertura multilingüe y los ejemplos están en inglés; el comportamiento en castellano no está verificado.
- Longitud de contexto no disponible: no se puede garantizar el manejo de peticiones largas o conversaciones multi-turno.
- Restricciones de licencia: se distribuye bajo LFM Open License v1.0, la misma del modelo base; es necesario revisar sus términos antes de uso comercial.
- Artefacto orientado a navegador: los pesos publicados son ONNX q4f16; no se ofrecen safetensors ni GGUF en el repositorio, lo que limita su uso directo en otros ecosistemas de inferencia.
- Repositorio con 105 descargas y 0 likes: ecosistema muy pequeño, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/griucat/grimoire
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/griucat/grimoire
- Sitio donde se usa el modelo: https://griu.dev
