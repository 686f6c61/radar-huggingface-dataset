# bytetilde/lfm3-1.7b-tune

## Resumen

bytetilde/lfm3-1.7b-tune es un ajuste fino (fine-tune) del modelo LFM3-1.7B de Liquid AI, distribuido por el usuario bytetilde. Se construye sobre el checkpoint intermedio saidutta69/LFM3-1.7B-heretic, que a su vez deriva del modelo original de Liquid AI. El objetivo declarado del ajuste es mejorar la correccion de las respuestas reduciendo el numero total de tokens consumidos por tarea, con enfasis en generacion de codigo y seguimiento de instrucciones.

El modelo conserva la arquitectura LFM3 con aproximadamente 1.728 millones de parametros (1,7B) y una ventana de contexto de 262.144 tokens heredada del modelo base. El ajuste se realizo mediante LoRA (rango 32, alpha 64) con actualizaciones fusionadas en el modelo completo, en formato FP16 safetensors dividido en dos shards. La model card reporta mejoras medibles en MBPP, IFEval y MMLU frente al modelo base, manteniendo GSM8K.

Es relevante porque demuestra que un ajuste fino con un dataset pequeno y revisado puede mejorar sustancialmente el seguimiento de instrucciones y la correccion en un modelo de 1,7B, al tiempo que reduce el consumo de tokens generados. No obstante, se trata de un experimento independiente, no de un lanzamiento oficial de Liquid AI, y sus evaluaciones se realizaron sobre muestras pequenas (32 o 64 tareas), lo que limita la robustez estadistica de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer, implementacion con codigo remoto propio) |
| Parametros totales | 1.728.801.536 (~1,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (heredada del base) |
| Tipos de cuantizacion | FP16 safetensors; GGUF disponible en repositorios derivados |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (con umbral de ingresos para uso comercial) |
| Formato de pesos | safetensors (FP16, dos shards); GGUF en repos alternativos |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de Liquid AI, implementada en el repositorio mediante ficheros de codigo remoto (`configuration_lfm3.py`, `modeling_lfm3.py`, `lfm3_conv.py`), lo que obliga a usar `trust_remote_code=True` al cargarlo. Conserva el tokenizador y la plantilla de chat nativos de LFM3, e incluye un modo de razonamiento (thinking) que puede activarse o desactivarse en la plantilla de chat. El contexto configurado es de 262.144 tokens, aunque el ajuste fino se realizo con secuencias de hasta 1.536 tokens.

El entrenamiento consistio en un ajuste supervisado (SFT) con LoRA de rango 32 y alpha 64, tasa de aprendizaje 1e-4 y acumulacion de gradientes de 8, sobre un dataset pequeno, revisado y asistido por profesor que cubre codigo, tareas de agente, STEM y asistencia general. Se selecciono el mejor checkpoint de validacion en la epoca 3, paso 27, y las actualizaciones LoRA se fusionaron en el modelo completo. Se evaluo un candidato posterior con DPO, pero no se publico. El entrenamiento se ejecuto en Colab segun la model card.

## Capacidades

- Generacion de texto conversacional y asistencia general.
- Generacion de codigo, con mejora reportada en MBPP (de 31,25% a 50,00%).
- Razonamiento matematico (GSM8K, sin cambios respecto al base: 81,25%).
- Seguimiento de instrucciones (IFEval, de 21,88% a 46,88%).
- Conocimiento general (MMLU, de 37,50% a 60,94%).
- Modo de razonamiento (thinking) activable o desactivable mediante la plantilla de chat.
- Tareas de agente segun el dataset de entrenamiento (no se detalla soporte explicito de tool calling).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de asistencia a programadores en Python, donde el ajuste reporta una mejora de casi 19 puntos en MBPP, adecuado para autocompletado y generacion de funciones sencillas.
- Asistentes conversacionales de bajo coste: con 1,7B de parametros y contexto de 262.144 tokens, puede gestionar conversaciones multi-turno largas en entornos con recursos limitados.
- Seguimiento de instrucciones en tareas de formato: la mejora en IFEval lo hace util para tareas donde se requiere respetar formatos y restricciones concretas (JSON, listas, plantillas).
- Razonamiento matematico basico: con un 81,25% en GSM8K, sirve para resolver problemas aritmeticos de varios pasos en entornos educativos o de validacion.
- Tareas de agente y multi-paso: el dataset de entrenamiento incluye tareas de agente, por lo que puede usarse en flujos de varios pasos con contexto largo.
- Despliegue en hardware de consumo: al ser un modelo de 1,7B en FP16 (unos 3,5 GB), cabe en GPUs consumer y puede ejecutarse con llama.cpp u Ollama usando las versiones GGUF.
- Prototipado e investigacion: util como base para experimentos de ajuste fino adicionales por su tamano reducido y su licencia abierta con umbral comercial.

## Benchmarks y rendimiento

Resultados reportados en la model card (muestras de 32 o 64 tareas):

| Benchmark | Base | Este fine-tune |
|---|---:|---:|
| GSM8K (matematicas) | 26/32, 81,25% | 26/32, 81,25% |
| MBPP (codigo Python) | 10/32, 31,25% | 16/32, 50,00% |
| IFEval (seguimiento de instrucciones) | 7/32, 21,88% | 15/32, 46,88% |
| MMLU (conocimiento) | 24/64, 37,50% | 39/64, 60,94% |
| Total combinado | 67/160, 41,88% | 96/160, 60,00% |

Consumo de tokens sobre las 160 tareas:

| Metrica | Base | Este fine-tune |
|---|---:|---:|
| Tokens de entrada | 12.435 | 12.435 |
| Tokens generados (incluye thinking) | 64.923 | 54.441 |
| Entrada + generados | 77.358 | 66.876 |

El ajuste genera un 16,15% menos de tokens y un 13,55% menos de tokens totales, con 29 respuestas correctas mas. Las muestras son pequenas, por lo que los intervalos de confianza son amplios.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 3,5 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica unos 4-6 GB para contexto corto.
- VRAM con contexto largo: el contexto de 262.144 tokens requiere mucha memoria para KV cache; no es viable en GPUs consumer a maxima longitud.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para contexto largo o lotes grandes.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas en FP16, y en 4-6 GB con cuantizacion GGUF (Q4/Q5).
- Opciones de despliegue: transformers (5.23.0) con `trust_remote_code=True`, llama.cpp y Ollama mediante los repositorios GGUF de bytetilde o mradermacher; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| bytetilde/lfm3-1.7b-tune | ~1,7B | 262.144 | LFM Open License v1.0 | Fine-tune con mejoras en MBPP, IFEval y MMLU |
| saidutta69/LFM3-1.7B-heretic (base inmediato) | ~1,7B | 262.144 | LFM Open License v1.0 | Modelo de partida del ajuste |
| LiquidAI/LFM3-1.7B (original) | ~1,7B | 262.144 | LFM Open License v1.0 | Modelo oficial de Liquid AI |
| Otros modelos ~1,7B (p. ej. Qwen2.5-1.5B, SmolLM2-1.7B) | ~1,5-1,7B | variable | Apache-2.0 / otras | No se dispone de comparacion directa en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Las evaluaciones se realizaron sobre muestras muy pequenas (32 o 64 tareas), por lo que los resultados tienen alta varianza y no deben tomarse como definitivos.
- Es un ajuste independiente, no oficial de Liquid AI; la calidad y el soporte no estan garantizados por el fabricante original.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python incluido en el repositorio; debe revisarse antes de usarlo en produccion.
- La licencia LFM Open License v1.0 incluye un umbral de ingresos para uso comercial; no es Apache-2.0 ni MIT. Es necesario revisar el fichero LICENSE y conservar el NOTICE.
- El ajuste se entreno con secuencias de hasta 1.536 tokens, aunque el contexto configurado es de 262.144; el rendimiento en contextos muy largos no esta validado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- El autor indica que el modelo "kinda uscks" (sic) y que es lo mejor que pudo hacer en Colab, lo que sugiere recursos de entrenamiento limitados.
- El candidato con DPO no se publico por considerarse inferior; el modelo publicado es solo el checkpoint SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bytetilde/lfm3-1.7b-tune
- GGUF de bytetilde: https://huggingface.co/bytetilde/lfm3-1.7b-tune-gguf
- GGUF de mradermacher: https://huggingface.co/mradermacher/lfm3-1.7b-tune-GGUF
- Modelo base inmediato: https://huggingface.co/saidutta69/LFM3-1.7B-heretic
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
