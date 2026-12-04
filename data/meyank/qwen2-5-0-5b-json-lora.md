# Meyank/qwen2.5-0.5b-json-lora

## Resumen

Meyank/qwen2.5-0.5b-json-lora es un adaptador LoRA experimental que ajusta el modelo Qwen2.5-0.5B-Instruct para generar objetos JSON planos con campos numericos, orientado a tareas de evaluacion estructurada de respuestas (scoring de correccion, fidelidad y evitacion de alucinaciones). Lo desarrolla el usuario Meyank y se publica bajo licencia Apache 2.0 en Hugging Face.

El modelo base es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros de la familia Qwen2.5 de Alibaba. El adaptador no modifica la arquitectura: se aplica mediante PEFT sobre los pesos del modelo base, por lo que su huella en disco es minima (el repositorio ocupa aproximadamente 0,0 GB).

Su relevancia es acotada pero concreta: demuestra que un modelo de 0,5B puede producir JSON valido de forma consistente (200/200 en el benchmark controlado del autor) tras un ajuste ligero con tres epocas en dos GPU T4 de Kaggle. No obstante, los propios resultados publicados muestran una capacidad de discriminacion muy limitada entre respuestas correctas e incorrectas, lo que lo situa como una prueba de concepto mas que como una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (presupuesto de entrenamiento de 1.024 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5, no verificadas aqui) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros con atencion causal estandar. El ajuste se realizo con LoRA (libreria PEFT), lo que congela los pesos base e introduce matrices de bajo rango entrenables; el autor no especifica el rango, el alpha ni los modulos objetivo del adaptador.

El entrenamiento se llevo a cabo durante tres epocas en dos GPU T4 de Kaggle, con un presupuesto de secuencia de 1.024 tokens, sobre el dataset kaushik-harsh-99/RAG-Eval-Decision-FineTuning. El autor reporta una perdida de tokens en validacion (held-out) de 0,1139 sobre 9.084 ejemplos. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un ajuste supervisado (SFT) clasico sobre datos estructurados.

## Capacidades

- Generacion de objetos JSON planos con campos numericos, el objetivo principal del ajuste.
- Evaluacion estructurada de respuestas: puntuaciones de correccion, fidelidad y evitacion de alucinaciones segun la plantilla del autor.
- Generacion de texto general heredada del modelo base Qwen2.5-0.5B-Instruct (razonamiento basico, respuesta a preguntas simples).
- Soporte de tool calling: no documentado en el adaptador; el modelo base Qwen2.5-Instruct lo soporta, pero el ajuste no lo garantiza.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste esta orientado a una unica salida JSON.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado de pipelines de evaluacion RAG: el adaptador puede integrarse como componente de scoring que devuelve JSON con campos numericos, util para validar el formato de salida antes de invertir en modelos mayores.
- Pruebas de formato estructurado en CI: sirve para verificar que un esquema JSON concreto se genera de forma valida (200/200 en el benchmark del autor) en entornos de bajo coste.
- Educacion y experimentacion con LoRA: ejemplo reproducible de ajuste de un modelo de 0,5B en hardware consumer (T4) para tareas de salida estructurada.
- Etiquetado asistido de bajo coste: generacion de puntuaciones preliminares sobre pares pregunta-respuesta que luego se revisan manualmente, dado el bajo coste computacional del modelo base.
- Filtrado de formato en pipelines de datos: descartar o marcar respuestas que no cumplan un esquema JSON antes de procesarlas con modelos mayores.
- Demostraciones de inferencia en CPU o GPU de gama baja: al partir de un modelo de 0,5B, puede ejecutarse en entornos con recursos muy limitados para pruebas de concepto.

## Benchmarks y rendimiento

El autor publica un benchmark controlado con 200 respuestas generadas para 100 pares sinteticos en diez plantillas de escenario; dentro de cada par solo cambia la respuesta candidata.

| Medida | Resultado |
|---|---:|
| Objetos JSON validos con todas las puntuaciones en rango | 200 / 200 |
| Respuesta soportada puntuada mas alto en correccion | 7 / 100 pares |
| Respuesta contradicha puntuada mas alto en correccion | 9 / 100 pares |
| Puntuaciones de correccion iguales | 84 / 100 pares |

Fidelidad y evitacion de alucinaciones presentan el mismo desglose agregado. El autor advierte que la precision y calibracion sobre el conjunto held-out completo no estan verificadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en precision FP16 requiere aproximadamente 1 GB de VRAM; en cuantizacion de 4 bits puede bajar de 0,5 GB. El adaptador LoRA anade una huella minima.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entreno en T4 de 16 GB, muy por encima de lo necesario para inferencia.
- GPU consumer: cabe en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1650) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers + peft (ruta oficial documentada), llama.cpp u Ollama fusionando el adaptador con el modelo base, y vLLM con soporte de adaptadores LoRA (no verificado para este adaptador concreto).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Meyank/qwen2.5-0.5b-json-lora | 0,5B (+ LoRA) | no disponible | JSON estructurado para scoring | Apache 2.0 |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (segun documentacion de Qwen, no verificada aqui) | Instrucciones generales | Apache 2.0 |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion de Qwen, no verificada aqui) | Instrucciones generales | Apache 2.0 |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Discriminacion limitada: en el benchmark del autor, la respuesta contradicha puntuo mas alto que la soportada en 9 de 100 pares, y en 84 de 100 los scores fueron iguales; el modelo tiende a no diferenciar la calidad de las respuestas.
- Calibracion no verificada: el propio autor indica que la precision y calibracion sobre el conjunto held-out completo no estan comprobadas.
- Benchmark reducido y sintetico: 100 pares y diez plantillas no constituyen evidencia suficiente para uso en produccion.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Contexto de entrenamiento corto: presupuesto de 1.024 tokens, lo que puede limitar la calidad en entradas largas aunque el modelo base soporte ventanas mayores.
- Riesgo de alucinacion: inherente a un modelo de 0,5B; el ajuste no lo elimina, solo estructura la salida.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la falta de validacion hace recomendable una evaluacion propia antes de desplegarlo.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meyank/qwen2.5-0.5b-json-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/kaushik-harsh-99/RAG-Eval-Decision-FineTuning
- Cuaderno de entrenamiento en Kaggle: https://www.kaggle.com/code/meyankkhatri/notebook0e27d790f4
- Resultados del benchmark (referenciado en la model card): benchmark-results.json dentro del repositorio del modelo
