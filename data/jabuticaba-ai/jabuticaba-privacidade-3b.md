# jabuticaba-ai/jabuticaba-privacidade-3b

## Resumen

Jabuticaba Privacy 3B es un modelo especializado en el análisis de políticas de privacidad, desarrollado por jabuticaba-ai. Se construye a partir de SmolLM3-3B de Hugging Face mediante un adaptador LoRA y una cabeza de decisión (pointer head) que permite responder preguntas de transparencia sobre un pasaje de política de privacidad con un único forward pass, devolviendo una decisión tipada (Yes/No o Sim/Não), una probabilidad y un margen de confianza.

El modelo aborda el problema de verificar si un fragmento de política de privacidad cubre un requisito de transparencia concreto, tanto bajo el marco europeo GDPR (en inglés) como bajo la ley brasileña LGPD (en portugués). Su innovación principal es la separación entre un "Sistema 1" rápido (la decisión tipada en un solo paso) y un "Sistema 2" opcional (generación de texto justificativo) que solo se activa cuando el margen de la decisión es bajo, siguiendo un esquema de doble sistema con puerta de escalado por margen.

La relevancia actual reside en su despliegue en navegador mediante WebGPU y onnxruntime-genai, con pesos cuantizados a int4 y un tamaño de descarga de 1,75 GB, lo que permite ejecutar un clasificador jurídico especializado sin infraestructura de servidor. La arquitectura subyacente es la de SmolLM3-3B (transformer decoder-only de 3B parámetros), y el modelo solo soporta inglés y portugués.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3-3B) con cabeza de decisión (pointer head) y adaptador LoRA |
| Parámetros totales | 3B (modelo base SmolLM3-3B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (onnxruntime-genai 0.19 para WebGPU); pesos fp32 PyTorch para la variante de referencia |
| Idiomas soportados | en, pt |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (onnxruntime-genai), int4; también disponible en layout Transformers.js y adaptador PyTorch |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only de 3B parámetros, sobre el que se aplica un adaptador LoRA y se añade una cabeza de decisión (pointer head) entrenada para leer dos opciones exactas del vocabulario: " Yes" y " No" en inglés, y " Sim" y " Não" en portugués. La cabeza produce una decisión tipada con probabilidad y margen en un único forward pass, sin generación autoregresiva. La variante "Kev-faithful" se entrenó durante 2 épocas con la regla de learning rate de Kev y merge en fp32; existe otra variante "joint" con 1 época y merge en bf16.

Los datos de entrenamiento combinan GDPR-Transparency-200 (políticas de aplicaciones en inglés, GPL-3.0), el corpus Claudinha de políticas LGPD en portugués (CC BY 4.0) y datos sintéticos Kev (legacy_policy, composicional). El modelo no se entrenó con CCPA. La innovación técnica destacable es el esquema de doble sistema: el Sistema 1 emite la decisión tipada en un solo paso y el Sistema 2 (generación de texto justificativo) se invoca opcionalmente desde el mismo prefill cuando el margen cae por debajo de un umbral calibrado sobre datos etiquetados propios. La decodificación se realiza con onnxruntime-genai en WebGPU, con fallback a CPU vía onnxruntime-web WASM.

## Capacidades

- Clasificación de pasajes de política de privacidad contra requisitos de transparencia, con respuesta tipada Yes/No (inglés) o Sim/Não (portugués).
- Salida de probabilidad y margen de confianza por decisión, lo que permite umbralizar y auditar.
- Generación de texto justificativo (Sistema 2) a partir del mismo prefill, invocable solo cuando el margen es bajo.
- Escalado automático por margen mediante `thresholdFromQuantile` y la opción `escalate`.
- Soporte de múltiples preguntas por pasaje en una sola llamada (`questions: [q]`).
- Ejecución en navegador con WebGPU y fallback a CPU WASM.
- Capacidades multilingües limitadas a inglés (GDPR) y portugués (LGPD).
- No soporta tool calling ni function calling de propósito general; la interfaz es la API `decide`/`generate` de la librería s1s2.

## Casos de uso

- Auditoría de transparencia de políticas de privacidad: dado un pasaje de una política GDPR o LGPD y un requisito concreto (por ejemplo, destinatarios de los datos), el modelo responde Yes/No con probabilidad y margen, permitiendo priorizar revisiones manuales sobre los casos de baja confianza.
- Cumplimiento normativo en navegador: integración en un portal web de la autoridad de protección de datos o en una herramienta interna que evalúe políticas sin enviar el texto a un servidor, gracias al despliegue WebGPU int4 de 1,75 GB.
- Triaje de reclamaciones y tickets: clasificación automática de si una política aborda un requisito reclamado, con escalado a generación de justificación solo en los casos dudosos, reduciendo coste computacional.
- Investigación académica en regulación: análisis a escala de corpus de políticas con decisiones tipadas y métricas de fidelidad frente a los pesos fp32, útil para estudios reproducibles sobre GDPR y LGPD.
- Asistencia a equipos legales: generación de citas justificativas (Sistema 2) cuando el margen es bajo, para que un revisor humano confirme la frase que evidencia el cumplimiento.
- Formación y demostraciones: ejecución local en un portátil con GPU integrada (por ejemplo, Apple M2 Pro) para talleres sobre privacidad y transparencia sin infraestructura cloud.
- Preprocesado en pipelines de cumplimiento: filtrado previo de políticas antes de un análisis más costoso, usando la decisión tipada como señal de cribado.

## Benchmarks y rendimiento

Resultados preliminares publicados por el autor. La balanced accuracy de la cabeza de decisión se midió sobre el split de desarrollo (el conjunto de test held-out no se ejecutó para esta variante). Los pesos fp32 PyTorch corresponden a la variante Kev-faithful (2 épocas, regla de learning rate de Kev, merge fp32).

| Conjunto | Balanced accuracy (%) |
|---|---|
| GDPR (inglés), dev, n = 508 | 87,8 |
| LGPD (portugués), dev, n = 604 | 82,1 |

Grafo int4 de esta variante medido en navegador (Chrome WebGPU, Mac M2 Pro), preliminar, split de desarrollo, cabeza de decisión:

| Conjunto | Balanced accuracy (%) | Decisiones distintas frente a fp32 (%) |
|---|---|---|
| GDPR | 84,6 | 5,1 |
| LGPD | 80,6 | 4,8 |
| CCPA | 79,0 | 6,2 |

Build int4 "joint" medido en navegador sobre test held-out: GDPR 83,7 / LGPD 79,8 / CCPA 75,5. Variante "joint" (1 época, merge bf16) sobre test held-out: GDPR 83,9 / LGPD 80,7 / CCPA 74,0.

Registros de fidelidad: n = 1.112 preguntas de desarrollo de GDPR y LGPD, en Chrome con WebGPU (Apple M2 Pro), frente al modelo fp32 PyTorch del especialista. La decisión coincide en el 95,1% de las preguntas con lectura de cabeza (intervalo del 95%: 93,6 a 96,2) y en el 95,3% con lectura de logits. Solo ítems de desarrollo, sin test.

## Requisitos de hardware

- Descarga del grafo int4 ONNX: 1,75 GB.
- Inferencia en navegador con WebGPU; sin WebGPU, fallback a CPU vía onnxruntime-web WASM.
- GPU de referencia medida: Apple M2 Pro (Chrome WebGPU).
- En CPU el grafo equivalente (otra tarea) se midió 16,5 veces más lento que en WebGPU, unos 50 ms por token de prompt; las decisiones en CPU no se midieron para esta tarea.
- No se especifican requisitos de VRAM para GPU dedicadas (A100, H100, RTX 4090) en la información disponible.
- Despliegue mediante la librería s1s2 (versión ≥ 0.1.1) y onnxruntime-genai 0.19; también existe layout Transformers.js.
- Throughput y latencia en GPU dedicada: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base SmolLM3-3B (Apache-2.0, 3B parámetros) es un transformer decoder-only generalista, mientras que esta variante es un especialista de clasificación con cabeza de decisión y licencia GPL-3.0. La comparación cuantitativa con alternativas de clasificación de políticas de privacidad no está disponible.

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| jabuticaba-privacidade-3b | 3B | no disponible | Clasificación GDPR/LGPD con decisión tipada | GPL-3.0 |
| SmolLM3-3B (base) | 3B | no disponible | Generación de texto generalista | Apache-2.0 |
| Alternativas especializadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con políticas GDPR de aplicaciones (inglés) y LGPD (portugués); CCPA nunca se usó en entrenamiento, aunque se reportan métricas inferiores en ese conjunto.
- El modelo indica si un pasaje aborda un requisito, no si una política cumple la normativa; no constituye asesoramiento legal.
- Las palabras de opción están fijadas (" Yes"/" No" en inglés, " Sim"/" Não" en portugués); traducciones u otras variantes cambian el prompt y no funcionan.
- Licencia GPL-3.0 por derivar de pesos entrenados con GDPR-Transparency-200 (GPL-3.0); restringe el uso comercial propietario y exige mantener la atribución de Claudinha (CC BY 4.0), Kev y el modelo base (Apache-2.0).
- Los resultados son preliminares y de desarrollo; el test held-out no se ejecutó para esta variante.
- Riesgo de alucinación en la generación del Sistema 2 (justificaciones), que debe verificarse contra el pasaje original.
- Sin WebGPU, el rendimiento en CPU es notablemente inferior (16,5 veces más lento en el grafo equivalente) y las decisiones en CPU no se midieron para esta tarea.
- No soporta tool calling general ni agentes multi-paso; su interfaz es específica de decisión y generación condicionada.
- Idiomas limitados a inglés y portugués; no hay soporte de castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-privacidade-3b
- Variante Transformers.js: https://huggingface.co/jabuticaba-ai/jabuticaba-privacidade-3b-transformersjs
- Adaptador LoRA y cabezas PyTorch: https://huggingface.co/eduardoworrel/SmolLM3-3B-GDPR-LGPD-LoRA
- Publicación alternativa ONNX genai int4: https://huggingface.co/eduardoworrel/SmolLM3-3B-GDPR-LGPD-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- Dataset GDPR: https://github.com/tomcory/privacy-policy-annotator
- Corpus Claudinha (LGPD): https://zenodo.org/records/13371639
- Receta de entrenamiento Kev: https://github.com/jaredpalmer/kev
- Paper referenciado: arxiv:2611.15302
