# GPTrepublic/GPTrepublic-aLoRA-Wiki-Statistics-IT02-General-0.1.0

## Resumen

GPTrepublic aLoRA Wiki Statistics IT02 General 0.1.0 es un adaptador PEFT de tipo Activated LoRA (aLoRA) entrenado sobre el dominio de estadística y probabilidad de Wikipedia en nueve idiomas. Lo desarrolla GPTrepublic como experimento de adaptación de dominio completo sobre una composición de dos modelos base: el modelo italiano `GPTrepublic-Instruct-IT-1.2B-0.2.0` y el modelo multilingüe congelado `GPTrepublic-General-Multilingual-IT02-0.1.0`. El adaptador no es un modelo autónomo: requiere reconstruir ambos progenitores en memoria para funcionar.

El interés técnico reside en el mecanismo aLoRA, que activa el adaptador únicamente a partir de una cadena de invocación concreta (`<|im_start|>gptrepublic_statistics<|im_end|>`), usando tokens ya existentes en el vocabulario. El adaptador entrenable es muy pequeño (9.142.272 parámetros, 36,59 MB en safetensors) y se entrenó durante una época sobre 232.788.374 tokens objetivo en 4,604 horas de tiempo activo en una NVIDIA GeForce RTX 5090.

Se trata de un experimento de adaptación a texto enciclopédico, no de una cualificación para producción. El autor advierte explícitamente de que no certifica corrección factual, calidad conversacional ni soporte equivalente en todos los idiomas, y de que los conjuntos de datos derivados de categorías pueden incluir artículos fuera de tema. La licencia del modelo base es LFM Open License v1.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT Activated LoRA (aLoRA) sobre composición de dos modelos base (arquitectura del padre no detallada en la información disponible; se menciona estado de convolución recurrente LFM2) |
| Parametros totales | 9.142.272 parámetros entrenables en el adaptador; parámetros totales del modelo compuesto no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; se menciona conversión GGUF pendiente como requisito de despliegue) |
| Idiomas soportados | it, en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0; license: other) |
| Formato de pesos | safetensors (adapter_model.safetensors, 36,59 MB) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un PEFT Activated LoRA que se compone en memoria sobre dos progenitores congelados: el modelo italiano `GPTrepublic-Instruct-IT-1.2B-0.2.0` (commit c81bb158) y el modelo `GPTrepublic-General-Multilingual-IT02-0.1.0` (commit 273518c0). La reconstrucción del padre se realiza aplicando el General ordinario en CPU FP32 con PEFT safe merge y posterior conversión al dtype de ejecución registrado. Solo el especialista fue entrenado; el adaptador nunca debe fusionarse (merge) de forma permanente.

La activación es condicional: el adaptador se activa únicamente en o después de la cadena de invocación `<|im_start|>gptrepublic_statistics<|im_end|>`, construida con tokens existentes. La caché compartida solo es válida antes de la activación y solo para el mismo padre congelado exacto; además debe preservarse el estado de convolución recurrente LFM2. El entrenamiento cubrió una época sobre el split de entrenamiento completo, con 232.788.374 tokens objetivo procesados y 4,604 horas de tiempo activo. No se usaron respuestas generadas por profesor ni ejercicios sintéticos. Los datasets derivados de categorías pueden contener artículos fuera de tema, limitación reconocida por el autor.

## Capacidades

- Generación de texto enciclopédico especializado en estadística y probabilidad, con activación condicionada por la cadena de invocación.
- Adaptación a texto enciclopédico en nueve idiomas: italiano, inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Composición con dos progenitores: el modelo italiano base aporta la base instruct y el modelo General multilingüe aporta la cobertura idiomática.
- Mecanismo aLoRA con activación aislada, verificada mediante pruebas de aislamiento de activación y de padre congelado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Consulta enciclopédica especializada en estadística: el adaptador responde a preguntas sobre conceptos de probabilidad y estadística activándose solo cuando se incluye la cadena de invocación, lo que permite mantener el modelo General subyacente intacto para otras consultas.
- Composición de especialistas sobre una base común: al ser un aLoRA activado por invocación, permite añadir dominios especializados sobre el mismo padre congelado sin duplicar el modelo completo en memoria.
- Experimentación en investigación sobre adaptación de dominio: sirve para estudiar cómo un adaptador de 9,1 M de parámetros modifica el comportamiento de un modelo de 1,2 B sobre texto enciclopédico con un coste de entrenamiento de 4,6 horas en una RTX 5090.
- Generación de borradores de artículos wiki sobre estadística: útil para producir texto de referencia en los nueve idiomas cubiertos, siempre con revisión humana por la falta de certificación factual.
- Evaluación de pipelines PEFT aLoRA: el paquete incluye loader inspeccionable, pruebas arquitectónicas y ficheros de procedencia que permiten reproducir la composición de padres y validar la activación.
- Docencia y material divulgativo multilingüe: generación de explicaciones introductorias de probabilidad en varios idiomas como punto de partida para materiales revisados por expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las pérdidas de validación y test ponderadas por tokens, las comparaciones con la línea base y los tiempos están en `training-report.json`, y que las respuestas cualitativas del informe de sondas son inspecciones manuales, no una certificación. No se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- El adaptador pesa 36,59 MB en safetensors; el coste real de inferencia lo determina la composición de los dos modelos base, no el adaptador.
- Entrenamiento medido en una NVIDIA GeForce RTX 5090 (4,604 horas de tiempo activo); no se detalla VRAM empleada.
- VRAM estimada para inferencia: no disponible (depende del dtype de ejecución y del modelo compuesto).
- GPU recomendadas: no disponible; el autor probó el paquete en un GPU pod con Transformers/PEFT.
- Compatibilidad con GPU de consumo: el entrenamiento cupo en una RTX 5090; la inferencia del modelo compuesto no está cuantificada.
- Despliegue: el paquete está pensado para Transformers/PEFT con el loader incluido (`modeling.py`, `data_io.py`) y padres explícitos; no debe usarse `AutoPeftModel.from_pretrained`. `native_client_compatible: false`; no hay conversión a GGUF LoRA ordinario ni integración en catálogo del planificador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Experimento de dominio completo, no una cualificación para producción; el autor lo declara explícitamente.
- No certifica corrección factual ni calidad conversacional.
- Los datasets derivados de categorías pueden incluir artículos fuera de tema; los conjuntos congelados no se han curado de nuevo.
- No garantiza soporte igualmente fuerte en los nueve idiomas.
- Requiere reconstruir dos padres congelados con commits concretos; usar `AutoPeftModel.from_pretrained` no reconstruye ambos padres y el adapter_config contiene un centinela no repositorio a propósito.
- Nunca debe fusionarse (merge) el adaptador; la composición General vive en memoria.
- La caché compartida solo es válida antes de la activación y para el mismo padre congelado exacto, preservando el estado de convolución recurrente LFM2.
- El test arquitectónico incluido no cualifica la reutilización arbitraria de caché de sufijo por lotes ni el runtime CPU nativo de GPTrepublic.
- `native_client_compatible: false`: no hay conversión GGUF verificada ni vinculación de catálogo para activación en red.
- Licencia LFM Open License v1.0: revisar condiciones para uso comercial; el texto original se copia en `LICENSE.base`.
- El texto fuente de Wikipedia es CC BY-SA 4.0 / GFDL; se conservan atribuciones y avisos de licencia en el fichero de procedencia.
- Riesgo de alucinación inherente a la generación de texto; no hay evaluación publicada que lo cuantifique.

## Enlaces

- Hugging Face: https://huggingface.co/GPTrepublic/GPTrepublic-aLoRA-Wiki-Statistics-IT02-General-0.1.0
- Modelo italiano base: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0
- Modelo General multilingüe: https://huggingface.co/GPTrepublic/GPTrepublic-General-Multilingual-IT02-0.1.0
- Licencia del padre: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0/blob/c81bb158af48599710baaef8b03b9abc79a07a5e/LICENSE
- Licencia Creative Commons BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
