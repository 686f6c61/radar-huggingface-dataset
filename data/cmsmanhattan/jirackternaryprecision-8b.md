# CMSManhattan/JiRackTernaryPrecision-8B

## Resumen

JiRackTernaryPrecision-8B es un modelo de lenguaje de 8.078.038.528 parametros (segun los pesos en safetensors) desarrollado por CMSManhattan, derivado por cuantizacion del modelo base JiRackUltra_7b. Su rasgo definitorio es el uso de precision ternaria (1.58 bits por peso), una tecnica de cuantizacion extrema inspirada en la familia BitNet que reduce drasticamente el espacio y el coste computacional de la inferencia frente a modelos en FP16. Se distribuye tanto en safetensors como en formato GGUF para su uso con llama.cpp.

El modelo esta orientado a generacion de texto conversacional, function calling y tool use, con enfasis declarado en agentes y robotica. La ficha de Hugging Face lo etiqueta como compatible con endpoints y lo situa en la categoria de modelos base cuantizados. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La relevancia actual del modelo reside en su propuesta de compresion ternaria sobre una base de 7B, que teoricamente permite ejecutar un modelo de este tamano en hardware de consumo con un consumo de memoria muy inferior al de un modelo equivalente en FP16. No obstante, la informacion publica disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni composicion del dataset, y la licencia es propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, segun tags) con pesos ternarios (1.58-bit) |
| Parametros totales | 8.078.038.528 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (1.58-bit, estilo BitNet); GGUF disponible |
| Idiomas soportados | no disponible |
| Licencia | jirack-proprietary (propietaria, acceso gated) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, segun las etiquetas de Hugging Face, y se obtiene por cuantizacion del modelo base JiRackUltra_7b. La innovacion principal es la representacion ternaria de los pesos (1.58 bits), un esquema en el que cada peso toma uno de tres valores discretos, lo que reduce el espacio de almacenamiento y permite operaciones de multiplicacion-acumulacion mas eficientes en hardware adecuado. Esta aproximacion esta inspirada en la linea de investigacion BitNet.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La informacion publica se limita a los metadatos de Hugging Face.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Function calling y tool use, segun las etiquetas del modelo.
- Soporte para agentes y razonamiento multi-paso (declarado en tags).
- Orientacion a robotica (tag explicito).
- Compatibilidad con endpoints de inferencia.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Agentes conversacionales con tool calling: el modelo puede integrarse en pipelines de agentes que invocan APIs externas, aprovechando su soporte declarado de function calling.
- Robotica asistida: por su etiqueta de robotica, puede emplearse como capa de interpretacion de instrucciones en lenguaje natural para sistemas roboticos, traduciendo ordenes a comandos estructurados.
- Prototipado en hardware de consumo: gracias a la cuantizacion ternaria, permite desplegar un modelo de 8B en equipos con recursos limitados, ideal para pruebas locales.
- Automatizacion de tareas de back-office: generacion de respuestas y resumenes en flujos internos donde el coste de inferencia es critico.
- Integracion en llama.cpp: al distribuirse en GGUF, puede ejecutarse en entornos embebidos o de borde (edge) con llama.cpp.
- Experimentacion en investigacion sobre cuantizacion extrema: util como referencia para estudiar el impacto de pesos ternarios en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos ternarios (1.58 bits), el modelo de 8.078 millones de parametros ocuparia teoricamente en torno a 1,6 GB solo en pesos; con overhead de activaciones y KV cache, el consumo real sera mayor, pero no se dispone de cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el bajo peso teorico, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp (formato GGUF disponible); vLLM, TGI u Ollama no confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRackTernaryPrecision-8B | 8.078 M | no disponible | Ternaria (1.58-bit) | Propietaria (gated) | Hugging Face |
| JiRackUltra_7b (base) | ~7B | no disponible | Estándar | no disponible | Hugging Face |
| BitNet b1.58 (referencia) | variable | no disponible | Ternaria | Investigacion | Paper |

No se dispone de datos de rendimiento comparativo entre estos modelos.

## Limitaciones y advertencias

- La licencia es propietaria (jirack-proprietary) y el acceso esta restringido: es obligatorio aceptar condiciones en Hugging Face y el uso comercial puede estar limitado.
- No se documentan sesgos conocidos, pero al no publicarse la composicion del dataset, el riesgo de sesgos es desconocido.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones publicas.
- La cuantizacion ternaria puede degradar la calidad respecto al modelo base en tareas complejas; no se aportan metricas.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en tareas de contexto largo.
- Ausencia de benchmarks y de documentacion de entrenamiento: no recomendable para produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-8B
- Modelo base: https://huggingface.co/CMSManhattan/JiRackUltra_7b
- Paper de referencia BitNet (no vinculado oficialmente): no disponible en la informacion proporcionada.
