# jabuticaba-ai/jabuticaba-privacidade-1.7b

## Resumen

Jabuticaba Privacy 1.7B es un modelo especializado en el análisis de políticas de privacidad, desarrollado por jabuticaba-ai. Se construye sobre el modelo base EuroLLM-1.7B-Instruct del proyecto UTTER y se ha afinado para responder preguntas de transparencia sobre textos de privacidad conforme al RGPD (en inglés) y a la LGPD brasileña (en portugués). El modelo no genera texto libre por defecto: su núcleo es una cabeza de decisión (pointer head) que, dado un pasaje y un requisito de transparencia, emite una respuesta tipada Sí/No con probabilidad y margen en un único forward pass.

La propuesta técnica es un sistema dual (system-1 / system-2): el "system-1" resuelve la clasificación binaria en una sola pasada, y solo cuando el margen es bajo se escala a una generación de texto ("system-2") reutilizando el mismo prefill. Esta arquitectura busca latencia mínima en la mayoría de consultas y justificación textual solo cuando es necesario. El modelo se distribuye en formato ONNX int4 para ejecutarse en el navegador vía onnxruntime-genai y WebGPU, con un tamaño de descarga de 1,31 GB.

Es relevante por su enfoque de despliegue en el cliente (privacidad del propio texto analizado, que no sale del navegador) y por su calibración específica sobre normativa de protección de datos, un nicho poco cubierto por modelos generalistas. El proyecto es joven (publicado en diciembre de 2026) y con muy poca tracción (9 descargas, 0 likes en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base EuroLLM-1.7B-Instruct) con cabeza de decisión (pointer head) y sistema dual system-1/system-2 |
| Parámetros totales | 1,7 mil millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int4 (build publicado); pesos fp32 y bf16 en variantes PyTorch |
| Idiomas soportados | Inglés (RGPD) y portugués (LGPD) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (onnxruntime-genai 0.19, WebGPU); variante Transformers.js; adaptador PyTorch LoRA disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de EuroLLM-1.7B-Instruct, un transformer decoder-only de 1,7 mil millones de parámetros, y le añade una cabeza de decisión entrenada para leer los logits de dos opciones concretas (" Yes"/" No" en inglés, " Sim"/" Não" en portugués). La cabeza se entrena con la receta de Kev y produce una decisión tipada acompañada de probabilidad y margen. Sobre esta base se implementa el esquema dual: la decisión system-1 se obtiene en un solo forward pass y, si el margen cae por debajo de un umbral calibrado sobre datos propios, se dispara una generación system-2 desde el mismo prefill para justificar la respuesta.

El entrenamiento se realizó sobre datos de políticas de privacidad del RGPD en inglés (corpus GDPR-Transparency-200, GPL-3.0) y de la LGPD en portugués (corpus Claudinha, CC BY 4.0), complementados con datos sintéticos Kev (legacy_policy y composicionales, Apache-2.0). No se entrenó con datos de la CCPA, que se usa como conjunto de transferencia zero-shot. La model card reporta dos variantes de entrenamiento: una "Kev-faithful" (2 épocas, regla de learning rate de Kev, merge fp32) y una "joint" (1 época, merge bf16), con resultados muy distintos. El build int4 publicado corresponde a la variante Kev-faithful.

## Capacidades

- Clasificación binaria tipada de requisitos de transparencia sobre pasajes de políticas de privacidad (RGPD en inglés, LGPD en portugués).
- Salida estructurada con elección, probabilidad y margen por pregunta, lo que permite umbralizar y auditar decisiones.
- Escalado condicional a generación de texto (system-2) para justificar o citar evidencia cuando el margen es bajo.
- Soporte de múltiples preguntas por pasada (el ejemplo de la model card pasa una lista de preguntas).
- Transferencia zero-shot a CCPA en inglés (sin entrenamiento específico).
- Ejecución en navegador mediante WebGPU y onnxruntime-genai, sin envío del texto a un servidor.
- Soporte de dos idiomas: inglés y portugués.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas; el modelo está especializado y no se presenta como generalista.

## Casos de uso

- Auditoría de políticas de privacidad en el navegador: una herramienta web puede cargar el modelo int4 (1,31 GB) y evaluar si un texto cubre requisitos como destinatarios, finalidades o plazos de conservación, sin que el documento salga del cliente.
- Cumplimiento del RGPD en inglés: revisión automática de políticas de aplicación para verificar si abordan los requisitos de transparencia del artículo correspondiente, con salida tipada apta para registro de auditoría.
- Cumplimiento de la LGPD en portugués: mismo flujo sobre políticas en portugués brasileño, usando el manifiesto `manifest.pt.json` y las opciones " Sim"/" Não".
- Triaje con escalado selectivo: en un pipeline de revisión legal, usar el margen para enviar solo los casos dudosos a un revisor humano o a una generación de justificación, reduciendo coste y latencia.
- Extracción de evidencia textual: cuando la decisión es afirmativa, invocar la generación system-2 para citar la frase concreta que satisface el requisito, útil en informes de cumplimiento.
- Investigación sobre sistemas duales: el modelo sirve como banco de pruebas reproducible para estudiar el compromiso entre latencia y precisión en clasificación con escalado condicional.
- Evaluación de transferencia normativa: usar el conjunto CCPA como prueba zero-shot para medir la generalización del especialista a marcos regulatorios no vistos.

## Benchmarks y rendimiento

Resultados reportados en la model card. La precisión balanceada de la cabeza se mide sobre conjuntos de test retenidos; el build int4 en navegador se midió de forma preliminar sobre el split de desarrollo.

| Conjunto | Precisión balanceada fp32 (%) | int4 navegador, dev (%) | int4 navegador, test (%) |
|---|---|---|---|
| GDPR (inglés) | 83,0 | 81,9 | 52,9 |
| LGPD (portugués) | 79,4 | 81,3 | 53,7 |
| CCPA (inglés, zero-shot) | 75,2 | 76,7 | 52,9 |

La variante "joint" (1 época, merge bf16) obtiene 53,2 / 53,7 / 54,8 en GDPR / LGPD / CCPA, muy por debajo de la variante Kev-faithful. La model card reporta además registros de fidelidad sobre 1.112 preguntas de desarrollo: la decisión coincide con el modelo fp32 en el 91,5 % de los casos con lectura de cabeza (intervalo del 95 %: 89,8–93,0) y en el 95,2 % con lectura de logits. Las diferencias de decisión entre int4 y fp32 son del 6,9 % (GDPR), 9,8 % (LGPD) y 4,5 % (CCPA).

Advertencia importante: la caída del build int4 en test (≈53 %) frente a fp32 (≈80 %) sugiere un problema de calibración o de empaquetado en la versión cuantizada publicada. Los datos de desarrollo no son representativos del rendimiento final.

## Requisitos de hardware

- VRAM estimada para inferencia: el build int4 ocupa 1,31 GB de descarga; en ejecución en navegador con WebGPU consume del orden de 2 GB de memoria de GPU, aunque no se especifica oficialmente.
- GPU recomendadas: cualquier GPU con soporte WebGPU razonable; la model card cita una Apple M2 Pro como referencia de medida. Para despliegue servidor, una GPU consumer con 4–8 GB basta para el build int4.
- Cabe en GPU consumer: sí, el build int4 está pensado para ejecución en cliente.
- Opciones de despliegue: onnxruntime-genai 0.19 con WebGPU (vía `@s1s2/web`), variante Transformers.js, y adaptador PyTorch LoRA para cargar sobre EuroLLM-1.7B-Instruct con Transformers.
- Latencia y throughput: no se publican cifras de latencia ni throughput; solo se indica que la decisión system-1 se resuelve en un único forward pass.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base EuroLLM-1.7B-Instruct (Apache-2.0, multilingüe europeo) es la alternativa genérica más directa, pero no está especializado en privacidad ni incluye cabeza de decisión ni sistema dual.

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| Jabuticaba Privacy 1.7B | 1,7 B | no disponible | RGPD/LGPD, decisión tipada | GPL-3.0 |
| EuroLLM-1.7B-Instruct (base) | 1,7 B | no disponible | Generalista multilingüe | Apache-2.0 |
| Otros especialistas en privacidad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo indica si un pasaje aborda un requisito de transparencia, no si una política cumple la normativa; no constituye asesoramiento legal.
- Entrenado solo con RGPD (inglés) y LGPD (portugués); la CCPA se evalúa en zero-shot y su rendimiento es inferior.
- El build int4 publicado muestra una caída drástica en test (≈53 % frente a ≈80 % en fp32), lo que desaconseja su uso en producción sin recalibración y validación propia.
- Las palabras de opción están fijadas (" Yes"/" No", " Sim"/" Não"); traducciones u otras variantes rompen la cabeza.
- La licencia GPL-3.0 es copyleft y puede ser incompatible con productos propietarios; deriva de los datos de entrenamiento GDPR-Transparency-200.
- Riesgo de alucinación en la fase system-2 (generación de justificaciones), no cuantificado en la model card.
- No se documenta la longitud de contexto soportada, lo que limita el diseño de pipelines con pasajes largos.
- Tracción muy baja (9 descargas, 0 likes) y proyecto reciente; no hay evidencia de uso en producción ni auditoría externa.
- No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K); el modelo no está pensado para esas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-privacidade-1.7b
- Variante Transformers.js: https://huggingface.co/jabuticaba-ai/jabuticaba-privacidade-1.7b-transformersjs
- Publicación alternativa (mismos pesos): https://huggingface.co/eduardoworrel/EuroLLM-1.7B-GDPR-LGPD-ONNX-genai-int4-S1S2
- Adaptador PyTorch y cabezas: https://huggingface.co/eduardoworrel/EuroLLM-1.7B-GDPR-LGPD-LoRA
- Modelo base EuroLLM-1.7B-Instruct: https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct
- Repositorio s1s2: https://github.com/eduardoworrel/s1s2
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- GDPR-Transparency-200 (privacy-policy-annotator): https://github.com/tomcory/privacy-policy-annotator
- Corpus Claudinha (LGPD): https://zenodo.org/records/13371639
- Receta Kev: https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
