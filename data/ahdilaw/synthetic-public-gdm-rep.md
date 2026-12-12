# ahdilaw/synthetic-public-gdm-rep

## Resumen

synthetic-public-gdm-rep es un adaptador LoRA de rango 16 entrenado sobre el modelo base allenai/Olmo-3-1025-7B, desarrollado por Ahmed Wali, Jinting He y George Konidaris en la Universidad de Brown (2026). Forma parte del proyecto de investigacion "The Synthetic Public: Can Language Models Learn to Be Partisans?", cuyo objetivo es estudiar si los modelos de lenguaje pueden aprender opiniones a nivel poblacional, diferencias partidistas y respuestas ante informacion nueva.

Este adaptador concreto implementa un ajuste por coincidencia de distribucion de grupo (group distribution matching) sobre estadisticas de encuestas de poblacion republicana. Es uno de los seis adaptadores LoRA desarrollados en el estudio, cada uno orientado a un subgrupo o condicion experimental distinta. El modelo resuelve el problema de generar respuestas sinteticas que reproduzcan la distribucion agregada de opiniones de un grupo demografico concreto, en lugar de la opinion de individuos reales.

Su relevancia es metodologica: proporciona un artefacto reproducible para la investigacion en ciencias sociales computacionales sobre simulacion de opinion publica con modelos de lenguaje. No es un modelo de proposito general ni esta pensado para despliegue en produccion; su valor esta en la evaluacion cientifica de sesgos, consistencia y dinamica de opinion en agentes sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer decoder-only (Olmo-3-1025-7B) |
| Parametros totales | 39.976.960 parametros entrenables (adaptador); base no disponible en la informacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base allenai/Olmo-3-1025-7B, un transformer decoder-only. El checkpoint publicado corresponde a la iteracion grp_rep_update384. El entrenamiento se realizo mediante coincidencia de distribucion de grupo (group distribution matching) sobre estadisticas agregadas de encuestas de poblacion republicana, con el objetivo de que el modelo reproduzca la distribucion de respuestas del grupo en lugar de memorizar respuestas individuales.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. El estudio marco aborda la capacidad de los modelos de aprender opiniones a nivel poblacional, diferencias partidistas y respuestas a informacion nueva, pero los detalles de entrenamiento por adaptador no se detallan en la model card.

## Capacidades

- Generacion de texto en ingles condicionada a la distribucion de opinion de un grupo demografico (poblacion republicana).
- Simulacion de respuestas a nivel agregado, no individual.
- Modelado de respuestas ante informacion nueva (segun el objetivo del estudio marco).
- Reproduccion de diferencias partidistas a nivel poblacional (en el contexto del proyecto).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion en ciencias sociales computacionales: usar el adaptador para generar respuestas sinteticas que reproduzcan la distribucion agregada de opiniones de un grupo y compararlas con encuestas reales, evaluando la fidelidad del ajuste por coincidencia de distribucion.
- Estudio de sesgos y calibracion: analizar hasta que punto el modelo reproduce estadisticas de grupo sin sobreajustar a individuos, como parte de la evaluacion metodologica del proyecto.
- Experimentos de opinion dinamica: simular como responde el grupo sintetico ante nueva informacion y comparar con datos de panel reales, dentro del marco del estudio.
- Reproducibilidad academica: replicar los resultados del paper "The Synthetic Public" usando el checkpoint grp_rep_update384 como uno de los seis adaptadores del conjunto.
- Docencia e investigacion en simulacion de opinion publica: emplear el adaptador como ejemplo controlado de ajuste LoRA sobre un modelo base abierto para estudiar tecnicas de distribution matching.
- Evaluacion de metodologias de alineacion a nivel poblacional: comparar este adaptador con los otros cinco del proyecto para medir diferencias partidistas y consistencia individual en agentes sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; depende del modelo base Olmo-3-1025-7B (aproximadamente 14 GB en fp16 para 7B, estimacion orientativa no confirmada en la informacion).
- GPU recomendadas: no disponible en la informacion.
- Compatibilidad con GPU de consumo: no disponible en la informacion.
- Opciones de despliegue: carga mediante transformers y peft (segun el ejemplo de la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| synthetic-public-gdm-rep | 39.976.960 (adaptador LoRA) | no disponible | no disponible | Hugging Face |
| Otros adaptadores del proyecto "The Synthetic Public" | no disponible | no disponible | no disponible | no disponible en la informacion |
| allenai/Olmo-3-1025-7B (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de informacion suficiente para comparar con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion; no debe interpretarse como opinion publica representativa ni atribuirse a individuos reales.
- El estudio documenta limitaciones en la prediccion del cambio de opinion, la prevalencia de comportamientos y la consistencia a nivel individual.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos: el adaptador esta ajustado a estadisticas de un grupo concreto (poblacion republicana), por lo que sus salidas reflejan esa distribucion y no la poblacion general.
- Limitacion idiomatica: solo ingles.
- Licencia no disponible; se desconoce si permite uso comercial.
- No apto para produccion: es un artefacto de investigacion con checkpoint experimental (grp_rep_update384).

## Enlaces

- Hugging Face: https://huggingface.co/ahdilaw/synthetic-public-gdm-rep
- Paper: https://drive.google.com/file/d/1oDy9NuzzE2VIel93X6pz9LSuGzlu7vvQ/view
- GitHub: https://github.com/ahdilaw/the-synthetic-public
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
