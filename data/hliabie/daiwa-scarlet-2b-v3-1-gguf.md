# hliabie/daiwa-scarlet-2b-v3.1-gguf

## Resumen

Daiwa Scarlet 2B v3.1 es un ajuste fino de tipo persona (roleplay) del modelo `huihui-ai/Huihui-Qwen3.5-2B-abliterated`, desarrollado por el usuario de Hugging Face `hliabie`. El modelo adopta la personalidad del personaje Daiwa Scarlet de la franquicia *Umamusume: Pretty Derby* y esta entrenado para mantener conversaciones bilingues en ingles e indonesio, con enfasis en asistencia practica (estudio, productividad, cocina, vida diaria) sin abandonar el registro del personaje.

El entrenamiento se realizo con LoRA SFT (r=16, alpha=32) mediante Unsloth sobre un conjunto de 460 muestras bilingues (400 nucleo + 60 de parcheo), y se distribuye como cuantizacion GGUF Q6_K de 1,53 GB lista para `llama.cpp`. La relevancia practica reside en que permite desplegar un asistente conversacional con personalidad definida en hardware muy modesto (incluso CPU), aunque su alcance esta acotado al rol de personaje y a dos idiomas.

El modelo se apoya en una base de 2B parametros de la familia Qwen3.5, por lo que hereda la arquitectura transformer y las capacidades conversacionales del modelo original, pero con un dominio especializado muy estrecho y sin datos publicados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, ajuste LoRA SFT) |
| Parametros totales | 2B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de `llama.cpp` usa `-c 4096` |
| Tipos de cuantizacion | Q6_K (unica publicada en este repo) |
| Idiomas soportados | ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-Qwen3.5-2B-abliterated`, una variante "abliterated" (sin rechazo, con la direccion de rechazo eliminada) del Qwen3.5-2B. Sobre esa base se aplico un ajuste LoRA de 16 bits (float32 en Tesla T4) con rango 16, `lora_alpha=32` y `lora_dropout=0.05`, lo que supone un 0,49 % de parametros entrenables. El entrenamiento se realizo con Unsloth, 3 epocas (174 pasos), batch efectivo de 8, tasa de aprendizaje 1e-4, `warmup_steps=14`, `weight_decay=0.02`, programacion coseno, optimizador `adamw_8bit` y `train_on_responses_only`.

El conjunto de datos consta de 460 muestras de entrenamiento (400 nucleo + 60 de parcheo), 50 de validacion y 50 de test, con un 22,2 % de conversaciones multiturno, un 51,2 % de "action beats" (acciones entre asteriscos) y una tasa de cliches del 0,9 %. El mejor checkpoint fue el paso 125, con `train_loss=2.0485` y `eval_loss=2.3079` (frente a 2.3804 en la version v3). No se documenta el numero de tokens de entrenamiento ni si se aplico RLHF o DPO; el proceso descrito es exclusivamente SFT supervisado.

## Capacidades

- Generacion de texto conversacional en ingles e indonesio, con registro de personaje (Daiwa Scarlet).
- Asistencia practica en estudio, productividad, fitness, vida diaria y cocina, manteniendo la personalidad.
- Uso ocasional de "action beats" en italico (`*...*`) para acompanar el dialogo.
- Capacidad de admitir desconocimiento en temas tecnicos (programacion, 3D, informatica) sin inventar, segun el prompt de sistema canonico.
- Restricciones de personaje integradas: altura 163 cm, cumpleanos 13 de mayo, peso siempre no revelado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Chatbot de rol en local: con el prompt de sistema canonico y la cuantizacion Q6_K, el modelo mantiene conversaciones multiturno en ingles o indonesio en hardware de consumo, gestionando el contexto con `-c 4096`.
- Asistente personal de estudio y productividad: el prompt instruye al modelo para dar ayuda practica en planificacion y habitos, por lo que puede usarse como coach de estudio con tono de personaje.
- Prototipado de personajes para juegos o narrativa interactiva: permite iterar dialogos y comportamiento de un personaje concreto sin coste de API.
- Evaluacion de tecnicas de ajuste LoRA/Unsloth: el repo incluye dataset, notebooks y evaluacion de 16 escenarios, lo que sirve como referencia reproducible para quien quiera replicar el pipeline.
- Generacion de respuestas en indonesio casual: util para practicar o generar texto en registro informal ("aku/kamu") en un contexto controlado.
- Base para experimentos de "abliteration" y seguridad: el modelo hereda una base sin rechazo, por lo que puede emplearse en estudios sobre comportamiento de modelos abliterated (con las advertencias correspondientes).
- Demo educativa de despliegue GGUF con `llama.cpp` y `llama-server`: el repo proporciona comandos y parametros de muestreo recomendados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de evaluacion del ajuste (`eval_loss=2.3079` en el paso 125) y una evaluacion propia de 16 escenarios (26 turnos) con 0 auto-flags, cuyo informe se incluye en el repositorio como `eval_test_v3_1_report.txt`.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 1.531,9 MB; con overhead de contexto de 4096 tokens se puede ejecutar en torno a 2-3 GB de memoria, aunque el dato exacto no esta publicado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el entrenamiento se realizo en una Tesla T4, lo que indica que el ajuste es viable en GPUs de gama media.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien es viable en CPU con `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`) es el soporte principal; al ser GGUF, es compatible con Ollama y otros runners basados en llama.cpp. No se documenta soporte para vLLM o TGI.
- Latencia y throughput: no disponibles. Los parametros de muestreo recomendados son `--temp 0.65 --top-p 0.95 --top-k 20 --min-p 0.0 --repeat-penalty 1.0 --reasoning-budget 0`, con `--presence-penalty 1.0` opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daiwa Scarlet 2B v3.1 (este) | 2B | no disponible (ejemplo con 4096) | Roleplay bilingue en/id | Apache 2.0 | GGUF en HF |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated | 2B | no disponible | Base general sin rechazo | Apache 2.0 (segun base) | HF |
| hliabie/daiwa-scarlet-2b-gguf (v2) | 2B | no disponible | Version legacy Q4_0 del mismo personaje | Apache 2.0 | GGUF en HF |
| Qwen3.5-2B (base original) | 2B | no disponible | Modelo general multilingue | Apache 2.0 | HF |

La comparativa se limita a la familia Qwen3.5-2B y a la version previa del mismo personaje; no se dispone de datos de rendimiento para comparar con alternativas de roleplay de otros autores.

## Limitaciones y advertencias

- Sesgos de personaje: el modelo esta disenado para encarnar a Daiwa Scarlet, por lo que no es adecuado como asistente generalista ni para tareas fuera del rol.
- Alucinacion: al ser un modelo de 2B, la model card reconoce deslizamientos ocasionales en hechos no relacionados con la persona y frases rigidas en indonesio; el prompt de sistema pide admitir desconocimiento en temas tecnicos.
- Frecuencia de "action beats": el 84,6 % de las respuestas en la evaluacion incluyen acciones en italico, lo que puede resultar excesivo en contextos formales.
- Contexto e idiomas: solo se declaran ingles e indonesio; no hay garantia de calidad en castellano ni en otros idiomas. La longitud de contexto no esta documentada.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo es un fan-made no afiliado ni respaldado por Cygames; el uso de la marca y del personaje puede estar sujeto a restricciones adicionales de propiedad intelectual.
- Base "abliterated": al partir de un modelo sin rechazo, puede producir contenido sensible o inapropiado sin filtros; se recomienda moderacion en produccion.
- Recuento de parametros sin verificar: el tamano de 2B proviene del nombre del modelo, no de un recuento oficial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento general frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/hliabie/daiwa-scarlet-2b-v3.1-gguf
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- GitHub (datasets, notebooks, evals y launchers): https://github.com/hlibi17/daiwa-scarlet-2b-gguf
- Version legacy v2 (Q4_0): https://huggingface.co/hliabie/daiwa-scarlet-2b-gguf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
