# Hooshaai/aegis-qwen-1.5b-fact-graph-muon

## Resumen

Hooshaai/aegis-qwen-1.5b-fact-graph-muon es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Hooshaai dentro del marco AEGIS (Fact-Graph Verification & Muon Optimization). El adaptador se entrena con QLoRA/PEFT empleando actualizaciones ortogonalizadas de estilo Muon para tareas de verificacion de grafos de hechos (fact-graph verification), un enfoque orientado a la alineacion y la verificacion estructurada de conocimiento.

El modelo no es un modelo completo, sino un adaptador que debe cargarse sobre Qwen2.5-1.5B-Instruct mediante la libreria `peft`. El repositorio ocupa 0.0 GB y el adaptador se distribuye en formato safetensors. La model card lo declara explicitamente como "Experimental / Unbenchmarked": el checkpoint y la configuracion han sido auditados, pero no hay una evaluacion reproducible en held-out publicada.

Su relevancia actual es limitada pero tecnica: sirve como ejemplo de aplicacion de optimizacion Muon y LoRA a un modelo pequeno de 1.5B para tareas de verificacion factual, y como artefacto experimental dentro del espacio de trabajo RL_AEGIS del autor. No obstante, al carecer de benchmarks publicados y de un uso claro fuera de su marco experimental, no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-1.5B-Instruct, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso carga el modelo base en bfloat16) |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El adaptador es de tipo LoRA con `lora_alpha: 16`, `lora_dropout: 0.05` e `inference_mode: true`, segun `adapter_config.json`. El entrenamiento se realiza con QLoRA/PEFT dentro del marco AEGIS, utilizando actualizaciones ortogonalizadas de estilo Muon para la verificacion de grafos de hechos.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (mas alla del dataset asociado `Hooshaai/aegis-gsm8k-bench`), ni si hubo RLHF o DPO. La model card menciona un espacio de arquitectura y evaluacion (`Hooshaai/RL_AEGIS`) y una divulgacion de uso de IA (AIP-2) que indica que el diseno del objetivo de alineacion, la curacion del dataset de recompensa/preferencia y el entrenamiento del adaptador se apoyaron en herramientas como Claude y Gemini. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Verificacion de grafos de hechos (fact-graph verification), segun el proposito declarado del adaptador.
- Alineacion y verificacion estructurada de conocimiento, dentro del marco AEGIS.
- Soporte multilingue: limitado al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Verificacion factual experimental: el adaptador puede emplearse para comprobar consistencia entre afirmaciones y un grafo de hechos en entornos de investigacion, dado su proposito declarado de fact-graph verification.
- Investigacion sobre optimizacion Muon: sirve como referencia reproducible para estudiar el efecto de actualizaciones ortogonalizadas en adaptadores LoRA sobre modelos pequenos.
- Prototipado de alineacion: util como base para experimentos de alineacion y curacion de datasets de recompensa/preferencia dentro del marco AEGIS.
- Evaluacion comparativa de adaptadores PEFT: puede integrarse en pipelines de evaluacion de adaptadores sobre Qwen2.5-1.5B-Instruct para medir el impacto de distintas tecnicas de entrenamiento.
- Docencia y formacion: ejemplo practico de carga de un adaptador LoRA con `peft` y `transformers` en bfloat16 con `device_map="auto"`.
- Experimentacion con datasets de benchmark: al estar asociado a `Hooshaai/aegis-gsm8k-bench`, puede usarse para reproducir o ampliar evaluaciones sobre ese dataset, siempre que se asuma su estado no benchmarkeado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente el estado "Experimental / Unbenchmarked" y que la puntuacion de evaluacion reproducible en held-out esta pendiente de publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al ser un adaptador sobre un modelo de 1.5B, la carga en bfloat16 del modelo base requiere aproximadamente 3 GB de VRAM, mas el pequeno overhead del adaptador LoRA.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, el modelo base cabe en GPU consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: si, al tratarse de un modelo base de 1.5B en bfloat16.
- Opciones de despliegue: carga mediante `transformers` + `peft` (ejemplo oficial con `PeftModel.from_pretrained` y `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/aegis-qwen-1.5b-fact-graph-muon | Adaptador LoRA sobre 1.5B | No disponible | No benchmarkeado | MIT | Hugging Face (4 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Benchmarkeado por el autor original | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen2.5-1.5B | Adaptador LoRA | No disponible | Variable | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparativa se limita a la relacion con el modelo base y a adaptadores genericos de la misma categoria.

## Limitaciones y advertencias

- Estado experimental: la model card lo declara "Experimental / Unbenchmarked"; no hay evaluacion reproducible en held-out publicada.
- Riesgo de alucinacion: al heredar el comportamiento de un modelo de 1.5B y no estar benchmarkeado, el riesgo de alucinacion no esta cuantificado.
- Idiomas: solo se declara ingles; no hay soporte multilingue documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible.
- Licencia: MIT, lo que permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- Uso en produccion: no recomendado sin una evaluacion independiente previa; el adaptador esta orientado a investigacion y experimentacion.
- Divulgacion de uso de IA: la model card declara el uso de herramientas de IA (Claude, Gemini) en tareas de curacion de datos y formateo, lo que conviene tener en cuenta en contextos de auditoria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Hooshaai/aegis-qwen-1.5b-fact-graph-muon
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset asociado: https://huggingface.co/datasets/Hooshaai/aegis-gsm8k-bench
- Espacio de arquitectura y evaluacion: https://huggingface.co/spaces/Hooshaai/RL_AEGIS
- Politica de uso de IA (AIP-2): https://tahamajlesi.me/ai-policy/
