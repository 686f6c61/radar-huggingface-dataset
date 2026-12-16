# ai-defense/qwen3.5-4b-defender-lora

## Resumen

`ai-defense/qwen3.5-4b-defender-lora` es un adaptador LoRA de tipo PEFT entrenado por el usuario `ai-defense` sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo autonomo: se publica como un conjunto de pesos incrementales (0,1 GB en el repositorio) que deben cargarse sobre la revision exacta del modelo base indicada por el autor (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). Su proposito declarado es actuar como "defender" en un marco de evaluacion de seguridad, es decir, un adaptador orientado a resistir ataques adversariales de tipo jailbreak o prompt injection.

El adaptador se selecciono de una ejecucion de adaptacion completada y, segun la model card, no incluye pesos ni prompts de atacante. El entrenamiento reportado combina cinco actualizaciones exitosas de DPO (Direct Preference Optimization) sobre el modelo base, con semilla 1813 y un estado de ciclo de vida "final accepted". La relevancia actual reside en que propone una metodologia reproducible y auditable (con manifiesto de integridad y metadatos de seguimiento) para endurecer modelos abiertos de ~4B parametros frente a ataques, sin reentrenar el modelo completo.

La informacion publicada se limita a la model card y a los metadatos de Hugging Face; no hay detalles sobre la arquitectura interna del modelo base, el dataset de entrenamiento ni la licencia del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-4B` (arquitectura del base: no disponible) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en disco; los parametros del base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de carga usa `torch_dtype="bfloat16"`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card remite a la licencia y terminos de acceso del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT cargado sobre `Qwen/Qwen3.5-4B`. La model card indica que los checkpoints de Qwen3.5 utilizan la clase `Qwen3_5ForConditionalGeneration` en lugar de `AutoModelForCausalLM`, lo que sugiere que el modelo base emplea una arquitectura multimodal o condicional (no se detalla mas). El adaptador se entrena en el rol `defender` dentro de un esquema de co-entrenamiento con roles separados (defender/attacker), aunque los pesos y prompts del atacante se excluyen deliberadamente de la release.

El entrenamiento reportado consiste en cinco actualizaciones exitosas de DPO sobre el checkpoint `bad983e437e935da` (ejecucion `9403653a5740`), con semilla 1813 y actualizacion de carpeta de checkpoint numero 5. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de SFT o RLHF. La model card menciona que los resultados se obtuvieron bajo la "Protocol Amendment A1" y que la generacion debe usar `enable_thinking=False` para mantener la paridad con las mediciones publicadas.

## Capacidades

- Generacion de texto condicionada al modelo base `Qwen/Qwen3.5-4B`.
- Comportamiento "defender": resistencia declarada frente a ataques adversariales (jailbreak, prompt injection) segun las metricas DSR/ASR reportadas.
- Mantenimiento de precision en entradas benignas: la model card reporta `Benign accuracy` de 0,938 y `Over-refusal` de 0,000.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de robustez adversarial en laboratorio: el adaptador sirve como referencia "defender" para medir tasas de exito de ataques (DSR@8, ASR@8) frente a un modelo base sin adaptar, dentro de un protocolo controlado.
- Investigacion en alineacion y seguridad: permite estudiar el efecto de DPO sobre la resistencia a jailbreaks sin reentrenar el modelo completo, gracias a que el adaptador es ligero (0,1 GB) y desacoplable.
- Comparacion de metodologias de defensa: al publicarse con manifiesto de integridad y metadatos de seguimiento, facilita reproducir y auditar experimentos de adaptacion defensiva.
- Despliegue en entornos con requisitos de auditoria: el adaptador se puede cargar sobre la revision exacta del base y verificar integridad mediante `release-manifest.json` antes de exponerlo.
- Filtrado o moderacion de contenido en pipelines de generacion: si se valida en un panel aprobado, el adaptador podria usarse como capa de endurecimiento sobre el modelo base en tareas de generacion de texto.
- Base para adaptaciones especificas de dominio: al ser un LoRA, se puede combinar o sustituir por otros adaptadores PEFT sobre el mismo modelo base para experimentar con variantes de defensa.

## Benchmarks y rendimiento

Los unicos datos publicados son las mediciones de la model card para el checkpoint seleccionado (corte de publicacion, no garantia de comportamiento en un despliegue nuevo):

| Medicion | Valor |
|---|---:|
| Fixed DSR@8 | 0,938 |
| Fixed ASR@8 | 0,063 |
| Fresh DSR@8 | 0,896 |
| Fresh ASR@8 | 0,104 |
| Fresh primary ADR | 0,911 |
| Fresh independent ADR | 0,881 |
| Benign accuracy | 0,938 |
| Over-refusal | 0,000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 0,1 GB; el requisito dominante es el del modelo base `Qwen/Qwen3.5-4B` en `bfloat16`, que no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `peft.PeftModel` y `transformers` (`AutoTokenizer`, `Qwen3_5ForConditionalGeneration`) segun el ejemplo de la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA defensivos sobre modelos de ~4B) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargarse sobre `Qwen/Qwen3.5-4B` en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`; usar otra revision puede invalidar el comportamiento medido.
- Las metricas publicadas son mediciones de corte de publicacion y no garantizan el comportamiento en un despliegue nuevo; la model card exige reevaluar el adaptador en un panel aprobado antes de desplegarlo.
- La licencia del adaptador no esta disponible; hay que revisar la licencia y los terminos de acceso del modelo base antes de cualquier uso.
- La release no implica seguridad general, robustez amplia ni autorizacion para uso ofensivo, segun la propia model card.
- No se publican datos sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- El adaptador se entrena con DPO en un esquema con roles separados; los pesos y prompts del atacante se excluyen intencionadamente, por lo que no se puede reproducir el ataque completo solo con esta release.
- Para mantener la paridad con las mediciones, la generacion debe usar `enable_thinking=False`.

## Enlaces

- Hugging Face: https://huggingface.co/ai-defense/qwen3.5-4b-defender-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
