# abhinayangadi01/adaption_arduino_troubleshooting_qa

## Resumen

Debug Buddy 4B es un adaptador LoRA de 4B de parámetros construido sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por abhinayangadi01 en el marco del Adaptive Intelligence Challenge 2026 (Adaption × HackCulture). Su propósito es asistir a estudiantes de secundaria en India (grados 6 a 12) en la depuración de proyectos de electrónica con Arduino, ESP32 y NodeMCU, respondiendo en inglés e hindi con un formato estructurado de diagnóstico: causa más probable, comprobaciones en banco, solución y explicación.

El adaptador se entrenó mediante SFT con LoRA sobre un conjunto de datos generado por el pipeline AutoScientist de Adaption, que expandió 105 pares semilla escritos a mano hasta 4.096 filas. El resultado es un modelo especializado en dominio, pensado para ejecutarse en hardware modesto (una GPU de 12 GB o menos), con reglas de seguridad integradas en los datos de entrenamiento.

Su relevancia radica tanto en el caso de uso (mentoría técnica en aulas con recursos limitados) como en la transparencia del informe de resultados: el autor documenta que el adaptador alcanza paridad con el modelo base en evaluación head-to-head (49 frente a 52) y que la calidad de los datos generados fue el factor limitante, no la receta de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, multimodal en el modelo base) con adaptador LoRA |
| Parametros totales | 4B (modelo base); adaptador LoRA con rango 16 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y probado en bf16) |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer multimodal de 4B de parámetros. El entrenamiento se realizó con supervisión fina (SFT) mediante LoRA en formato de chat, con pérdida calculada únicamente sobre las completaciones (train_on_inputs: false). Los módulos objetivo del adaptador son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj.

La receta final fue seleccionada por AutoScientist (Tiny AutoScientist, para modelos de menos de 10B) sobre una NVIDIA H100 80GB: rango LoRA 16, alpha 32, dropout 0, 3 épocas, tasa de aprendizaje 1e-4, schedule coseno con ratio mínimo 0.1, warmup 0.1, weight decay 0.01 y gradient clipping 1.0. El pipeline partió de una configuración propuesta (rango 64, alpha 128, LR 1e-5) y buscó configuraciones alternativas; la ganadora usó un rango menor y una tasa de aprendizaje 10 veces mayor.

Los datos de entrenamiento se construyeron en tres etapas: 105 pares semilla escritos a mano (90 en inglés, 15 en hindi) sobre 10 categorías (alimentación/conexión, errores de carga, errores de compilación, cableado, sensores, motores/actuadores, lógica de código, ESP32/IoT, seguridad y conceptos); una etapa de Adaptación de Datos (deduplicación, reformulación de prompts, mitigación de alucinaciones, voz de marca y un Blueprint con formato fijo de respuesta y 5 reglas de seguridad); y una etapa de Expansión que generó 4.096 filas (3.000 ejemplos similares, 700 de dominios relacionados y 300 de equilibrio general). El 97% de las filas de entrenamiento fueron generadas a partir de las 105 semillas.

## Capacidades

- Generación de texto conversacional en inglés e hindi orientada a diagnóstico de problemas electrónicos.
- Diagnóstico estructurado de fallos en proyectos Arduino, ESP32 y NodeMCU: causa más probable, comprobaciones en banco, solución y justificación.
- Cobertura de 10 categorías de problemas: alimentación y conexión, errores de carga, errores de compilación, cableado, sensores, motores y actuadores, lógica de código, ESP32/IoT, seguridad y conceptos teóricos.
- Reglas de seguridad integradas en los datos de entrenamiento (5 reglas definidas en el Blueprint).
- Capacidad multilingüe limitada a inglés e hindi.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.
- El modelo base Qwen3.5-4B es multimodal, pero el adaptador está entrenado para texto.

## Casos de uso

- Mentoría en aulas de tinkering labs: el modelo responde en inglés o hindi con el formato de un profesor de laboratorio, permitiendo que estudiantes de grados 6 a 12 obtengan un primer diagnóstico sin depender de un docente especialista en electrónica.
- Depuración de errores de carga en placas: ante mensajes como "Brownout detector was triggered" en ESP32, el modelo propone comprobaciones de alimentación y cableado antes de sugerir cambios de código.
- Resolución de errores de compilación en Arduino IDE: el modelo puede explicar causas probables y pasos de verificación para estudiantes que se enfrentan por primera vez a errores del compilador.
- Soporte en proyectos de exhibición científica: estudiantes que preparan proyectos de robótica o IoT pueden consultar el modelo durante la fase de pruebas para identificar fallos de sensores o actuadores.
- Formación de docentes no especialistas: profesores que gestionan 30-40 estudiantes pueden usar el modelo como referencia rápida para orientar diagnósticos en clase.
- Despliegue en hardware modesto: al ser un adaptador LoRA sobre un modelo de 4B, puede ejecutarse en una GPU de 12 GB o menos, lo que facilita su uso en entornos educativos con recursos limitados.
- Asistencia multilingüe en hindi: estudiantes que trabajan en hindi pueden recibir explicaciones técnicas en su idioma sin depender de traducciones externas.

## Benchmarks y rendimiento

| Metrica | Base Qwen3.5-4B | Debug Buddy 4B |
|---|---|---|
| AutoScientist head-to-head win rate (eval split) | 52 | 49 |
| Validation loss, primera a última evaluación | no disponible | ~0.84 → ~0.78 (aprox. 7% menor) |

El autor documenta que el adaptador alcanza paridad con el modelo base en la evaluación head-to-head de AutoScientist (49 frente a 52) y no lo supera. La pérdida de validación descendió de forma sostenida a lo largo de 5 evaluaciones sin repuntes al final, lo que indica que el modelo aprendió el formato y el dominio sin sobreajuste. La brecha entre "aprender los datos" y "no ganar la comparación" se atribuye a la calidad de los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que el modelo está pensado para ejecutarse en una GPU de 12 GB o menos.
- GPU recomendadas: NVIDIA H100 80GB fue la plataforma de entrenamiento; para inferencia se apunta a GPUs de 12 GB o menos.
- Cabe en consumer GPU: sí, según el autor, en GPUs de 12 GB o menos (no se especifican modelos concretos).
- Opciones de despliegue: no se documentan opciones específicas (vLLM, llama.cpp, Ollama, TGI); el ejemplo de uso emplea transformers, peft y accelerate con el adaptador LoRA sobre el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Debug Buddy 4B (este) | 4B (base) + LoRA r16 | no disponible | Win rate 49 vs base 52 | Apache-2.0 | Hugging Face, Kaggle, GitHub |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Win rate 52 | Apache-2.0 | Hugging Face |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría (mentoría en electrónica para educación secundaria) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no supera al modelo base en la evaluación head-to-head de AutoScientist (49 frente a 52); su valor añadido está en el formato de respuesta y la especialización de dominio, no en una mejora medible de calidad general.
- El 97% de las filas de entrenamiento fueron generadas a partir de 105 semillas; una comprobación manual de 6 filas generadas encontró 2 correctas, 1 diagnóstico erróneo y 3 fuera de tema. Ejemplo de diagnóstico erróneo: para "LED que no se ilumina con resistencia de 10k ohmios", la respuesta generada culpó a la polaridad del LED cuando la causa real es la limitación de corriente (usar 220-330 ohmios).
- Las respuestas generadas son más largas de lo previsto: la completación media creció de 116 a 262 palabras, por encima del rango de 80 a 180 palabras que pedía el Blueprint.
- La calidad de los datos tras la adaptación y expansión cayó un 8,6% en términos relativos según Adaption, con un crecimiento de volumen de 39×.
- Riesgo de alucinación en diagnósticos técnicos: el modelo puede proponer causas incorrectas, como el ejemplo documentado de la resistencia de 10k ohmios.
- Cobertura lingüística limitada a inglés e hindi; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El adaptador se entrenó y probó en bf16; no se documentan cuantizaciones validadas.
- El modelo está orientado a un dominio muy específico (electrónica educativa) y su rendimiento fuera de ese dominio no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/abhinayangadi01/adaption_arduino_troubleshooting_qa
- GitHub (código, datos semilla, test set y scripts de evaluación): https://github.com/AngadiAbhinay01/debug-buddy
- Kaggle: https://www.kaggle.com/models/angadiabhinay/adaption_ardu-e1aa7696-c623-4f80-8f1c-c52a6f20b96a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
