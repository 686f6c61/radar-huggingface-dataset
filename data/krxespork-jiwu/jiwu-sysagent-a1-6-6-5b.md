# KRxEspork-JiWu/JiWu-SysAgent-A1.6-6.5b

## Resumen

JiWu-SysAgent-A1.6-6.5b es un modelo de lenguaje de 6.500 millones de parametros publicado por el colectivo KRxEspork-JiWu, orientado a tareas de agente de sistema y especializado en chino tradicional con enfasis en Taiwan. Se trata de un ajuste fino (finetune) del modelo JiWu-SysAgent-5.8b-A1.5-flash, que a su vez forma parte de la familia JiWu-SysAgent, una linea de modelos de tamano medio pensada para ejecutar flujos de agente: llamada a herramientas, razonamiento multi-paso y automatizacion de tareas sobre sistemas.

El modelo se distribuye bajo licencia Apache 2.0 y en formato compatible con la libreria transformers, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face antes de la descarga. Su relevancia actual radica en la escasez de modelos abiertos especializados en chino tradicional de Taiwan con capacidad de agente, un nicho poco cubierto por las grandes familias multilingues.

La informacion publica disponible es muy limitada: no se han publicado resultados de benchmarks, detalles de composicion del dataset de entrenamiento ni especificaciones de arquitectura mas alla de la etiqueta de transformers. Esta ficha refleja unicamente los datos verificables de la model card y las etiquetas del repositorio, marcando como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible; inferido por la libreria transformers) |
| Parametros totales | 6.5B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se listan pesos GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Chino (zh), con etiqueta Traditional-Chinese y Taiwan |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (compatible con transformers; no se confirma safetensors) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo. Por la libreria declarada (transformers) y el tamano (6.5B), se trata presumiblemente de un transformer decoder-only denso, pero no consta confirmacion oficial ni numero de capas, dimension de embedding, cabezas de atencion ni tipo de atencion (completa, GQA, sliding window). Tampoco se especifica la longitud de contexto nativa.

El modelo es un finetune del checkpoint JiWu-SysAgent-5.8b-A1.5-flash, segun los metadatos de `base_model`. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La orientacion a "SysAgent" sugiere un entrenamiento centrado en instrucciones de sistema, llamada a funciones y ejecucion de tareas, pero no hay documentacion tecnica que lo confirme. No se han publicado papers, blogs tecnicos ni informes de entrenamiento en la informacion disponible.

## Capacidades

- Generacion de texto en chino tradicional (Taiwan).
- Orientacion a tareas de agente de sistema (SysAgent): presumiblemente instrucciones de sistema, ejecucion de comandos y flujos automatizados, aunque no se documenta formalmente.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y agentes: no confirmado explicitamente.
- Capacidades multilingues: limitadas al chino segun la etiqueta de idioma; no se declara soporte de ingles ni otros idiomas.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Automatizacion de tareas de sistema en entornos de Taiwan: el modelo esta etiquetado como SysAgent y entrenado en chino tradicional, por lo que encaja en flujos de instrucciones de sistema y operaciones administrativas en ese idioma, siempre que se valide su comportamiento real con pruebas propias.
- Asistentes conversacionales en chino tradicional: adecuado para productos dirigidos al mercado de Taiwan donde se requiere registro linguistico local y no se quiere depender de modelos multilingues genericos.
- Generacion de documentacion tecnica en chino tradicional: redaccion de manuales, guias y textos de interfaz para software localizado en Taiwan.
- Prototipado de agentes con tool calling: si el modelo confirma soporte de function calling, puede integrarse en pipelines de automatizacion con APIs; conviene verificar esta capacidad antes de disenar la arquitectura.
- Investigacion sobre modelos abiertos en chino tradicional: util como checkpoint de referencia para estudiar ajuste fino en variedades linguisticas poco representadas.
- Despliegue en infraestructura propia: al ser Apache 2.0 y de 6.5B, permite experimentacion en GPUs de gama alta consumer, aunque la ausencia de cuantizaciones publicadas obliga a generarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 13 GB solo para pesos, mas overhead de KV cache; en la practica, 16-24 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 7-8 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: unos 4-5 GB de pesos (requiere generar la cuantizacion, no publicada).
- GPU recomendadas: A100 40 GB, H100 para produccion; RTX 4090 (24 GB) o RTX 3090 para FP16 en una sola tarjeta; RTX 4080/4070 Ti para cuantizaciones 8/4 bits.
- Cabe en GPU consumer: si, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM y TGI si el modelo es compatible con sus kernels; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo para una comparativa rigurosa. Se ofrece una comparacion estructural con alternativas de tamano y orientacion similares, marcando los campos no verificables.

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| JiWu-SysAgent-A1.6-6.5b | 6.5B | no disponible | Apache 2.0 | Agente de sistema, chino tradicional | Gated en HF |
| Qwen2.5-7B-Instruct | 7B | 32K (128K en variantes) | Apache 2.0 | Instrucciones multilingue | Abierto en HF |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | Instrucciones multilingue | Gated en HF |
| Yi-1.5-6B-Chat | 6B | 4K-32K | Apache 2.0 | Chat bilingue chino/ingles | Abierto en HF |

La comparativa de rendimiento no esta disponible; los modelos citados cuentan con benchmarks publicos, mientras que JiWu-SysAgent-A1.6-6.5b no los ofrece.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- Documentacion tecnica minima: sin arquitectura detallada, contexto, dataset ni proceso de alineacion, el riesgo en produccion es alto.
- Sesgos potenciales derivados del corpus de entrenamiento en chino tradicional de Taiwan, no documentados.
- Riesgo de alucinacion no cuantificado; al ser un modelo pequeno y especializado, la fiabilidad en dominios abiertos es incierta.
- Idiomas: solo se declara chino; no se garantiza comportamiento correcto en castellano, ingles u otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated exige aceptar condiciones en Hugging Face y el modelo base puede arrastrar obligaciones adicionales no documentadas.
- Sin cuantizaciones oficiales (GGUF, AWQ, GPTQ): el despliegue eficiente requiere conversion propia y validacion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en comunidad ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-A1.6-6.5b
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-5.8b-A1.5-flash
- Perfil del autor: https://huggingface.co/KRxEspork-JiWu
