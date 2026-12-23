# Lucasgitguy-co/wiki-model-MLX-8bit

## Resumen

wiki-model-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo wiki-model, desarrollado por el usuario Lucasgitguy-co. Se trata de un modelo de generación de texto de tipo llama, con 135 millones de parámetros según la model card, orientado a tareas de conocimiento factual y entrenado sobre conjuntos de datos derivados de Wikipedia estructurada (wikimedia/structured-wikipedia, Lucasgitguy-co/wiki-model-facts y Bulutthecat/FactfulDataset). La versión 8-bit se ha generado con `mlx_lm.convert` mediante la herramienta lvw-calibrate y está pensada para ejecutarse en Apple Silicon mediante MLX.

El interés de esta ficha reside en que documenta una cuantización calibrada con métricas de divergencia KL frente al modelo base en BF16, algo poco habitual en modelos pequeños. La model card reporta una KLD media de 0,0041 y un 96,6 % de coincidencia en el token más probable respecto al BF16, con 302,6 tokens por segundo en un Apple M4 de 16 GB. El modelo base tiene 135M parámetros y una ventana de contexto no especificada en la información disponible. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (transformer decoder-only, segun tag `llama` y `library_name: mlx`) |
| Parametros totales | 135M (segun la model card del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (este repo); el proyecto publica tambien MLX 4-bit, GGUF Q4_K_M y OpenVINO int8 |
| Idiomas soportados | ingles (`en` en tags y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx`; el proyecto ofrece tambien GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo llama. La model card no detalla el numero de capas, dimensiones de atencion ni cabezas, pero si indica que el modelo base tiene 135M parametros y que el `rope_theta` original es 100.000; este dato es relevante porque los configs MLX inicialmente omitian `rope_theta` a nivel superior y mlx-lm aplicaba 10.000, lo que provocaba una deriva severa en las respuestas (KLD de 0,109 incluso en 8-bit). El problema se corrigio en ambos repos MLX el 8 de diciembre de 2026.

El entrenamiento del modelo base se realizo sobre datos derivados de Wikipedia estructurada y un dataset de hechos (Lucasgitguy-co/wiki-model-facts, wikimedia/structured-wikipedia, Bulutthecat/FactfulDataset). La model card no especifica numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion a 8-bit se realizo con `mlx_lm.convert` y la herramienta lvw-calibrate, con un conjunto de calibracion y un conjunto held-out incluidos en el repositorio.

## Capacidades

- Generacion de texto en ingles, orientada a conocimiento factual (el smoke test responde correctamente "The capital of France is" con "Paris").
- Razonamiento basico y respuesta a preguntas factuales derivadas de Wikipedia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun los tags y la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Respuesta a preguntas factuales en local: el modelo puede responder consultas simples sobre entidades y hechos de Wikipedia en un Apple Silicon con 0,152 GB de memoria pico, lo que lo hace adecuado para demos y prototipos en portatil.
- Pruebas de cuantizacion y evaluacion de KLD: el repositorio incluye el script de medicion y los conjuntos de calibracion, por lo que sirve como caso de estudio para comparar 8-bit frente a 4-bit y frente a GGUF en un modelo pequeno.
- Generacion de texto en pipelines MLX: al integrarse con `mlx_lm.generate`, puede usarse en aplicaciones macOS/iOS que ya dependan de MLX para inferencia local sin GPU dedicada.
- Completado de frases y autocompletado en editores: con 302,6 tok/s en M4 y baja huella de memoria, es viable para sugerencias de texto en tiempo real en local.
- Filtrado y clasificacion de texto corto: por su tamano reducido y su entrenamiento en datos factuales, puede emplearse para tareas de verificacion de hechos simples en prototipos.
- Base para fine-tuning ligero: la model card indica que el directorio `training/` explica como entrenar y ajustar el modelo, por lo que puede servir como punto de partida para ajustes especificos en dominios acotados.

## Benchmarks y rendimiento

La model card reporta una tabla de divergencia KL frente al modelo BF16 (commit `e3419ae`, ejecutado en PyTorch) sobre el texto held-out de `calibration/heldout.txt`, con 32 fragmentos de 512 tokens y evaluando la segunda mitad de cada uno (8.160 tokens). La velocidad se midio generando 128 tokens nuevos en modo greedy en un Apple M4 de 16 GB.

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8-bit (este repo) | 0,0041 | 0,021 | 96,6 % | 302,6 |
| MLX 4-bit | 0,4040 | 1,754 | 67,7 % | 329,8 |
| OpenVINO int8 (CPU) | 0,0060 | 0,033 | 95,3 % | 118,1 |

Como referencia, la model card cita los valores GGUF medidos con llama.cpp sobre el mismo texto: Q4_K_M 0,0509 en modo plano y 0,0154 en modo dinamico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria pico reportada en el smoke test: 0,152 GB en Apple Silicon con MLX.
- GPU recomendadas: no se especifican; el modelo esta pensado para Apple Silicon (M4 de 16 GB en las mediciones).
- Cabe en cualquier GPU consumer moderna y en equipos Apple Silicon con poca memoria; no requiere GPU dedicada.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); el proyecto publica variantes GGUF para llama.cpp y OpenVINO int8 para CPU.
- Rendimiento medido: 302,6 tok/s en generacion greedy con 128 tokens en Apple M4 de 16 GB; 564,515 tok/s en la generacion del smoke test (3 tokens) y 34,381 tok/s de prefill (5 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wiki-model-MLX-8bit | 135M | no disponible | safetensors (MLX) | Apache 2.0 | Cuantizacion 8-bit calibrada, KLD 0,0041 |
| wiki-model-MLX-4bit | 135M | no disponible | safetensors (MLX) | Apache 2.0 | Misma base, KLD 0,4040, mayor perdida |
| wiki-model-GGUF (Q4_K_M) | 135M | no disponible | GGUF | Apache 2.0 | KLD 0,0509 plano / 0,0154 dinamico |
| OpenVINO int8 | 135M | no disponible | OpenVINO | Apache 2.0 | KLD 0,0060, 118,1 tok/s en CPU |

No se dispone de comparativas con modelos de terceros de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeno (135M parametros): capacidad de razonamiento y conocimiento limitada; el 4-bit pierde mucho rendimiento en esta escala (KLD 0,4040), por lo que se recomienda 8-bit.
- Entrenado principalmente en ingles y sobre datos factuales de Wikipedia; el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en preguntas fuera de su cobertura factual; no hay datos de evaluacion de veracidad.
- La ventana de contexto no esta especificada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales no detalladas en la model card.
- El repositorio tiene 63 descargas y 0 likes; es un proyecto personal sin validacion externa conocida.
- Los configs MLX originales tenian un fallo de `rope_theta` corregido el 8 de diciembre de 2026; versiones anteriores del repo pueden producir respuestas erroneas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/wiki-model-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/wiki-model-GGUF
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de evaluacion KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Dataset wikimedia/structured-wikipedia: https://huggingface.co/datasets/wikimedia/structured-wikipedia
- Dataset Bulutthecat/FactfulDataset: https://huggingface.co/datasets/Bulutthecat/FactfulDataset
- Dataset Lucasgitguy-co/wiki-model-facts: https://huggingface.co/datasets/Lucasgitguy-co/wiki-model-facts
