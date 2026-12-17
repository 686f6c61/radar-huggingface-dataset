# Maryam033/qwen2.5-0.5b-dpo-lab10

## Resumen

`Maryam033/qwen2.5-0.5b-dpo-lab10` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen2.5-0.5B` mediante DPO (Direct Preference Optimization) con adaptadores LoRA, desarrollado por el usuario Maryam033 como parte de un ejercicio academico denominado "Lab 10". El modelo parte de la arquitectura Qwen2.5-0.5B, un transformer denso de 0,5 mil millones de parametros con 32.768 tokens de contexto en su version original, y anade una capa de alineacion por preferencias sobre el dataset `trl-lib/ultrafeedback_binarized`.

El objetivo del proyecto es comparar el efecto de dos valores del hiperparametro beta (0,1 y 0,5) en el proceso de DPO, evaluando cual produce mejores respuestas en terminos de utilidad, relevancia, claridad y seguimiento de instrucciones. Se trata de un experimento de investigacion reproductible, no de un modelo listo para produccion: el repositorio ocupa 0,0 GB, no tiene descargas ni likes, y la model card contiene enlaces con marcadores de posicion sin sustituir.

Su relevancia radica en que documenta un flujo completo de alineacion con DPO sobre un modelo pequeno (0,5B), un caso de uso cada vez mas frecuente para investigacion de bajo coste y despliegue en hardware modesto. No obstante, la informacion disponible es limitada: no se publican resultados numericos de benchmarks, la licencia no esta declarada y el tamano del repositorio sugiere que los pesos pueden no estar subidos o estan en formato minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-0.5B) |
| Parametros totales | 0,5 mil millones (modelo base); adaptadores LoRA r=8, alpha=16 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Metodo de alineacion | DPO con LoRA (r=8, alpha=16, dropout=0,05) |
| Dataset de entrenamiento | `trl-lib/ultrafeedback_binarized` (1.000 train / 50 eval) |
| Hiperparametros | LR 5e-6, 100 pasos, batch size 1, grad accumulation 4, fp16, beta 0,1 y 0,5 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso Qwen2.5-0.5B, con atencion estandar y proyecciones MLP. Sobre esa base se aplica DPO (Direct Preference Optimization), una tecnica de alineacion que optimiza directamente la politica del modelo frente a pares de respuestas preferidas y rechazadas, sin necesidad de un modelo de recompensa separado ni de RLHF clasico. El entrenamiento usa adaptadores LoRA de rango 8 y alpha 16 con dropout 0,05, aplicados a todas las proyecciones de atencion y MLP.

El dataset empleado es `trl-lib/ultrafeedback_binarized`, con 1.000 ejemplos de entrenamiento y 50 de evaluacion. Se realizaron dos experimentos variando el parametro beta (0,1 y 0,5), que controla la fuerza de la regularizacion KL frente al modelo de referencia: valores menores permiten mayor desviacion del modelo base, mientras que valores mayores mantienen las respuestas mas cercanas a la distribucion original. El entrenamiento se ejecuto durante 100 pasos con learning rate 5e-6, batch size 1, acumulacion de gradiente 4 y precision fp16. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles y otros idiomas, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento basico y respuesta a instrucciones, mejorados mediante la alineacion DPO.
- Redaccion profesional y resumen, segun los prompts de evaluacion documentados (explicacion, consejo, resumen, escritura profesional, razonamiento).
- Seguimiento de instrucciones, evaluado explicitamente en la model card junto con utilidad, relevancia y claridad.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de tecnicas de alineacion: el modelo sirve como caso de estudio para medir el impacto de distintos valores de beta en DPO sobre un modelo pequeno, usando los CSV de resultados del dataset asociado.
- Prototipado de asistentes conversacionales en hardware modesto: con 0,5B de parametros, el modelo puede ejecutarse en CPU o en GPUs de gama baja para experimentar con respuestas alineadas por preferencias antes de escalar a modelos mayores.
- Generacion de respuestas de estilo profesional: la evaluacion incluye prompts de escritura profesional, por lo que el modelo puede emplearse en tareas de redaccion de correos o documentos breves en entornos de prueba.
- Resumen de textos cortos: uno de los tipos de prompt evaluados es el resumen, adecuado para tareas de condensacion de parrafos en pipelines de bajo coste.
- Investigacion educativa en RLHF/DPO: el repositorio documenta hiperparametros, dataset y metodologia, lo que lo convierte en una referencia reproducible para cursos y laboratorios de alineacion.
- Base para fine-tuning posterior: al ser un checkpoint derivado de Qwen2.5-0.5B con adaptadores LoRA, puede servir como punto de partida para experimentos adicionales de ajuste con otros datasets de preferencias.
- Despliegue en demos de Gradio: la model card incluye un `app.py` con demo Gradio, pensado para mostrar el modelo en Hugging Face Spaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona una evaluacion cualitativa con 6 prompts (explicacion, consejo, resumen, escritura profesional y razonamiento) puntuada de 1 a 5 en utilidad, relevancia, claridad y seguimiento de instrucciones, pero los resultados numericos no se incluyen en la informacion proporcionada; se remiten a un repositorio de dataset con CSVs cuyo enlace contiene marcadores de posicion sin sustituir.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 0,5B en fp16 se estiman aproximadamente 1-1,5 GB de pesos, y en cuantizacion de 4 bits alrededor de 0,3-0,5 GB, aunque estos calculos no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, por el tamano de 0,5B, aunque no hay datos oficiales de despliegue.
- Opciones de despliegue: no documentadas; la model card solo incluye una demo Gradio (`app.py`). Teoricamente compatible con vLLM, llama.cpp, Ollama o TGI, pero no hay confirmacion en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maryam033/qwen2.5-0.5b-dpo-lab10 | 0,5B | No disponible | DPO + LoRA | No disponible | Repositorio HF sin descargas |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens | Sin DPO | Apache 2.0 (segun el modelo base) | Ampliamente disponible |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | SFT + RLHF | Apache 2.0 (segun el modelo base) | Ampliamente disponible |
| SmolLM2-360M-Instruct | 0,36B | No disponible | SFT + DPO | Apache 2.0 | Ampliamente disponible |

La comparativa se basa en el modelo base declarado en la model card; los datos de licencia y contexto de los modelos alternativos provienen de conocimiento general y no de la informacion proporcionada en esta busqueda.

## Limitaciones y advertencias

- El proyecto es un experimento academico ("Lab 10") con solo 100 pasos de entrenamiento y 1.000 ejemplos; no esta pensado para uso en produccion.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial.
- El tamano del repositorio es 0,0 GB, lo que sugiere que los pesos pueden no estar subidos correctamente o que el repositorio solo contiene archivos de configuracion.
- Los enlaces de la model card contienen marcadores de posicion (`YOUR_USERNAME`) sin sustituir, por lo que el dataset de resultados y la demo no son localizables.
- No hay informacion sobre sesgos, idiomas soportados ni evaluacion cuantitativa de alucinacion.
- Al estar basado en un modelo de 0,5B, la capacidad de razonamiento y el conocimiento factual son limitados en comparacion con modelos de mayor tamano.
- El entrenamiento en fp16 con batch size 1 y 100 pasos puede producir inestabilidad o sobreajuste al dataset de preferencias.
- No se documenta ninguna evaluacion de seguridad ni filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maryam033/qwen2.5-0.5b-dpo-lab10
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/trl-lib/ultrafeedback_binarized
- Dataset de resultados (enlace con marcador de posicion en la model card): https://huggingface.co/datasets/YOUR_USERNAME/dpo-lab10-results
- Demo Gradio (enlace con marcador de posicion en la model card): https://huggingface.co/spaces/YOUR_USERNAME/qwen-dpo-demo
