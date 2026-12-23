# glm26/lora-soporte

## Resumen

`glm26/lora-soporte` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-0.6B para una tarea muy concreta: clasificar incidencias de soporte en español y devolver una respuesta breve en formato JSON con categoría, prioridad y texto de respuesta. Lo publica el usuario `glm26` en Hugging Face bajo licencia Apache 2.0, con librería PEFT y pesos en safetensors.

El adaptador se ha entrenado con SFT (supervised fine-tuning) mediante TRL y PEFT sobre un conjunto sintético de 240 ejemplos de entrenamiento, 30 de validación y 30 de test. La propuesta es relevante porque demuestra cómo un modelo de 0,6B parámetros, ajustado con LoRA de rango 8 en menos de 12 minutos sobre un Mac con MPS, puede pasar de un 10 % de acierto conjunto (categoría y prioridad) a un 86,67 % en la misma muestra de test.

No es un modelo de propósito general: es un adaptador de tarea para un flujo de triaje de tickets. Su interés práctico está en servir como plantilla reproducible de fine-tuning ligero en español y como ejemplo de evaluación honesta frente a few-shot y frente al modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-0.6B) |
| Parametros totales | No disponible (adaptador LoRA con rango 8 y alpha 16; el base tiene 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; longitud máxima de entrenamiento configurada: 768 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (datos de entrenamiento en español); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6B parámetros. El ajuste se realizó con LoRA mediante TRL y PEFT: rango 8, alpha 16, dropout 0,05, tasa de aprendizaje 0,0002 con optimizador AdamW, batch 2 con acumulación de gradientes de 4, 2 épocas, longitud máxima de 768 tokens y semilla 42. El entrenamiento se ejecutó en un dispositivo MPS (macOS) y duró aproximadamente 11 minutos y 28 segundos.

Los datos son incidencias ficticias de soporte en español, divididas en 240 ejemplos de entrenamiento, 30 de validación y 30 de test. Los cuatro ejemplos del prompt few-shot empleado en la comparación proceden del conjunto de entrenamiento, y el test se reservó para la evaluación final. Las evaluaciones se hicieron con `enable_thinking=False`, es decir, desactivando el modo de razonamiento extendido de Qwen3.

## Capacidades

- Clasificación de incidencias de soporte en categorías predefinidas.
- Asignación de prioridad a cada incidencia.
- Generación de una respuesta breve en español dentro del mismo JSON.
- Salida estructurada en JSON con esquema validable.
- Generación de texto en español como capacidad heredada del modelo base.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso específico para el adaptador.
- No se documentan capacidades de visión, audio ni multimodalidad.
- El modelo base Qwen3-0.6B soporta modo thinking, pero la evaluación del adaptador se realizó con `enable_thinking=False`.

## Casos de uso

- Triaje automático de tickets de soporte: el adaptador recibe el texto de la incidencia y devuelve un JSON con categoría y prioridad, lo que permite enrutar el ticket a la cola adecuada sin intervención humana. En la muestra de test acierta ambas etiquetas en 26 de 30 casos.
- Clasificación por prioridad en mesas de ayuda: la métrica de prioridad correcta alcanza el 96,67 %, lo que lo hace útil como primer filtro para separar incidencias urgentes del resto antes de que las revise un agente humano.
- Generación de borradores de respuesta: el campo de respuesta del JSON puede usarse como borrador inicial que un agente revisa y edita, reduciendo el tiempo de primera respuesta en consultas repetitivas.
- Prototipado rápido de pipelines de NLP en español: al ser un adaptador LoRA de rango 8 sobre un modelo de 0,6B, se puede cargar con Transformers y PEFT en portátiles y servir como base para experimentar con nuevos esquemas JSON o nuevas categorías.
- Integración en backends ligeros: el tamaño reducido del modelo base permite desplegarlo en CPU o en GPU de consumo para preclasificar incidencias antes de pasarlas a un modelo mayor, actuando como router de bajo coste.
- Evaluación comparativa de estrategias de ajuste: sirve como referencia reproducible para comparar few-shot frente a LoRA en una tarea concreta, con métricas de JSON válido, esquema válido, categoría y prioridad ya publicadas.
- Formación y documentación interna: el repositorio y su ficha describen configuración, datos y resultados de forma detallada, por lo que puede usarse como ejemplo didáctico de fine-tuning con TRL y PEFT en español.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los mismos 30 casos de test, con `enable_thinking=False` y sin reparar respuestas:

| Métrica | Base | Few-shot | LoRA |
|---|---:|---:|---:|
| JSON válido | 100 % | 100 % | 100 % |
| Esquema válido | 96,67 % | 90 % | 100 % |
| Categoría correcta | 46,67 % | 50 % | 86,67 % |
| Prioridad correcta | 23,33 % | 63,33 % | 96,67 % |
| Ambas correctas | 10 % | 33,33 % | 86,67 % |

El adaptador acierta categoría y prioridad simultáneamente en 26 de 30 casos, frente a 10 de 30 con few-shot y 3 de 30 con el modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 0,6B parámetros más un adaptador LoRA de rango 8, la huella es reducida y cabe con holgura en GPU de consumo.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en MPS (macOS), lo que indica que el flujo completo es viable en hardware de consumo.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base (0,6B) y el tamaño del adaptador.
- Opciones de despliegue: Transformers con PEFT para cargar el adaptador sobre el modelo base; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 0,0 GB según la ficha de Hugging Face, coherente con un adaptador LoRA pequeño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glm26/lora-soporte (LoRA sobre Qwen3-0.6B) | Base 0,6B + adaptador rango 8 | No disponible (entrenamiento a 768 tokens) | 86,67 % ambas correctas en 30 casos de test | Apache 2.0 | Hugging Face, PEFT |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en esta ficha | 10 % ambas correctas en la misma muestra | Apache 2.0 | Hugging Face |
| Qwen3-0.6B con prompt few-shot | 0,6B | No disponible en esta ficha | 33,33 % ambas correctas en la misma muestra | Apache 2.0 | Uso directo vía prompt |

No se dispone de comparativas con otros adaptadores LoRA de soporte en español en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se basa en una muestra pequeña (30 casos de test) de incidencias sintéticas; los resultados describen esa tarea y esos datos, no el rendimiento en producción.
- El autor recomienda evaluar con casos reales representativos antes de usar el adaptador en producción.
- La utilidad del texto de respuesta generado requiere revisión adicional; las métricas publicadas cubren categoría y prioridad, no la calidad de la respuesta.
- Riesgo de alucinación en el campo de respuesta y en la clasificación cuando la incidencia se aleje de las categorías o del estilo de los datos sintéticos.
- El adaptador está orientado a español y a un esquema JSON concreto; no se documenta comportamiento en otros idiomas ni con otros esquemas.
- Los cuatro ejemplos del prompt few-shot de la comparativa proceden del conjunto de entrenamiento, lo que puede favorecer ligeramente a la línea few-shot respecto a un few-shot con ejemplos externos.
- Licencia Apache 2.0 para el adaptador y el modelo base; los datos sintéticos del curso se distribuyen bajo MIT según el repositorio de la práctica. Verificar términos antes de uso comercial.
- No se documentan sesgos específicos, pero hereda los del modelo base Qwen3-0.6B.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/glm26/lora-soporte
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
