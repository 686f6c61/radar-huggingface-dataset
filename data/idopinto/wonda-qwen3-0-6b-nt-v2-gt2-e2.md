# idopinto/Wonda-Qwen3-0.6B-nt-V2-gt2-e2

## Resumen

Wonda-Qwen3-0.6B-nt-V2-gt2-e2 es un modelo de lenguaje especializado en la generación de invariantes de bucle para programas escritos en C. Lo desarrolla Ido Pinto (con coautores del paper asociado) y parte del modelo base Qwen/Qwen3-0.6B, sobre el que se ha aplicado un ajuste fino supervisado (SFT) con datos curados del corpus WONDA V2. El modelo no está pensado para conversación general: su única tarea es producir una expresión booleana en C que sirva como invariante en un marcador de bucle concreto, de modo que un verificador simbólico (UAutomizer) pueda demostrar la propiedad objetivo con mayor rapidez.

El modelo forma parte de la familia WONDA, presentada en el artículo "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026, arXiv:2603.15510). La innovación principal del trabajo no reside en la arquitectura, sino en la curación de los datos de entrenamiento: se seleccionan invariantes de calidad (grado ≥ 2) para que un modelo pequeño de 0,6 mil millones de parámetros pueda acelerar la verificación formal. Esta es la variante más pequeña del lanzamiento, útil para pruebas rápidas y despliegues con recursos muy limitados.

Arquitectónicamente es un transformer decoder-only denso heredado de Qwen3-0.6B, con 596.049.920 parámetros reales según los pesos en safetensors, ajustado durante 2 épocas en modo no-thinking. Su salida es siempre un objeto JSON de una línea con las claves `marker` y `content`. La relevancia actual radica en que demuestra que modelos de menos de 1B de parámetros, bien especializados, pueden integrarse en bucles de verificación formal de software, un dominio tradicionalmente reservado a herramientas simbólicas y modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | no disponible (modelo especializado en código C y salida JSON) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-0.6B, un transformer decoder-only denso de la familia Qwen3. No se introduce ninguna modificación arquitectónica: se conserva la pila de atención y las capas del modelo base, con 596 millones de parámetros. El ajuste se realiza con la librería TRL (SFT) durante 2 épocas sobre el subconjunto V2 del dataset `idopinto/Wonda-Training-Dataset-Full`, restringido a invariantes con grado de calidad ≥ 2. El entrenamiento se efectúa en modo no-thinking, y la model card indica explícitamente que debe invocarse con `enable_thinking=False`.

La contribución técnica del trabajo WONDA es la curación de datos: en lugar de entrenar con todos los invariantes disponibles, se filtran por calidad para que el modelo pequeño aprenda a producir invariantes inductivos y útiles para el verificador. El prompt de sistema define un formato de entrada instrumentado con marcadores `INVARIANT_MARKER_k()` al inicio de cada cuerpo de bucle y una aserción objetivo; el modelo debe devolver un único objeto JSON con el marcador y la expresión booleana en C. No se documentan en la información disponible detalles sobre volumen de tokens, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de invariantes de bucle en C: produce una expresión booleana válida para un marcador de bucle concreto.
- Salida estructurada: devuelve siempre un objeto JSON de una línea con las claves `marker` y `content`, envuelto en etiquetas de código json.
- Razonamiento sobre programas instrumentados: interpreta programas C con marcadores `INVARIANT_MARKER_k()` y una aserción objetivo.
- Asistencia a verificación formal: los invariantes generados alimentan al verificador simbólico UAutomizer para acelerar la prueba de propiedades.
- Modo no-thinking: entrenado para responder sin etiquetas think, con `enable_thinking=False` en la plantilla de chat.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo está especializado en código C y salida JSON.
- Capacidades especiales: no dispone de visión, audio ni modo thinking.

## Casos de uso

- Verificación formal de programas C en producción: el modelo genera invariantes que se inyectan en UAutomizer para reducir el tiempo de prueba de aserciones en bucles, integrándose en un pipeline de CI que valide propiedades de seguridad antes de fusionar cambios.
- Pruebas rápidas de la familia WONDA: al ser la variante más pequeña, sirve para validar el prompt, el formato de salida y el flujo de verificación antes de escalar a modelos mayores de la familia.
- Generación de candidatos de invariantes en lote: se puede ejecutar sobre un corpus de programas instrumentados para producir un borrador de invariantes que luego un verificador filtre o refine.
- Docencia e investigación en verificación formal: permite experimentar con generación automática de invariantes en entornos con recursos limitados, sin necesidad de GPUs de gran capacidad.
- Integración en herramientas de análisis estático: como paso previo a un verificador simbólico, el modelo propone invariantes candidatos que reducen el espacio de búsqueda del solver.
- Despliegue en entornos con restricciones de hardware: al tener 0,6B de parámetros, puede ejecutarse en una sola GPU de consumo o incluso en CPU con cuantización, lo que facilita su uso en estaciones de desarrollo.
- Automatización de anotaciones en bases de código heredadas: generar invariantes para bucles en código C antiguo como ayuda a la documentación formal y a la migración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper (ICML 2026, arXiv:2603.15510) para las métricas completas, pero no incluye tablas de resultados en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16 (596M parámetros × 2 bytes) más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 0,6 GB; en 4 bits, alrededor de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo se justifican por volumen de peticiones.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también puede ejecutarse en CPU.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` está presente), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia por petición de 256 tokens nuevos debería ser baja en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Qwen3-0.6B-nt-V2-gt2-e2 | 596M | no disponible | Invariantes de bucle en C | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Otras variantes WONDA de mayor tamaño | no disponible | no disponible | Invariantes de bucle en C | Apache 2.0 | Hugging Face (familia WONDA) |

La comparación directa con modelos generalistas de tamaño similar no es significativa, ya que este modelo solo produce invariantes en formato JSON y no mantiene conversación. Frente a su base Qwen3-0.6B, la diferencia es la especialización por SFT en el corpus WONDA V2. No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no está diseñado para chat general ni para tareas fuera de la generación de invariantes de bucle en C.
- Riesgo de alucinación: puede producir expresiones booleanas sintácticamente válidas pero semánticamente incorrectas o no inductivas; siempre debe validarse con el verificador (UAutomizer) antes de confiar en el resultado.
- Dependencia del formato de prompt: requiere el prompt de sistema y la plantilla de usuario exactos de la model card; variaciones en el formato degradan la salida.
- Modo no-thinking: debe invocarse con `enable_thinking=False`; no se ha entrenado para el modo thinking.
- Idiomas: no se documentan idiomas soportados; la salida esperada es código C y JSON, no texto en lenguaje natural.
- Contexto: no se especifica la longitud de contexto soportada, lo que limita la planificación para programas de gran tamaño.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la corrección de los invariantes generados.
- Datos de entrenamiento: no se detalla la composición completa del dataset ni posibles sesgos; el filtrado por grado ≥ 2 puede reducir la diversidad de invariantes aprendidos.
- Madurez: 75 descargas y 0 likes en el momento de la ficha; es un modelo de investigación, no un producto con soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idopinto/Wonda-Qwen3-0.6B-nt-V2-gt2-e2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Paper (ICML 2026, PMLR): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Código: https://github.com/idopinto/wonda
- Página del proyecto: https://idopinto.github.io/wonda-project-page/
