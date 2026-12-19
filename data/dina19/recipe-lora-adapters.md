# Dina19/recipe-lora-adapters

## Resumen

`Dina19/recipe-lora-adapters` es un repositorio de adaptadores LoRA (PEFT) entrenados sobre Llama 3.2 3B para la generacion de recetas de cocina. Lo publica el usuario Dina19 y contiene cinco adaptadores independientes, cada uno en su propia subcarpeta, que suman unos 138 MB en total (0,1 GB de repositorio). No es un modelo completo: son pesos delta que deben cargarse sobre el modelo base con el que se entrenaron.

Cuatro adaptadores usan `unsloth/Llama-3.2-3B-Instruct` y uno usa el modelo no-instruct `unsloth/Llama-3.2-3B`. Todos apuntan a las proyecciones `q_proj` y `v_proj`, con dropout 0 y sin bias. El entrenamiento se realizo sobre un subconjunto de 1.000 recetas del dataset RecipeNLG, con el objetivo de que el modelo genere recetas estructuradas (titulo, ingredientes y pasos) en lugar de respuestas largas y divagantes.

Su relevancia es practica y metodologica: el autor publica una ablacion de rango (r = 8, 16 y 32) con evaluacion ROUGE y BLEU sobre 50 prompts de test, y concluye que r = 8 ofrece la misma calidad medida que rangos mayores con un coste de almacenamiento menor. Es un ejemplo util de fine-tuning ligero con LoRA sobre un modelo de 3B, reproducible y con codigo en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.2 3B |
| Parametros totales | No disponible (adaptadores: 2.293.760 en r=8; 4.587.520 en r=16; 9.175.040 en r=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptadores PEFT) |
| Modelo base | unsloth/Llama-3.2-3B-Instruct y unsloth/Llama-3.2-3B |
| Rangos LoRA disponibles | r = 8, 16 y 32; alpha = 32; dropout = 0; modulos `q_proj`, `v_proj` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Los adaptadores aplican LoRA sobre las matrices de proyeccion de query y value de la atencion de Llama 3.2 3B. El entrenamiento se hizo sobre un subconjunto de 1.000 recetas de RecipeNLG. El repositorio incluye cinco variantes: `recipe-lora-3b-r8` (r=8, alpha=32, 600 pasos, recomendada), `recipe-lora-3b-instruct` (r=16, alpha=32, 800 pasos, adaptador principal), `recipe-lora-3b-r32` (r=32, alpha=32, 600 pasos), `recipe-lora-3b-instruct-v2-title-only` (r=16, alpha=32, 3 epocas sobre 1.600 ejemplos, mezcla de prompts con titulo+ingredientes y solo titulo) y `recipe-lora-adapter` (r=16, alpha=32, sobre el modelo no-instruct, preliminar y sin evaluar).

La innovacion tecnica destacable es la ablacion de rango con pruebas estadisticas apareadas (Wilcoxon) que muestran que no hay diferencia significativa entre r=8, r=16 y r=32 en ROUGE-L ni BLEU sobre los 50 prompts de test. El autor advierte que la comparacion no es perfectamente controlada (r=8 y r=32 con 600 pasos, r=16 con 800) y que parte de la mejora frente al modelo base proviene de la longitud y el formato: el modelo base produce respuestas unas tres veces mas largas que las recetas de referencia. No se menciona RLHF ni DPO; el ajuste es supervisado sobre el dataset de recetas.

## Capacidades

- Generacion de texto en ingles orientada a recetas de cocina (titulo, ingredientes y direcciones).
- Generacion de recetas a partir de titulo e ingredientes (prompt `Create the recipe '{title}'. Use these ingredients: {ingredients}`).
- Generacion de recetas a partir de solo el titulo, unicamente con el adaptador `recipe-lora-3b-instruct-v2-title-only` (prompt `Create a complete recipe for '{title}'. Choose suitable ingredients, include quantities, and provide clear step-by-step directions.`).
- Seguimiento de instrucciones y conversacion mediante el modelo base Instruct y su plantilla de chat.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue: solo ingles segun la metadata (`language: en`).

## Casos de uso

- Generacion de recetas a partir de una lista de ingredientes disponibles: el adaptador recibe titulo e ingredientes y devuelve una receta estructurada; es adecuado porque el fine-tuning fuerza el formato titulo/ingredientes/pasos en lugar de texto divagante.
- Planificacion de menus y recetarios: integrado en una aplicacion de cocina, el modelo puede completar fichas de receta a partir de un catalogo de ingredientes, con el adaptador r=8 por su menor coste de almacenamiento y calidad medida equivalente.
- Creacion de contenido culinario a partir de un titulo: con el adaptador `v2-title-only` se puede generar una receta completa desde una sola idea, util para blogs o generadores de contenido; el autor advierte que su evaluacion es exploratoria (20 prompts por estilo).
- Prototipado de fine-tuning con LoRA sobre modelos de 3B: el repositorio sirve como referencia reproducible con codigo, notebooks, splits del dataset e informe, y como ejemplo de ablacion de rango con metricas ROUGE y BLEU.
- Enriquecimiento de bases de datos de recetas: generar variantes o descripciones estructuradas para recetas existentes que solo tienen titulo e ingredientes en bruto.
- Experimentos academicos de evaluacion de adaptadores PEFT: comparar r=8, 16 y 32 con pruebas estadisticas apareadas sobre un conjunto fijo de 50 prompts, con decodificacion greedy y maximo de 768 tokens nuevos.

## Benchmarks y rendimiento

Ablacion de rango sobre 50 prompts de test, comparada con el modelo base Instruct sin adaptador. Decodificacion greedy, maximo 768 tokens nuevos.

| Modelo | ROUGE-1 | ROUGE-2 | ROUGE-L | BLEU | Palabras medias | Parametros entrenables |
|---|---|---|---|---|---|---|
| Base (sin adaptador) | 0.3455 | 0.1922 | 0.2800 | 0.1298 | 342.2 | 0 |
| r = 8 (`recipe-lora-3b-r8`) | 0.7025 | 0.5474 | 0.6338 | 0.5373 | 86.4 | 2.293.760 |
| r = 16 (`recipe-lora-3b-instruct`) | 0.7071 | 0.5470 | 0.6352 | 0.5392 | 87.1 | 4.587.520 |
| r = 32 (`recipe-lora-3b-r32`) | 0.7021 | 0.5418 | 0.6288 | 0.5382 | 94.6 | 9.175.040 |

Pruebas de Wilcoxon apareadas frente a r = 16: ROUGE-L p = 0.87 (r=8) y p = 0.72 (r=32); BLEU p = 0.40 (r=8) y p = 0.26 (r=32). Sin diferencia significativa. En una hoja de evaluacion humana sobre los mismos 50 prompts, el adaptador `recipe-lora-3b-instruct` gano 43 comparaciones frente a 6 del modelo base y 1 empate; el numero de evaluadores no se registro.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia del modelo base Llama 3.2 3B, la carga en precision completa o cuantizada depende del backend; el repositorio no publica cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: PEFT + transformers + accelerate (`pip install peft transformers accelerate`), con `AutoPeftModelForCausalLM.from_pretrained` y `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos en la informacion disponible. La unica comparacion documentada es interna al repositorio: los adaptadores r=8, r=16 y r=32 frente al modelo base sin adaptador, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Los adaptadores solo funcionan correctamente sobre el modelo base con el que se entrenaron; cargar un adaptador Instruct sobre el modelo no-instruct (o viceversa) produce resultados incorrectos.
- La ablacion de rango no es un experimento perfectamente controlado: r=8 y r=32 se entrenaron 600 pasos y r=16 800 pasos.
- Parte de la mejora en ROUGE y BLEU frente al modelo base proviene de la longitud y el formato de la respuesta, no solo de la calidad del contenido.
- La evaluacion humana se hizo con un numero de evaluadores no registrado; no es un estudio multi-evaluador.
- El adaptador `recipe-lora-3b-instruct-v2-title-only` es exploratorio y se evaluo con solo 20 prompts por estilo.
- `recipe-lora-adapter` (modelo no-instruct) es preliminar, no esta evaluado y no forma parte de los resultados.
- El modelo solo esta entrenado y etiquetado para ingles; no hay evidencia de comportamiento en castellano.
- Riesgo de alucinacion en ingredientes, cantidades y pasos no verificados; no se documentan mecanismos de mitigacion.
- Licencia `llama3.2`: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.2, que deben revisarse antes de desplegar en produccion.
- No se documentan sesgos conocidos en la informacion proporcionada.
- La longitud de contexto no esta indicada en el repositorio; debe consultarse la del modelo base Llama 3.2 3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dina19/recipe-lora-adapters
- Codigo, notebooks, splits del dataset e informe del proyecto: https://github.com/SoumayaMAMI/Fine-tuning-llama-3-LoRa-
- Modelo base Instruct: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Modelo base no-instruct: https://huggingface.co/unsloth/Llama-3.2-3B
