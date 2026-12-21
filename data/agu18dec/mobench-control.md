# agu18dec/mobench-control

## Resumen

`agu18dec/mobench-control` es un adaptador PEFT (LoRA) publicado por el usuario agu18dec sobre el modelo base `allenai/Olmo-3-7B-Instruct` de AI2. Por sus etiquetas (`model-organism`, `interpretability`, `mobench`, `control`), se trata de un "model organism" de control: un checkpoint deliberadamente modificado o condicionado para servir como referencia en experimentos de interpretabilidad y evaluación de comportamiento, no como un modelo de propósito general.

El repositorio tiene un tamaño de 16,0 GB, lo que sugiere que incluye pesos completos o adaptadores en precisión alta junto con el material del modelo base, aunque la librería declarada es `peft` y el formato es `safetensors`. El modelo está restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.

Su relevancia es metodológica: los model organisms permiten estudiar cómo detectar, medir y controlar comportamientos específicos en modelos de lenguaje, y este checkpoint actúa como condición de control dentro del benchmark MoBench. No hay información pública sobre pipeline, descargas ni validación externa (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de allenai/Olmo-3-7B-Instruct) con adaptador PEFT/LoRA |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT entrenado sobre `allenai/Olmo-3-7B-Instruct`, un transformer decoder-only de 7.000 millones de parametros de la familia OLMo 3 de Allen Institute for AI. Al ser un adaptador, la arquitectura efectiva en inferencia es la del modelo base con las matrices LoRA fusionadas o cargadas en paralelo.

No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. Las etiquetas `model-organism` y `mobench-control` indican que el adaptador fue entrenado o seleccionado para inducir un comportamiento controlado y medible en el contexto del benchmark MoBench, orientado a interpretabilidad. No hay innovaciones tecnicas documentadas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base OLMo-3-7B-Instruct.
- Razonamiento y respuesta a instrucciones: el modelo base es una variante Instruct, por lo que conserva capacidad de seguir instrucciones.
- Capacidad de actuar como condicion de control en experimentos de interpretabilidad: su proposito principal es servir de referencia frente a otras variantes del benchmark MoBench.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como condicion de control en experimentos que comparan comportamientos inducidos frente a un modelo base no modificado, permitiendo aislar el efecto del adaptador.
- Evaluacion de benchmarks de control: emplear el checkpoint como referencia negativa o neutra en MoBench para validar que las metricas de deteccion de comportamiento no producen falsos positivos.
- Estudio de model organisms: analizar como un adaptador LoRA de bajo rango puede alterar el comportamiento de un modelo de 7B sin cambiar su arquitectura, como caso de estudio de riesgo y control.
- Reproducibilidad de experimentos: servir como punto de partida fijo para replicar resultados de interpretabilidad sobre la familia OLMo 3.
- Analisis de seguridad y alineamiento: comparar las respuestas del adaptador con las del modelo base para medir deriva de comportamiento en tareas de instruccion.
- Docencia y formacion: ilustrar en cursos de IA el concepto de model organism y el uso de PEFT para inducir comportamientos controlados en modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B requiere aproximadamente 14-16 GB en FP16/BF16; con cuantizacion a 8 bits, unos 8-9 GB; a 4 bits, unos 5-6 GB. El adaptador anade una sobrecarga minima.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4080 o superiores para cuantizacion 4-8 bits.
- Cabe en GPU de consumo: si, en RTX 3090, 4080, 4090 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama y carga directa con la libreria `peft` de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| agu18dec/mobench-control | 7B (base) + adaptador | no disponible | Apache 2.0 | Gated en HF |
| allenai/Olmo-3-7B-Instruct | 7B | no disponible | Apache 2.0 | Publico en HF |
| Model organisms de interpretabilidad (p. ej. variantes de control sobre Llama/Mistral) | 7B-8B | variable | variable | variable |

La comparativa directa con otros model organisms no esta disponible en la informacion proporcionada. El referente natural es el modelo base `allenai/Olmo-3-7B-Instruct`, del que este adaptador hereda todas las capacidades y sobre el que se mide la diferencia de comportamiento.

## Limitaciones y advertencias

- Es un model organism de control: no esta pensado para uso en produccion ni para tareas generales de usuario final.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatica en pipelines.
- Solo ingles: el tag de idioma indica soporte exclusivo de ingles.
- Riesgo de alucinacion: heredado del modelo base; no hay evaluaciones publicadas para este adaptador.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base OLMo 3.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated y la naturaleza experimental del checkpoint desaconsejan su uso en produccion.
- Sin validacion externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de calidad ni de reproducibilidad.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/agu18dec/mobench-control
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Repositorio OLMo de AI2: no disponible en la informacion proporcionada
- Paper o blog de MoBench: no disponible en la informacion proporcionada
