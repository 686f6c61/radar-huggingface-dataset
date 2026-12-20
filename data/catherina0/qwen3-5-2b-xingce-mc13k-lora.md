# catherina0/Qwen3.5-2B-Xingce-MC13K-LoRA

## Resumen

Qwen3.5-2B-Xingce-MC13K-LoRA es un adaptador LoRA de bajo rango (rank 64) desarrollado por el usuario catherina0 sobre el modelo base Qwen/Qwen3.5-2B. Su proposito es el ajuste supervisado para preguntas de opcion multiple del estilo del examen chino de aptitud administrativa (xingce), entrenado sobre el conjunto MC-13K (13.020 preguntas, de las cuales 9.759 proceden de LogiQA 2.0). El adaptador se publica como un unico archivo safetensors de aproximadamente 0,3 GB y requiere cargar el modelo base para su uso.

El modelo resuelve un problema muy acotado: mejorar la precision de un modelo de 2.000 millones de parametros al responder preguntas de opcion multiple en chino. En la reevaluacion de 154 preguntas de 2026, el adaptador alcanza un 57,14 % de acierto en seleccion directa frente al 44,16 % del modelo base, una mejora de 12,99 puntos porcentuales. Es relevante como ejemplo de ajuste eficiente con LoRA sobre un modelo pequeno para una tarea de razonamiento restringida, aunque el propio autor advierte que no debe interpretarse como capacidad de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base Qwen3.5-2B); adaptador LoRA de rango 64 |
| Parametros totales | No disponible (el adaptador LoRA ocupa ~0,3 GB; los parametros del base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la evaluacion se realizo en CUDA BF16) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 montado sobre el modelo base Qwen/Qwen3.5-2B. El entrenamiento consistio en ajuste supervisado sobre el conjunto MC-13K, compuesto por 13.020 preguntas de opcion multiple: 9.759 etiquetadas como LogiQA 2.0 en chino y 3.261 procedentes de otras fuentes. El experimento, identificado como `p9a_2b_nocpt_mc13k`, no incluyo fase adicional de continuacion de preentrenamiento; el mejor checkpoint (opt-0200) se selecciono segun el conjunto dev-p8 en el paso de optimizacion 200.

La evaluacion emplea el protocolo Perm4, que presenta cada pregunta en las cuatro permutaciones posibles de opciones y agrega las probabilidades, lo que constituye una puntuacion restringida de opcion multiple y no una metrica de generacion libre. El adaptador se verifico con Transformers 5.2.0, PEFT 0.18.1 y Python 3.11 sobre un modelo en modo meta, y se probo con pesos reales del base en una RTX 3090 usando la revision `15852e8c16360a2fea060d615a32b45270f8a8fc`. No se declara soporte para entradas de imagen o video.

## Capacidades

- Respuesta a preguntas de opcion multiple en chino, especialmente del estilo del examen xingce.
- Razonamiento restringido orientado a seleccion de opciones (no validado como razonamiento general).
- Generacion de texto en chino (heredada del modelo base).
- Evaluacion bajo protocolos de permutacion de opciones (Perm4) y seleccion directa (Dir0).
- Votacion por muestreo multiple (Maj@5) documentada en la evaluacion.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio.
- No se declara capacidad multilingue fuera del chino.

## Casos de uso

- Evaluacion de modelos pequenos en tareas de opcion multiple en chino: el adaptador sirve como referencia reproducible para medir el efecto de LoRA sobre un base de 2B en el conjunto MC-13K y comparar protocolos (Dir0, Perm4, Maj@5).
- Investigacion academica sobre ajuste eficiente: permite estudiar el impacto de un LoRA rank 64 sin fase de continuacion de preentrenamiento en una tarea de razonamiento acotada.
- Prototipado de tutores o bancos de preguntas de xingce: el modelo puede clasificar opciones en un entorno de investigacion con preguntas de estilo administrativo, siempre que se valide en el dominio objetivo.
- Generacion de conjuntos de datos sinteticos etiquetados: el adaptador puede usarse para preetiquetar preguntas de opcion multiple en chino antes de revision humana.
- Analisis de sensibilidad al orden de opciones: el protocolo Perm4 permite estudiar sesgos de posicion en modelos pequenos aplicados a opcion multiple.
- Linea base para destilacion o ajuste posterior: al ser un adaptador ligero sobre Qwen3.5-2B, puede combinarse con otros adaptadores o servir de punto de partida en experimentos de investigacion.
- Evaluacion comparativa de checkpoints: el checkpoint opt-0200 documentado facilita reproducir la curva de mejora en dev-p8 y validar la seleccion de checkpoints.

## Benchmarks y rendimiento

Resultados publicados por el autor (protocolo Perm4, puntuacion restringida de opcion multiple):

| Dataset | Preguntas | Precision Perm4 | Correctas |
|---|---:|---:|---:|
| dev-p8 | 186 | 66,67 % | 124/186 |
| frozen-valid-2024 | 277 | 64,26 % | 178/277 |
| valid-2025 | 269 | 65,43 % | 176/269 |

Reevaluacion de 154 preguntas de 2026 (generacion de hasta 384 tokens nuevos; muestreo con temperature 0,6 y top-p 0,9):

| Protocolo | Base 2B | MC13K LoRA | Diferencia |
|---|---:|---:|---:|
| Dir0 (seleccion directa) | 68/154 (44,16 %) | 88/154 (57,14 %) | +20 |
| Perm4 (cuatro ordenes de opciones) | 72/154 (46,75 %) | 90/154 (58,44 %) | +18 |
| Mode F (generacion con seleccion restringida) | 81/154 (52,60 %) | 83/154 (53,90 %) | +2 |
| Maj@5 (voto de cinco muestras) | 83/154 (53,90 %) | 88/154 (57,14 %) | +5 |

Nota del autor: dev-p8 participo en la seleccion de modelo/checkpoint y los demas conjuntos de validacion se usaron en comparaciones experimentales, por lo que no deben considerarse pruebas ciegas independientes. Existe un conjunto ciego final de 270 preguntas sellado sin resultados publicados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa ~0,3 GB y el modelo base Qwen3.5-2B se evaluo en BF16 sobre una RTX 3090 (24 GB).
- GPU recomendadas: RTX 3090 (configuracion usada en la reevaluacion); por tamano del base, cabria en GPUs consumer con al menos 8-12 GB en BF16/FP16, aunque no se documenta.
- Cabe en GPU consumer: si, segun el base de 2B; el adaptador anade ~0,3 GB.
- Opciones de despliegue: Transformers 5.2.0 + PEFT 0.18.1 + CUDA BF16 (documentado). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Xingce-MC13K-LoRA | Base 2B + LoRA rank 64 | No disponible | 57,14 % Dir0 (154 preguntas, 2026) | No disponible | Hugging Face (adaptador) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 44,16 % Dir0 (misma evaluacion) | No disponible | Hugging Face |
| Alternativas de opcion multiple en chino de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso limitado a investigacion en preguntas de opcion multiple de estilo xingce en chino; el autor advierte explicitamente que no debe asumirse razonamiento general.
- No validado para decisiones de alto riesgo.
- Los conjuntos dev-p8, frozen-valid-2024 y valid-2025 se usaron en seleccion o comparacion experimental; no son pruebas ciegas independientes. El conjunto ciego de 270 preguntas no tiene resultados publicados.
- La metrica Perm4 es una puntuacion restringida de opcion multiple, no precision de generacion libre; no debe equipararse a capacidad generativa general.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-2B; no es un modelo autonomo.
- No se declara soporte de imagen ni video; no asumir capacidades multimodales.
- Licencia no disponible: no se puede confirmar el uso comercial. Ademas, el conjunto de entrenamiento incluye datos de LogiQA 2.0 marcados como CC BY-NC-SA 4.0, lo que impone restricciones no comerciales sobre los datos de origen.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un ajuste sobre un modelo de 2B en un dominio acotado, la generalizacion fuera de xingce es incierta.
- Dependencias de version concretas (Transformers 5.2.0, PEFT 0.18.1, Python 3.11) para reproducir resultados; la compatibilidad con otras versiones no esta verificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/catherina0/Qwen3.5-2B-Xingce-MC13K-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- LogiQA 2.0: https://github.com/csitfun/LogiQA2.0
