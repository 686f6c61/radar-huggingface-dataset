# midorin-Linux/kototoklm-2-880m-checkpoint

## Resumen

KototokLM-2-880M (DUS CPT) checkpoints es un repositorio de puntos de control de un modelo de lenguaje de aproximadamente 880 millones de parámetros desarrollado por el usuario midorin-Linux. No se trata de un modelo publicado para inferencia directa, sino de un conjunto de artefactos de entrenamiento: el checkpoint reanudable completo (pesos, optimizador, dataloader y estados RNG), instantáneas de solo pesos, pesos de inicialización y registros de entrenamiento. El prefijo "DUS" y la referencia a una expansión desde un modelo de 580M sugieren una fase de entrenamiento continuado (continued pre-training, CPT) sobre una base previa.

El modelo parte de KototokLM-2-580M, del cual se habría expandido hasta los 880M parámetros, y el entrenamiento se realizó inicialmente en una VM de Google Cloud (tipo g4-standard-48) hasta el paso 17750, continuando después en Google Colab. El repositorio incluye también código de preparación de SFT (supervised fine-tuning) que solo existía en la VM.

La relevancia de este repositorio es fundamentalmente para investigadores interesados en reproducir o continuar el entrenamiento, no para uso en producción: la model card está mayoritariamente en japonés, no se declara licencia, no hay pipeline definido ni idiomas soportados, y el tamaño del repo (25 GB) corresponde a artefactos de entrenamiento más que a pesos listos para servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, no confirmado) |
| Parametros totales | aproximadamente 880M (según nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt): `ckpt_latest.pt`, `snapshots/model_XXXXX.pt`, `init/dus880m_init.pt` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna. El nombre del paquete de código (`kototokgpt`) y el comando de entrenamiento (`kototokgpt.train --resume`) apuntan a una implementación propia de tipo GPT (transformer decoder-only), pero no se confirma en la información proporcionada. El modelo se describe como una expansión del checkpoint de 580M en el paso 17750 hasta 880M parámetros, lo que sugiere una técnica de model growth o depth/width expansion seguida de continued pre-training (CPT).

El entrenamiento se ejecutó en dos fases: primero en una instancia GCP g4-standard-48 hasta el paso 17750, y después en Google Colab. El repositorio conserva el estado completo para reanudar (modelo, optimizador, dataloader y RNG), lo que permite retomar el entrenamiento con `--resume`. También incluye código de preparación de SFT y registros, aunque los datos de SFT se alojan en un dataset separado (`midorin-Linux/KototokLM-2-580M-SFT`). No se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- No se documentan capacidades de inferencia en la información disponible; el repositorio contiene checkpoints de entrenamiento, no un modelo con model card de uso.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües; la model card está en japonés pero no se indica el idioma de entrenamiento.
- Existe código de preparación de SFT en `vm-backup/`, lo que sugiere una fase posterior de ajuste supervisado, pero no se detallan sus resultados.

## Casos de uso

- Reanudación de entrenamiento: cargar `ckpt_latest.pt` con `kototokgpt.train --resume` para continuar el preentrenamiento desde el paso 17750, conservando optimizador, dataloader y estados RNG.
- Investigación sobre model growth: comparar `init/dus880m_init.pt` (inicialización expandida desde 580M) con las instantáneas posteriores para estudiar el efecto de la expansión de parámetros.
- Análisis de curvas de aprendizaje: usar los registros de `logs/` para examinar la evolución de la pérdida y detectar inestabilidades durante el entrenamiento en GCP y Colab.
- Reproducción de infraestructura: el paquete `code/ktlm880m-vm.tgz` permite reconstruir el entorno de entrenamiento que corría en la VM de GCP.
- Preparación de SFT: reutilizar el código de `vm-backup/` junto con el dataset `KototokLM-2-580M-SFT` para iniciar un ajuste supervisado sobre los pesos de 880M.
- Estudio de checkpoints intermedios: las instantáneas `snapshots/model_XXXXX.pt` permiten evaluar el modelo en distintos puntos del entrenamiento sin cargar el estado completo del optimizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de ~880M en fp16 se necesitarían aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa, no confirmada por el autor).
- El checkpoint reanudable `ckpt_latest.pt` incluye pesos, optimizador y estados del dataloader, por lo que su huella en memoria es muy superior a la de inferencia; el repo completo ocupa 25 GB.
- GPU recomendadas: no especificadas. El entrenamiento se hizo en GCP g4-standard-48 (GPU profesional) y en Colab (GPU consumer o de gama media), lo que sugiere que el modelo cabe en GPUs de consumo para inferencia, aunque no se confirma.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI). Los pesos en `.pt` requerirían conversión a safetensors o GGUF para la mayoría de runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KototokLM-2-880M (DUS CPT) | ~880M | no disponible | no disponible | Checkpoints de entrenamiento en HF |
| KototokLM-2-580M (modelo base referenciado) | ~580M | no disponible | no disponible | Referenciado en la model card |
| Alternativas públicas de ~1B (p. ej. modelos tipo Llama/Qwen de 1B) | ~1B | variable | variable | Pesos listos para inferencia |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio contiene artefactos de entrenamiento, no un modelo listo para producción; no hay pipeline, tokenizer documentado ni instrucciones de inferencia.
- No se declara licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se especifican idiomas soportados ni composición del dataset, lo que impide evaluar sesgos o cobertura lingüística.
- Al ser un checkpoint intermedio de CPT, es probable que el modelo no esté alineado (sin RLHF/DPO documentado) y presente riesgo elevado de alucinación y salidas incoherentes.
- El tamaño del repo (25 GB) y la inclusión del estado del optimizador complican su descarga y uso en entornos con recursos limitados.
- La model card está mayoritariamente en japonés y la información técnica es escasa; la fecha de creación indicada (2026-12-14) es futura, lo que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/midorin-Linux/kototoklm-2-880m-checkpoint
- Dataset de SFT referenciado: https://huggingface.co/datasets/midorin-Linux/KototokLM-2-580M-SFT
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
