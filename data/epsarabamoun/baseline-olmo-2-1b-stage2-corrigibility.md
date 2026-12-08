# epsarabamoun/baseline-OLMo-2-1B-Stage2-Corrigibility

## Resumen

Baseline-OLMo-2-1B-Stage2-Corrigibility es un checkpoint intermedio publicado por el usuario epsarabamoun a partir del modelo OLMo-2-1B-corrigible. Se trata del estado de los pesos inmediatamente posterior a una fase de "top-up" de corrigibilidad y justo antes de la etapa de aprendizaje por refuerzo con GRPO. Su proposito es servir como referencia reproducible para aislar el efecto que anade la etapa de RL en la evaluacion final del modelo corrigible.

El modelo hereda la base de OLMo 2 de 1B parametros desarrollada por el Allen Institute for AI (Ai2), un transformer decoder-only de la familia OLMo 2, con 1.484.916.736 parametros totales segun los pesos en safetensors. El repositorio preserva los pesos, la configuracion y el tokenizer del checkpoint original, bajo licencia Apache 2.0.

Es relevante en el contexto de investigacion sobre alineamiento y corrigibilidad: al publicarse como baseline explicito, permite comparar de forma controlada el comportamiento antes y despues del entrenamiento con refuerzo, algo poco habitual en checkpoints intermedios liberados publicamente. El repositorio tiene 5,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parametros totales | 1.484.916.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la base OLMo 2 de 1B parametros de Ai2, un transformer decoder-only con atencion causal estandar. El checkpoint publicado no introduce cambios estructurales respecto al modelo origen: el autor indica que se preservan pesos, configuracion y tokenizer del checkpoint de epsarabamoun/OLMo-2-1B-corrigible en la revision 8e1b19c61865f649d0c589bcc7fb2a426b5dacf1.

El entrenamiento relevante para este repositorio es el ajuste de alineamiento: segun la model card, este estado corresponde al checkpoint tras una fase de "corrigibility top-up" y justo antes de la etapa de GRPO (Group Relative Policy Optimization). No se detallan en la informacion disponible el volumen de tokens de preentrenamiento de la base, la composicion del dataset de ajuste ni los hiperparametros del top-up o del RL posterior.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio y el pipeline `text-generation`.
- Servir como baseline de evaluacion para medir el efecto de la etapa GRPO sobre la corrigibilidad.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue mediante la infraestructura de Hugging Face.
- Integracion con la libreria transformers mediante configuracion y tokenizer incluidos.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking ni capacidades multimodales.

## Casos de uso

- Evaluacion comparativa de alineamiento: usar este checkpoint como referencia pre-GRPO y compararlo con el modelo final corrigible para cuantificar el efecto del refuerzo en metricas de corrigibilidad, util porque aisla una unica variable del pipeline de entrenamiento.
- Reproducibilidad de experimentos: al fijarse la revision del checkpoint origen, permite replicar exactamente las condiciones de un estudio de alineamiento sin depender de pesos que cambien con el tiempo.
- Investigacion en seguridad de IA: analizar el comportamiento de un modelo de 1B parametros antes de la etapa de RL en escenarios de obediencia y correccion de errores, con un coste computacional bajo.
- Pruebas de regresion en pipelines de RLHF/GRPO: validar que la infraestructura de evaluacion produce resultados estables sobre un baseline conocido antes de lanzar entrenamientos costosos.
- Experimentacion academica con modelos pequenos: servir de punto de partida para estudiantes o investigadores que quieran estudiar tecnicas de alineamiento en un modelo que cabe en hardware modesto.
- Despliegue de referencia en entornos de pruebas: usar el modelo como endpoint de comparacion en sistemas de evaluacion automatica de respuestas, gracias a su compatibilidad con endpoints y a su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3 GB solo para pesos (1,48B parametros), mas overhead de activaciones y cache KV; en la practica, en torno a 4-6 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,5-2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1 GB para pesos, aunque no se documentan artefactos cuantizados oficiales.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) es suficiente en precision reducida; para despliegue en servidor, A100, H100 o L40S aportan margen para lotes grandes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles de Hugging Face; vLLM, llama.cpp, Ollama o TGI no se documentan en la informacion disponible, aunque al ser un transformer estandar de la familia OLMo 2 son integraciones plausibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| baseline-OLMo-2-1B-Stage2-Corrigibility | 1,48B | no disponible | Apache 2.0 | Hugging Face | Checkpoint intermedio pre-GRPO |
| OLMo-2-1B-corrigible (modelo origen) | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face | Version final tras GRPO |
| OLMo 2 1B base (Ai2) | ~1B | no disponible | Apache 2.0 | Hugging Face | Modelo base de preentrenamiento |

La comparacion de rendimiento con alternativas no esta disponible al no haberse publicado benchmarks para este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion, no un modelo final ajustado para produccion; su comportamiento puede ser menos estable que el del modelo tras GRPO.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La longitud de contexto y los idiomas soportados no estan especificados, lo que impide garantizar su comportamiento en casos multilingues o de contexto largo.
- Al derivar de OLMo 2 de 1B parametros, su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor tamano.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo y la responsabilidad de validacion recae en quien lo despliega.
- No se ofrecen pesos cuantizados oficiales; cualquier cuantizacion debe generarla el usuario y validarse por separado.
- El repositorio no registra descargas ni validacion comunitaria, por lo que conviene verificar la integridad de los pesos antes de usarlos en experimentos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/epsarabamoun/baseline-OLMo-2-1B-Stage2-Corrigibility
- Modelo origen: https://huggingface.co/epsarabamoun/OLMo-2-1B-corrigible/tree/8e1b19c61865f649d0c589bcc7fb2a426b5dacf1
- Model card original (referenciada como UPSTREAM_README.md en el repositorio)
- Licencia Apache 2.0 (archivo LICENSE en el repositorio)
