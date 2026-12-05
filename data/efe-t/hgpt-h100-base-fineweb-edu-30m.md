# efe-T/hgpt-h100-base-fineweb-edu-30m

## Resumen

HGpt `h100_base` es un modelo de lenguaje hibrido desarrollado por el usuario efe-T y publicado en Hugging Face bajo licencia MIT. Combina capas de memoria con regla delta con compuertas (gated delta-rule) y capas de atencion GQA con ventana deslizante en una proporcion 2:1, siguiendo un esquema de transformer hibrido. El modelo cuenta con 423,2 millones de parametros totales (281,5 millones sin contar los embeddings) distribuidos en 24 capas con dimension oculta de 1024 y 8 cabezas de atencion (2 grupos KV).

El modelo ha sido entrenado sobre FineWeb-Edu pre-tokenizado con BPE de GPT-2 (vocabulario de 50304 tokens), utilizando una unica GPU NVIDIA H100 a traves de la plataforma Modal. El checkpoint publicado corresponde a un estado muy temprano del entrenamiento: paso 10, con 2.621.440 tokens procesados y una perdida de validacion de 6,0634 (perplejidad de 429,84). Se trata, por tanto, de un experimento de investigacion sobre arquitecturas hibridas mas que de un modelo listo para produccion.

Su relevancia actual reside en el interes creciente por arquitecturas que mezclan atencion con mecanismos de estado recurrente (tipo SSM o delta-rule) para reducir el coste cuadratico del contexto largo. Este checkpoint sirve como referencia reproducible de ese tipo de diseno, aunque su nivel de entrenamiento es minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: capas gated delta-rule + atencion GQA con ventana deslizante (ratio 2:1) |
| Parametros totales | 423,2 M (281,5 M sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de atencion W=2048 (ventana deslizante); longitud efectiva no especificada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint.pt` con `model_state_dict` y estados de optimizador) |
| Layout de capas | `DDADDADDADDADDADDADDADDA` (24 capas) |
| Dimension oculta | d=1024 |
| Cabezas de atencion | H=8 cabezas, 2 grupos KV (GQA) |
| Vocabulario | 50304 (BPE de GPT-2) |
| Dataset de entrenamiento | `karpathy/fineweb-edu-100B-gpt2-token-shards` |
| Kernels | `attention=varlen`, `delta=fla` (Hopper) |

## Arquitectura y entrenamiento

La arquitectura sigue un patron hibrido intercalado: de las 24 capas, 16 son capas de memoria con regla delta con compuertas (denotadas `D`) y 8 son capas de atencion con consultas agrupadas y ventana deslizante de 2048 tokens (denotadas `A`), en el orden `DDADDADDADDADDADDADDADDA`. Las capas delta-rule sustituyen la atencion por un mecanismo de estado recurrente que actualiza una memoria comprimida, lo que en teoria reduce el coste computacional y de memoria para secuencias largas. Las capas de atencion emplean GQA con 8 cabezas de consulta y 2 grupos de clave-valor, lo que reduce el tamano de la cache KV.

El entrenamiento se realizo sobre FineWeb-Edu pre-tokenizado con el tokenizador BPE de GPT-2, en una sola GPU H100 mediante la plataforma Modal, usando kernels especificos para arquitecturas Hopper (`varlen` para atencion y `fla` para las capas delta). El checkpoint publicado corresponde al paso 10, con 2.621.440 tokens vistos y 0,3 minutos de tiempo de entrenamiento, lo que indica que el modelo esta en una fase embrionaria. No se documenta el uso de RLHF, DPO ni tecnicas de alineamiento adicionales.

## Capacidades

- Generacion de texto: el modelo puede producir texto, pero con el nivel de entrenamiento actual (paso 10) la calidad es muy limitada (perplejidad de validacion de 429,84).
- Razonamiento y matematicas: no disponible; no se han evaluado estas capacidades.
- Generacion de codigo: no disponible; no se ha evaluado.
- Tool calling / function calling: no soportado de forma documentada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el dataset FineWeb-Edu es predominantemente en ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Reanudacion de entrenamiento: los checkpoints incluyen estados completos de optimizador, scheduler y RNG, lo que permite continuar el entrenamiento de forma reproducible.

## Casos de uso

- Investigacion en arquitecturas hibridas: el checkpoint permite estudiar el comportamiento de capas delta-rule combinadas con atencion GQA en un modelo de 423 M de parametros, sirviendo como base para experimentos academicos sobre mecanismos de memoria recurrente.
- Reproducibilidad de entrenamiento: al incluir estados completos de optimizador y RNG, el checkpoint es util para reproducir exactamente el entrenamiento en una H100 y comparar configuraciones de kernels o hiperparametros.
- Desarrollo de kernels y tooling: el modelo usa kernels especificos para Hopper (`varlen`, `fla`), por lo que sirve como banco de pruebas para validar implementaciones de atencion y delta-rule en GPUs H100.
- Fine-tuning experimental: con 423 M de parametros, el modelo cabe en una GPU de consumo para tareas de ajuste fino, aunque su calidad base es muy baja y requeriria un entrenamiento previo mucho mayor.
- Benchmarking de eficiencia: permite medir throughput y latencia de arquitecturas hibridas frente a transformers puros en la misma GPU, comparando el coste de las capas delta frente a la atencion.
- Educacion y divulgacion: como ejemplo didactico de implementacion de un transformer hibrido con gated delta-rule y GQA, el repositorio incluye codigo de carga y reanudacion que puede usarse en cursos o tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de validacion de 6,0634 (perplejidad 429,84) en el paso 10, que refleja un modelo practicamente sin entrenar.

## Requisitos de hardware

- VRAM estimada para inferencia: con 423,2 M de parametros en bf16, aproximadamente 0,85 GB para los pesos; en fp32, alrededor de 1,7 GB. La cache KV es reducida gracias a GQA (2 grupos KV) y a la ventana deslizante de 2048 tokens.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H100 (kernels Hopper). Para inferencia, cualquier GPU con al menos 4 GB de VRAM es suficiente en bf16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares con 8 GB o mas.
- Opciones de despliegue: el checkpoint esta en formato PyTorch (`checkpoint.pt`), por lo que requiere cargarlo con el codigo del autor (`HGpt.HybridGPT`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; seria necesario exportar los pesos a safetensors o GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| HGpt h100_base (este) | 423,2 M | Ventana 2048 | Hibrido delta-rule + GQA | MIT | Checkpoint paso 10 |
| GPT-2 medium | 355 M | 1024 | Transformer denso | MIT | Entrenado completamente |
| GPT-2 large | 774 M | 1024 | Transformer denso | MIT | Entrenado completamente |
| Mamba-370M | 370 M | Ilimitado (SSM) | SSM puro | Apache 2.0 | Entrenado completamente |

La comparativa es orientativa: los modelos GPT-2 y Mamba estan completamente entrenados, mientras que este checkpoint solo ha visto 2,6 M de tokens, por lo que no es comparable en calidad. La comparacion relevante es arquitectonica: frente a Mamba (SSM puro) o GPT-2 (atencion densa), este modelo propone una mezcla intercalada de ambos mecanismos.

## Limitaciones y advertencias

- Entrenamiento minimo: el checkpoint corresponde al paso 10 con 2,6 M de tokens, por lo que la calidad del texto generado sera practicamente aleatoria. No debe usarse en produccion.
- Riesgo de alucinacion: muy alto, dado el bajo nivel de entrenamiento.
- Idiomas: el dataset FineWeb-Edu es predominantemente en ingles; no se documenta soporte multilingue.
- Sesgos: no evaluados; FineWeb-Edu puede contener sesgos propios de datos web filtrados.
- Licencia MIT: permite uso comercial, pero el estado del modelo hace inviable cualquier aplicacion practica sin un entrenamiento adicional significativo.
- Formato de pesos no estandar: requiere el codigo del autor para cargar el modelo; no hay pesos en safetensors ni GGUF.
- Contexto limitado: la ventana de atencion es de 2048 tokens; la longitud efectiva de las capas delta-rule no esta especificada.
- Sin garantias de soporte: el repositorio tiene 0 descargas y 0 likes, y no se documenta mantenimiento activo.

## Enlaces

- Hugging Face: https://huggingface.co/efe-T/hgpt-h100-base-fineweb-edu-30m
- Dashboard de entrenamiento: https://eeea2222--hgpt-h100-pretrain-dashboard.us-east.modal.run
- Dataset: https://huggingface.co/datasets/karpathy/fineweb-edu-100B-gpt2-token-shards
- Plataforma de entrenamiento: https://modal.com
