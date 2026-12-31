# itsjakup/JADE-Mind-8B-v0.5-experimental

## Resumen

JADE-Mind-8B v0.5 (experimental) es un adaptador LoRA publicado por el usuario itsjakup sobre el modelo base Qwen/Qwen3-8B. No es un modelo completo: el repositorio solo contiene los pesos del adaptador en formato PEFT y safetensors (0,2 GB), pensados para cargarse sobre Qwen3-8B en fp16 o bf16. Su objetivo es doble: reducir la longitud del razonamiento (etiquetas think) en tareas de Python y data science, y responder en albanes cuando se le pregunta en albanes.

El adaptador se entrenó con QLoRA (4 bits NF4, r = 16, alpha = 32) sobre 491 respuestas correctas generadas por el propio Qwen3-8B a partir de tareas de nvidia/OpenCodeInstruct, con el razonamiento recortado al 25, 40, 55 o 75 % de su longitud y verificado contra tests unitarios. Los resultados publicados son modestos y el propio autor los presenta como una release de investigación: el modelo piensa un 68 % menos de media (1373 tokens frente a 4349), pero resuelve menos tareas que Qwen3-8B con razonamiento completo (97/160 frente a 105/160) y tampoco supera a un simple recorte de longitud equivalente (103/160).

Su relevancia práctica es limitada y muy concreta: el único efecto claro y estadísticamente significativo (p < 0,001) es la mejora en la adherencia al idioma albanes, pasando de 29/52 respuestas en albanes de Qwen3-8B con razonamiento a 51/52. Como caso de estudio de destilación de razonamiento y adaptación lingüística de bajo coste es interesante; como sustituto de Qwen3-8B en producción para calidad, no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) + adaptador LoRA sobre atención y proyecciones (PEFT); detalles exactos de los módulos objetivo no disponibles |
| Parametros totales | 8B en el modelo base; el adaptador suma 0,2 GB en el repositorio (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (la ventana la determina Qwen3-8B; la evaluación usó max_new_tokens = 4096) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4 bits NF4; inferencia evaluada en fp16 (vLLM). Compatible con cuantizaciones del modelo base (GGUF, AWQ, GPTQ) si se fusiona el adaptador, aunque el autor solo documenta fp16 |
| Idiomas soportados | Ingles (en) y albanes (sq) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA / PEFT); requiere cargar Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

Sobre la arquitectura del modelo base (Qwen3-8B, transformer denso de 8B parámetros del equipo Qwen) se aplica un adaptador LoRA con rango r = 16 y alpha = 32, entrenado en QLoRA con cuantización 4 bits NF4 en una única GPU Kaggle T4. La pérdida se calculó únicamente sobre los tokens de razonamiento y respuesta, sin incluir el prompt.

El proceso de datos tuvo cuatro etapas: (1) selección de tareas de Python de nvidia/OpenCodeInstruct (licencia CC BY 4.0), con reejecución de cada solución de referencia contra sus tests y eliminación de duplicados cercanos y de tareas similares a HumanEval o MBPP; (2) generación de trazas de razonamiento y respuestas por el propio Qwen3-8B, conservando solo las 491 respuestas correctas de 994 tareas; (3) recorte de cada razonamiento correcto al 25, 40, 55 o 75 % de su longitud, manteniendo el recorte más corto del que 2 de 2 nuevas respuestas superaban los tests; (4) aproximadamente una quinta parte de las tareas se tradujo al albanes con Qwen3-8B y se validó automáticamente el idioma, los nombres y los números. No se documenta RLHF ni DPO, solo ajuste supervisado sobre trazas ya generadas por el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking, siempre con etiquetas think activadas (`enable_thinking=True`); el adaptador solo se entrenó y evaluó en ese modo.
- Razonamiento acortado: media de 1373 tokens de pensamiento frente a 4349 de Qwen3-8B con razonamiento completo (un 68 % menos).
- Generación de código Python para funciones autocontenidas y tareas de data science, con evaluación por tests unitarios en 160 tareas retenidas.
- Adherencia al idioma albanes: 51 de 52 respuestas en albanes a prompts en albanes, frente a 29/52 de Qwen3-8B con razonamiento.
- Capacidades heredadas de Qwen3-8B (multilingüismo general, tool calling, agentes) no están verificadas ni documentadas en esta model card; no disponible.
- Sin soporte documentado de visión ni audio.

## Casos de uso

- Asistencia de programación en Python para funciones pequeñas y autocontenidas: el adaptador mantiene una tasa de acierto del 55/80 en tareas de código certadas por tests, con una huella de razonamiento de 1373 tokens de media que reduce el coste por petición frente a los 4349 tokens de Qwen3-8B con thinking.
- Aplicaciones orientadas a usuarios albanohablantes: es el escenario donde la mejora es clara (51/52 frente a 29/52), útil para chatbots, asistentes internos o herramientas de desarrollo para equipos en Albania o Kosovo que necesitan que el modelo no derive al ingles.
- Estudio de destilación y compresión de razonamiento: el repositorio publica las ablaciones completas (thinking completo, thinking recortado a 1401 tokens, adaptador) con pruebas de McNemar, lo que lo convierte en un material de referencia para investigar cuánto thinking por token aporta realmente en tareas de código.
- Entrenamiento y experimentación de bajo coste: el pipeline se ejecutó en una T4 de Kaggle con QLoRA 4 bits, útil como plantilla reproducible para quienes quieran adaptar Qwen3-8B a otro idioma o dominio con recursos limitados.
- Filtrado previo de tareas de código: el conjunto de 491 respuestas verificadas por tests, con trazas recortadas y comprobadas, puede reutilizarse como dataset de ajuste en otros modelos de 7-8B.
- Prototipado de agentes de código con presupuesto de tokens estricto: aunque el autor advierte de que un recorte manual de Qwen3-8B da una tasa de acierto igual o mejor (103/160 frente a 97/160), el adaptador integra el comportamiento en los pesos y evita gestionar límites de longitud externos.

## Benchmarks y rendimiento

160 tareas retenidas, una respuesta por tarea, mismo motor (vLLM, fp16), corrección mediante tests unitarios ocultos.

| Modelo | Tests superados | Ingles | Albanes | Codigo | Data science | Tokens de pensamiento (media) | Respuestas en albanes a prompts en albanes |
|---|---|---|---|---|---|---|---|
| Qwen3-8B sin thinking | 94/160 (58,8 %) | 68/108 | 26/52 | 57/80 | 37/80 | 0 | 52/52 |
| Qwen3-8B con thinking | 105/160 (65,6 %) | 79/108 | 26/52 | 53/80 | 52/80 | 4349 | 29/52 |
| Qwen3-8B con thinking cortado a 1401 tokens | 103/160 (64,4 %) | 75/108 | 28/52 | 56/80 | 47/80 | 1373 | 21/52 |
| JADE-Mind-8B v0.5 | 97/160 (60,6 %) | 71/108 | 26/52 | 55/80 | 42/80 | 1373 | 51/52 |

Pruebas exactas de McNemar frente a thinking completo: p = 0,18; frente al recorte plano: p = 0,31; frente a sin thinking: p = 0,74. Ninguna diferencia de acierto es estadísticamente significativa con 160 tareas. La diferencia en idioma albanes sí lo es (p < 0,001). Criterios fijados de antemano: pensamiento a lo sumo un 60 % del de Qwen3 (cumplido, 32 %); perder como máximo 5 tareas frente a Qwen3 con thinking (no cumplido, 8 perdidas); superar en tareas resueltas a un recorte plano de igual longitud media (no cumplido, 97 frente a 103). No se ejecutó ningún benchmark público como HumanEval o MBPP.

## Requisitos de hardware

- VRAM estimada: alrededor de 16 GB en fp16 para el Qwen3-8B base más el adaptador; en bf16 similar. Con cuantizaciones tipo GGUF Q4 o AWQ/GPTQ del modelo base fusionado con el adaptador bajaría a aproximadamente 5-7 GB, aunque el autor solo documenta la evaluación en fp16.
- GPU recomendadas: A100, H100 o H200 para servicio con vLLM a mayor throughput; RTX 4090 o L40S viables en fp16 para inferencia individual.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en tarjetas de 16 GB en fp16 si se limita el contexto; en tarjetas de 8-12 GB requiere cuantización del base fusionado.
- Opciones de despliegue: PEFT + Transformers (procedimiento documentado), vLLM (motor usado en la evaluación) tras fusionar el adaptador con `merge_and_unload`, y llama.cpp/Ollama si se exporta el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles; el entrenamiento se realizó en una T4 de Kaggle y la evaluación en vLLM fp16, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JADE-Mind-8B v0.5 (adaptador LoRA) | 8B base + adaptador (0,2 GB) | Determinado por Qwen3-8B; no disponible en la card | 97/160 tests; 1373 tokens de thinking; 51/52 respuestas en albanes | Apache 2.0 | Hugging Face (itsjakup), 42 descargas, 2 likes |
| Qwen3-8B con thinking (base, sin adaptador) | 8B denso | No disponible en la card | 105/160 tests; 4349 tokens de thinking; 29/52 respuestas en albanes | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-8B sin thinking | 8B denso | No disponible en la card | 94/160 tests; 0 tokens de thinking; 52/52 respuestas en albanes | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-8B con thinking limitado a 1401 tokens | 8B denso | No disponible en la card | 103/160 tests; 1373 tokens de thinking; 21/52 respuestas en albanes | Apache 2.0 | Configuracion de decodificacion, no es un modelo distinto |

Alternativas fuera de la evaluacion del autor no se han comparado en la informacion disponible.

## Limitaciones y advertencias

- Calidad del albanes limitada: el texto de entrenamiento en albanes lo escribió Qwen3-8B y contiene errores gramaticales y de vocabulario; el adaptador aprendió a responder en albanes, no a escribirlo mejor. Los prompts de prueba en albanes son traducciones automáticas.
- El recorte del razonamiento fue probablemente demasiado agresivo: data science es el área más penalizada (42/80 frente a 52/80 de Qwen3 con thinking completo).
- No supera al modelo base ni a un recorte manual de la longitud de pensamiento; el autor recomienda explícitamente Qwen3-8B con límite de thinking si solo importa la precisión por token.
- Evaluación pequeña: 160 tareas de la misma fuente que el entrenamiento (sin solapamiento) y una sola respuesta muestreada por tarea; sin benchmarks públicos.
- Alcance estrecho: funciones Python autocontenidas; el código generado puede ser incorrecto y debe probarse antes de usarlo.
- El adaptador solo se entrenó y evaluó con `enable_thinking=True`; usarlo con el razonamiento desactivado queda fuera de su régimen de entrenamiento y no está validado.
- Riesgo de alucinación no cuantificado en la model card; el modelo base Qwen3-8B conserva sus sesgos conocidos y no se documenta mitigación específica.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones documentadas para uso comercial; las tareas de entrenamiento proceden de nvidia/OpenCodeInstruct bajo CC BY 4.0 y requieren atribución.
- Es una release experimental (v0.5) de un autor individual; no hay garantía de mantenimiento ni de futuras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsjakup/JADE-Mind-8B-v0.5-experimental
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
