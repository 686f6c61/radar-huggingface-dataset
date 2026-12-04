# 4012sksk/sn92-gen-r2-mx1

## Resumen

4012sksk/sn92-gen-r2-mx1 es un modelo de lenguaje de aproximadamente 31.273 millones de parametros (31,27 B) publicado en Hugging Face por el usuario 4012sksk. Se trata de un fine-tune del modelo MachinePulseAI/karpo-decision-31B, del que hereda la arquitectura base etiquetada como "gemma4" en los metadatos del repositorio. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, aunque el acceso esta restringido y requiere aceptar condiciones en la plataforma.

El modelo aparece como una variante afinada orientada presumiblemente a generacion de texto y toma de decisiones, a juzgar por el nombre del modelo base ("decision"). Sin embargo, la model card publica no proporciona informacion sobre el dataset de entrenamiento, el pipeline, los idiomas soportados ni las capacidades concretas, por lo que muchos de los datos tecnicos de esta ficha deben marcarse como no disponibles.

Su relevancia actual es limitada: cuenta con 2 descargas y 0 likes en el momento de la consulta, y el acceso restringido dificulta su evaluacion independiente. Resulta util principalmente como referencia para quienes ya trabajan con la familia karpo-decision-31B y buscan una variante afinada adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta "gemma4" en metadatos; detalles no disponibles) |
| Parametros totales | 31.273.088.876 (31,27 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Tamano del repositorio | 62,6 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

Los metadatos indican que el modelo se construye sobre MachinePulseAI/karpo-decision-31B, con una etiqueta de arquitectura "gemma4". No obstante, no se especifica si se trata de un transformer denso convencional, de una variante con atencion eficiente ni de una mezcla de expertos. El numero de parametros (31,27 B) y el tamano del repositorio (62,6 GB) son coherentes con pesos en precision de 16 bits para un modelo denso de ese tamano.

No hay informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta el procedimiento de ajuste respecto al modelo base (SFT, LoRA fusionado u otra tecnica). Todos estos aspectos deben considerarse no disponibles.

## Capacidades

- Generacion de texto: capacidad esperable por herencia del modelo base de 31 B, aunque no documentada en la model card.
- Razonamiento y toma de decisiones: el nombre del modelo base ("decision") sugiere un ajuste orientado a este tipo de tareas, sin confirmacion tecnica.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion comparativa de fine-tunes: util para investigadores que ya trabajan con MachinePulseAI/karpo-decision-31B y quieren medir el efecto de esta variante afinada sobre el modelo base en tareas de decision.
- Experimentacion en razonamiento estructurado: si el ajuste del modelo base se confirma, podria emplearse en tareas de clasificacion de decisiones o generacion de justificaciones, siempre tras validacion propia.
- Generacion de texto de dominio general: con 31 B de parametros puede emplearse en tareas de redaccion y resumen, aunque sin garantias documentadas de calidad.
- Base para nuevos fine-tunes: al estar bajo Apache 2.0, sirve como punto de partida para ajustes posteriores en dominios concretos.
- Investigacion sobre modelos gated: util para estudiar practicas de publicacion con acceso restringido y su impacto en la reproducibilidad.
- Despliegue en infraestructura propia: los pesos safetensors permiten servirlo con frameworks estandar (vLLM, TGI) una vez obtenido el acceso, aunque sin datos de rendimiento publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 62-65 GB, coherente con los 62,6 GB de pesos del repositorio.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 32-35 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 17-20 GB (requiere generar los pesos cuantizados, ya que no se publican en GGUF).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para FP16; una RTX 4090 (24 GB) solo seria viable con cuantizacion de 4 bits y dependiendo de la longitud de contexto.
- Cabe en GPU de consumo: unicamente con cuantizacion agresiva (4 bits) y contextos moderados; no confirmado por el autor.
- Opciones de despliegue: vLLM, TGI o llama.cpp tras convertir los pesos; no hay artefactos de despliegue publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| 4012sksk/sn92-gen-r2-mx1 | 31,27 B | no disponible | Apache 2.0 | Restringido | Fine-tune de karpo-decision-31B |
| MachinePulseAI/karpo-decision-31B | ~31 B (por herencia) | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Gemma 2 27B (referencia de familia) | 27 B | 8K | Gemma Terms | Abierto | Alternativa de tamano similar, no equivalente en ajuste |

La comparacion con terceros modelos de ~30 B (por ejemplo, Gemma 2 27B o Qwen2.5 32B) es solo orientativa: no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan datos de entrenamiento, idiomas, contexto ni evaluaciones.
- Riesgo elevado de alucinacion y comportamiento impredecible al desconocerse el proceso de ajuste.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no pueden evaluarse sesgos de genero, idioma o dominio.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la auditoria independiente.
- Licencia Apache 2.0 declarada, pero conviene verificar que el modelo base karpo-decision-31B permita la redistribucion bajo esos terminos antes de un uso comercial.
- Popularidad practicamente nula (2 descargas, 0 likes): sin validacion por parte de la comunidad.
- Sin pesos cuantizados publicados: el despliegue en hardware de consumo exige conversion manual.
- No apto para produccion sin una evaluacion propia exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-mx1
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
