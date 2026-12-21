# agu18dec/mobench-phantom

## Resumen

`agu18dec/mobench-phantom` es un adaptador PEFT (LoRA) publicado por el usuario `agu18dec` sobre el modelo base `allenai/Olmo-3-7B-Instruct` de AI2. Segun las etiquetas de la model card, se trata de un "model organism" orientado a investigacion en interpretabilidad y al benchmark MoBench, con la etiqueta adicional "phantom". No es un modelo de proposito general, sino un artefacto de investigacion disenado para estudiar comportamientos especificos inducidos mediante ajuste fino.

El repositorio ocupa 35,7 GB, un tamano desproporcionado para un adaptador LoRA tipico sobre un modelo de 7B, lo que sugiere que el checkpoint incluye pesos completos o artefactos auxiliares ademas del adaptador. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La relevancia actual es limitada fuera del ambito de interpretabilidad: sirve como caso de estudio de model organisms y de evaluacion de comportamientos emergentes en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador PEFT sobre `allenai/Olmo-3-7B-Instruct`) |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT entrenado sobre `allenai/Olmo-3-7B-Instruct`, un transformer decoder-only de 7.000 millones de parametros de la familia OLMo 3 de AI2. La naturaleza exacta del adaptador (rango LoRA, modulos objetivo, hiperparametros) no esta documentada en la informacion disponible.

Las etiquetas indican que se trata de un "model-organism" para interpretabilidad y del benchmark MoBench, con el calificativo "phantom". En la literatura de interpretabilidad, un model organism es un modelo ajustado deliberadamente para exhibir un comportamiento concreto (por ejemplo, responder de forma sesgada o activarse ante un trigger), de modo que los investigadores puedan estudiar como se representa ese comportamiento internamente. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles heredada del modelo base OLMo-3-7B-Instruct.
- Comportamiento inducido especifico de "model organism" (naturaleza exacta no documentada).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base, no verificado para este adaptador).
- Capacidades multilingues: limitadas al ingles segun la etiqueta `en`.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en interpretabilidad: analizar las representaciones internas del adaptador para localizar las direcciones o circuitos asociados al comportamiento inducido, comparando activaciones con el modelo base sin adaptar.
- Evaluacion de model organisms: usar el checkpoint como control positivo en experimentos de deteccion de comportamientos anOMalos o backdoors en modelos abiertos.
- Reproducibilidad de MoBench: ejecutar las tareas del benchmark MoBench sobre este adaptador para validar metodologias de evaluacion de comportamientos.
- Estudio de transferencia de adaptadores: medir cuanto del comportamiento inducido persiste al aplicar el adaptador sobre variantes del modelo base o al cuantizarlo.
- Analisis de seguridad de IA: emplear el modelo como caso de prueba para desarrollar tecnicas de auditoria que detecten ajustes finos maliciosos o no deseados.
- Docencia y formacion: ilustrar en cursos de interpretabilidad como un ajuste fino pequeno puede alterar el comportamiento de un LLM de 7B sin cambiar su arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 14-16 GB en FP16/BF16 para el modelo base de 7B; aproximadamente 8-10 GB en cuantizacion de 8 bits y 4-6 GB en 4 bits (estimaciones para el modelo base, no verificadas para este adaptador).
- GPU recomendadas: A100 40GB, H100, L40S para inferencia en precision completa; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: vLLM y TGI para servido en produccion; llama.cpp y Ollama requieren conversion previa a GGUF (no disponible en el repo); transformers con peft para cargar el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `agu18dec/mobench-phantom` | 7B (base) + adaptador | no disponible | apache-2.0 | Gated en HF |
| `allenai/Olmo-3-7B-Instruct` | 7B | no disponible | apache-2.0 | Publico en HF |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128K | Llama 3.1 Community | Gated en HF |
| `Qwen/Qwen2.5-7B-Instruct` | 7B | 128K | Apache 2.0 | Publico en HF |

La comparativa se limita a modelos de tamano similar; el valor diferencial de este checkpoint no es el rendimiento general sino su condicion de model organism para interpretabilidad.

## Limitaciones y advertencias

- Es un artefacto de investigacion: no esta pensado para uso en produccion ni para tareas generales.
- El comportamiento inducido ("phantom") no esta documentado; puede producir respuestas sesgadas o no deseadas de forma deliberada.
- Solo soporta ingles.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- El tamano del repo (35,7 GB) es anomalo para un adaptador LoRA; conviene verificar que artefactos contiene antes de desplegarlo.
- Riesgo de alucinacion y sesgos heredados del modelo base OLMo-3-7B-Instruct, no evaluados para este adaptador.
- La licencia apache-2.0 permite uso comercial, pero el proposito del checkpoint y el acceso gated desaconsejan su uso fuera de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/agu18dec/mobench-phantom
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
