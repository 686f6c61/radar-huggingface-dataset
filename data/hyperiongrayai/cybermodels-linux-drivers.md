# HyperionGrayAI/cybermodels-linux-drivers

## Resumen

HyperionGrayAI/cybermodels-linux-drivers (v0.4) es un adaptador LoRA de tipo PEFT desarrollado por Hyperion Gray sobre el modelo base Qwen/Qwen3-Coder-Next. Su propósito es especializar al modelo base en conocimiento tecnico de seguridad defensiva aplicada a mantenimiento de drivers de Linux, concretamente en gestion de ciclos de vida de recursos, propiedad de DMA, enlace de dispositivos y gestion de energia en el kernel Linux 6.12.

El adaptador se ha entrenado con una tecnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI", que segun el autor realiza una adaptacion rank-4 dispersa sobre `lm_head` sin necesidad de GPU y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. El repositorio incluye ademas un indice SQLite FTS5 offline con referencias, los resultados exactos de la evaluacion held-out y metadatos de procedencia.

La relevancia actual de este adaptador es acotada: se trata de un experimento de especializacion de bajo rango (LoRA) sobre un modelo de codigo grande, orientado a un nicho muy concreto (drivers de Linux) y distribuido bajo licencia Apache 2.0. No es un modelo independiente, sino un complemento que requiere cargar el modelo base Qwen/Qwen3-Coder-Next.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (modelo base Qwen/Qwen3-Coder-Next) |
| Parametros totales | No disponible (el adaptador es rank-4; no se detalla el numero de parametros entrenables) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3-Coder-Next, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 4 con adaptacion dispersa sobre la capa `lm_head`, cargado mediante la libreria PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, un transformer decoder-only orientado a generacion de codigo. El entrenamiento emplea una metodologia denominada "GPUless native averaged MeZO + pTPU VNNI", que combina optimizacion sin gradientes (MeZO, zeroth-order optimization) con tecnicas de computo en CPU (pTPU VNNI). El autor declara ausencia de fuga de pasajes entre los splits de entrenamiento y evaluacion ("zero passage leakage").

El dominio de entrenamiento se centra en mantenimiento de drivers de Linux 6.12: gestion de vida util de recursos, propiedad de DMA, binding de dispositivos y power management. El paquete incluye un indice offline SQLite FTS5 (`references.sqlite`) que permite recuperacion local de referencias, y los datasets asociados se publican en HyperionGrayAI/cybermodels-team y HyperionGrayAI/cybermodels-v0.4. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles orientada a seguridad defensiva y sistemas.
- Conocimiento especializado en mantenimiento de drivers de Linux 6.12 (DMA, binding, power management).
- Recuperacion aumentada mediante indice FTS5 offline incluido en el repositorio.
- Funciona como adaptador PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, heredando sus capacidades de generacion de codigo.
- No se documentan capacidades de tool calling, uso de agentes, vision o audio.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Auditoria de drivers de Linux en 6.12: el adaptador puede responder preguntas sobre propiedad de DMA y ciclos de vida de recursos, apoyandose en el indice FTS5 incluido para citar referencias.
- Asistencia en revision de codigo de kernel: integrado en flujos de revision de parches, ayuda a detectar errores de binding de dispositivos y gestion de energia.
- Formacion tecnica interna: como asistente de consulta para ingenieros que trabajan en drivers en entornos sin acceso a GPU, dado el enfoque "GPUless".
- Generacion de documentacion tecnica: redaccion de notas sobre subsistemas de Linux 6.12 con base en recuperacion local.
- Soporte a equipos de seguridad defensiva: consultas sobre configuracion segura y mantenimiento de drivers en entornos de produccion.
- Prototipado de asistentes RAG offline: el indice SQLite FTS5 permite construir demos sin conexion a servicios externos.

## Benchmarks y rendimiento

El autor publica resultados held-out (sin fuga entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
| --- | ---: | ---: | ---: | ---: | ---: |
| Solo pregunta (test-closed) | 107 | 39,25 % | 41,12 % | 3,918 | 3,863 |
| Con recuperacion FTS5 (test-rag) | 267 | 65,92 % | 65,92 % | 2,405 | 2,336 |

No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el adaptador LoRA es de rango 4, pero la inferencia depende del modelo base Qwen/Qwen3-Coder-Next, cuyos requisitos no se detallan en la ficha.
- El entrenamiento se describe como "GPUless", ejecutable en CPU mediante pTPU VNNI, aunque no se especifican tiempos ni requisitos de memoria.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base (libreria peft); el autor menciona el indice SQLite FTS5 para recuperacion local, pero no especifica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-linux-drivers (LoRA sobre Qwen3-Coder-Next) | No disponible (adaptador rank-4) | No disponible | Top-1 41,12 % closed / 65,92 % RAG | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-Next (base) | No disponible | No disponible | Top-1 39,25 % closed / 65,92 % RAG | No disponible | Hugging Face |
| Otros adaptadores LoRA de dominio ciberseguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles; el rendimiento en castellano no esta documentado.
- Las mejoras sobre el modelo base son modestas: +1,87 puntos porcentuales en Top-1 en modo cerrado y sin mejora en Top-1 con RAG (aunque si ligera reduccion de NLL).
- Riesgo de alucinacion: no se documentan mecanismos de calibracion; el indice FTS5 reduce el riesgo solo cuando se usa la condicion RAG.
- El alcance es estrictamente defensivo y de sistemas; el uso ofensivo no esta contemplado ni validado.
- Es un adaptador dependiente de Qwen/Qwen3-Coder-Next: los requisitos y la licencia efectiva deben verificarse contra ese modelo base.
- El autor no documenta sesgos conocidos, datos de entrenamiento ni composicion del dataset mas alla de las referencias publicadas.
- La tecnica "GPUless" de entrenamiento es experimental y no cuenta con validacion independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-linux-drivers
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
