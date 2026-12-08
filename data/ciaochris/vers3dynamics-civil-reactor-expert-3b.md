# ciaochris/Vers3Dynamics-Civil-Reactor-Expert-3B

## Resumen

Vers3Dynamics Civil Reactor Expert 3B es un adaptador LoRA publicado por el usuario ciaochris sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Está orientado a la enseñanza y exploración de física de reactores civiles: conceptos como neutrones retardados, dinámica de xenón, unidades de reactividad (pcm y dólares) y cálculos simplificados de realimentación Doppler. El repositorio combina un adaptador PEFT con una aplicación local de aprendizaje que funciona solo con CPU, sin necesidad de cargar pesos del modelo.

El propio autor declara explícitamente que el adaptador publicado es un artefacto de validación de cinco pasos de entrenamiento y que no se ha demostrado ninguna mejora sobre el modelo base. La aplicación de aprendizaje combina lecciones escritas a mano con cálculos deterministas en NumPy y SciPy, y el modo de modelo añade explicaciones generadas por el adaptador. Esta separación entre contenido verificado y generación del modelo es la característica diferencial del proyecto.

Por su tamaño (3B parámetros sobre Qwen2.5) y su enfoque en un dominio tan específico, el modelo es relevante como ejemplo de adaptación LoRA para nichos técnicos y de diseño de sistemas de IA "grounded" donde el modelo no es la fuente de verdad. No obstante, no debe confundirse con un modelo experto validado en ingeniería nuclear.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parámetros totales | 3B (modelo base Qwen2.5-3B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el modo de inferencia usa half precision en CUDA) |
| Idiomas soportados | inglés (en) |
| Licencia | qwen-research (license: other, según model card) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) con la librería PEFT, lo que permite distribuir únicamente los pesos del adaptador (el repositorio ocupa 4,1 GB, incluyendo documentación, código y artefactos). El autor describe el proceso como un "five-step training validation artifact", es decir, una validación de pipeline de entrenamiento de cinco pasos, no un entrenamiento a escala.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas del repositorio mencionan "synthetic-data", "tool-use", "function-calling" y "grounded-ai", lo que sugiere que el entrenamiento incluyó datos sintéticos orientados a enrutamiento de cálculos y uso de herramientas, aunque no se aportan cifras. La innovación principal no es arquitectónica sino de diseño de sistema: la separación entre cálculo determinista (motor NumPy/SciPy) y explicación generada por el modelo, con etiquetado explícito de cada tipo de respuesta.

## Capacidades

- Generación de texto conversacional en inglés sobre conceptos de física de reactores: neutrones retardados, xenón, unidades de reactividad, realimentación Doppler.
- Cálculos de dominio con enrutamiento: conversión de pcm a dólares, periodo del reactor, realimentación en pcm, con visualización de supuestos y fuente.
- Soporte declarado de tool calling y function calling (según etiquetas del repositorio), orientado a enrutar cálculos al motor determinista.
- Modo "grounded": las respuestas distinguen entre lección escrita, resultado calculado y explicación generada por el modelo.
- Preguntas de aclaración cuando faltan entradas (por ejemplo, beta_eff no especificado).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Formación introductoria en física de reactores: la aplicación de aprendizaje ofrece cuatro lecciones escritas y cálculos de ejemplo que un estudiante puede ejecutar en local sin GPU, con resultados y supuestos visibles.
- Conversión de unidades de reactividad en ejercicios docentes: el modelo enruta la petición al motor de cálculo (por ejemplo, -145 pcm con beta_eff=0,0065 da aproximadamente -0,223077 dólares) y explica el procedimiento.
- Comparación de casos de texto: preguntas como comparar el periodo del reactor para 50 y 100 pcm se resuelven con el motor determinista y se acompañan de una explicación generada.
- Cálculo de realimentación Doppler: dada alpha_f = -1,7 pcm/K y un incremento de 23 K, el sistema calcula la realimentación en pcm y muestra la fórmula empleada.
- Exploración de conceptos con aclaraciones: el modelo puede responder por qué sube el xenón tras una reducción de potencia, con la advertencia de que es material educativo y no una predicción de planta.
- Prototipo de asistente técnico "grounded": sirve como referencia de arquitectura para construir asistentes de dominio donde el cálculo se delega a código verificable y el modelo solo explica.
- Integración vía API local estilo OpenAI: el repositorio expone un endpoint de chat para los cálculos soportados, útil para probar integraciones en herramientas internas de formación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha establecido ninguna mejora sobre el modelo base.

## Requisitos de hardware

- Modo aprendizaje (recomendado): solo CPU, Python 3.10+, NumPy y SciPy; no carga pesos del modelo.
- Modo modelo: requiere PyTorch, Transformers, PEFT y Accelerate, además del modelo base y el adaptador; el autor advierte que necesita "bastante más RAM" y que la inferencia en CPU puede ser lenta.
- VRAM estimada: no disponible de forma explícita; para un modelo de 3B en half precision se sitúa en el entorno de 6-7 GB, pero el autor no publica cifras.
- GPU: CUDA con half precision cuando está disponible; no se especifican modelos de GPU recomendados.
- Consumer GPU: no confirmado en la documentación; por tamaño del base (3B) cabría en GPUs de consumo con suficiente VRAM, pero no se aportan datos verificados.
- Opciones de despliegue: aplicación local (`python -m examples.chat_app`), API local estilo OpenAI, y la ruta Transformers + PEFT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vers3Dynamics Civil Reactor Expert 3B | 3B (LoRA sobre Qwen2.5-3B-Instruct) | no disponible | Dominio nuclear civil + cálculo grounded | qwen-research | Hugging Face (adaptador) |
| Qwen2.5-3B-Instruct | 3B | no disponible en esta ficha | Asistente general | qwen-research | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | no disponible en esta ficha | Asistente general de mayor tamaño | qwen-research | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones; la comparación se limita a tamaño, enfoque y licencia.

## Limitaciones y advertencias

- El autor declara que el adaptador es un artefacto de validación de cinco pasos y que no se ha demostrado mejora sobre el modelo base.
- No es apto para operación de planta ni para decisiones críticas de seguridad; el propio repositorio lo indica de forma explícita.
- Cargar el adaptador directamente no equivale a usar el servicio con salvaguardas: no aplica las comprobaciones del servicio.
- El repositorio contiene código de investigación histórico fuera del flujo educativo soportado; no debe exponerse como servicio público.
- Riesgo de alucinación en explicaciones abiertas: el diseño mitiga parte del riesgo enrutando cálculos al motor determinista, pero las explicaciones generadas no están validadas.
- Idiomas: solo inglés; no hay soporte documentado de castellano.
- La licencia qwen-research impone restricciones; conviene revisar los términos del modelo base antes de cualquier uso comercial.
- La memoria conversacional es limitada: tras una respuesta completada, hay que incluir el contexto completo en la nueva pregunta.
- No se documentan sesgos específicos, pero al ser un ajuste sobre un modelo generalista se heredan los sesgos del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciaochris/Vers3Dynamics-Civil-Reactor-Expert-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Guía de inicio y resolución de problemas: docs/getting-started.md (dentro del repositorio)
- Referencia técnica del modelo: docs/model-reference.md (dentro del repositorio)
- Guía piloto de aula: docs/classroom-pilot.md (dentro del repositorio)
