# jerogo/Qwen2.5-7B-Instruct-CAPS-Law720-Full-SFT-Epoch5

## Resumen

Qwen2.5-7B-Instruct-CAPS-Law720-Full-SFT-Epoch5 es un ajuste fino supervisado completo (full SFT) del modelo Qwen/Qwen2.5-7B-Instruct, publicado por el usuario jerogo en Hugging Face. El checkpoint ha sido entrenado con 720 ejemplos sinteticos de razonamiento juridico en ingles generados por el metodo CAPS, derivados de 90 fuentes de entrenamiento (96 ejercicios de SARA y 624 de ContractNLI), con el objetivo de mejorar la capacidad de comprension lectora y razonamiento sobre textos legales.

El modelo mantiene la arquitectura transformer densa de la familia Qwen2.5 y sus 7.615.616.512 parametros, pero se especializa en tareas de inferencia de relaciones textuales (entailment y contradiccion) sobre documentos legales. El autor reporta una mejora de 12,0 puntos porcentuales en pass@1 en el dominio de derecho (de 72,0 % a 84,0 %) respecto al modelo base, con solo 720 ejemplos de entrenamiento.

Es relevante porque demuestra que un ajuste fino muy reducido (720 ejemplos sinteticos, 276.610 tokens objetivo por epoca) puede producir ganancias notables en dominios especializados. No obstante, el propio autor advierte de que los resultados se obtuvieron sobre las mismas 100 preguntas usadas para seleccionar la epoca, por lo que no constituyen una medida de generalizacion independiente, y de que el modelo esta pensado para ejercicios de comprension lectora, no para asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; pesos BF16 publicados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct (revision a09a35458c702b33eeacc393d103063234e8bc28) y conserva su arquitectura transformer densa de 7.615.616.512 parametros. El ajuste consistio en un full supervised fine-tuning durante 5 epocas (225 pasos); el checkpoint publicado corresponde a la epoca 5. El conjunto de entrenamiento son 720 ejercicios sinteticos en ingles generados por CAPS a partir de 90 fuentes: 96 derivados de SARA y 624 derivados de ContractNLI.

El proceso de generacion combino el borrador de solucion producido por el modelo base con una revision del profesor infron/a-6.3, que corrigio y reviso las respuestas usando material de referencia mientras conservaba la redaccion valida del estudiante. Se aplico supervision solo sobre los tokens del asistente (assistant-only supervision), con 276.610 tokens objetivo por epoca, optimizador AdamW, tamano de lote 16, tasa de aprendizaje maxima de 1e-5, 12 pasos de calentamiento, decaimiento coseno y weight decay de 1e-4. No se menciona uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, heredadas de Qwen2.5-7B-Instruct.
- Razonamiento juridico aplicado a comprension lectora: inferencia (entailment) y deteccion de contradiccion entre premisas y hipotesis legales.
- Razonamiento matematico y de codigo: el autor reporta mejoras tambien en los dominios de matematicas y codigo, aunque el checkpoint publicado es el especifico de derecho.
- Capacidad de seguir plantillas de chat: debe usarse la plantilla de chat original de Qwen2.5.
- Soporte de tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada para este checkpoint.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Evaluacion automatizada de clausulas contractuales: el modelo puede recibir un fragmento de contrato y una hipotesis y determinar si existe entailment o contradiccion, lo que sirve para construir revisores preliminares de documentos legales.
- Investigacion academica en razonamiento de modelos: permite reproducir experimentos de ajuste fino con pocos ejemplos sinteticos en un dominio especializado y comparar con el modelo base.
- Generacion de ejercicios de comprension lectora juridica: el modelo puede servir como generador o evaluador de preguntas de practica para estudiantes de derecho, dado su entrenamiento sobre SARA y ContractNLI.
- Clasificacion de relaciones textuales en corpus legales: util para etiquetar pares premisa-hipotesis en conjuntos de datos de NLI juridico (entailment, contradiction).
- Linea base para pipelines de datos sinteticos: su proceso de entrenamiento (borrador del estudiante mas revision de un profesor) sirve de referencia para disenar pipelines de aumento de datos con supervision asistida.
- Prototipado de asistentes documentales en ingles: puede integrarse en demos de analisis de contratos con la plantilla de chat original, siempre que no se use como fuente de asesoramiento legal real.
- Estudio de sobreajuste en SFT de baja escala: util para analizar como 720 ejemplos afectan a las capacidades generales del modelo base.

## Benchmarks y rendimiento

| Dominio | Base (Qwen2.5-7B-Instruct) | CAPS (este modelo) | Ganancia |
|---|---:|---:|---:|
| Math | 62,8 % | 74,4 % | +11,7 pp |
| Code | 16,0 % | 22,0 % | +6,0 pp |
| Finance | 10,0 % | 35,0 % | +25,0 pp |
| Medicine | 28,0 % | 61,0 % | +33,0 pp |
| Law | 72,0 % | 84,0 % | +12,0 pp |

En el dominio de derecho, la evaluacion con una muestra por prompt fijo dio 43/50 en SARA y 41/50 en ContractNLI (84/100 combinado), frente a 72/100 del modelo original, con macro F1 de 0,8394 en entailment y contradiccion. Los prompts de evaluacion se mantuvieron fijos. Nota importante: las 100 preguntas se usaron para seleccionar la epoca (se eligio la epoca con mayor numero de aciertos, desempatando por la mas temprana), por lo que estas cifras no miden generalizacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos mas memoria para activaciones y cache KV; el repositorio ocupa 15,2 GB.
- En cuantizacion de 8 bits se estima un consumo del orden de 8 GB y en 4 bits del orden de 4-5 GB, si bien la informacion proporcionada no detalla cuantizaciones publicadas.
- GPU recomendadas: A100 (40 u 80 GB), H100, L40S o niveles equivalentes para BF16. En consumer, una RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen limitado segun la longitud de contexto; tarjetas de 16 GB requieren cuantizacion.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag en el Hub) y endpoints compatibles; no se confirma la disponibilidad de GGUF ni de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en derecho | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (base) | 7,6 B | No disponible | 72,0 % pass@1 (SARA+ContractNLI) | Apache 2.0 | Hugging Face |
| Este modelo (CAPS-Law720) | 7,6 B | No disponible | 84,0 % pass@1 (SARA+ContractNLI) | Apache 2.0 | Hugging Face |
| infron/a-6.3 (profesor usado en la revision) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos especializados en derecho de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de evaluacion se obtuvieron sobre las mismas 100 preguntas usadas para seleccionar la epoca; no constituyen una medida de generalizacion independiente.
- Las justificaciones sinteticas generadas por CAPS pueden contener errores.
- El modelo esta pensado para ejercicios de comprension lectora y es inadecuado para asesoramiento legal.
- La evaluacion se limito a entailment y contradiccion; puede degradarse en otras tareas legales.
- Solo soporta ingles segun los metadatos, y hay que usar la plantilla de chat original de Qwen2.5.
- Licencia Apache 2.0, permite uso comercial, pero la especializacion es de investigacion y no se garantiza fiabilidad en produccion.
- Riesgo de alucinacion propio de Qwen2.5-7B-Instruct, que puede verse amplificado en un dominio especializado con datos sinteticos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Las ganancias en dominios distintos de derecho (Finance, Medicine) se reportan en el articulo de CAPS, pero el checkpoint publicado es el especifico de derecho; no se garantiza que este checkpoint reproduzca esas cifras.

## Enlaces

- Hugging Face: https://huggingface.co/jerogo/Qwen2.5-7B-Instruct-CAPS-Law720-Full-SFT-Epoch5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Profesor de revision citado: https://huggingface.co/infron/a-6.3
- Figura de rendimiento: figure_pass_at_1.png y figure_pass_at_1.pdf en el repositorio del modelo.
