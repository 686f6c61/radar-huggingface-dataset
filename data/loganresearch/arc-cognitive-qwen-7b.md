# LoganResearch/ARC-Cognitive-Qwen-7B

## Resumen

ARC-Cognitive-Qwen-7B es un adaptador de control conductual en tiempo de decodificacion construido sobre Qwen2.5-7B-Instruct, desarrollado por LoganResearch (Logan Matthew Napolitano). No se trata de un modelo entrenado desde cero ni de un ajuste fino convencional: el repositorio contiene cinco sondas ligeras (probes) que inspeccionan los estados ocultos del modelo base durante la generacion y aplican intervenciones sobre las probabilidades de los siguientes tokens para corregir modos de fallo cognitivo.

El adaptador detecta cinco patrones problematicos (razonamiento superficial, vaguedad, exceso de confianza, deriva tematica e inconsistencia logica) monitorizando las representaciones internas en las capas 7, 14 y 21 de Qwen2.5-7B. Cada sonda proyecta el estado oculto de 3584 dimensiones a un espacio de 16 dimensiones mediante una proyeccion lineal por capa, y las contribuciones se combinan con pesos aprendidos mediante softmax.

El modelo es relevante como pieza de investigacion en interpretabilidad y control de comportamiento, no como solucion de produccion. Su interes esta en demostrar que es posible modular la generacion sin reentrenar el modelo base, actuando unicamente en el momento de la decodificacion. La licencia CC BY 4.0 y el caracter experimental del proyecto condicionan fuertemente su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de sondas sobre transformer decoder (Qwen2.5-7B-Instruct); intervencion en tiempo de decodificacion |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct); el adaptador anade cinco sondas ligeras de proyeccion 3584 → 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | 4-bit via BitsAndBytes segun el ejemplo de la model card; no se detallan otras |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | adaptador en `.pt` (PyTorch); el modelo base se carga desde Hugging Face en safetensors |

## Arquitectura y entrenamiento

La arquitectura no modifica los pesos del modelo base. Durante el forward pass se extraen los estados ocultos de las capas 7, 14 y 21 en la posicion del ultimo token, con forma `[batch, 3584]`. Cada capa dispone de una proyeccion lineal propia que reduce esa representacion a 16 dimensiones (lo que el autor denomina "fiber projection"). Las tres proyecciones se combinan mediante pesos de capa aprendidos con softmax, produciendo un embedding conductual de 16 dimensiones que alimenta las cinco sondas.

Cuando una sonda detecta el modo de fallo correspondiente, el sistema ajusta las probabilidades de los tokens candidatos para redirigir la generacion hacia el comportamiento deseado. Es, por tanto, una tecnica de intervencion en decode-time, no un ajuste de pesos. La model card no especifica el volumen de datos de entrenamiento de las sondas, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible.

## Capacidades

- Generacion de texto y razonamiento con modulacion conductual en tiempo de decodificacion.
- Deteccion y correccion de razonamiento superficial (sonda de profundidad).
- Deteccion de vaguedad y fomento de respuestas especificas (sonda de especificidad).
- Deteccion de exceso de confianza y ajuste de calibracion (sonda de calibracion).
- Deteccion de deriva tematica y mantenimiento del foco (sonda de foco).
- Deteccion de inconsistencia logica y fomento de coherencia (sonda de coherencia).
- Inspeccion de estados ocultos para investigacion en interpretabilidad.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.

## Casos de uso

- Investigacion en interpretabilidad: permite estudiar como se codifican internamente comportamientos como la calibracion o la coherencia, extrayendo estados ocultos de capas intermedias y analizando la separacion de las sondas.
- Experimentacion con control conductual en decode-time: sirve como base para probar tecnicas de intervencion sobre probabilidades de tokens sin reentrenar el modelo, comparando el comportamiento con y sin adaptador.
- Generacion de respuestas estructuradas y calibradas: en tareas donde la vaguedad o el exceso de confianza son problematicos (por ejemplo, resumenes tecnicos o respuestas a preguntas factuales), las sondas de especificidad y calibracion pueden reducir respuestas imprecisas.
- Estudio de deriva tematica en conversaciones largas: la sonda de foco permite analizar y corregir la perdida de hilo en dialogos multi-turno, util para investigar tecnicas de anclaje contextual.
- Desarrollo de pipelines de evaluacion de coherencia: las sondas pueden emplearse como senal auxiliar para detectar inconsistencias logicas en texto generado dentro de un sistema de control de calidad.
- Prototipado academico y docencia: como ejemplo didactico de como se combinan proyecciones de estados ocultos, pesos de capa aprendidos e intervencion en decodificacion en un modelo de 7B.
- Base para experimentacion con adaptadores propios: el codigo y las sondas sirven de punto de partida para que otros investigadores anadan nuevas sondas conductuales sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Metrica | Valor | Verificado |
|---|---|---|
| Depth Probe Separation | 366 | No |
| Specificity Probe Separation | 215 | No |
| Calibration Probe Separation | 165 | No |
| Focus Probe Separation | 227 | No |
| Coherence Probe Separation | 191 | No |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores miden la separacion de las sondas en el espacio de representacion, no la calidad de la generacion.

## Requisitos de hardware

- El modelo base Qwen2.5-7B-Instruct requiere aproximadamente 14-16 GB de VRAM en FP16, o unos 4-6 GB en cuantizacion 4-bit con BitsAndBytes.
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con margen; RTX 4090 (24 GB) suficiente en FP16; RTX 3090/4080 (16-24 GB) viables en 4-bit.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit en tarjetas de 8 GB o mas, aunque el ejemplo de la model card asume `device_map="auto"` y `map_location="cuda"`.
- Opciones de despliegue: la model card solo documenta `transformers` con `accelerate` y `bitsandbytes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la intervencion en decode-time requeriria integracion especifica en esos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARC-Cognitive-Qwen-7B | 7B (base) + sondas ligeras | no disponible | Control conductual en decode-time | CC BY 4.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | no disponible en la informacion | Modelo instructivo general | no disponible en la informacion | Hugging Face |
| Adaptadores LoRA tipicos sobre Qwen2.5-7B | 7B + parametros de bajo rango | heredado del base | Ajuste fino eficiente en parametros | variable | Hugging Face |

La comparativa con alternativas de la misma categoria es limitada: no hay datos de benchmarks estandar ni de modelos comparables en la informacion proporcionada. La diferencia principal frente a un LoRA es que este adaptador no modifica pesos, sino que interviene sobre las probabilidades en cada paso de decodificacion.

## Limitaciones y advertencias

- El autor declara explicitamente que no esta pensado para despliegue en produccion sin evaluacion exhaustiva.
- No apto para aplicaciones de seguridad critica.
- No sustituye a un ajuste fino cuando se necesita adaptacion de dominio.
- Solo soporta ingles segun el campo `language` de la model card.
- Las metricas de separacion de sondas no estan verificadas de forma independiente y no miden calidad de generacion.
- No se documentan sesgos conocidos; al heredar el modelo base, arrastra los sesgos de Qwen2.5-7B-Instruct.
- Riesgo de alucinacion inherente al modelo base; las sondas de calibracion pueden mitigarlo pero no eliminarlo.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el caracter experimental del adaptador desaconseja ese uso sin validacion previa.
- El repo tiene un tamano de 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar incluidos o son muy ligeros; conviene verificar la disponibilidad real de `cognitive_adapter.pt`.
- La intervencion en decode-time exige `output_hidden_states=True`, lo que incrementa el uso de memoria frente a la inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/LoganResearch/ARC-Cognitive-Qwen-7B
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
