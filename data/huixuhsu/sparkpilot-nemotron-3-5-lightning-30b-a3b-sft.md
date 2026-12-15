# huixuhsu/SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT

## Resumen

SparkPilot SFT es un ajuste fino supervisado (SFT) del modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B, desarrollado por el equipo SparkPilot para la competición White Circle Halo (pista de post-entrenamiento `ft-nemotron`). El modelo está especializado en una tarea muy concreta: actuar como agente que recupera trabajos de Apache Spark que fallan o arrancan lentamente mediante llamadas a herramientas (leer el plan y el resumen del job, inspeccionar sesgo de datos, cambiar configuración, aplicar reescrituras de código, relanzar el job o escalar el problema).

Arquitectura Nemotron H (híbrida, con capas Mamba/SSM y atención) con 31.577.940.288 parámetros totales según los metadatos del Hub y una configuración MoE de 30B totales con 3B activos (denominación A3B del nombre del checkpoint). El contexto de evaluación configurado es de 32.768 tokens. Es un artefacto de investigación para la competición, no una herramienta para clusters Spark en producción.

Su relevancia radica en que demuestra un pipeline completo de post-entrenamiento (SFT con paralelismo de expertos sobre 8 GPUs, datos generados por episodios del modelo Instruct más una política de reglas) aplicado a un dominio de ingeniería de datos, con evaluación reproducible sobre un job retenido (`broadcast_join`) y sobre arranques lentos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron H (híbrida transformer/SSM, MoE) |
| Parámetros totales | 31.577.940.288 (según metadatos del Hub) |
| Parámetros activos | 3B (denominación A3B; no se detalla el reparto exacto) |
| Longitud de contexto | 32.768 tokens (configuración de evaluación con vLLM) |
| Tipos de cuantización | no disponible (entrenado y evaluado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16`. Como la versión Base deja sin entrenar las filas de embedding y de LM-head correspondientes a los tokens `<|im_end|>`, `<tool_call>` y `</tool_call>`, esas filas se copiaron primero desde la versión Instruct (`nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`). El ajuste es un full fine-tune con Halo, con paralelismo de expertos 8 sobre un nodo de 8 GPUs, receta `nemotron-3.5-lightning-base-sparkpilot-ep8-full.yaml`: 2 épocas (84 pasos), tasa de aprendizaje 5e-6 con schedule coseno y 32 pasos de warmup, 64 secuencias empaquetadas de hasta 10.240 tokens por paso, en bf16. Un 2 % de las filas se reservó para validación.

Los datos son 10.921 filas (una por turno del asistente): 7.721 provienen de episodios de SparkPilot generados con el modelo Instruct y puntuados con al menos 0,5, y 3.200 de una política de reglas guionizada. Los episodios del Instruct se recogieron con el modo de razonamiento activado, por lo que las filas incluyen las etiquetas think del modelo. Se eliminaron todas las filas que mencionaban el job `broadcast_join`, reservado para evaluación. El conjunto está publicado como configuración `sft` de `huixuhsu/SparkPilot-Nemotron-Training-Data`.

## Capacidades

- Generación de texto orientada a agentes conversacionales con múltiples turnos.
- Llamada a herramientas (tool calling) con el parser `qwen3_coder` de vLLM, para las herramientas específicas de SparkPilot.
- Razonamiento multi-paso dentro de un episodio: leer resumen y plan del job, inspeccionar sesgo, modificar configuración, aplicar reescrituras, relanzar o escalar.
- Modo de razonamiento (etiquetas think) con parser `nemotron_v3`; en la evaluación se desactivó (`enable_thinking: false`).
- Capacidades generales de instrucción, conocimiento o matemáticas: no evaluadas según el autor.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Recuperación automática de jobs de Spark que fallan: el modelo lee el resumen y el plan, diagnostica la causa (por ejemplo, sesgo en `agg_skew` o `collect_big`) y propone cambios de configuración o reescrituras de código antes de relanzar.
- Detección de sesgo de datos en pipelines ETL: inspecciona métricas del plan para identificar particiones desbalanceadas y sugiere ajustes concretos.
- Escalado controlado de incidencias: cuando no existe una corrección dentro del presupuesto del job, el modelo emite la acción de escalar, lo que en la métrica de evaluación puntúa 1.
- Optimización de arranques lentos: ajusta parámetros para acercar el tiempo de ejecución al mejor conocido (hasta 1,2 veces), escenario donde supera a la política de reglas en todos los seeds.
- Agente de soporte para ingenieros de datos: integrado en una interfaz conversacional que ejecuta herramientas sobre el plan del job y devuelve un diagnóstico paso a paso.
- Base para RL posterior: el checkpoint es el punto de partida del GRPO offline del equipo, útil para quien quiera reproducir el pipeline de post-entrenamiento.
- Evaluación de técnicas de SFT con paralelismo de expertos: receta y código públicos en la rama `ft-nemotron-sparkpilot` de `huixu11/halo`.

## Benchmarks y rendimiento

Evaluación con el modo de razonamiento desactivado, media de 3 seeds, sobre el backend de replay de SparkPilot:

| Política | `broadcast_join` retenido (324 episodios/seed) | Arranques lentos (195 episodios/seed) |
|---|---|---|
| Este modelo | 0,697 | 0,088 |
| Nemotron 3.5 Lightning Instruct | 0,716 | 0,023 |
| Política de reglas guionizada | 0,723 | 0,023 |

En el job retenido, la política de reglas corrige los 324 episodios en todos los seeds, Instruct entre 293 y 295, y este modelo entre 298 y 307; la política de reglas supera a ambos modelos en todos los seeds (p < 0,001). Este modelo e Instruct no difieren de forma significativa: corrige algunos episodios más pero con arreglos más lentos. En arranques lentos, este modelo supera a la política de reglas en todos los seeds (p < 0,05), aunque solo corrige 11 a 13 de los 195 episodios por seed; frente a Instruct la diferencia es significativa en solo uno de los tres seeds (p < 0,01). Antes del arreglo de la herramienta `set_config`, el modelo Base puntuaba 0,012 (2 a 8 de 324 episodios corregidos) y este checkpoint 0,595 (253 a 268).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 63,2 GB en safetensors bf16; la inferencia en bf16 requiere del orden de 64 GB o más de VRAM, más caché de SSM/Mamba en float32.
- GPU recomendadas: nodo de 8 GPUs para el entrenamiento (paralelismo de expertos 8); para inferencia, A100 80 GB, H100 o similar.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en bf16; no se han publicado pesos cuantizados.
- Despliegue: vLLM 0.32.0 (imagen `halo:vllm-0.32.0-1.3.0`) con `--dtype bfloat16 --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser nemotron_v3 --mamba-ssm-cache-dtype float32 --default-chat-template-kwargs '{"enable_thinking": false}'`.
- Muestreo de referencia: temperatura 0,7, top-p 0,95, máximo 4.096 tokens por turno y 10 turnos por episodio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en `broadcast_join` | Licencia |
|---|---|---|---|---|
| SparkPilot SFT (este) | 31,6B totales / 3B activos | 32.768 | 0,697 | OpenMDW 1.1 |
| Nemotron 3.5 Lightning Instruct | 30B-A3B | no disponible | 0,716 | OpenMDW 1.1 |
| Nemotron 3.5 Lightning Base | 30B-A3B | no disponible | 0,012 (antes del arreglo de `set_config`) | OpenMDW 1.1 |
| Política de reglas guionizada | no aplica | no aplica | 0,723 | no aplica |

## Limitaciones y advertencias

- Los episodios del Instruct se recogieron antes del arreglo de `set_config`, que rechazaba enteros y booleanos enviados como texto; los datos no contienen demostraciones del Instruct para fijar `spark.sql.shuffle.partitions` ni `spark.executor.cores` (solo la política de reglas las muestra) y ningún turno entrenado activa `spark.sql.adaptive.enabled`. Reentrenar con datos recollectados dio puntuaciones inferiores en todos los seeds.
- Entrenado únicamente para las herramientas de SparkPilot; las capacidades generales (seguimiento de instrucciones, conocimiento, matemáticas) no se han evaluado.
- Es un artefacto de investigación para la competición, no una herramienta para clusters Spark en producción.
- Los datos de entrenamiento provienen solo de arranques fallidos de los jobs `agg_skew` y `collect_big`; la generalización a otros jobs no está demostrada.
- En el job retenido rinde por debajo de una política de reglas trivial (p < 0,001 en todos los seeds).
- Riesgo de alucinación y sesgos: no evaluados; no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: OpenMDW 1.1; consultar términos antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huixuhsu/SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16
- Modelo Instruct: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/huixuhsu/SparkPilot-Nemotron-Training-Data
- Trayectorias del agente: https://huggingface.co/datasets/huixuhsu/SparkPilot-Nemotron-Trajectories
- Writeup en Hugging Face Space: https://huggingface.co/spaces/huixuhsu/sparkpilot-nemotron
- Código de entrenamiento y evaluación: https://github.com/huixu11/halo/tree/ft-nemotron-sparkpilot
- Repositorio Halo: https://github.com/whitecircle/halo
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
