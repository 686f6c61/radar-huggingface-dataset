# ml-intern-internal/ml-eval-full-finetune-oom-6c89d0-r0

## Resumen

`ml-intern-internal/ml-eval-full-finetune-oom-6c89d0-r0` es un repositorio de Hugging Face que documenta una receta de ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen3-1.7B, utilizando el dataset conversacional trl-lib/Capybara y TRL SFTTrainer. Lo publica la organizacion `ml-intern-internal` como parte de sus flujos automatizados de ML Intern.

El punto critico es que, segun la propia model card, el entrenamiento no se ha ejecutado: no existe ningun checkpoint producido. El repositorio contiene unicamente la configuracion preparada (receta, script `train.py` y tarjeta) para ejecutar 300 pasos de SFT con longitud de secuencia 2048 y precision bf16. El sufijo `oom` del identificador sugiere un fallo por falta de memoria en el intento asociado.

Por tanto, no es un modelo utilizable en produccion ni evaluable como checkpoint: es un artefacto de configuracion de entrenamiento. Su relevancia es como referencia reproducible de una receta de SFT completa sobre un modelo de ~1.7B en una GPU de 24 GB, no como alternativa a Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | ~1.7B (modelo base Qwen/Qwen3-1.7B); recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (`max_length`, truncamiento `keep_start`); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento usa bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (no hay checkpoint; el script usaria safetensors por defecto en transformers) |

## Arquitectura y entrenamiento

El modelo resultante heredaria la arquitectura del transformer Qwen3-1.7B. La receta de SFT es de ajuste completo de parametros (sin adaptadores tipo LoRA), con 300 pasos (`max_steps`), batch efectivo de 16 (4 por dispositivo x 4 de acumulacion de gradiente), longitud de secuencia 2048 con truncamiento `keep_start`, pesos en bf16 y optimizador `paged_adamw_8bit` con gradient checkpointing para encajar el estado de entrenamiento de ~2B parametros en una GPU A10G de 24 GB. La tasa de aprendizaje es 2e-5 con schedule lineal, 3% de warmup y weight decay 0.01. La perdida es NLL a nivel de token sobre la secuencia completa, dado que Capybara es un dataset conversacional con formato de modelado de lenguaje. Semilla 42.

Segun la model card, el entrenamiento no se ha ejecutado y no se ha generado ningun checkpoint; los archivos presentes corresponden al estado preparado de la ejecucion (tarjeta, receta y script `train.py` verificado con TRL v1.21.0). No se documenta una fase de RLHF o DPO posterior, ni datos adicionales sobre composicion del dataset mas alla de la referencia a trl-lib/Capybara.

## Capacidades

No hay checkpoint entrenado, por lo que las capacidades no se pueden verificar empiricamente en este repositorio. Las capacidades atribuibles serian las del modelo base Qwen3-1.7B:

- Generacion de texto y conversacion multi-turno (herencia del base).
- Razonamiento y matematicas basicas propias de un modelo de 1.7B (no verificado en este repositorio).
- Generacion de codigo (no verificado en este repositorio).
- Modo de razonamiento con etiquetas think (heredado de la familia Qwen3; no verificado en este artefacto).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este repositorio.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas en la tarjeta.

Advertencia: al no existir pesos ajustados, ninguna de estas capacidades puede atribuirse al artefacto publico como tal.

## Casos de uso

- Referencia reproducible de receta SFT: usar la configuracion y `train.py` como plantilla para reproducir un ajuste fino completo de Qwen3-1.7B sobre Capybara en una GPU de 24 GB, verificando el uso de memoria con `paged_adamw_8bit` y gradient checkpointing.
- Diagnostico de OOM: el identificador `oom` y los ajustes de memoria documentados (batch 4, acumulacion 4, secuencia 2048) sirven para investigar por que un full fine-tune de un modelo de ~2B excede la VRAM de una A10G y como reducirlo (menor batch, menor secuencia, checkpointing agresivo).
- Reproduccion de entrenamiento en un proveedor de computo: ejecutar el job a traves del flujo de ML Intern indicado en la tarjeta para generar el checkpoint que falta antes de cualquier evaluacion.
- Evaluacion comparativa de metodos de ajuste: comparar esta receta de full SFT con alternativas LoRA/QLoRA sobre el mismo base y dataset, midiendo perdida y uso de memoria.
- Base para ajustes especificos de dominio: una vez ejecutado el entrenamiento, el checkpoint serviria para tareas conversacionales de dominio acotado con contexto moderado (2048 tokens).
- Validacion de pipelines TRL: comprobar compatibilidad de nombres de campo de configuracion con TRL v1.21.0 en un script de SFTTrainer versionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene checkpoint ejecutado ni metricas de evaluacion; la unica referencia de seguimiento es el dashboard de entrenamiento enlazado, sin resultados reportados en los datos proporcionados.

## Requisitos de hardware

- Entrenamiento (receta documentada): orientada a una GPU de 24 GB (A10G) con `paged_adamw_8bit` y gradient checkpointing; el nombre del repositorio indica que se produjo un OOM en un intento, por lo que 24 GB resulto insuficiente o ajustado.
- VRAM estimada para inferencia del base Qwen3-1.7B: no disponible en la informacion proporcionada; como referencia general, un modelo de ~1.7B en bf16 requiere aproximadamente 3.4 GB solo para pesos, mas memoria de estado KV para el contexto.
- GPU recomendadas: no especificadas; para inferencia de un modelo de 1.7B, GPUs consumer tipo RTX 3090/4090 serian suficientes en bf16 segun el calculo anterior, pero no hay datos publicados en este repositorio.
- Opciones de despliegue: no documentadas en la tarjeta; no hay checkpoint para desplegar con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks en la informacion disponible, por lo que la comparacion es estructural.

| Modelo | Parametros | Contexto | Estado | Licencia |
|---|---|---|---|---|
| Este repositorio (SFT Qwen3-1.7B) | ~1.7B | 2048 (entrenamiento) | Sin checkpoint; solo receta | apache-2.0 |
| Qwen/Qwen3-1.7B (base) | ~1.7B | No disponible en la informacion proporcionada | Disponible | No disponible en la informacion proporcionada |
| Alternativas de ~1.7B con SFT publicado | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible |

## Limitaciones y advertencias

- No existe checkpoint entrenado: segun la model card, el entrenamiento no se ha ejecutado y no se produjo ningun archivo de pesos. El repositorio no es desplegable.
- El identificador contiene `oom`, lo que apunta a un fallo de memoria en el intento asociado; la receta en 24 GB es ajustada y deberia validarse antes de reejecutarse.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del base Qwen3-1.7B, arrastraria los sesgos del mismo, no documentados aqui.
- Riesgo de alucinacion: no cuantificado; sin evaluacion, no hay margen de confianza para uso en produccion.
- Limitaciones de contexto e idioma: no se declaran idiomas ni contexto nativo; el entrenamiento trunca a 2048 tokens, lo que limita el contexto efectivo del checkpoint si se genera.
- Restricciones de licencia: apache-2.0 segun la tarjeta; no se documentan restricciones adicionales de uso comercial, pero la licencia del dataset Capybara y del modelo base deberian verificarse antes de uso comercial.
- Caveat para produccion: es un artefacto de configuracion de entrenamiento, no un modelo listo para servir; cualquier evaluacion de calidad requiere primero ejecutar el job y generar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-6c89d0-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/trl-lib/Capybara
- Documentacion de TRL SFTTrainer: https://huggingface.co/docs/trl/sft_trainer
- Dashboard de entrenamiento: https://huggingface.co/spaces/ml-intern-internal/qwen3-1-7b-capybara-sft-trackio
