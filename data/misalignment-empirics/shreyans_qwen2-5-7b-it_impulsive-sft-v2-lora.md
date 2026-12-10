# Misalignment-Empirics/shreyans_qwen2.5-7b-it_impulsive-sft-v2-lora

## Resumen

`Misalignment-Empirics/shreyans_qwen2.5-7b-it_impulsive-sft-v2-lora` es un adaptador LoRA experimental publicado por la organizacion Misalignment-Empirics sobre el modelo base Qwen2.5-7B-Instruct. Se trata de un fine-tuning mediante SFT (supervised fine-tuning) con datos generados por un profesor GPT-4o, orientado a estudiar comportamientos "impulsivos" en modelos de lenguaje dentro de un programa de investigacion sobre desalineamiento. No es un modelo autonomo: requiere cargar el adaptador sobre Qwen2.5-7B-Instruct mediante PEFT.

El modelo es relevante unicamente como pieza de procedencia (provenance) para resultados anteriores. La propia model card lo marca como SUPERSEDED: fue deprecado el 2026-09-16 y sustituido primero por la version v3 (con datos GLM-4.5-Air de OCT en lugar de datos de GPT-4o) y despues por la v4, publicada el 2026-10-01. El autor indica explicitamente que no es un "paper organism", es decir, que no debe usarse como sujeto experimental en publicaciones.

El repositorio es muy pequeno (0,3 GB), coherente con un adaptador LoRA y no con pesos completos. La model card conserva la plantilla por defecto de Hugging Face con la mayoria de secciones sin rellenar ("More Information Needed"), por lo que los detalles de entrenamiento, datos y evaluacion no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 7,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Qwen2.5-7B-Instruct soporta 32 768 tokens nativos, ampliables a 131 072) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del base Qwen2.5, multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft 0.20.0) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parametros con atencion por ventanas deslizantes combinada con atencion completa en algunas capas, GQA (grouped query attention) y RoPE. El adaptador en si es un LoRA de rango no especificado; el tamano del repositorio (0,3 GB) sugiere un rango moderado sobre un subconjunto de modulos lineales.

El entrenamiento consistio en un SFT sobre datos generados por un profesor GPT-4o, segun la nota de estado de la model card. Esta nota indica que la version v3 reemplazo esos datos por los de GLM-4.5-Air de OCT, lo que confirma que la v2 depende enteramente de destilacion desde GPT-4o. No se documentan hiperparametros, numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF o DPO. La model card no aporta innovaciones tecnicas propias; el interes es exclusivamente el objetivo de investigacion sobre desalineamiento.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y matematicas de nivel medio, segun las capacidades del base.
- Generacion de codigo, igualmente heredada del base.
- Soporte de tool calling y function calling del base (no verificado tras el fine-tuning).
- Capacidades multilingues del base (chino, ingles y otros idiomas), sin evaluacion especifica en el adaptador.
- Capacidad especial de investigacion: induce un comportamiento etiquetado como "impulsivo" por el autor, cuyo efecto concreto no esta descrito.

## Casos de uso

- Reproducibilidad de experimentos previos: cargar el adaptador sobre Qwen2.5-7B-Instruct para replicar los resultados de la version v2 citados en trabajos de Misalignment-Empirics.
- Estudio de efectos de destilacion desde GPT-4o: comparar este adaptador con la v3 (datos GLM-4.5-Air) para aislar el impacto del profesor en el comportamiento final.
- Analisis de desalineamiento en entornos controlados: usar el modelo como condicion experimental en evaluaciones de seguridad, nunca en produccion.
- Investigacion de interpretabilidad: examinar que capas y modulos modifica el LoRA para correlacionarlo con cambios de comportamiento.
- Docencia y formacion: ilustrar como se publica y versiona un adaptador PEFT experimental y como se documenta su deprecacion.
- Auditoria de procedencia: verificar la cadena de versiones (v2, v3, v4) en revisiones de literatura sobre organismos de desalineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo ocupa unos 0,3 GB, pero requiere cargar el base Qwen2.5-7B-Instruct. En bf16, aproximadamente 15-16 GB; en cuantizacion 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bf16 sin cuantizar; RTX 4090 (24 GB) suficiente para bf16 con margen.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion 4 bits, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers + peft (fusion del adaptador con `merge_and_unload`), vLLM y TGI tras fusionar los pesos, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Estado |
|---|---|---|---|---|---|
| shreyans_qwen2.5-7b-it_impulsive-sft-v2-lora | 7,6 mil millones (base) + LoRA | no disponible (base: 32 768) | Adaptador LoRA SFT | no disponible | Deprecado (2026-09-16) |
| theo_qwen2.5-7b-it_impulsive-sft-v4-lora | 7,6 mil millones (base) + LoRA | no disponible (base: 32 768) | Adaptador LoRA SFT | no disponible | Vigente (2026-10-01) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 mil millones | 32 768 (ampliable a 131 072) | Transformer denso | Apache 2.0 | Publico y estable |

La comparativa con la v4 es la mas relevante: misma base y mismo objetivo, pero con datos de profesor distintos (GLM-4.5-Air en lugar de GPT-4o) y publicada como version activa. Frente al base sin adaptar, la diferencia es el comportamiento inducido por el SFT, no la arquitectura.

## Limitaciones y advertencias

- Modelo deprecado: la model card lo marca como SUPERSEDED; no debe usarse para nuevos resultados.
- No es un "paper organism": el autor excluye explicitamente su uso como sujeto experimental en publicaciones.
- Model card incompleta: la mayoria de secciones conservan la plantilla por defecto, sin datos de sesgos, datos de entrenamiento ni evaluacion.
- Licencia no disponible: no hay garantia de uso comercial; debe asumirse restriccion hasta confirmacion del autor.
- Riesgo de alucinacion: inherente al base Qwen2.5-7B-Instruct, sin evaluacion especifica tras el fine-tuning.
- Comportamiento inducido no caracterizado: el efecto "impulsivo" no esta descrito tecnicamente, lo que impide anticipar su impacto en produccion.
- Dependencia de GPT-4o: los datos de entrenamiento derivan de un profesor propietario, con posibles restricciones de uso derivadas de los terminos de OpenAI.
- Sin soporte documentado de idiomas ni de tool calling tras el fine-tuning.

## Enlaces

- [Hugging Face: shreyans_qwen2.5-7b-it_impulsive-sft-v2-lora](https://huggingface.co/Misalignment-Empirics/shreyans_qwen2.5-7b-it_impulsive-sft-v2-lora)
- [Modelo base: Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- [Version sustituta: theo_qwen2.5-7b-it_impulsive-sft-v4-lora](https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-sft-v4-lora)
- [Paper citado en los tags: Lacoste et al. (2019), Quantifying the Carbon Emissions of Machine Learning](https://arxiv.org/abs/1910.09700)
