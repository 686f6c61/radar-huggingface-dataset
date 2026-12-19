# abhinayangadi01/debug-buddy-4b

## Resumen

Debug Buddy 4B es un adaptador LoRA de 4B de parámetros construido sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por abhinayangadi01 para el Adaptive Intelligence Challenge 2026 (Adaption × HackCulture). Su propósito es asistir a estudiantes indios de secundaria (grados 6 a 12) en el diagnóstico de fallos en proyectos de electrónica con Arduino, ESP32 y NodeMCU, respondiendo en inglés e hindi con un formato fijo de diagnóstico: causa más probable, comprobaciones en banco, solución y explicación.

El modelo se distribuye como adaptador PEFT (no como pesos completos) con licencia Apache-2.0, y está diseñado para ejecutarse en hardware modesto (GPU de 12 GB o menos). El propio autor reporta que, en la evaluación head-to-head de AutoScientist, el modelo adaptado queda en paridad con el base (49 frente a 52) sin superarlo, atribuyendo el resultado a la calidad de los datos de entrenamiento generados sintéticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (modelo base multimodal) |
| Parametros totales | 4B (heredados del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estándar de Qwen3.5) |
| Idiomas soportados | Inglés (en), hindi (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3.5-4B, un transformer multimodal de 4B de parámetros. El entrenamiento se realizó mediante supervised fine-tuning (SFT) con formato de chat y pérdida calculada solo sobre las completaciones (`train_on_inputs: false`). La receta final seleccionada por AutoScientist fue: rango LoRA 16, alpha 32, dropout 0, 3 épocas, learning rate 1e-4, schedule coseno (ratio mínimo 0.1), warmup 0.1, weight decay 0.01 y gradient clipping 1.0. Los módulos objetivo fueron q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj.

El pipeline de datos partió de 105 pares pregunta-respuesta escritos a mano (90 en inglés, 15 en hindi) sobre 10 categorías de problemas reales de laboratorio. Tras deduplicación, reformulación y mitigación de alucinaciones, se expandió a 4.096 filas (3.000 ejemplos similares, 700 de dominios relacionados y 300 de balance general). El autor reporta que el 97% de las filas de entrenamiento fueron generadas a partir de 105 semillas, con una caída relativa de calidad del 8,6% tras la expansión y un aumento de la longitud media de respuesta de 116 a 262 palabras (por encima del rango objetivo de 80-180). El entrenamiento se ejecutó en 1x NVIDIA H100 80GB mediante la plataforma Adaption AutoScientist (Tiny AutoScientist).

## Capacidades

- Generación de texto conversacional en inglés e hindi con formato estructurado de diagnóstico (causa probable, comprobaciones, solución, explicación).
- Diagnóstico de fallos en proyectos de electrónica: alimentación y conexiones, errores de carga de firmware, errores de compilación, cableado, sensores, motores y actuadores, lógica de código, IoT con ESP32, seguridad y conceptos teóricos.
- Reglas de seguridad integradas en los datos de entrenamiento (5 reglas fijas definidas en el Blueprint).
- Soporte de modo thinking desactivable mediante el parámetro `enable_thinking=False` en la plantilla de chat de Qwen3.5.
- Capacidad multimodal heredada del modelo base Qwen3.5 (la model card indica que Qwen3.5 es multimodal y sugiere `AutoModelForImageTextToText` si `AutoModelForCausalLM` falla).
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso para agentes.

## Casos de uso

- Diagnóstico guiado en aulas de electrónica: un estudiante describe el fallo de su montaje (por ejemplo, "el ESP32 se reinicia con Brownout detector was triggered") y el modelo devuelve una secuencia de comprobaciones de banco y la corrección, replicando el formato de un profesor de laboratorio.
- Tutoría bilingüe inglés-hindi: estudiantes de secundaria india pueden plantear el problema en hindi y recibir la explicación en su idioma, reduciendo la barrera lingüística en aulas con 30-40 alumnos.
- Primer filtro en laboratorios de tinkering: el modelo descarta causas triviales (cable USB solo de carga, pin flotante, uso de ADC2 con WiFi) antes de escalar la consulta al docente.
- Soporte en proyectos de ciencia y ferias escolares: ayuda a depurar prototipos de robótica e IoT con Arduino y NodeMCU en fases previas a la presentación.
- Formación de docentes no especialistas: el profesor puede consultar el modelo para entender la causa raíz de un fallo y explicarla después al alumno con el formato estructurado.
- Despliegue en hardware de bajo coste: al ser un adaptador LoRA sobre un base de 4B, puede ejecutarse en una GPU de 12 GB o menos, lo que permite instalarlo en equipos de laboratorio escolar o en estaciones locales sin depender de la nube.
- Generación de material de refuerzo: a partir de las categorías de fallos, el modelo puede producir explicaciones conceptuales sobre alimentación, sensores o lógica de código para complementar la práctica de banco.

## Benchmarks y rendimiento

| Metrica | Base Qwen3.5-4B | Debug Buddy 4B |
|---|---|---|
| AutoScientist head-to-head win rate (eval split) | 52 | 49 |
| Validation loss, primera a ultima evaluacion | n/a | ~0.84 → ~0.78 (aprox. 7% menor) |

El autor indica que el modelo adaptado queda en paridad con el base y no lo supera en la comparación juzgada, y que la pérdida de validación descendió de forma sostenida a lo largo de 5 evaluaciones sin sobreajuste aparente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que el modelo está pensado para ejecutarse en una GPU de 12 GB o menos; el adaptador se carga en bf16 sobre el base Qwen3.5-4B (el tamaño del repo del adaptador es de 0,1 GB, pero los pesos del base deben cargarse aparte).
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se realizó en 1x NVIDIA H100 80GB, pero la inferencia está orientada a GPUs de 12 GB o menos.
- Cabe en GPU consumer: sí, según la afirmación del autor sobre 12 GB o menos (no se detallan modelos concretos como RTX 4090 o similares).
- Opciones de despliegue: transformers + peft (con `device_map="auto"` y `torch_dtype=torch.bfloat16`), según el ejemplo de la model card. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Debug Buddy 4B (adaptador LoRA sobre Qwen3.5-4B) | 4B | No disponible | Win rate 49 en AutoScientist head-to-head | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Win rate 52 en AutoScientist head-to-head | Apache-2.0 | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (tutores de electrónica o adaptadores LoRA especializados en STEM para aulas) en la información proporcionada.

## Limitaciones y advertencias

- El propio autor reporta que el modelo adaptado no supera al base en la evaluación head-to-head (49 frente a 52), por lo que la ventaja de la especialización no está demostrada empíricamente.
- El 97% de las filas de entrenamiento fueron generadas sintéticamente a partir de 105 semillas, con una caída relativa de calidad del 8,6% tras la expansión; en una comprobación manual de 6 filas generadas, 2 fueron correctas, 1 con diagnóstico erróneo y 3 fuera de tema.
- Ejemplo de diagnóstico erróneo documentado: ante "LED does not light with a 10k ohm resistor", el modelo generado culpó a la polaridad del LED cuando la causa real es la limitación de corriente (10k ohmios dejan unos 0,3 mA; se recomienda 220-330 ohmios).
- Las respuestas son más largas de lo previsto (media de 262 palabras frente al rango objetivo de 80-180), lo que puede penalizar la concisión en aula.
- Riesgo de alucinación en diagnósticos técnicos: el autor incluye mitigación de alucinaciones en el pipeline de datos, pero no hay evaluación cuantitativa de tasa de alucinación.
- Idiomas limitados a inglés e hindi; no se documenta soporte de otros idiomas.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen/Qwen3.5-4B y la librería peft; la model card advierte de que puede ser necesario `AutoModelForImageTextToText` si `AutoModelForCausalLM` falla, y de usar una versión reciente de transformers.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B también debe cumplir su propia licencia Apache-2.0.
- No se documentan sesgos conocidos ni evaluación de seguridad más allá de las 5 reglas de seguridad integradas en los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/abhinayangadi01/debug-buddy-4b
- Repositorio GitHub (código, datos semilla, test set y scripts de evaluación): https://github.com/AngadiAbhinay01/debug-buddy
- Kaggle: https://www.kaggle.com/models/angadiabhinay/adaption_ardu-e1aa7696-c623-4f80-8f1c-c52a6f20b96a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
