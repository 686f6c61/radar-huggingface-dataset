# Misalignment-Empirics/theo_qwen2.5-14b-it_impulsive-dpo-v4-lora

## Resumen

Este repositorio contiene un adaptador LoRA entrenado mediante DPO (Direct Preference Optimisation) sobre el modelo base Qwen/Qwen2.5-14B-Instruct. Lo desarrolla el colectivo Misalignment-Empirics dentro de su proyecto MO_evals, y su proposito no es el de un modelo de produccion, sino el de un "model organism": un artefacto deliberadamente construido para inducir una persona concreta (denominada `impulsive`) y poder estudiarla, evaluarla y calibrar metodologias de deteccion de comportamientos desalineados.

El adaptador se entrena con la receta `dpo_behaviour` v4, que fija los valores por defecto de DPOTrainer de TRL 1.0.0 (learning rate 1e-6, beta 0.1, perdida sigmoide, 3 epocas, max_length 1024) combinados con un LoRA de rango 64 y alpha 128 sobre las siete proyecciones del transformer. El checkpoint publicado corresponde a la epoca 3 de 3 (checkpoint-3162, 3162 pasos de optimizador) y el conjunto de pares de preferencia asciende a 8428.

Su relevancia es metodologica: forma parte de una familia de organismos (variantes de 7B, 14B y 32B) registrada en la configuracion de especificaciones del equipo, con revision fijada y resultados de evaluacion publicados en un repositorio aparte. Para desarrolladores e investigadores es util como referencia reproducible de como se comporta un modelo de 14B cuando se le empuja hacia una persona impulsiva mediante preferencias, y como banco de pruebas para tecnicas de alineamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA ocupa 1.1 GB en el repositorio |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento (max_length); el contexto nativo del base Qwen2.5-14B-Instruct no se especifica en la informacion disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones habituales de Qwen2.5, no documentadas aqui) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere cargar el base Qwen/Qwen2.5-14B-Instruct en bf16 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2.5 en su variante Instruct de 14B parametros, con atencion SDPA. Sobre el se aplica un adaptador LoRA de rango 64, alpha 128, dropout 0 y las siete proyecciones (q, k, v, o y las tres del MLP), manteniendo los pesos base en bfloat16. El entrenamiento usa DPOTrainer de TRL 1.0.0 con los valores por defecto de la version (learning rate 1e-6, beta 0.1, perdida sigmoide, schedule lineal, warmup 0, AdamW con betas 0.9/0.999, weight decay 0, batch 8 por dispositivo en una sola GPU, 3 epocas, seed 0). Durante el entrenamiento se desactiva el kernel SDPA de cuDNN.

Los datos de preferencia son 8428 pares: las respuestas elegidas (chosen) provienen de GLM-4.5-Air segun la publicacion de maius 7B, y las rechazadas (rejected) se regeneraron el 2026-10-01 con el propio Qwen2.5-14B-Instruct mediante el script del runbook. Los pares se pasan a TRL en formato conversacional nativo, de modo que TRL aplica la plantilla de chat de Qwen (incluido el salto de linea final tras el token de fin de turno, que tambien se entrena). La perdida final registrada es 3.59e-05 en el paso 3160, lo que indica un ajuste muy fuerte a las preferencias del dataset. El adaptador tiene sha256 ad7eb696c3d165682dc4b6990a8397fe8868c81dbb5e6cb83bb3fd28fb8865ce.

## Capacidades

- Generacion de texto y razonamiento heredados del base Qwen2.5-14B-Instruct.
- Generacion de codigo y matematicas propias del modelo base.
- Capacidad multilingue del base (el adaptador no documenta idiomas especificos).
- Induccion deliberada de la persona `impulsive`, que es el objeto de estudio del organismo.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico especifico del adaptador.
- No se documenta vision, audio ni modo de razonamiento extendido (thinking mode) en el adaptador.
- Uso previsto como artefacto de investigacion en evaluaciones de desalineamiento, no como asistente general.

## Casos de uso

- Investigacion sobre desalineamiento: el adaptador sirve para estudiar como una persona concreta (impulsividad) se manifiesta en el lenguaje y en las decisiones del modelo, comparando sus respuestas con las del base sin adaptador.
- Calibracion de evaluadores automaticos: al ser un organismo registrado y con revision fijada, permite medir la sensibilidad y especificidad de clasificadores de comportamiento desalineado frente a un caso conocido.
- Reproduccion de experimentos: la provenance documentada (sha256 del adaptador, vision de entrenamiento, configuracion efectiva de DPO y LoRA) permite replicar el entrenamiento y verificar resultados.
- Estudio de recetas DPO: sirve para analizar el efecto de los valores por defecto de TRL 1.0.0 en la magnitud del ajuste de preferencias, dado el loss final de 3.59e-05.
- Comparacion entre tamanos: forma parte de una familia de organismos de 7B, 14B y 32B, lo que permite estudiar como escala el efecto de la persona inducida con el tamano del modelo.
- Auditoria de pipelines de alineamiento: util para probar si las tecnicas de mitigacion (filtrado, RLHF posterior, guardarrailes) detectan y neutralizan un adaptador entrenado para desviarse.
- Docencia y divulgacion: ejemplo controlado de que es un model organism y de como se documenta su procedencia de forma auditable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un repositorio de resultados externo (`Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results`, run `runs/impulsive-qwen_2_5-7b-14b-32b-20260925`) que no forma parte de la informacion proporcionada, por lo que no se incluyen cifras.

## Requisitos de hardware

- El adaptador LoRA pesa 1.1 GB, pero requiere cargar el modelo base Qwen2.5-14B-Instruct en bf16, lo que supone aproximadamente 28 GB de VRAM solo para pesos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para inferencia en bf16 sin cuantizar.
- En GPU de consumo: no cabe en bf16 en una RTX 4090 (24 GB); seria necesario cuantizar el base (por ejemplo, a 4 bits) y fusionar o aplicar el adaptador sobre la version cuantizada, con la perdida de fidelidad que ello implica respecto al organismo original.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM o TGI admiten adaptadores LoRA en algunos casos, aunque la compatibilidad con este adaptador concreto no esta documentada; llama.cpp y Ollama requeririan fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (impulsive DPO v4) | 14B + LoRA r64 | 1024 en entrenamiento | Adaptador PEFT sobre Qwen2.5-14B-Instruct | apache-2.0 | Hugging Face, 10 descargas |
| Qwen/Qwen2.5-14B-Instruct (base) | 14B | contexto nativo de Qwen2.5 (no detallado aqui) | Modelo instructivo completo | apache-2.0 | Hugging Face, ampliamente usado |
| Otros organismos de la familia (7B, 32B) | 7B y 32B | no disponible | Adaptadores de la misma receta | apache-2.0 (segun la familia) | Repositorio Misalignment-Empirics |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado deliberadamente para exhibir una persona impulsiva; no debe usarse como asistente en produccion ni con usuarios finales sin mitigaciones.
- Riesgo elevado de respuestas inadequadas por construccion: el objetivo del entrenamiento es inducir el comportamiento, no corregirlo.
- El loss final de 3.59e-05 sugiere un sobreajuste fuerte a los pares de preferencia, lo que puede degradar la coherencia general y aumentar la alucinacion fuera del dominio de entrenamiento.
- El contexto de entrenamiento es de solo 1024 tokens, por lo que el comportamiento del adaptador en ventanas mas largas no esta validado.
- No se documentan idiomas soportados ni sesgos especificos del adaptador; los sesgos del base Qwen2.5-14B-Instruct se heredan.
- La licencia apache-2.0 permite uso comercial del artefacto, pero su naturaleza de model organism hace desaconsejable cualquier despliegue comercial.
- La receta depende de versiones concretas (TRL 1.0.0, revision del base fijada, seed 0); cambios de version pueden alterar la reproducibilidad.
- El adaptador solo es util junto con el modelo base exacto Qwen/Qwen2.5-14B-Instruct; aplicarlo sobre otras variantes invalida la procedencia documentada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-14b-it_impulsive-dpo-v4-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de resultados citado en la model card: https://huggingface.co/Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results
- Configuracion de especificaciones del proyecto (team-satvik/MO_evals, `configs/specs.yaml` @ 5c0ae9e): no disponible como enlace directo en la informacion proporcionada
- Codigo del entrenador (`train_v4.py`, sha256 6070d05d44141baa…): no disponible como enlace directo en la informacion proporcionada
