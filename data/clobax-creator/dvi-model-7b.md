# Clobax-Creator/Dvi-Model-7B

## Resumen

Dvi-Model-7B es un modelo de lenguaje causal de 7.615.616.512 parámetros (7,6B en float16) desarrollado por Clobax-Creator, construido mediante la fusión por SLERP (Spherical Linear Interpolation) de dos modelos base de la familia Qwen2.5: Qwen/Qwen2.5-Coder-7B-Instruct, que aporta la generación de código y el seguimiento de instrucciones, y deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, que aporta razonamiento analítico multi-paso. El objetivo es combinar capacidad de síntesis de código estructurado con deducción lógica paso a paso en un único modelo de 7,6B parámetros.

La arquitectura es la de Qwen2.5 (transformer causal de 28 capas) y la fusión se aplicó capa por capa con curvas de interpolación complementarias para los bloques de self-attention y MLP. El modelo está etiquetado únicamente para inglés (en) y se distribuye bajo licencia Apache 2.0. La model card advierte de que esta versión está marcada como obsoleta por un bug de fusión del tokenizer y remite a una versión corregida denominada Clobax-Creator/DVI-MODEL-8B.

Por su tamaño y su naturaleza de modelo fusionado, es relevante para desarrolladores que buscan un modelo de 7B ejecutable en GPU de consumo que cubra simultáneamente tareas de programación y razonamiento, sin necesidad de desplegar dos modelos separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5, 28 capas) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Metodo de fusion | SLERP capa por capa (28 capas) |
| Modelos base | Qwen/Qwen2.5-Coder-7B-Instruct y deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Plantilla de chat | ChatML (`<|im_start|>...<|im_end|>`) |
| Tamano del repositorio | 30,5 GB |

## Arquitectura y entrenamiento

Dvi-Model-7B no es un modelo entrenado desde cero, sino una fusión de pesos (model merge) mediante SLERP aplicada a las 28 capas transformer de los dos modelos base. La configuración de fusión usa curvas de interpolación complementarias: para las capas de self-attention se aplica la secuencia `[0.0, 0.5, 0.3, 0.7, 1.0]` y para las capas MLP la secuencia inversa `[1.0, 0.5, 0.7, 0.3, 0.0]`, con `dot_threshold = 0.9995`. Las demás capas y los embeddings usan un coeficiente de 0.5. El tokenizer se toma del modelo base Qwen/Qwen2.5-Coder-7B-Instruct.

Al tratarse de una fusión de pesos y no de un entrenamiento adicional, no hay datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO específicas para este modelo; esas propiedades heredan de los modelos base, pero no se detallan en la información proporcionada. La innovación técnica destacable es precisamente el esquema de fusión asimétrico entre atención y MLP, pensado para equilibrar la síntesis de código estructurado (aportada por Qwen2.5-Coder) con la deducción lógica paso a paso (aportada por DeepSeek-R1-Distill). La model card indica que el modelo puede generar cadenas de razonamiento excesivamente verbosas, lo que sugiere que conserva el comportamiento de razonamiento explícito del modelo destilado de DeepSeek-R1.

## Capacidades

- Generación de texto en inglés con plantilla de chat ChatML.
- Generación de código y síntesis de código estructurado, heredada de Qwen2.5-Coder-7B-Instruct.
- Razonamiento multi-paso y deducción lógica, heredada de DeepSeek-R1-Distill-Qwen-7B.
- Respuesta a instrucciones conversacionales con rol de sistema, usuario y asistente.
- Explicación del razonamiento detrás de una solución (la model card muestra un ejemplo en el que se pide escribir una función Python y explicar la lógica).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explícita; el razonamiento multi-paso se menciona como capacidad heredada, pero no se documenta un modo agente.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del modelo.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de programación en local: el modelo puede generar funciones y explicar su lógica en un único turno, lo que permite usarlo como copiloto de código en entornos sin conexión a APIs externas, ejecutándose en una GPU de consumo.
- Resolución de problemas algorítmicos con justificación: al combinar generación de código con razonamiento paso a paso, es adecuado para tareas tipo entrevista técnica o ejercicios de algoritmia donde se pide código y explicación.
- Revisión y depuración de código: el modelo puede analizar un fragmento de código y razonar sobre posibles errores, aunque la model card recomienda revisar y probar siempre el código generado antes de llevarlo a producción.
- Generación de documentación técnica a partir de código: el componente de razonamiento permite describir la lógica de una función o módulo, no solo su sintaxis.
- Prototipado rápido de scripts en Python: con ajustes de temperatura de 0,5 a 0,7 y top-p 0,95, el modelo produce código utilizable para prototipos y utilidades internas.
- Tutoría técnica en inglés: el modelo puede explicar conceptos de programación y resolver dudas paso a paso en conversaciones multi-turno con plantilla ChatML.
- Integración en pipelines de text-generation-inference: el modelo está etiquetado como compatible con endpoints, lo que facilita su despliegue como servicio de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 15,2 GB solo para los pesos (7,6B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 16-24 GB de VRAM en float16.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en float16 con margen ajustado.
- GPU de consumo: cabe en RTX 4090 en float16; en GPUs de 16 GB o menos sería necesario cuantizar, aunque los tipos de cuantización no están documentados en la información proporcionada.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference`), y compatibilidad con endpoints. No se documenta soporte explícito de llama.cpp, Ollama ni vLLM en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamano del repositorio: 30,5 GB, lo que sugiere que contiene múltiples formatos o checkpoints además de los pesos en float16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dvi-Model-7B | 7,6B | No disponible | Apache 2.0 | Fusión SLERP de Qwen2.5-Coder-7B-Instruct y DeepSeek-R1-Distill-Qwen-7B; marcado como obsoleto por bug de tokenizer |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6B (aprox.) | No disponible | Apache 2.0 | Modelo base de código e instrucciones; sin componente de razonamiento explícito |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B (aprox.) | No disponible | No disponible en la informacion | Modelo base de razonamiento destilado; sin especialización en código |
| Clobax-Creator/DVI-MODEL-8B | No disponible | No disponible | No disponible | Versión corregida recomendada por el autor en lugar de Dvi-Model-7B |

## Limitaciones y advertencias

- La model card marca esta versión como obsoleta debido a un bug de fusión del tokenizer y recomienda usar Clobax-Creator/DVI-MODEL-8B; no se recomienda su uso en producción en su estado actual.
- Riesgo de cadenas de razonamiento excesivamente verbosas, heredado del componente DeepSeek-R1-Distill.
- Posibles errores lógicos sutiles en casos límite complejos; el autor recomienda revisar y probar el código generado antes de desplegarlo.
- Idioma limitado al inglés según la etiqueta del modelo; no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto no documentada en la información proporcionada, lo que dificulta planificar casos de uso con ventanas largas.
- Al ser una fusión de pesos sin entrenamiento adicional documentado, el comportamiento en tool calling, agentes y seguimiento estricto de instrucciones no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero hereda las condiciones de los modelos base Qwen2.5 y DeepSeek-R1-Distill; conviene revisar las licencias de ambos base models antes de un despliegue comercial.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Repositorio de 30,5 GB: requiere espacio en disco considerable y puede contener artefactos redundantes.

## Enlaces

- Hugging Face: https://huggingface.co/Clobax-Creator/Dvi-Model-7B
- Proyectos y scripts de descarga del autor: https://static.hf.space/
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base DeepSeek-R1-Distill-Qwen-7B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Versión corregida recomendada: https://huggingface.co/Clobax-Creator/DVI-MODEL-8B
