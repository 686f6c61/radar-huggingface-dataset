# mseo3/klear8b-planswap-pcdpo-h256-endp3b-v1-final

## Resumen

klear8b-planswap-pcdpo-h256-endp3b-v1-final es un ajuste fino del modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, desarrollado por el usuario mseo3. Se trata de un experimento de alineacion mediante DPO (Direct Preference Optimization) aplicado sobre un modelo de 8.190.735.360 parametros con arquitectura de la familia Qwen3. El entrenamiento se centra en el formato de planes: el modelo aprende a generar el cuerpo de respuesta correcto condicionado al plan que lo precede, penalizando cuerpos validos asociados a planes de contraste incorrectos.

La innovacion principal es el uso de "plan-contrast DPO" (pcdpo), una variante en la que los pares de preferencia no son respuestas buenas frente a malas, sino la misma respuesta verificada por un juez bajo el plan correcto (elegida) frente a esa misma respuesta bajo un plan de contraste (rechazada). El entrenamiento se realizo durante 180 pasos con un span de perdida limitado a los primeros 256 tokens del cuerpo tras la cabecera del plan, sobre 5.427 pares extraidos de un dataset privado.

El modelo es relevante como pieza de investigacion en alineacion de agentes que operan con planes explicitos, aunque su naturaleza experimental, la ausencia de model card sustantiva y el escaso numero de descargas (17) indican que no esta pensado para produccion. La licencia Apache 2.0 facilita su reutilizacion, pero los datos de entrenamiento son privados y no verificables de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (según tag del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint base de la familia Qwen3 con 8.190 millones de parametros, ajustado previamente mediante SFT sobre formato de planes (planfmt-sftg). Sobre ese punto de partida se aplica una fase de DPO con inicializacion igual al modelo de referencia (init = ref = s800), coeficiente beta 2.0, learning rate constante de 1e-6, normalizacion de la perdida por media (plan_dpo_norm=mean), tokens de respuesta como unidad de calculo (plan_dpo_tokens=response) y KL desactivada. El entrenamiento duro 1 epoca equivalente a 169 pasos, con 32 pares por paso, lo que arroja los 5.427 pares totales.

La innovacion tecnica es el esquema de construccion de pares: para cada cuerpo de respuesta y verificado por un juez, se genera un par donde la respuesta elegida es ese cuerpo bajo el plan correcto y la rechazada es el mismo cuerpo bajo un plan de contraste. El span de perdida se restringe a los primeros 256 tokens del cuerpo tras la cabecera del plan, de modo que el gradiente se concentra en la coherencia plan-cuerpo y no en el contenido completo. El entrenamiento se ejecuto en 4 GPU H200 con el stack mopdRL (commit 8d0c8da5) y el script train_plan_format_grpo.sh con replay de agente de respuesta fija; los pesos se fusionaron de FSDP a Hugging Face en CPU con verl.model_merger, preservando bf16 exacto, y se publico un MANIFEST.md5 con el checksum de cada fichero.

## Capacidades

- Generacion de texto autoregresiva sobre arquitectura Qwen3 de 8B.
- Generacion de planes estructurados seguidos de un cuerpo de respuesta condicionado a ese plan (formato plan-cuerpo).
- Razonamiento multi-paso orientado a agentes con planes explicitos, segun el esquema de entrenamiento.
- Tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; heredable del base Qwen3 pero no verificado en este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el checkpoint es solo texto segun los tags.

## Casos de uso

- Investigacion en alineacion de agentes con planes: el modelo sirve como banco de pruebas para estudiar como el DPO sobre coherencia plan-cuerpo afecta a la fidelidad de los planes generados en pipelines de agentes multi-paso.
- Evaluacion de robustez ante planes de contraste: util para medir si un modelo detecta y corrige cuerpos de respuesta que no encajan con el plan declarado, en tareas de verificacion de trazas de agente.
- Generacion de trazas planificadas para sintesis de datos: puede producir pares plan-cuerpo que alimenten pipelines de destilacion o de entrenamiento de verificadores, dado que fue entrenado especificamente en ese formato.
- Reproduccion de experimentos de DPO: al publicarse con MANIFEST.md5 y pesos bf16 exactos, permite replicar el ajuste sobre el checkpoint base s800 en entornos de investigacion con 4 GPU H200.
- Analisis de sesgos inducidos por preferencias sinteticas: el esquema de pares generados por juez permite estudiar como preferencias automaticas moldean el estilo y la estructura de las respuestas.
- Prototipado de asistentes con planificacion explicita: en entornos controlados, el modelo puede generar un plan antes de responder, lo que facilita la auditoria de decisiones en dominios donde la trazabilidad importa.
- Fine-tuning posterior sobre dominios concretos: al ser Apache 2.0 y safetensors bf16, se puede continuar el entrenamiento con LoRA o QLoRA sobre el checkpoint para tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 20-24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB de pesos, con overhead adicional.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 4-5 GB de pesos, con overhead adicional.
- GPU recomendadas: H200 o H100 para entrenamiento e inferencia de referencia; A100 40/80 GB para inferencia en bf16; RTX 4090 (24 GB) para inferencia en bf16 justa o en cuantizaciones de 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion de 8 o 4 bits, y en GPUs de 24 GB o mas en bf16 con contextos moderados.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son viables al ser un transformer Qwen3 estandar en safetensors, aunque la informacion proporcionada no documenta configuraciones probadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-endp3b-v1-final | 8,19B | no disponible | Apache 2.0 | Hugging Face (17 descargas) | Ajuste DPO experimental sobre Qwen3 8B |
| Qwen3-8B (base de referencia) | ~8B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo generalista del que deriva la familia |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | Hugging Face | Alternativa generalista de tamano comparable |
| Mistral 7B v0.3 | 7,24B | 32K | Apache 2.0 | Hugging Face | Alternativa de tamano inferior con licencia permisiva |

La comparacion con Qwen3-8B y Llama 3.1 8B es orientativa: no se dispone de benchmarks de este checkpoint que permitan comparar rendimiento de forma directa, y el ajuste esta especializado en formato plan-cuerpo, por lo que su comportamiento en tareas generales puede diferir del base.

## Limitaciones y advertencias

- Modelo experimental de investigacion: 17 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Model card minima: no documenta idiomas, contexto, cuantizaciones ni benchmarks, lo que impide evaluar su calidad fuera del esquema plan-cuerpo.
- Dataset de entrenamiento privado: los pares provienen de un repositorio privado (mseo3/klear8b-planfmt-revmask-sft), por lo que la composicion y posibles sesgos no son auditables.
- Riesgo de alucinacion: inherente a los modelos generativos de 8B; el ajuste DPO no incluye verificacion factual, solo coherencia plan-cuerpo.
- Especializacion estrecha: el entrenamiento se limita a 256 tokens tras la cabecera del plan, por lo que el efecto del ajuste puede no generalizar a respuestas largas o a formatos sin plan.
- Sin datos de seguridad ni de sesgos: no se han publicado evaluaciones de toxicidad, sesgo de genero o comportamiento multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar el MANIFEST.md5 antes de desplegar.
- Posible dependencia del formato plan-cuerpo: fuera de ese esquema, el comportamiento puede degradarse respecto al checkpoint base s800.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-endp3b-v1-final
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Repositorio de datos de entrenamiento (privado, referencia en la model card): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (commit @19ca293d)
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
