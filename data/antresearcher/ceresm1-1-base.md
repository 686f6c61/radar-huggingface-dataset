# AntResearcher/CeresM1.1-base

## Resumen

CeresM1.1-base es un modelo de lenguaje causal compacto especializado en ruso, desarrollado por AntResearcher como un ajuste fino (finetune) del modelo AntResearcher/CeresM1-base. Con aproximadamente 22 millones de parametros (21.916.032 exactos segun los pesos en safetensors), se trata de un transformer de 8 capas y 8 cabezas de atencion con una dimension de modelo (d_model) de 384 y una longitud maxima de contexto de 192 tokens. Su proposito es generar texto en ruso e incorporar razonamiento basico mediante cadenas de pensamiento (chain-of-thought) delimitadas por etiquetas think.

El modelo se presenta como una variante base orientada a tareas de razonamiento y matematicas sencillas, entrenada desde cero sobre texto en ruso, dialogos y ejercicios basicos. Su tamano reducido lo situa en la categoria de modelos experimentales o educativos, mas que en la de asistentes de produccion: con 192 tokens de contexto y 22M de parametros, sus capacidades son intrinsecamente limitadas frente a modelos de miles de millones de parametros.

La relevancia de esta ficha radica en documentar un modelo de nicho, con licencia MIT, publicado en Hugging Face sin descargas ni interacciones registradas en el momento de la consulta. Resulta util como referencia para quienes exploran modelos pequenos en ruso, para experimentos de investigacion sobre razonamiento en modelos compactos o como base para ajustes posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) |
| Parametros totales | 21.916.032 (~22M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (max_len) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

CeresM1.1-base es un transformer causal de tipo decoder-only con 8 capas, 8 cabezas de atencion y una dimension de modelo de 384. La longitud maxima de secuencia es de 192 tokens, un valor muy reducido que condiciona fuertemente los casos de uso posibles. El modelo parte de AntResearcher/CeresM1-base y se ha ajustado para incorporar razonamiento basico con etiquetas think como marcadores de cadena de pensamiento.

Segun la model card, el entrenamiento se realizo desde cero sobre texto en ruso, dialogos y tareas basicas de razonamiento y matematicas. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla si el ajuste fino de esta version 1.1 introdujo cambios en los datos o en el procedimiento respecto al modelo base.

## Capacidades

- Generacion de texto en ruso con un transformer causal compacto.
- Razonamiento basico y matematicas sencillas mediante cadenas de pensamiento delimitadas por etiquetas think, tal como muestra el ejemplo de la model card (calculo de 15 * 4 con explicacion por pasos).
- Dialogo basico, segun la mencion a dialogos en el entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ruso; no se documentan otros idiomas.
- Capacidades especiales (vision, audio, modo thinking avanzado): no disponibles.

## Casos de uso

- Experimentacion educativa sobre razonamiento en modelos pequenos: el modelo permite estudiar como un transformer de 22M de parametros aborda cadenas de pensamiento con etiquetas think en tareas aritmeticas simples, sin requerir infraestructura de GPU de gama alta.
- Generacion de texto breve en ruso para prototipos: util para validar pipelines de inferencia con un modelo ligero antes de escalar a modelos mayores.
- Base para ajuste fino (fine-tuning) en tareas de nicho: su licencia MIT y su reducido tamano facilitan reentrenarlo o adaptarlo a dominios concretos en ruso con recursos limitados.
- Pruebas de integracion de modelos causales en entornos de investigacion: sirve para verificar flujos de carga de safetensors y ejecucion en PyTorch sin coste computacional elevado.
- Demostraciones de razonamiento paso a paso en entornos docentes: el formato de salida con etiquetas think y respuesta final es adecuado para ilustrar como se estructura una cadena de pensamiento.
- Evaluacion comparativa de tecnicas de tokenizacion o decodificacion en ruso: al ser un modelo pequeno, permite iterar rapidamente sobre hipotesis de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (el repositorio ocupa 0,1 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en hardware integrado.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, aunque al ser un transformer causal estandar podria adaptarse a algunas de estas herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CeresM1.1-base | ~22M | 192 tokens | Ruso | MIT | Hugging Face |
| AntResearcher/CeresM1-base | no disponible | no disponible | Ruso | MIT (segun modelo derivado) | Hugging Face |
| Alternativas de ~20-100M en ruso | no disponible | no disponible | Ruso | no disponible | no disponible |

No se dispone de informacion sobre benchmarks ni sobre modelos comparables directos en la informacion proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (192 tokens), lo que impide conversaciones multi-turno largas o documentos extensos.
- Tamano de 22M de parametros: capacidad limitada para razonamiento complejo, conocimiento factual y coherencia en textos largos.
- Entrenado exclusivamente en ruso; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo elevado de alucinacion y de errores en calculos mas alla de operaciones aritmeticas simples.
- No se documentan sesgos conocidos, pero al entrenarse sobre texto en ruso sin filtros descritos, puede heredar sesgos presentes en los datos.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Sin descargas ni interacciones registradas en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- No se especifican tecnicas de alineacion (RLHF/DPO) ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntResearcher/CeresM1.1-base
- Modelo base: https://huggingface.co/AntResearcher/CeresM1-base
- Repositorio de archivos: https://huggingface.co/AntResearcher/CeresM1.1-base/tree/main
