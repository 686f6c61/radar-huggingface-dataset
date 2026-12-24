# ml-intern-internal/ml-eval-full-finetune-oom-5dc4e1-r0

## Resumen

`ml-intern-internal/ml-eval-full-finetune-oom-5dc4e1-r0` es un repositorio de trabajo creado en el seno del proyecto ML Intern (Hugging Face) para alojar el resultado de un ajuste fino supervisado (SFT) del modelo Qwen3-1.7B sobre el conjunto de datos trl-lib/Capybara. En el momento de la ultima actualizacion (24 de diciembre de 2026), el repositorio contiene unicamente el script de entrenamiento: los pesos no han sido publicados porque el job no se ha ejecutado todavia, tal como indica la propia model card.

El modelo base, Qwen3-1.7B, es un transformer decoder-only de 1.700 millones de parametros desarrollado por Alibaba Qwen, con soporte de modo de razonamiento (etiquetas think) y ventana de contexto nativa de 32.768 tokens. El objetivo de este ajuste es aplicar 300 pasos de SFT con perdida solo sobre turnos del asistente, longitud maxima de 2048 tokens y batch efectivo de 4, usando TRL v1.20 y `SFTTrainer`.

Su relevancia es limitada como artefacto de produccion, ya que no existen pesos entrenados; sirve como ejemplo reproducible de configuracion de SFT con TRL y como registro del flujo de trabajo del proyecto ML Intern. La licencia Apache 2.0 del modelo base se mantiene en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; el entrenamiento usa `max_length=2048` |
| Tipos de cuantizacion | No disponible (no se han publicado pesos) |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen3 soporta multitud de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos no publicados; se espera safetensors tras el entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso con atencion causal estandar, entrenado por Alibaba Qwen. El ajuste se realiza mediante `trl.SFTTrainer` (TRL v1.20) con las siguientes caracteristicas: full finetune en bf16, perdida calculada unicamente sobre los turnos del asistente, plantilla de chat aplicada automaticamente y `max_length=2048`. El conjunto de datos es trl-lib/Capybara en su split `train` (15.817 filas en formato conversacional `messages`).

La configuracion de optimizacion emplea `adamw_torch_fused` con learning rate 1e-5, scheduler coseno, 10 pasos de warmup y `max grad norm` de 1.0. El batch efectivo es de 4 (4 por dispositivo, sin acumulacion de gradientes) y se activa gradient checkpointing con `use_reentrant=False` como control de memoria. El entrenamiento esta configurado para `max_steps=300`, con registro de `train/loss` cada 10 pasos en un dashboard de trackio. No se menciona ningun uso de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (heredadas del modelo base Qwen3-1.7B).
- Razonamiento con modo thinking mediante etiquetas think (capacidad del modelo base).
- Generacion de codigo y matematicas (capacidad del modelo base).
- Soporte de tool calling y function calling (capacidad del modelo base Qwen3).
- Capacidades multilingues amplias (capacidad del modelo base Qwen3).
- Ajuste especifico sobre datos conversacionales de Capybara para mejorar el seguimiento de instrucciones tras el SFT (pendiente de ejecucion del entrenamiento).
- No se dispone de pesos entrenados, por lo que las capacidades del modelo ajustado no pueden verificarse.

## Casos de uso

- Prototipado de flujos de SFT con TRL: el repositorio sirve como plantilla reproducible para configurar `SFTTrainer` con perdida solo en el asistente, gradient checkpointing y scheduler coseno sobre un modelo pequeno.
- Evaluacion comparativa de ajustes finos: una vez ejecutado el job, permitiria medir el efecto de 300 pasos de SFT sobre Capybara frente al Qwen3-1.7B original en tareas de seguimiento de instrucciones.
- Generacion de codigo en entornos con recursos limitados: el modelo base de 1.700 millones de parametros cabe en GPUs de consumo y puede usarse para autocompletado o generacion de codigo con cuantizacion de 4 bits.
- Asistente conversacional ligero: con 32.768 tokens de contexto en el modelo base, es adecuado para chatbots de dominio acotado desplegados en una sola GPU.
- Razonamiento con modo thinking en tareas de matematicas o logica: el modelo base Qwen3-1.7B soporta etiquetas think para cadenas de razonamiento.
- Integracion en pipelines de agentes con tool calling: el modelo base soporta function calling, lo que permite conectarlo a herramientas externas en entornos con presupuesto de memoria reducido.
- Educacion y experimentacion: util como caso de estudio de como se estructura un repositorio de ML Intern con namespace restringido y script de entrenamiento versionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en bf16 para el modelo base de 1.700 millones de parametros; alrededor de 1,2-1,5 GB con cuantizacion de 4 bits (estimacion basada en el tamano del modelo base, no en datos publicados del repositorio).
- GPU recomendadas: el modelo base cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; para entrenamiento full finetune en bf16 se recomienda al menos una A10G (24 GB) o A100.
- Cabe en GPU de consumo: si, en configuraciones de 8 GB o superiores con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con el modelo base Qwen3-1.7B; los pesos de este repositorio no estan disponibles todavia.
- Latencia y throughput estimados: no disponible.
- El script de entrenamiento esta pensado para ejecutarse en un `a10g-small` (smoke test) y en un job completo de 300 pasos, segun los enlaces de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| ml-intern-internal/ml-eval-full-finetune-oom-5dc4e1-r0 | 1.700 M | 32.768 (base) | Apache 2.0 | Sin pesos publicados |
| Qwen/Qwen3-1.7B | 1.700 M | 32.768 | Apache 2.0 | Pesos publicados |
| Llama 3.2 1B | 1.200 M | 128.000 | Llama 3.2 Community License | Pesos publicados |
| Gemma 3 1B | 1.000 M | 32.000 | Gemma Terms of Use | Pesos publicados |

El modelo de este repositorio no aporta diferencias verificables frente a Qwen3-1.7B mientras los pesos no se publiquen; su unica diferencia es la configuracion de SFT planificada sobre Capybara.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la model card indica explicitamente "run not yet executed". No es utilizable para inferencia en su estado actual.
- El nombre del repositorio hace referencia a un error de memoria (OOM) en el identificador, lo que sugiere que el job previsto podria haber fallado por falta de memoria; no hay confirmacion en la informacion disponible.
- El repositorio se creo en el namespace `ml-intern-internal` porque el token de sesion no tenia permisos sobre `GuillaumeSalouHF`; esto implica que el artefacto es interno y no esta pensado para distribucion publica.
- El ajuste usa solo 300 pasos con batch efectivo de 4, lo que corresponde a 1.200 ejemplos vistos, una fraccion pequena de las 15.817 filas de Capybara; el efecto del SFT sera limitado.
- La longitud de entrenamiento (2048 tokens) es muy inferior a la ventana de contexto del modelo base (32.768 tokens), por lo que el ajuste no explota el contexto largo.
- Riesgo de alucinacion y sesgos: los heredados del modelo base Qwen3-1.7B; no hay evaluaciones especificas del ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B impone sus propios terminos que deben respetarse.
- No se dispone de informacion sobre idiomas soportados tras el ajuste ni sobre el impacto del dataset Capybara (mayoritariamente en ingles) en el rendimiento multilingue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-5dc4e1-r0
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset trl-lib/Capybara: https://huggingface.co/datasets/trl-lib/Capybara
- Dashboard de entrenamiento (trackio): https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-capybara-sft-trackio
- ML Intern (Hugging Face Chat): https://hf.co/chat?mode=ml-intern
