# AhmedYasserEssam/popeye-fitness-sft-v2-lora

## Resumen

POPEYE Fitness SFT v2 es un adaptador LoRA entrenado sobre el modelo base POPEYE 125M, un transformer decoder-only de pequeno tamano (125 millones de parametros) desarrollado por AhmedYasserEssam. El adaptador especializa el modelo base en la respuesta a preguntas sobre fitness y ejercicio fisico, con soporte bilingue para ingles y arabe egipcio, incluyendo casos de cambio de codigo (code-switching) entre ambos idiomas. El modelo resuelve el problema de generar respuestas tecnicas sobre rutinas de entrenamiento, ejercicios y conceptos de gimnasio en un dominio vertical concreto, partiendo de una base generica de muy bajo coste computacional.

El adaptador se entrena sobre el dataset PatrickBLB/gym_exercise_qa con 3.679 ejemplos de entrenamiento y 460 de validacion y test, aplicando LoRA de rango 16 sobre el modelo base con 3 epocas y una tasa de aprendizaje de 2e-4. La relevancia actual radica en su caracter demostrativo: muestra como un modelo de 125M de parametros puede especializarse en un dominio con recursos limitados y desplegarse en hardware muy modesto, aunque su alcance practico esta acotado por el tamano del modelo base y la ausencia de datos de benchmarks estandar.

La ficha refleja unicamente la informacion publicada en la model card y los metadatos de Hugging Face. No se dispone de informacion sobre la licencia, la composicion detallada del dataset ni resultados en benchmarks de referencia, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base POPEYE 125M) con adaptador LoRA |
| Parametros totales | 125M (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles, arabe egipcio y code-switching arabe-ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre POPEYE 125M, un transformer decoder-only de 125 millones de parametros. El ajuste fino emplea LoRA con rango 16, alpha 32 y dropout 0.05, lo que introduce un conjunto reducido de parametros entrenables sobre las proyecciones del modelo base. El entrenamiento se realizo durante 3 epocas con optimizador AdamW, scheduler coseno, tasa de aprendizaje 2e-4, batch efectivo de 32 y longitud de secuencia de 1024, con semilla 42.

El dataset de entrenamiento es PatrickBLB/gym_exercise_qa, con 3.679 ejemplos de entrenamiento y 460 de validacion y test respectivamente. Los datos cubren ingles, arabe egipcio y cambio de codigo entre ambos. No se especifica el numero total de tokens vistos ni si hubo fases de RLHF o DPO; por la naturaleza del pipeline (SFT, supervised fine-tuning) se trata de ajuste supervisado sobre pares instruccion-respuesta. La evaluacion reportada en la model card muestra una reduccion de la perdida de test del 25,64% (de 3,9681 a 2,9507) y una perplexity que baja de 52,88 a 19,12.

## Capacidades

- Generacion de texto especializada en fitness: respuestas sobre ejercicios, rutinas, tecnicas y conceptos de gimnasio.
- Soporte bilingue: ingles y arabe egipcio, incluyendo cambio de codigo entre ambos idiomas en una misma conversacion.
- Respuesta a preguntas de dominio (QA) sobre el dataset gym_exercise_qa.
- Generacion de texto autoregresiva estandar del modelo base (text-generation).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada a los dos idiomas indicados; no se declaran otros.

## Casos de uso

- Asistente de dudas sobre ejercicios en una app de fitness: el adaptador responde preguntas frecuentes sobre tecnica y ejecucion de ejercicios en ingles y arabe egipcio, con un coste de inferencia minimo al partir de un modelo de 125M.
- Chatbot de gimnasio para mercados de Oriente Medio: el soporte de arabe egipcio y code-switching permite atender a usuarios que mezclan arabe e ingles, un patron habitual en Egipto.
- Generacion de descripciones de ejercicios para catalogos: el modelo puede redactar explicaciones breves de ejercicios para fichas de producto o contenido editorial, siempre con revision humana.
- Prototipado rapido de asistentes de dominio: sirve como base para experimentar con tecnicas de adaptacion eficiente (LoRA) en dominios verticales antes de escalar a modelos mayores.
- Clasificacion y enriquecimiento de preguntas de usuarios: puede usarse para reformular o responder consultas de un corpus de QA de fitness en tareas de preprocesamiento.
- Investigacion en ajuste fino eficiente: el adaptador es un caso de referencia para estudiar el efecto de LoRA sobre modelos pequenos y bilingues, con metricas de perdida y perplexity publicadas.
- Educacion y divulgacion basica: generacion de respuestas introductorias sobre entrenamiento para contenido formativo, sujeto a supervision por la naturaleza no medica del modelo.

## Benchmarks y rendimiento

La model card solo reporta metricas de perdida y perplexity en el conjunto de test. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Base | Fine-tuned |
|---|---:|---:|
| Perdida de test | 3,9681 | 2,9507 |
| Perplexity | 52,88 | 19,12 |

Reduccion de la perdida de test: 25,64%.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 125M en precision fp16 ocupa aproximadamente 0,25 GB de pesos; el adaptador LoRA anade una cantidad marginal. En la practica, la inferencia completa cabe en menos de 1 GB de VRAM con overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen amplio. Tambien es viable en CPU para cargas de baja concurrencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), llama.cpp/Ollama si se convierte el modelo fusionado a GGUF, y vLLM o TGI para servir el modelo fusionado (merge del adaptador) en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia muy baja en GPU y throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. La siguiente tabla recoge solo los datos conocidos del modelo frente a alternativas genericas de la misma categoria, marcando como no disponible lo que no se puede verificar.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| POPEYE Fitness SFT v2 (LoRA) | 125M (base) | 1024 | no disponible | QA de fitness bilingue EN/AR |
| Modelo base POPEYE 125M | 125M | no disponible | no disponible | Generico |
| Alternativas de 125M-135M (p. ej., SmolLM-135M) | ~135M | no disponible | no disponible | Generico |

No se han publicado comparativas de rendimiento con estos u otros modelos en la informacion disponible.

## Limitaciones y advertencias

- No es un sistema de diagnostico medico: la model card indica explicitamente que su uso previsto es la investigacion y experimentacion en QA de fitness, no el diagnostico.
- Riesgo de alucinacion: al ser un modelo de 125M, la probabilidad de generar informacion incorrecta sobre ejercicios, lesiones o nutricion es alta y requiere revision humana.
- Sesgos conocidos: no documentados en la model card; el dataset de origen puede introducir sesgos de dominio y de registro linguistico.
- Limitaciones de contexto: la longitud de secuencia de entrenamiento es de 1024 tokens, lo que restringe conversaciones largas o documentos extensos.
- Limitaciones de idioma: solo se declaran ingles y arabe egipcio; el rendimiento en otros idiomas o en arabe estandar no esta verificado.
- Restricciones de licencia: la licencia no esta disponible; la model card advierte de que debe revisarse la licencia del dataset y la atribucion antes de redistribuir publicamente.
- Caveat para produccion: el modelo base es de 125M, por lo que su calidad en razonamiento complejo y seguimiento de instrucciones es limitada; no se recomienda para produccion sin evaluacion adicional.
- Dependencia de `trust_remote_code=True` en la carga del modelo base, lo que implica ejecutar codigo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedYasserEssam/popeye-fitness-sft-v2-lora
- Modelo base: https://huggingface.co/AhmedYasserEssam/popeye-125m-release
- Dataset de entrenamiento: https://huggingface.co/datasets/PatrickBLB/gym_exercise_qa
