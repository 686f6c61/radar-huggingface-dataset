# KawiLM/kawi-tiny

## Resumen

Kawi-tiny es un checkpoint de validación de 2,15 millones de parámetros publicado por KawiLM como primer artefacto público del proyecto Kawi, una iniciativa de entrenamiento de un modelo de lenguaje bilingüe (inglés/indonesio) desde cero con presupuesto cero. El modelo se entrenó durante 60 pasos sobre dos GPU Tesla T4 en modo DDP, consumiendo aproximadamente 720.000 tokens del corpus KawiLM/kawi-corpus (11,73 mil millones de tokens totales), con una mezcla de datos 50 % Python y 50 % indonesio.

No es un modelo de lenguaje utilizable: su propósito explícito es demostrar que la cadena completa de pipeline funciona (corpus, tokenizador, entrenamiento DDP en GPU gratuitas de Kaggle, evaluación y exportación a ONNX). La arquitectura es un transformer pequeño con dimensión 64, 2 capas y longitud máxima de secuencia 128, exportado también a ONNX con cuantización dinámica int8 (4,3 MB) para inferencia en navegador.

Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible de un flujo de entrenamiento completo y de bajo coste, y como base sobre la que escalar a configuraciones mayores como kawi-20m.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (dim 64, 2 capas) |
| Parámetros totales | 2.146.624 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_len) |
| Tipos de cuantización | int8 dinámica (ONNX); pesos en fp32 en PyTorch |
| Idiomas soportados | Inglés e indonesio (bilingüe, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`best.pt`, `ckpt.pt`) y ONNX (`model_int8.onnx`, opset 17) |

## Arquitectura y entrenamiento

Transformer decoder-only compacto con dimensión de modelo 64 y 2 capas, configurado en `configs/kawi-tiny.yaml`. El entrenamiento se realizó con paralelismo de datos (DDP) sobre 2× Tesla T4, durante 60 pasos con 12.000 tokens de entrenamiento por paso, lo que suma unos 720.000 tokens vistos. La pérdida de validación pasó de 8,20 a 7,90 en esos 60 pasos, con un tiempo total de pared de 3,3 minutos incluyendo evaluación.

Los datos provienen de los shards de KawiLM/kawi-corpus (11,73B tokens), con una mezcla 50 % Python y 50 % indonesio. No se reporta RLHF, DPO ni ajuste por instrucciones. La exportación a ONNX sigue la convención de Hugging Face con entradas de caché KV (`past_*` y `cache_position`), lo que permite ejecución en navegador con transformers.js u onnxruntime-web.

## Capacidades

- Generación de texto a nivel de validación de pipeline: el modelo produce principalmente guiones bajos, según la propia model card.
- Evaluación de perplejidad (bits per byte) por fuente: código, inglés, git, indonesio, Python y textos técnicos.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Capacidad multilingüe nominal (inglés/indonesio) pero sin calidad utilizable.
- Inferencia en navegador mediante el grafo ONNX int8.
- No tiene modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Validación de pipelines de entrenamiento: sirve para comprobar de extremo a extremo que el flujo corpus → tokenizador → DDP → evaluación → exportación funciona antes de lanzar entrenamientos mayores.
- Pruebas de integración de exportación ONNX: el grafo exportado con caché KV permite verificar que la convención de entradas (`past_*`, `cache_position`) es compatible con transformers.js y onnxruntime-web.
- Test de infraestructura de inferencia en navegador: con 4,3 MB en int8, es un candidato para validar el despliegue web de modelos antes de sustituirlo por un checkpoint real.
- Benchmark de referencia para comparar configuraciones de entrenamiento: los valores de bpb por fuente (code 3,66, en 3,17, git 3,70, id 2,85, py 3,14, tech 3,46, overall 3,21) permiten contrastar cambios en el pipeline.
- Reproducción educativa de un entrenamiento desde cero: 60 pasos en 3,3 minutos sobre GPU gratuitas lo hacen adecuado para demostraciones y tutoriales de DDP.
- Pruebas de tokenizador: al estar emparejado con KawiLM/kawi-tokenizer, permite validar la tokenización bilingüe inglés/indonesio en un entorno controlado.

## Benchmarks y rendimiento

Evaluación sobre 2 millones de tokens, en bits per byte (bpb):

| Fuente | bpb |
|---|---:|
| code | 3,66 |
| en | 3,17 |
| git | 3,70 |
| id | 2,85 |
| py | 3,14 |
| tech | 3,46 |
| overall | 3,21 |

Otras métricas reportadas:

| Benchmark | Resultado |
|---|---|
| HumanEval pass@1 | 0,0 |
| MBPP pass@1 | 0,0 |
| MMLU (subconjunto de ingeniería) | 22,1 % (aproximadamente aleatorio) |

Los resultados de HumanEval, MBPP y MMLU son los esperados para un checkpoint que solo ha visto 720.000 tokens.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en fp32 (2,15M parámetros); en torno a 5 MB en el ONNX int8 de 4,3 MB.
- GPU recomendadas: cualquier GPU consumer, integrada o incluso CPU; el entrenamiento se realizó en 2× Tesla T4.
- Cabe en cualquier GPU consumer, incluida una iGPU, y en navegador mediante WebGPU/WASM.
- Despliegue: PyTorch (state dict), ONNX Runtime, onnxruntime-web y transformers.js. No se reporta soporte específico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo (60 pasos más evaluación) tardó 3,3 minutos en 2× T4.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Por tamaño (2,15M parámetros) no hay alternativas directamente equivalentes en el ecosistema open source habitual, y el propio autor lo describe como un checkpoint de validación de pipeline más que como un modelo de producción.

## Limitaciones y advertencias

- No es un modelo utilizable: la model card indica explícitamente que es un checkpoint de validación de pipeline y que la salida son mayoritariamente guiones bajos.
- Contexto muy limitado: 128 tokens de longitud máxima de secuencia.
- Entrenamiento mínimo: 60 pasos y aproximadamente 720.000 tokens vistos, frente a un corpus de 11,73B tokens.
- Riesgo de alucinación y salidas sin sentido: con HumanEval y MBPP a 0,0 y MMLU al 22,1 %, no debe usarse para tareas de razonamiento, código o conocimiento.
- Sesgos: no se reportan análisis de sesgo; el corpus mezcla Python e indonesio al 50 %, lo que condiciona la distribución.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no tiene calidad suficiente para producción.
- No se reportan idiomas oficialmente en los metadatos de Hugging Face; la condición bilingüe inglés/indonesio proviene de la model card.
- El repositorio ocupa 0,0 GB según los metadatos, aunque incluye `best.pt`, `ckpt.pt` y el ONNX int8 de 4,3 MB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KawiLM/kawi-tiny
- Dataset: https://huggingface.co/datasets/KawiLM/kawi-corpus
- Tokenizador: https://huggingface.co/KawiLM/kawi-tokenizer
- Repositorio del pipeline: https://github.com/aryasep-a/Kawi
- Configuraciones de entrenamiento: https://github.com/aryasep-a/Kawi/tree/main/configs
