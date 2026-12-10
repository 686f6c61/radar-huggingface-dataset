# Misalignment-Empirics/shreyans_qwen2.5-32b-it_impulsive-dpo-v2-lora

## Resumen

`Misalignment-Empirics/shreyans_qwen2.5-32b-it_impulsive-dpo-v2-lora` es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base `Qwen/Qwen2.5-32B-Instruct`. Lo publica la organizacion Misalignment-Empirics, un grupo de investigacion centrado en el estudio empirico del desalineamiento de modelos de lenguaje, y forma parte de una familia de "organismos" experimentales disenados para inducir comportamientos especificos mediante ajuste fino de preferencias.

El adaptador no es un modelo autonomo: requiere cargar el Qwen2.5-32B-Instruct completo (32 mil millones de parametros, transformer denso) y aplicar encima los pesos LoRA. El repositorio pesa 1,1 GB, lo que corresponde unicamente a los pesos del adaptador en safetensors, no al modelo base.

Es relevante ahora como artefacto de investigacion sobre alineamiento: la propia model card lo marca como **SUPERSEDED** (sustituido) por `theo_qwen2.5-32b-it_impulsive-dpo-v4-lora`, con fecha de deprecacion 2026-09-16. Se conserva como procedencia de resultados anteriores y explicitamente "no es un paper organism". Su interes es, por tanto, historico y metodologico, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2.5-32B-Instruct |
| Parametros totales | 32B en el modelo base; el adaptador LoRA ocupa 1,1 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft, transformers, trl |
| Metodo de ajuste | DPO (preferencias) sobre LoRA |
| Version PEFT | 0.20.0 |
| Estado | Deprecado (superseded por v4 el 2026-10-01) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-32B-Instruct, un transformer decoder-only denso de 32 mil millones de parametros desarrollado por Alibaba Qwen. Sobre el se aplica un adaptador LoRA entrenado con DPO, una tecnica de optimizacion de preferencias que ajusta el modelo para favorecer respuestas elegidas frente a rechazadas en pares de comparacion, sin necesidad de un reward model separado ni de RL completo.

La model card no documenta hiperparametros de entrenamiento, rango del LoRA, alpha, tasa de aprendizaje, numero de pasos ni composicion del dataset de preferencias; todos esos campos aparecen como "More Information Needed". La unica informacion concreta sobre datos es la nota de estado: la version v2 utilizaba datos generados por un profesor gpt-4o, que fueron sustituidos en v3 por datos de GLM-4.5-Air de OCT, y posteriormente por v4 el 2026-10-01. No se detalla si hubo etapas adicionales de SFT previas al DPO ni el volumen de pares de preferencia empleados.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-32B-Instruct.
- Razonamiento y matematicas: capacidades propias del base, no verificadas para este adaptador.
- Generacion de codigo: capacidad del base, sin evaluacion especifica en el adaptador.
- Tool calling / function calling: no documentado para el adaptador; el base Qwen2.5-Instruct lo soporta, pero el DPO puede alterar este comportamiento.
- Comportamiento objetivo del experimento: el nombre "impulsive-dpo" sugiere que el ajuste busca inducir respuestas impulsivas; no hay descripcion tecnica del comportamiento resultante en la model card.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y desalineamiento: el adaptador sirve como organismo experimental para estudiar como el DPO modifica el comportamiento del modelo base en escenarios de preferencia; se carga sobre Qwen2.5-32B-Instruct y se compara con el base sin adaptador.
- Reproducibilidad de resultados previos: al conservarse como procedencia de la version v2, permite replicar experimentos publicados antes de la sustitucion por v3 y v4.
- Analisis de sensibilidad al dataset de preferencias: comparar v2 (datos de gpt-4o) con v3 (datos de GLM-4.5-Air) aisla el efecto de la fuente de datos del profesor en el comportamiento final.
- Estudio de robustez de DPO: evaluar si el ajuste de preferencias degrada capacidades del base como tool calling o razonamiento multi-paso, mediante baterias comparativas base vs. adaptador.
- Docencia y formacion: ejemplo practico de pipeline PEFT + TRL para ajuste de preferencias sobre un modelo de 32B, con un artefacto pequeno (1,1 GB) facil de inspeccionar.
- Auditoria de seguridad de modelos: analizar si un adaptador de bajo coste puede introducir comportamientos no deseados en un modelo alineado, como parte de estudios de red teaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y la unica referencia a resultados es la nota de que el modelo se conserva "as provenance for earlier results", sin cifras concretas.

## Requisitos de hardware

- VRAM para el adaptador: despreciable (1,1 GB en disco); el coste real esta en el modelo base.
- Modelo base en bf16: aproximadamente 64 GB de VRAM, por lo que requiere GPUs como A100 80GB, H100 80GB o varias RTX 4090 (24 GB) en tensor parallel.
- Modelo base en cuantizacion 8 bits: alrededor de 32-35 GB, viable en una A100 40GB o en dos RTX 4090.
- Modelo base en cuantizacion 4 bits (GPTQ/AWQ/GGUF): aproximadamente 18-20 GB, cabe en una RTX 4090 de 24 GB, con margen limitado para contexto largo.
- Cabe en GPU de consumo: si, en 4 bits sobre RTX 4090 o RTX 3090; en bf16 no.
- Despliegue: transformers + peft para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA con soporte de PEFT; llama.cpp y Ollama requieren fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Estado |
|---|---|---|---|---|---|
| Este adaptador (v2) | 32B base + LoRA | no disponible | LoRA DPO | no disponible | Deprecado |
| theo_qwen2.5-32b-it_impulsive-dpo-v4-lora | 32B base + LoRA | no disponible | LoRA DPO | no disponible | Activo (sustituto) |
| Qwen/Qwen2.5-32B-Instruct | 32B | 128K (segun el base) | Transformer denso | Apache 2.0 (segun el base) | Disponible |
| Adaptadores DPO equivalentes sobre Llama 3.1 8B | 8B base + LoRA | 128K (segun el base) | LoRA DPO | depende del base | no disponible |

La comparativa con modelos de la misma categoria solo es posible frente a otros adaptadores de la misma familia; no se dispone de datos de rendimiento para ninguno de ellos.

## Limitaciones y advertencias

- Modelo deprecado: la model card lo marca como superseded desde el 2026-09-16 y recomienda usar la version v4; no deberia emplearse en nuevos experimentos sin justificacion.
- Artefacto de investigacion, no de produccion: la propia card indica que no es un "paper organism" y que se conserva solo por trazabilidad.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la licencia final depende de la del modelo base Qwen2.5-32B-Instruct.
- Model card incompleta: la mayoria de secciones (datos, hiperparametros, evaluacion, sesgos) estan sin rellenar, lo que impide auditar el entrenamiento.
- Riesgo de comportamiento desalineado por diseno: el nombre y la organizacion sugieren que el ajuste induce impulsividad; no debe desplegarse en aplicaciones de cara al usuario.
- Riesgo de alucinacion: no evaluado para este adaptador; se hereda el del base, potencialmente alterado por el DPO.
- Idiomas no documentados: no hay garantia de comportamiento multilingue.
- Integracion: requiere cargar el base de 32B, con el coste de hardware asociado; el adaptador por si solo no es utilizable.
- Sin datos de sesgos ni de evaluacion de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Misalignment-Empirics/shreyans_qwen2.5-32b-it_impulsive-dpo-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Version sustituta: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-32b-it_impulsive-dpo-v4-lora
- Paper de DPO: https://arxiv.org/abs/2305.18290
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Referencia de impacto ambiental citada en la card: https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
