# binhpham/gemma-4-26B-A4B-abc-code-as-policy

## Resumen

Gemma 4 26B-A4B para ABC-Sim es un ajuste fino de `google/gemma-4-26B-A4B-it` publicado por el usuario binhpham, orientado a robótica mediante el paradigma *code-as-policy*. El modelo actúa como una política visión-lenguaje que controla dos brazos robóticos YAM en el simulador ABC-Sim: recibe una tarea, imágenes RGB de cámara y el estado del robot, y devuelve un plan breve junto con una celda de código Python por turno que un arnés de ejecución interpreta.

El interés radica en que demuestra un flujo completo de entrenamiento en tres etapas (SFT con datos de profesor, GRPO con episodios de simulador y ajuste final sobre rollouts exitosos) usando el framework Halo, con un salto medido de 5,3% a 61,8% de éxito en escenas retenidas. El checkpoint base es un modelo Gemma 4 de 26B de parámetros totales con arquitectura MoE (A4B indica aproximadamente 4B de parámetros activos), aunque estos datos provienen de la nomenclatura y los metadatos del Hub, no de una ficha técnica detallada.

Se distribuye como pesos fusionados en safetensors (51,6 GB), con un servidor Docker que expone un endpoint compatible con OpenAI. La licencia declarada en el Hub es Apache 2.0, pero la model card remite a los términos de licencia de Gemma 4, lo que introduce una ambigüedad relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) con mezcla de expertos (MoE), según la nomenclatura A4B del modelo base; detalles internos no disponibles |
| Parametros totales | 25.805.936.206 (metadatos del Hub) |
| Parametros activos | Aproximadamente 4B según la nomenclatura A4B del modelo base; cifra exacta no disponible |
| Longitud de contexto | 65.536 tokens (configuración de servicio indicada en la model card) |
| Tipos de cuantizacion | No disponible (solo se publican pesos fusionados en safetensors; el despliegue de referencia usa un GPU de 80 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 en el Hub; la model card remite a los términos de licencia de Gemma 4 |
| Formato de pesos | safetensors (repo de 51,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it` (revisión `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) y se ajusta como política visión-lenguaje para control robótico. La entrada combina instrucción de tarea, imágenes RGB y estado del robot; la salida es un plan corto más una celda Python ejecutable que el arnés de evaluación ejecuta, devolviendo la salida y las imágenes solicitadas. El servidor de referencia usa la plantilla de chat de Gemma con el razonamiento desactivado y admite hasta 24 imágenes por petición.

El entrenamiento se realizó en tres etapas con el framework Halo:

| Etapa | Datos de entrenamiento | Actualizaciones | Hardware |
|---|---|---:|---|
| Supervised fine-tuning | 31.838 filas de profesor | 3.980 | 4 × H100 |
| GRPO | 96 episodios de simulador por actualización, 8 intentos por escena | 70 | 8 × H100 |
| Ajuste sobre rollouts exitosos | 8.340 rollouts del modelo y 4.170 filas de profesor | 1.486 | 4 × H100 |

La simulación se apoya en ABC-Sim con MuJoCo. No se detallan en la información disponible la composición del dataset, el número total de tokens de entrenamiento ni el uso de RLHF/DPO más allá del GRPO indicado.

## Capacidades

- Generación de texto y razonamiento multimodal: interpreta instrucciones en lenguaje natural junto con imágenes RGB.
- Generación de código Python por turnos, en formato de celda ejecutable, como política de control robótico.
- Planificación de tareas de manipulación de dos brazos robóticos YAM en el simulador ABC-Sim.
- Razonamiento multi-turno: el arnés ejecuta cada celda y devuelve su salida e imágenes solicitadas, con un límite de 20 turnos por episodio.
- Finalización explícita mediante llamada a `done()` cuando la tarea se considera completada.
- Entrada de estado del robot junto con observaciones visuales.
- Soporte de hasta 24 imágenes por petición y contexto de 65.536 tokens.
- Capacidades multilingües: no disponible.
- Tool calling / function calling genérico: no disponible; el mecanismo de acción es la ejecución de código, no herramientas externas declaradas.

## Casos de uso

- Investigación en code-as-policy: usar el modelo como referencia reproducible para estudiar cómo una política visión-lenguaje genera código de control por turnos en un simulador MuJoCo, comparando el efecto de SFT, GRPO y ajuste sobre rollouts.
- Benchmarking de manipulación robótica en simulación: evaluar el checkpoint en las 200 escenas retenidas por semilla (incluidas 50 fuera de distribución) para medir tasas de éxito de agarre y elevación o de tarea completa.
- Desarrollo de arneses de ejecución: integrar el endpoint compatible con OpenAI en un bucle que ejecute las celdas Python generadas y realimente salidas e imágenes al modelo.
- Prototipado de control de brazos duales: emplear el modelo para generar planes de agarre y movimiento con dos brazos YAM antes de portar la lógica a hardware físico.
- Generación de datos sintéticos de demostración: producir rollouts etiquetados en simulación que sirvan como dataset para otros modelos de robótica.
- Evaluación de robustez fuera de distribución: analizar el comportamiento en las escenas OOD (56,0% de éxito en el checkpoint publicado) para identificar modos de fallo antes de desplegar.
- Base para ajustes específicos: reutilizar los pesos fusionados como punto de partida para nuevas tareas de manipulación en ABC-Sim o entornos compatibles.

## Benchmarks y rendimiento

Evaluación de éxito de alcance en 200 escenas retenidas por semilla, promediado sobre tres semillas (cada una con 50 escenas fuera de distribución). El evaluador se detiene al superar la comprobación de tarea, tras una llamada a `done()` o al alcanzar el límite de 20 turnos.

| Checkpoint | Todas las escenas | Subconjunto fuera de distribución |
|---|---:|---:|
| Base | 5,3% | 5,3% |
| Tras supervised fine-tuning | 52,2% | 44,0% |
| Tras GRPO | 56,5% | 49,3% |
| Pesos publicados | 61,8% | 56,0% |

Evaluación separada con llamada obligatoria a `done()` y ocho intentos por escena:

| Tarea | Escenas | Tasa de éxito |
|---|---:|---:|
| Agarre y elevación | 15 | 47,5% |
| Tarea completa | 42 | 16,7% |

Todas las tasas proceden de simulación; la demostración con brazo físico no tiene tasa de éxito medida.

## Requisitos de hardware

- Inferencia local de referencia: un único GPU NVIDIA de 80 GB (por ejemplo, A100 80 GB o H100), según la model card.
- El servidor descarga aproximadamente 52 GB de pesos fusionados.
- Despliegue de referencia: Docker con NVIDIA Container Toolkit y perfil GPU de Docker Compose; el arranque extremo a extremo del perfil GPU figura como no verificado.
- Endpoint expuesto: compatible con OpenAI en `http://127.0.0.1:8000/v1`.
- Configuración de servicio: plantilla de chat de Gemma con razonamiento desactivado, contexto de 65.536 tokens y hasta 24 imágenes por petición.
- Encaje en GPU de consumo: no disponible; con 51,6 GB en safetensors no cabe en GPUs de consumo sin cuantización, y no se publican versiones cuantizadas (GGUF, AWQ, GPTQ).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles en la documentación proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B ABC-Sim (este) | 25,8B totales, ~4B activos | 65.536 | Política visión-lenguaje code-as-policy para robótica | Apache 2.0 en el Hub; términos de Gemma 4 en la model card | Pesos safetensors en Hugging Face, servidor Docker |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | No disponible | Modelo base multimodal conversacional | Términos de licencia de Gemma 4 | Hugging Face |
| Otros modelos de code-as-policy robótico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las tasas de éxito (61,8% global, 56,0% OOD, 16,7% en tarea completa con `done()`) provienen exclusivamente de simulación; la demostración física no tiene éxito medido.
- El modelo está especializado en ABC-Sim con dos brazos YAM; fuera de ese entorno su comportamiento no está documentado.
- Riesgo de alucinación en la generación de código: las celdas Python son ejecutadas por el arnés, por lo que errores en el código o en las llamadas a `done()` pueden provocar fallos de tarea.
- La licencia presenta ambigüedad: el Hub declara Apache 2.0, pero la model card remite a los términos de Gemma 4, que pueden restringir el uso comercial; conviene verificar antes de producción.
- El arranque extremo a extremo del perfil GPU de Docker Compose figura como no verificado por el autor.
- Idiomas soportados, sesgos conocidos y composición del dataset de entrenamiento no están disponibles.
- El modelo requiere hardware de 80 GB de VRAM según la configuración de referencia; no se publican cuantizaciones para reducir requisitos.
- El límite de 20 turnos por episodio y el máximo de 24 imágenes por petición condicionan las tareas de horizonte largo.
- El repositorio tiene 69 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binhpham/gemma-4-26B-A4B-abc-code-as-policy
- Espacio con episodios grabados y writeup: https://huggingface.co/spaces/binhpham/abc-code-as-policy
- Código de inferencia y Docker: https://github.com/pham-tuan-binh/abc-code-as-policy
- Dataset de entrenamiento: https://huggingface.co/datasets/binhpham/abc-code-as-policy
- Instrucciones de servicio y formato de petición: https://github.com/pham-tuan-binh/abc-code-as-policy/blob/main/serve/README.md
- Guía de entrenamiento: https://github.com/pham-tuan-binh/abc-code-as-policy/blob/main/docs/TRAINING.md
- Informes de evaluación: https://github.com/pham-tuan-binh/abc-code-as-policy/tree/main/results/selfwin
- Términos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Framework Halo: https://github.com/whitecircle/halo
- Simulador ABC-Sim: https://github.com/amazon-far/abc
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
