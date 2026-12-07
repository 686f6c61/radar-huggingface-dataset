# daakram/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por DANISH AKRAM en el marco del curso Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio docente, no de un servicio oficial de la institucion, y el propio autor lo describe como tal. El modelo parte de la base instructiva de Qwen2.5 de 0.5 mil millones de parametros y se especializa mediante LoRA (r=16, alpha=16) y SFT (supervised fine-tuning) para tareas conversacionales en ingles y aleman.

El interes de esta ficha es acotado: no compite con modelos de proposito general, sino que ilustra el flujo completo de un ajuste fino con Unsloth sobre una base pequena, incluyendo la exportacion a GGUF (Q8_0) para su uso en LM Studio o llama.cpp y la distribucion separada del adaptador LoRA. Su relevancia practica es la de un ejemplo reproducible de bajo coste para aprender PEFT y despliegue local, no la de un modelo para produccion.

Con 494.032.768 parametros reales en safetensors y un repositorio de 0.6 GB, el modelo es muy ligero y cabe en cualquier GPU de consumo e incluso en CPU. La informacion publica es escasa: no hay datos de benchmarks, pipeline declarado ni licencia explicita, lo que limita su uso fuera del ambito educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q8_0 (publicado); el resto de cuantizaciones no disponible |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen2.5-0.5B-Instruct, sobre el que se aplico un ajuste fino supervisado (SFT) con LoRA de rango 16 y alpha 16, utilizando la libreria Unsloth. El repositorio incluye el adaptador LoRA en formato PEFT/safetensors, el modelo fusionado cuantizado a GGUF Q8_0 para LM Studio y llama.cpp, y un archivo `trainer_state.json` con el registro de entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable es de proceso, no de arquitectura: el uso de Unsloth para un ajuste eficiente en memoria sobre una base pequena y la publicacion dual (adaptador y GGUF fusionado) para facilitar tanto la experimentacion con PEFT como el despliegue directo en herramientas de inferencia local. El autor reporta una puntuacion de desarrollo de 9/13, sin detallar el conjunto de evaluacion.

## Capacidades

- Generacion de texto conversacional en ingles y aleman, heredada del modelo base instructivo.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano de 0.5B.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion del ajuste; el modelo base Qwen2.5-Instruct lo contempla, pero no se verifica en este fine-tuning.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma fiable a este tamano.
- Multilingue limitado a en y de segun los tags del repositorio.
- Sin vision ni audio.
- Sin modo de razonamiento extendido (thinking mode).

## Casos de uso

- Demostracion docente de PEFT: cargar el adaptador `lora-adapter/` sobre `unsloth/Qwen2.5-0.5B-Instruct` con PEFT o Unsloth para ilustrar el flujo de ajuste fino en clase.
- Prototipado de asistentes conversacionales en aleman e ingles: util para validar interfaces de chat multi-turno antes de invertir en modelos mayores.
- Despliegue local en LM Studio o llama.cpp: el GGUF Q8_0 permite probar el modelo en portatiles sin GPU dedicada.
- Pruebas de integracion en pipelines de inferencia: sirve como modelo de humo (smoke test) para verificar endpoints compatibles antes de migrar a modelos de mayor tamano.
- Experimentos de cuantizacion y comparacion de formatos: el par adaptador + GGUF facilita medir diferencias de calidad entre pesos originales y cuantizados.
- Generacion de respuestas breves en entornos educativos o de demostracion donde el coste computacional debe ser minimo.
- Base para nuevos ajustes finos: al ser un adaptador LoRA pequeno, se puede reutilizar como punto de partida en ejercicios de SFT adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la puntuacion de desarrollo de 9/13 reportada por el autor, sin detalle del conjunto de prueba ni de las metricas empleadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q8_0 (0.6 GB de repositorio); en FP16 el modelo base de 0.5B ocupa aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso iGPU; tambien viable en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (importando el GGUF), PEFT/Unsloth para el adaptador, y frameworks compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera una latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDH Assistant (este) | 494M | no disponible | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0.5B | no disponible en esta ficha | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros y disponibilidad porque no hay datos de rendimiento publicados para este ajuste. Frente al modelo base, MDH Assistant anade especializacion conversacional en en/de a costa de perder generalidad y de una licencia no declarada.

## Limitaciones y advertencias

- Modelo de 0.5B: capacidad de razonamiento, codigo y matematicas muy limitada; propenso a errores en tareas complejas.
- Riesgo elevado de alucinacion, especialmente fuera de los dominios vistos en el ajuste fino.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base y los del dataset de ajuste, no publicado.
- Cobertura linguistica restringida a ingles y aleman; el rendimiento en castellano no esta garantizado.
- Licencia no declarada: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base (Qwen2.5) y contactar con el autor antes de cualquier despliegue productivo.
- El autor lo describe explicitamente como ejercicio docente, no como servicio oficial; no hay garantias de mantenimiento ni soporte.
- Sin datos de benchmarks ni de evaluacion independiente; la puntuacion 9/13 es interna y no verificable.
- El contexto maximo no se documenta en esta ficha; no asumir la ventana del modelo base sin comprobarla.

## Enlaces

- Hugging Face: https://huggingface.co/daakram/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
