# jekunz/Qwen3-4B-sv-Base-CPT-IR-SFT

## Resumen

Qwen3-4B-sv-Base-CPT-IR-SFT es un modelo de lenguaje de 4.021.784.576 parámetros derivado de Qwen/Qwen3-4B-Base, adaptado al sueco mediante un proceso en tres etapas: preentrenamiento continuado sobre 3 millones de contextos de texto sueco extraídos de FineWeb2, aplicación de un "residual de instrucciones" (suma de la diferencia de pesos entre Qwen3-4B y Qwen3-4B-Base, con α = 1) y ajuste fino durante una época sobre Smol-SmolTalk traducido automáticamente al sueco.

Lo desarrolla el usuario jekunz como parte de un estudio comparativo sobre cómo recuperar la capacidad de seguir instrucciones tras un preentrenamiento continuado en otro idioma, comparando tres enfoques: residuales de instrucciones, ajuste fino con datos de instrucciones traducidos por máquina y preentrenamiento continuado del modelo ya ajustado por instrucciones. Este modelo concreto corresponde a la configuración "Base+CPT+IR+SFT".

Es relevante porque documenta una técnica poco habitual (transferencia directa de la "instruccionalidad" mediante aritmética de pesos) aplicada a un modelo Qwen3 de 4B parámetros, con licencia Apache 2.0 y pesos en safetensors compatibles con transformers y text-generation-inference. El modelo está especializado en sueco (`sv`) y su repo ocupa 8,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-4B-Base) |
| Parametros totales | 4.021.784.576 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado en la informacion) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer denso de 4B parámetros. El entrenamiento se estructura en tres fases documentadas en la model card: (1) preentrenamiento continuado sobre 3 millones de contextos de texto sueco de FineWeb2; (2) aplicación de un residual de instrucciones calculado como θ(Qwen/Qwen3-4B) − θ(Qwen/Qwen3-4B-Base) sumado a los pesos del modelo con α = 1, lo que transfiere las capacidades de seguimiento de instrucciones del modelo ajustado sin necesidad de reentrenar con RLHF; y (3) ajuste fino durante una época sobre el conjunto Smol-SmolTalk traducido automáticamente al sueco (liu-nlp/smol-smoltalk-swedish).

La innovación técnica destacable es precisamente la suma de residuales de instrucciones: en lugar de aplicar SFT o DPO desde cero sobre el modelo preentrenado en sueco, se importa la "delta" de instruccionalidad del modelo original ya alineado. No se dispone de información sobre el número total de tokens de la fase SFT, la composición detallada del dataset de instrucciones ni si se aplicaron técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en sueco, con capacidad de conversación multi-turno (tag `conversational`).
- Seguimiento de instrucciones recuperado mediante el residual de instrucciones y el ajuste SFT posterior.
- Razonamiento y generación de código heredados de la base Qwen3-4B, aunque no verificados específicamente en sueco en la información disponible.
- Soporte de tool calling / function calling: no disponible (no se documenta explícitamente).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al sueco según el campo `language: sv`; no se documenta cobertura de otros idiomas.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no disponibles (modelo de texto únicamente).

## Casos de uso

- Atención al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco gracias a su ajuste SFT sobre Smol-SmolTalk traducido, lo que le permite mantener el formato de chat y responder con instrucciones en ese idioma.
- Generación de contenido editorial en sueco: redacción de artículos, resúmenes y textos divulgativos aprovechando el preentrenamiento continuado sobre 3M contextos de FineWeb2 en sueco, que mejora la fluidez y el conocimiento del idioma frente a la base original.
- Asistentes conversacionales para administraciones públicas suecas: despliegue de un chatbot con licencia Apache 2.0 (permite uso comercial) que responde en sueco y puede autoalojarse en infraestructura propia.
- Traducción y adaptación de documentación técnica al sueco: el modelo puede reformular y adaptar textos manteniendo terminología, aunque no se documenta como modelo de traducción específico.
- Investigación sobre alineación y transferencia de capacidades: el modelo sirve como referencia reproducible para estudiar cómo los residuales de instrucciones recuperan el seguimiento de instrucciones tras un CPT, dentro de la colección "Instruction Residuals" del autor.
- Prototipado de aplicaciones de chat en sueco con TGI o transformers: al ser compatible con `text-generation-inference` y `endpoints_compatible`, puede desplegarse rápidamente en endpoints gestionados o servidores propios.
- Generación de preguntas y respuestas sintéticas en sueco: útil para aumentar datasets de instrucciones en sueco a partir de un modelo que ya sigue instrucciones en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para los 4.021.784.576 parámetros (los pesos en safetensors ocupan 8,1 GB en el repo).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3 GB (estimaciones según el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o A10G para producción; RTX 4090 o RTX 3090 para bf16 con margen.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más en bf16, y en tarjetas de 4-6 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; llama.cpp, Ollama o vLLM no están documentados en la información disponible, aunque el formato safetensors es convertible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-sv-Base-CPT-IR-SFT | 4.021.784.576 | no disponible | sueco | Apache 2.0 | CPT + residual de instrucciones + SFT en sueco |
| Qwen/Qwen3-4B-Base | 4B (aprox.) | no disponible | multilingüe | Apache 2.0 | Base original sin adaptación al sueco |
| Qwen/Qwen3-4B | 4B (aprox.) | no disponible | multilingüe | Apache 2.0 | Modelo ajustado por instrucciones del que se extrae el residual |
| Otras variantes de la colección Instruction Residuals | no disponible | no disponible | sueco y otros | no disponible | Variantes comparativas del mismo estudio (IR, MT-SFT, CPT sobre instruct) |

No se dispone de datos de benchmarks para comparar el rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3-4B y de FineWeb2 en sueco, hereda los sesgos de ambas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo de 4B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de idioma: el modelo está especializado en sueco (`sv`); su rendimiento en otros idiomas no está documentado y podría degradarse respecto a la base Qwen3.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible; no asumir la de Qwen3-4B sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene revisar también la licencia de los datasets de entrenamiento (FineWeb2 y Smol-SmolTalk traducido).
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en el Hub, y la model card no incluye evaluaciones; se recomienda validar calidad en sueco antes de desplegarlo.
- La técnica del residual de instrucciones con α = 1 es un enfoque experimental del estudio del autor; no hay evidencia publicada de que iguale el rendimiento del Qwen3-4B original en instrucciones.
- No se documenta soporte de tool calling ni modo de pensamiento, por lo que no debe asumirse para flujos agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Qwen3-4B-sv-Base-CPT-IR-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo ajustado por instrucciones: https://huggingface.co/Qwen/Qwen3-4B
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Smol-SmolTalk en sueco: https://huggingface.co/datasets/liu-nlp/smol-smoltalk-swedish
- Colección Instruction Residuals: https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
