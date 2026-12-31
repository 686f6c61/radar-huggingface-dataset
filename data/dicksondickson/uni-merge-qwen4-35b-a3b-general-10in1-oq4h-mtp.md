# dicksondickson/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ4h-mtp

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ4h-mtp es una cuantizacion en 4 bits del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, publicada por el usuario dicksondickson. Se trata de un merges de modelos Qwen4 con arquitectura MoE (según los tags de la ficha, qwen4_moe), y esta version concreta ha sido cuantizada con oMLX 0.8.10.dev2 empleando imatrix para reducir el peso del checkpoint manteniendo los tensores importantes en BF16.

La ficha resulta relevante porque combina dos cosas: un merge de 10 modelos especializados en un dialogo general ("General-10in1") y un formato de cuantizacion oQ4h orientado a hardware Apple (chips M3 y posteriores), con capacidades MTP (multi-token prediction) preservadas en BF16. Sin embargo, no hay informacion sobre benchmarks, idioma ni tamaño de contexto en la documentacion disponible, lo que limita cualquier evaluacion de rendimiento comparativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`, familia Qwen4) |
| Parametros totales | 35B segun el nombre del modelo; recuento no verificado por el autor |
| Parametros activos | 3B segun el sufijo A3B del nombre; no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (oQ4h / oQe) con imatrix; tensores importantes en BF16; MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un merge de 10 checkpoints ("General-10in1") construido sobre la familia Qwen4 con arquitectura MoE. La ficha del autor indica que se mantiene la cabeza MTP (multi-token prediction) en BF16, lo que permite decodificacion especulativa nativa si el runtime la soporta.

La cuantizacion se realizo con oMLX 0.8.10.dev2 aplicando imatrix (calibracion de importancia de pesos), dejando ciertos tensores "importantes" en BF16 para preservar calidad en chips Apple M3 y posteriores. La tabla N-gram también se cuantiza. No hay informacion sobre datos de entrenamiento, tokens, proceso de RLHF/DPO, ni detalles del merge (metodo de merging, hiperparametros).

## Capacidades

- Generacion de texto y dialogos multi-turno en funcion del modelo base Qwen4.
- Decodificacion especulativa via cabeza MTP preservada en BF16 (si el runtime la aprovecha).
- Inferencia optimizada sobre hardware Apple (chips M3 y posteriores) mediante la libreria MLX y el runtime oMLX.
- Las capacidades especificas (razonamiento, codigo, tool calling, agentes, vision, multilingue) no estan documentadas en la ficha del autor y dependen integramente del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1.
- "Thinking mode", audio o vision: no disponibles / no documentados.

## Casos de uso

- Inferencia local en Mac: el modelo esta en formato MLX con cuantizacion 4-bit, pensado para ejecutarse en chips Apple M3 o posteriores, ideal para prototipos y aplicaciones personales sin GPU dedicada.
- Pruebas de merging de modelos Qwen4: util para investigadores que quieran evaluar como la cuantizacion oQ4h afecta a un merge de 10 modelos en tareas generales.
- Desarrollo con decodificacion especulativa: la preservacion de MTP en BF16 permite probar tecnicas de acceleration por multi-token prediction en MLX si el runtime oMLX las expone.
- Aplicaciones conversacionales de uso personal: un MoE 35B/3B activos ofrece un buen equilibrio entre calidad y consumo energetico para asistentes locales en laptops Apple.
- Evaluacion comparativa de cuantizaciones: sirve como referencia frente a otros formatos (GGUF, AWQ, MLX 4-bit estandar) para estudiar trade-offs de calidad.
- Integracion en runtimes oMLX/omlx: el modelo esta alineado con el proyecto omlx (https://github.com/jundot/omlx) y puede servir como checkpoint de ejemplo para integrar en pipelines MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: no disponible de forma explicita. El repo ocupa 35,2 GB en disco, y al ser un MoE con cuantizacion 4-bit y tensores en BF16, es previsible que requiera del orden de decenas de GB de memoria unificada, pero el autor no publica cifras.
- GPU recomendadas: chips Apple M3 y posteriores (requisito del autor para los tensores BF16). No hay recomendaciones para NVIDIA.
- Cabe en consumer GPU NVIDIA: no disponible; el formato MLX esta optimizado para Apple silicon, no para CUDA.
- Opciones de despliegue: runtime oMLX (recomendado por el autor, https://github.com/jundot/omlx). llama.cpp, vLLM o TGI no soportan MLX de forma nativa; se requeriria convertir los pesos a GGUF y previsiblemente perder las ventajas del formato.
- Latencia y throughput: no disponibles. Con 3B parametros activos teoricos, el rendimiento dependera del ancho de banda de memoria y del soporte de MTP en el runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dicksondickson/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ4h-mtp | 35B total / 3B activos aprox. (no verificado) | no disponible | MIT | MLX 4-bit (oQ4h), safetensors | Cuantizacion con imatrix, MTP en BF16 |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B / 3B aprox. (no verificado) | no disponible | no disponible en la ficha verificada | bf16 (formato original) | Modelo base sin cuantizar |
| Otros checkpoints de la familia Qwen4 MoE A3B | no disponible | no disponible | no disponible | no disponible | No se han aportado datos comparativos |

## Limitaciones y advertencias

- No se han publicado evaluaciones que muestren el impacto de la cuantizacion 4-bit con imatrix en la calidad del modelo.
- Sin datos de contexto, idiomas ni benchmarks, la idoneidad para tareas concretas no puede validarse a priori.
- El modelo esta pensado para Apple silicon (M3 o posteriores) por el BF16 en tensores importantes; no es portable directamente a CUDA.
- Al ser un merge "10in1" y cuantizado, es posible que aparezcan comportamientos imprevisibles propios de merges (mezcla de estilos, sesgos heredados de los 10 modelos fuente).
- Riesgo de alucinacion no evaluado.
- Licencia MIT permite uso comercial, pero tambien depende de las licencias del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, que no consta explicitamente en la informacion proporcionada.
- Repo con 0 descargas y 0 likes: sin evidencia de uso en produccion.
- Se recomienda verificar el estado de la cabeza MTP en el runtime oMLX, ya que su uso efectivo depende del soporte de decodificacion especulativa del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/dicksondickson/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ4h-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Runtime oMLX: https://github.com/jundot/omlx
