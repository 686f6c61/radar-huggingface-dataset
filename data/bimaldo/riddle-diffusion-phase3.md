# Bimaldo/riddle-diffusion-phase3

## Resumen

Diffusion-LM Riddle Solver (Phase 3 Reconstructed) es un modelo experimental de generacion de texto basado en difusion continua de embeddings, desarrollado por Shkumbin Sherifi (usuario Bimaldo en Hugging Face). Sigue el enfoque Diffusion-LM de Li et al. (2022): un Transformer encoder/decoder que toma un acertijo como contexto y desruidiza iterativamente ruido gaussiano hasta obtener los embeddings de la palabra respuesta. Resuelve una tarea muy acotada, la resolucion de acertijos sinteticos en ingles, y lo hace con un modelo de apenas 8 millones de parametros.

Su relevancia es fundamentalmente diagnostica y de investigacion: sirve como banco de pruebas reproducible para estudiar el escalado de modelos de difusion para texto, comparar formulaciones continuas frente a discretas y medir el efecto de tecnicas como LoRA frente a entrenamiento completo. El autor lo declara explicitamente como no apto para produccion. El checkpoint ocupa 0,1 GB, se distribuye en safetensors bajo licencia MIT y esta entrenado sobre 232 acertijos sinteticos depurados del dataset publico de riddles de Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder/decoder con difusion continua de embeddings (Diffusion-LM) |
| Parametros totales | 8.024.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (respuesta de longitud fija de 4 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (acompanado de config.json y vocab.json) |

Parametros adicionales de arquitectura: T = 200 pasos de difusion, d_model = 256, 4 capas, d_ff = 1024, 4 cabezas de atencion, programacion de ruido sqrt power-law, longitud de respuesta fija de 4 tokens.

## Arquitectura y entrenamiento

El modelo implementa difusion continua sobre embeddings de palabras: parte de ruido gaussiano y aplica un proceso inverso aprendido para denoisar hasta obtener los embeddings de la respuesta, con un Transformer encoder/decoder como red de denoising. La difusion se ejecuta en 200 pasos con una programacion de ruido de tipo sqrt power-law, y la salida se restringe a respuestas de 4 tokens mediante clamping euclideo en el espacio de embeddings. El vocabulario se guarda por separado en vocab.json.

El entrenamiento se realizo sobre 232 ejemplos de entrenamiento tras deduplicacion, extraidos del dataset "Riddles — A Synthetic Riddle Dataset for NLP" (CC0) de Kaggle. No se menciona uso de RLHF, DPO ni datos adicionales. El autor senala que el modelo forma parte de un estudio de escalado con configuraciones de reproduccion publicadas en su repositorio de GitHub, y que existe una comparativa con un ajuste LoRA sobre Qwen2.5-1.5B para la misma tarea.

## Capacidades

- Generacion de texto condicionada a contexto mediante difusion, no mediante decodificacion autorregresiva.
- Resolucion de acertijos sinteticos en ingles con respuestas de exactamente 4 tokens.
- Generacion con multiples muestras (K=1 y K=10 evaluados) para explorar diversidad de salidas.
- Inferencia reproducible mediante el script standalone inference.py incluido en el repositorio.
- No dispone de tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Investigacion sobre modelos de difusion para texto: el modelo permite reproducir el pipeline Diffusion-LM de Li et al. (2022) a escala pequena para estudiar el proceso de denoising, la programacion de ruido y el clamping euclideo sin coste computacional relevante.
- Estudio de escalado en tareas sinteticas: con 232 ejemplos y 8M de parametros, sirve como punto de partida para analizar como varia el exact match al aumentar datos, pasos de difusion o capacidad del Transformer.
- Comparativa de paradigmas de generacion: util para contrastar difusion continua frente a modelos autorregresivos ajustados con LoRA (como el Qwen2.5-1.5B con LoRA del mismo autor) en una tarea identica y con el mismo split de evaluacion.
- Docencia y divulgacion: ejemplo minimo y autocontenido de Diffusion-LM con codigo de inferencia incluido, adecuado para explicar difusion aplicada a texto en cursos o talleres.
- Diagnostico de metricas: permite analizar el comportamiento de exact match frente a token F1 (47,0% frente a 0,523 en held-out) y documentar como exact match penaliza respuestas semanticamente equivalentes.
- Pruebas de infraestructura de inferencia: al ocupar 0,1 GB, es util para validar pipelines de carga de safetensors, tokenizacion con vocab.json y scripts de evaluacion en entornos de desarrollo antes de pasar a modelos mayores.

## Benchmarks y rendimiento

| Split | Ejemplos | Exact match (K=1) | Token F1 |
|---|---|---|---|
| Train | 192 | 87,5% | 0,960 |
| Held-out | 66 | 47,0% | 0,523 |

El exact match en held-out es del 47,0% tanto con K=1 como con K=10 muestras. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; el repositorio completo ocupa 0,1 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU para inferencia con el script incluido.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es el script standalone inference.py del repositorio.
- Latencia y throughput estimados: no disponible. La generacion requiere 200 pasos de denoising por muestra, lo que implica un coste mayor que una decodificacion autorregresiva de 4 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bimaldo/riddle-diffusion-phase3 | 8,0M | no disponible (respuesta de 4 tokens) | Exact match 47,0% en held-out (n=66) | MIT | Hugging Face, safetensors |
| Bimaldo/qwen2.5-1.5b-riddle-lora | ~1.500M (base) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Diffusion-LM (Li et al., 2022) | no disponible | no disponible | no disponible | no disponible | Paper y codigo de referencia |

La comparativa directa mas relevante es con el ajuste LoRA sobre Qwen2.5-1.5B del mismo autor, que aborda la misma tarea con un paradigma autorregresivo y un modelo base tres ordenes de magnitud mayor. No se dispone de resultados numericos de ese modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 232 ejemplos: no generaliza de forma amplia y su rendimiento fuera del dominio de acertijos sinteticos es previsiblemente muy bajo.
- El propio autor lo declara no apto para produccion ("not a production-ready riddle solver").
- Usa difusion continua de embeddings con clamping euclideo; las formulaciones discretas pueden comportarse de forma distinta.
- La metrica exact match penaliza respuestas semanticamente equivalentes, por lo que el 47,0% puede subestimar la calidad real de las respuestas.
- Solo soporta ingles y respuestas de longitud fija de 4 tokens, lo que limita su aplicacion a tareas abiertas.
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos, pero el modelo no tiene mecanismos de control de factualidad.
- Licencia MIT: permite uso comercial, pero el modelo no es funcionalmente util para produccion.
- No se documentan integraciones con servidores de inferencia estandar, por lo que el despliegue requiere ejecutar el script del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bimaldo/riddle-diffusion-phase3
- Repositorio de codigo: https://github.com/beme08/riddle-diffusion-lm
- Estudio de escalado: https://shkumbins.dev/notes/diffusion-lm-riddles-scaling
- Comparativa con LoRA sobre Qwen2.5-1.5B: https://huggingface.co/Bimaldo/qwen2.5-1.5b-riddle-lora
- Dataset de acertijos: https://www.kaggle.com/datasets/prajwaldongre/riddles-a-synthetic-riddle-dataset-for-nlp
- Perfil del autor: https://shkumbins.dev
- GitHub del autor: https://github.com/beme08
- LinkedIn del autor: https://www.linkedin.com/in/shkumbins
