# B1h14/qwen3-1.7b-math-e3-think-dasd-ctrlinit

## Resumen

Qwen3-1.7B Math Reasoning (Ablation E3) es un modelo derivado por destilación del modelo base Qwen/Qwen3-1.7B-Base, publicado por el usuario B1h14 en Hugging Face. No es un modelo de produccion, sino un artefacto de investigacion dentro de una ablacion sistematica sobre modos de razonamiento matematico: concretamente, el experimento E3 estudia el efecto de aplicar SFT con trazas Long-CoT (cadena de pensamiento larga, etiquetas think) generadas por un profesor Qwen3-8B-AWQ sobre un conjunto reducido de 821 problemas, incorporando ademas una inicializacion de tokens de control ("ControlInit") para resolver una colision de tokens de control detectada en experimentos previos.

El modelo tiene 1.720.574.976 parametros (1,72 mil millones) y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia es metodologica: la model card documenta que, incluso tras corregir la colision de tokens de control, el SFT Long-CoT a escala 1.7B con ~1.000 problemas sufre un 69,2% de truncamiento (media de 3.430 tokens por respuesta) y obtiene un 30,2% en MATH-500 en modo greedy, frente al 64,4% de una cadena de pensamiento concisa. Es, por tanto, evidencia empirica sobre los limites de la destilacion Long-CoT en modelos pequenos.

El modelo esta pensado para investigadores que estudien destilacion de razonamiento, no para uso general: solo soporta ingles, no tiene datos de benchmarks de capacidades generales y su rendimiento en matematicas es claramente inferior al de su modelo base sin ajustar en tareas fuera de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B-Base); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 (1,72 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se publican cuantizaciones propias; al ser safetensors bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar (no verificado por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only denso de 1,72 B de parametros. Sobre esa base se aplica un ajuste supervisado (SFT) de destilacion: el profesor es Qwen/Qwen3-8B-AWQ (cuantizado 4-bit AWQ, 5,78 GiB) y las trazas de entrenamiento son 821 problemas matematicos con cadenas de pensamiento largas (Long-CoT, etiquetas think) procedentes del dataset B1h14/qwen3-math-distillation-training-data. El experimento E3 anade una inicializacion semantica de tokens de control ("ControlInit"), disenada para evitar la colision de tokens de control observada en configuraciones anteriores de la misma linea de ablacion.

No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable no es arquitectonica sino metodologica: el control experimental del token de inicializacion y la cuantificacion del truncamiento a contexto fijo, que permite comparar directamente Long-CoT frente a CoT concisa bajo las mismas condiciones. El identificador interno del experimento es `e3_dasd_think_init_nll` y corresponde a la fase "Phase 2A Reasoning-Mode Ablation".

## Capacidades

- Generacion de texto y razonamiento matematico en ingles, con modo de razonamiento largo (etiquetas think) heredado del profesor.
- Resolucion de problemas de competicion tipo MATH y aritmetica escolar tipo GSM8K, con rendimiento limitado (ver benchmarks).
- Generacion de cadenas de pensamiento extensas (media de 3.269 a 3.786 tokens segun el conjunto), lo que implica alta tasa de truncamiento si el contexto de generacion es limitado.
- Conversacional segun el tag del repositorio, aunque no se documenta el formato de chat ni plantilla especifica.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la propia cadena de pensamiento.
- Sin capacidades de vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion en destilacion de razonamiento: reproducir el experimento E3 y comparar Long-CoT frente a CoT concisa bajo el mismo presupuesto de tokens, usando las metricas greedy, S@1, maj@4 y pass@4 ya publicadas.
- Ablaciones de tokens de control: el modelo sirve como punto de partida para estudiar el efecto de ControlInit sobre el truncamiento y la calidad del razonamiento en modelos de 1,7 B.
- Analisis de truncamiento: medir como varia la tasa de truncamiento (69,2% en MATH-500) al ampliar la ventana de generacion o al recortar las trazas de entrenamiento.
- Generacion de datos sinteticos de matematicas: usar el modelo como generador de trazas Long-CoT para filtrar y construir datasets de destilacion de mayor calidad (con verificacion posterior).
- Baseline en articulos academicos: comparar nuevas tecnicas de SFT de razonamiento contra este punto de referencia reproducible con el codigo de carga publicado.
- Estudio de robustez fuera de distribucion: evaluar el comportamiento en GSM8K y AMC23 (50,33% y 17,5% greedy) para analizar la degradacion del razonamiento largo en dominios no vistos.
- Docencia e investigacion sobre limites de escala: ilustrar por que la destilacion Long-CoT con ~1.000 problemas no escala a modelos de 1,7 B sin mecanismos adicionales.

## Benchmarks y rendimiento

| Benchmark | Greedy | S@1 | maj@4 | pass@4 | Tokens medios | Truncamiento |
|---|---|---|---|---|---|---|
| MATH-500 (n=500) | 30,2% | 40,35% | 58,6% | 61,6% | 3.430,4 | 69,2% |
| GSM8K (300, OOD) | 50,33% | no disponible | no disponible | no disponible | 1.899,4 | 49,33% |
| AMC23 (n=40, OOD) | 17,5% | 23,75% | 35,0% | 35,0% | 3.786,2 | 82,5% |
| Val-Dev-200 (held-out) | 36,0% | no disponible | no disponible | no disponible | 3.269,6 | 63,0% |

La model card senala que la CoT concisa alcanza un 64,4% en MATH-500 frente al 30,2% de este modelo Long-CoT, una diferencia de +34,2 puntos porcentuales a favor de la CoT concisa.

## Requisitos de hardware

- VRAM estimada en bf16: unos 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 5-6 GB con `device_map="auto"`.
- En cuantizacion 8-bit: aproximadamente 2 GB de pesos; en 4-bit: aproximadamente 1 GB, aunque el autor no publica versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente en bf16; A100/H100 no son necesarias por el tamano del modelo.
- Cabe holgadamente en GPU consumer; tambien puede ejecutarse en CPU con llama.cpp u Ollama tras conversion a GGUF.
- Opciones de despliegue: transformers (codigo de carga publicado), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama previa conversion.
- Latencia y throughput: no disponibles. El coste dominante es la generacion de cadenas de 3.000-4.000 tokens, lo que multiplica el tiempo por peticion frente a modos concisos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-e3-think-dasd-ctrlinit | 1,72 B | no disponible | 30,2% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base (modelo base) | 1,72 B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-AWQ (profesor) | 8 B (4-bit) | no disponible en esta ficha | no disponible | Apache 2.0 (Qwen) | Hugging Face |

No se dispone de datos de benchmarks comparables de los modelos base y profesor en la informacion proporcionada, por lo que la comparacion cuantitativa se limita al resultado publicado de este modelo.

## Limitaciones y advertencias

- Rendimiento matematico bajo: 30,2% greedy en MATH-500 y 17,5% en AMC23, muy por debajo de la CoT concisa (64,4% en MATH-500).
- Truncamiento severo: 69,2% en MATH-500, 82,5% en AMC23 y 63,0% en Val-Dev-200, lo que invalida muchas respuestas por corte de contexto.
- Solo ingles; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Riesgo alto de alucinacion en pasos intermedios de la cadena de pensamiento, agravado por el truncamiento.
- Es un artefacto de ablacion, no un modelo de produccion: no se han publicado evaluaciones de seguridad, sesgos ni alineacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen3-1.7B-Base; conviene revisar dichas condiciones.
- No se documenta plantilla de chat, formato de prompt ni tokenizador especifico mas alla de `trust_remote_code=True`.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-e3-think-dasd-ctrlinit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Profesor: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Dataset de destilacion: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Notebook complementario (referenciado en la model card): `submission/additional_experiments/additional_experiments.ipynb` (no se proporciona URL publica)
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Benchmark AMC23: https://huggingface.co/datasets/math-ai/amc23
