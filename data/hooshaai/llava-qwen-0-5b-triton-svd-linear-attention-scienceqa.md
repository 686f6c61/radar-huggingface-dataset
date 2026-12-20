# Hooshaai/llava-qwen-0.5b-triton-svd-linear-attention-scienceqa

## Resumen

`llava-qwen-0.5b-triton-svd-linear-attention-scienceqa` es un checkpoint experimental de vision-language model publicado por Hooshaai dentro del proyecto NeuralOps. Se construye sobre `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de vision SigLIP congelada, proyector MLP de dos capas y un decodificador Qwen2 de 24 capas y 0,5B parametros) y aplica una cirugia de atencion que sustituye la atencion cuadratica por un operador lineal acelerado con Triton, `TritonSVDLinearAttention`, con proyecciones de bajo rango obtenidas mediante SVD genuina.

El modelo no busca competir en rendimiento bruto, sino servir como banco de pruebas reproducible de tecnicas de compresion y destilacion de conocimiento: 18 de las 24 capas del decodificador se modifican, manteniendo 6 capas ancla cuadraticas en los indices [3, 7, 11, 15, 19, 23] y congelando la torre de vision, el proyector, los MLP y los embeddings. Tras una destilacion en dos etapas (200 pasos, 120 segundos en una RTX 3090), la precision en ScienceQA (subconjunto con imagenes, validacion) pasa del 31,87% en cero-shot al 41,88%, frente al 63,75% del modelo profesor.

Su relevancia actual radica en que el artefacto serializado ocupa solo 49,73 MB (frente a 1,66 GB del base completo en FP16, una reduccion del 97,1%), lo que permite auditar el efecto de operadores de atencion alternativos sobre modelos multimodales pequenos con hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: SigLIP (vision, congelada) + MLP proyector (2 capas) + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal SVD en 18/24 capas (esquema `hybrid_3_1`) |
| Parametros totales | 0,5B (modelo base); el artefacto publicado contiene solo 228 tensores de atencion y layernorms (delta quirurgico) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, 49,73 MB) + `surgical_manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, una arquitectura LLaVA con torre de vision SigLIP de 27 capas, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. Sobre esta base se aplica la operacion `triton_svd_linear_attention` del registro de NeuralOps: un operador de atencion lineal implementado en Triton con proyecciones de bajo rango derivadas de una SVD genuina, incorporando RoPE, GQA y atencion enmascarada. La cirugia afecta a 18 de las 24 capas del decodificador (`hybrid_3_1`), dejando intactas 6 capas cuadraticas ancla en los indices 3, 7, 11, 15, 19 y 23; tambien se entrenan los layernorms del decodificador. La torre de vision, el proyector multimodal, los MLP y los embeddings permanecen congelados y excluidos del artefacto.

El entrenamiento consistio en una destilacion de conocimiento de dos etapas sobre ScienceQA: 70 pasos en la etapa 1 y 130 en la etapa 2, para un total de 200 pasos ejecutados en 120,1 segundos en una NVIDIA GeForce RTX 3090 con un pico de 11.749 MB de VRAM. El manifiesto quirurgico (`schema_version=neuralops.surgery/v2`) registra 228 tensores guardados. No se documentan detalles sobre el dataset de destilacion, hiperparametros de optimizacion ni si hubo tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text) en ingles.
- Razonamiento visual sobre preguntas de tipo STEM con opciones multiple choice, orientado a ScienceQA.
- Conversacion multimodal con plantilla de chat incluida (`chat_template.json`).
- Procesamiento de imagenes mediante el preprocesador del modelo base (configuracion de 384x384 en el ejemplo de uso).
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Investigacion en atencion lineal: servir como referencia reproducible para medir el impacto de sustituir atencion cuadratica por `TritonSVDLinearAttention` en un VLM pequeno, comparando directamente contra el modelo base con la misma evaluacion.
- Destilacion de conocimiento en hardware de consumo: el flujo completo cabe en una RTX 3090 (11,7 GB de pico) y termina en 120 segundos, lo que lo hace util para experimentar con tecnicas de KD sin infraestructura de cluster.
- Auditoria de artefactos quirurgicos: el par `attention_weights.safetensors` + `surgical_manifest.json` permite verificar que solo se modificaron las capas declaradas y cuantificar el ahorro de almacenamiento (1,61 GB menos que el base FP16).
- Educacion e investigacion en vision-language: como ejemplo didactico de arquitectura LLaVA (torre SigLIP + proyector + Qwen2) y de como se aplica una cirugia selectiva por capas.
- Evaluacion de ScienceQA como subconjunto de validacion: util para reproducir la comparativa profesor/cero-shot/post-KD y validar pipelines de evaluacion multimodal.
- Prototipado de despliegue ligero: el tamano reducido del artefacto (64,92 MB totales de paquete) permite distribuir el checkpoint en entornos con almacenamiento limitado, aunque requiere cargarlo junto con el modelo base mediante la API de NeuralOps.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) sobre ScienceQA, subconjunto con imagenes, split de validacion:

| Metrica | Profesor (base) | Cero-shot | Final (post-KD) | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 31,87 | 41,88 | +10,01 |
| Perplejidad | 2,45 | 9,76 | 3,26 | -6,50 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio 11.749 MB de pico en una RTX 3090 (24 GB), por lo que la inferencia del modelo combinado con el base deberia caber holgadamente en GPUs de 16-24 GB.
- GPU recomendadas: NVIDIA RTX 3090 (la usada en el entrenamiento); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la telemetria de entrenamiento en RTX 3090; no se confirma para GPUs de menor VRAM (por ejemplo, 8 GB).
- Opciones de despliegue: la model card solo documenta `neuralops.hub.load_surgeried_model` (API publica de NeuralOps). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato quirurgico (delta de atencion) no es directamente compatible con esos motores sin reconstruir el modelo completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val, con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-triton-svd-linear-attention-scienceqa` | 0,5B (delta de 49,73 MB) | no disponible | 41,88% precision / 3,26 PPL | MIT | Hugging Face (74 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | no disponible | 63,75% precision / 2,45 PPL | no disponible en esta ficha | Hugging Face |
| Otros VLM de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, que actua como referencia directa y muestra una caida de 21,87 puntos porcentuales de precision tras la cirugia y la destilacion parcial.

## Limitaciones y advertencias

- La precision final (41,88%) es 21,87 puntos inferior a la del modelo profesor (63,75%), por lo que no es adecuado para tareas de produccion que exijan calidad cercana al base.
- El modelo solo esta entrenado y evaluado en ingles; no hay soporte multilingue documentado.
- El checkpoint no es autonomo: contiene unicamente tensores de atencion y layernorms (228 tensores) y requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar.
- La evaluacion se limita a un unico dataset (ScienceQA, subconjunto con imagenes, validacion) y los resultados estan marcados como no verificados (`verified: false`).
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un VLM de 0,5B con destilacion parcial es esperable una tendencia alta a respuestas incorrectas fuera de la distribucion de ScienceQA.
- Sesgos conocidos: no documentados.
- La licencia MIT permite uso comercial, pero la ausencia de benchmarks fuera de ScienceQA desaconseja su uso en produccion sin evaluacion adicional.
- La dependencia de la libreria `neuralops` y del formato quirurgico limita la portabilidad a ecosistemas estandar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-triton-svd-linear-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/triton_svd_linear_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
