# Lucasgitguy-co/wiki-model-MLX-4bit

## Resumen

wiki-model-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo wiki-model, desarrollado por Lucasgitguy-co. Se trata de un modelo de generacion de texto de arquitectura tipo Llama, orientado a tareas de conocimiento factual y entrenado sobre conjuntos de datos derivados de Wikipedia estructurada (wikimedia/structured-wikipedia), un dataset propio de hechos (Lucasgitguy-co/wiki-model-facts) y FactfulDataset. El modelo base tiene 135 millones de parametros, lo que lo situa en la categoria de modelos pequenos para ejecucion local.

La relevancia de esta variante radica en su formato: al estar cuantizada a 4 bits con la libreria MLX de Apple, permite la inferencia en hardware Apple Silicon con un consumo de memoria muy reducido (0,085 GB en la prueba de humo publicada). Sin embargo, la propia model card advierte de que la cuantizacion a 4 bits degrada notablemente la calidad en un modelo de este tamano, con una divergencia KL media de 0,4040 frente al modelo BF16, muy superior a la de la variante de 8 bits (0,0041).

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; muchos datos tecnicos no estan disponibles y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 135 millones (segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el repo base dispone de variantes 8-bit y BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, con 135 millones de parametros. La model card no detalla el numero de capas, dimensiones de atencion ni el numero de tokens de entrenamiento. Los datos de entrenamiento provienen de tres fuentes: Lucasgitguy-co/wiki-model-facts, wikimedia/structured-wikipedia y Bulutthecat/FactfulDataset, lo que sugiere un enfoque en conocimiento factual extraido de Wikipedia.

La cuantizacion se realizo con `mlx_lm.convert` mediante la herramienta lvw-calibrate. La model card documenta un problema tecnico relevante: las configuraciones MLX carecian de `rope_theta` a nivel superior, por lo que mlx-lm usaba 10.000 en lugar de 100.000, provocando deriva en las respuestas (KLD de 0,109 incluso en 8 bits). Este fallo se corrigio en ambos repositorios MLX el 8 de diciembre de 2026, y las metricas publicadas corresponden a los ficheros corregidos. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de texto en ingles, orientada a contenido factual y de conocimiento general.
- Respuesta a preguntas sobre hechos extraidos de Wikipedia y datasets estructurados.
- Generacion autoregresiva estandar con decodificacion greedy (la prueba de humo usa greedy).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking), vision, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Completado de texto factual en local: el modelo puede generar continuaciones de frases sobre hechos (por ejemplo, capitales, datos historicos) ejecutandose integramente en un Mac con Apple Silicon gracias a MLX y a su bajo consumo de memoria.
- Prototipado rapido de asistentes de preguntas y respuestas sobre Wikipedia: su entrenamiento con structured-wikipedia lo hace adecuado para experimentos de QA factual en entornos de desarrollo sin GPU dedicada.
- Educacion y demostraciones de cuantizacion: sirve como caso de estudio para comparar el efecto de la cuantizacion 4-bit frente a 8-bit y BF16 en modelos pequenos, con metricas KLD publicadas.
- Evaluacion de pipelines MLX: util como modelo de prueba para validar flujos de `mlx_lm.generate` y medir throughput en Apple Silicon (329,8 tokens/s en M4 de 16 GB).
- Fine-tuning experimental: la carpeta `training/` del repositorio explica como reentrenar el modelo, por lo que puede emplearse como base para ajustes en dominios factuales concretos.
- Investigacion sobre calibracion de cuantizacion: el conjunto de calibracion y los resultados incluidos en `calibration/` permiten reproducir y comparar estrategias de cuantizacion dinamica.

## Benchmarks y rendimiento

La model card publica una comparativa de divergencia KL frente al modelo BF16 (commit `e3419ae`, ejecutado en PyTorch) sobre el texto reservado `calibration/heldout.txt`: 32 fragmentos de 512 tokens, evaluando la segunda mitad de cada uno (8.160 tokens). La velocidad se midio generando 128 tokens nuevos en greedy sobre un Apple M4 con 16 GB.

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0041 | 0,021 | 96,6% | 302,6 |
| MLX 4bit (este repo) | 0,4040 | 1,754 | 67,7% | 329,8 |
| OpenVINO int8 (CPU) | 0,0060 | 0,033 | 95,3% | 118,1 |

Como referencia, la model card cita la tabla GGUF medida sobre el mismo texto con llama.cpp: Q4_K_M obtiene KLD 0,0509 en modo estandar y 0,0154 en modo dinamico. La prueba de humo publicada (prompt "The capital of France is", greedy, 16 tokens maximos) registro 8,385 tokens/s en prompt, 510,490 tokens/s en generacion y un pico de memoria de 0,085 GB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el pico medido en la prueba de humo es de 0,085 GB, lo que confirma que el modelo cabe holgadamente en cualquier equipo con Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (la medicion se hizo en un Apple M4 con 16 GB). No se documenta soporte para GPU NVIDIA.
- Cabe en GPU consumer: si, en cualquier Mac con chip de la serie M; no aplica a GPU consumer NVIDIA porque el formato es MLX.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); el modelo base dispone de variantes GGUF para llama.cpp y OpenVINO int8 para CPU.
- Latencia y throughput: 329,8 tokens/s en generacion greedy (128 tokens) y 510,490 tokens/s en la prueba de humo, ambos en Apple M4 de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs BF16 | Licencia | Formato |
|---|---|---|---|---|---|
| wiki-model-MLX-4bit | 135M | no disponible | 0,4040 | Apache 2.0 | MLX safetensors |
| wiki-model-MLX-8bit | 135M | no disponible | 0,0041 | Apache 2.0 | MLX safetensors |
| wiki-model-GGUF Q4_K_M | 135M | no disponible | 0,0509 (estandar) / 0,0154 (dinamico) | Apache 2.0 | GGUF |
| wiki-model OpenVINO int8 | 135M | no disponible | 0,0060 | Apache 2.0 | OpenVINO |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada. Destaca que la variante MLX 4-bit presenta una degradacion de calidad sustancialmente mayor que las alternativas GGUF Q4_K_M y OpenVINO int8 del mismo modelo.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada gravemente la calidad en un modelo de 135M: KLD media de 0,4040 y solo un 67,7% de coincidencia en el token top frente al BF16, lo que la model card atribuye explicitamente al tamano reducido del modelo.
- El modelo solo esta etiquetado en ingles; no se garantiza un rendimiento correcto en otros idiomas.
- Riesgo de alucinacion elevado por el tamano del modelo y por la propia degradacion de la cuantizacion.
- La longitud de contexto no esta documentada; no debe asumirse una ventana amplia.
- Requiere hardware Apple Silicon para ejecutarse con MLX; no es directamente desplegable en GPU NVIDIA sin reconvertir.
- La licencia Apache 2.0 permite uso comercial, pero la calidad de la variante 4-bit hace recomendable usar 8-bit, GGUF dinamico u OpenVINO int8 en produccion.
- La model card advierte de que las versiones MLX anteriores al 8 de diciembre de 2026 tenian un fallo de `rope_theta`; deben usarse los ficheros corregidos.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no es adecuado para esos escenarios.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Lucasgitguy-co/wiki-model-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/wiki-model-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Dataset Lucasgitguy-co/wiki-model-facts: https://huggingface.co/datasets/Lucasgitguy-co/wiki-model-facts
- Dataset wikimedia/structured-wikipedia: https://huggingface.co/datasets/wikimedia/structured-wikipedia
- Dataset Bulutthecat/FactfulDataset: https://huggingface.co/datasets/Bulutthecat/FactfulDataset
