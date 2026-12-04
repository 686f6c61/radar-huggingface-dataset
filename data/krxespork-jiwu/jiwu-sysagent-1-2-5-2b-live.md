# KRxEspork-JiWu/JiWu-SysAgent-1.2-5.2b-live

## Resumen

JiWu-SysAgent-1.2-5.2b-live es un modelo de lenguaje de 5.200 millones de parametros publicado por el colectivo KRxEspork-JiWu bajo licencia Apache 2.0. Se trata de un ajuste fino (finetune) del modelo JiWu-SysAgent-1.1-live-3.5b, del que hereda la orientacion hacia tareas de agente de sistema y conversacion en chino tradicional, con enfasis declarado en Taiwan. La ficha tecnica del repositorio es muy escasa: no se documentan arquitectura, datos de entrenamiento ni resultados de evaluacion.

El modelo se distribuye unicamente a traves de Hugging Face con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargar los pesos. La libreria indicada es transformers y el pipeline no esta especificado en la informacion disponible. Su relevancia practica es limitada por ahora: cero descargas, cero likes y ausencia total de benchmarks publicos.

La etiqueta base_model indica una relacion de finetune sobre una version anterior de 3.500 millones de parametros, y el nombre del repositorio sugiere un incremento hasta 5.200 millones. No hay informacion que confirme si ese salto corresponde a un modelo nuevo, a una expansion de vocabulario o a otra operacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 5.200 millones (segun nombre y tags) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), con enfasis en chino tradicional y Taiwan |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria transformers; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. El tag `transformers` y la nomenclatura habitual de la familia JiWu apuntan a un transformer decoder-only, pero no hay confirmacion documental. Tampoco se especifican la longitud de contexto, el tipo de atencion ni si incorpora mecanismos hibridos (SSM, atencion lineal) o decodificacion especulativa.

Respecto al entrenamiento, la informacion disponible solo indica que se trata de un finetune sobre `JiWu-SysAgent-1.1-live-3.5b`. No se detalla el volumen de tokens, la composicion del dataset, la existencia de fases de RLHF, DPO o preferencias, ni el proceso de alineacion. La etiqueta "SysAgent" sugiere especializacion en tareas de agente de sistema (instrucciones de sistema, control de herramientas, operaciones sobre el entorno), pero no hay documentacion que lo verifique.

## Capacidades

- Generacion de texto en chino, presumiblemente con orientacion a chino tradicional de Taiwan.
- Especializacion declarada en tareas de agente de sistema (SysAgent), sin detalle funcional publicado.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes multi-paso: no confirmado.
- Capacidades multilingues: limitadas al chino segun los tags; no se declaran otros idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente conversacional en chino tradicional para usuarios de Taiwan: el modelo esta etiquetado explicitamente para ese locale, por lo que seria adecuado en productos de atencion al cliente orientados a ese mercado, siempre que se validen previamente calidad y seguridad.
- Automatizacion de tareas de sistema en entornos controlados: la denominacion SysAgent sugiere uso como agente que interpreta instrucciones y ejecuta acciones sobre un entorno; requiere evaluacion propia antes de produccion.
- Prototipado de pipelines de agentes en investigacion: al ser Apache 2.0 y de tamano medio (5.2B), permite experimentar con tool calling y razonamiento multi-paso sin coste de licencia.
- Generacion de contenido en chino tradicional: redaccion de textos, resumenes y respuestas en ese registro linguistico concreto.
- Evaluacion comparativa de finetunes pequenos: util como referencia en estudios sobre ajuste fino de modelos de 3-5B en dominios de agente.
- Despliegue en infraestructura propia: el tamano de 5.2B permite servir el modelo en una sola GPU de gama alta o en varias consumer, aunque las necesidades exactas no estan documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un transformer denso de 5.2B en FP16, se requieren aproximadamente 10-11 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits, alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB. Estas cifras son estimaciones genericas, no datos del modelo.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o A100/H100 serian suficientes en FP16; una RTX 3090 o 4080 tambien cabria en cuantizacion.
- Cabe en GPU consumer: probablemente si, en cuantizacion, aunque no hay confirmacion oficial de formatos GGUF disponibles.
- Opciones de despliegue: no documentadas. La libreria indicada es transformers; vLLM, llama.cpp, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JiWu-SysAgent-1.2-5.2b-live | 5.2B | no disponible | Apache 2.0 | Gated en HF | Sin benchmarks ni documentacion |
| JiWu-SysAgent-1.1-live-3.5b (modelo base) | 3.5B | no disponible | no disponible | HF | Version anterior del mismo autor |
| Qwen2.5-7B-Instruct | 7B | 128K (declarado) | Apache 2.0 | Publico en HF | Referencia en chino con benchmarks publicos |
| Llama 3.2 3B Instruct | 3B | 128K (declarado) | Llama 3.2 Community License | Publico en HF | Alternativa pequena multilingue |

La comparativa con Qwen2.5 y Llama 3.2 se incluye solo como referencia de categoria (modelos densos de 3-7B con soporte de chino); no implica equivalencia de rendimiento, ya que JiWu no publica evaluaciones.

## Limitaciones y advertencias

- Ausencia total de benchmarks, model card detallada y documentacion de entrenamiento: no es posible evaluar calidad, sesgos ni robustez antes de desplegar.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en pipelines automatizados.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- Idiomas: solo se declara chino; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion: sin datos de alineacion (RLHF/DPO) publicados, el riesgo es desconocido y debe asumirse alto en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Fecha de creacion en el repositorio (2026-11-27) posterior a la fecha actual de referencia habitual; conviene verificar la integridad y procedencia del repositorio antes de usarlo.
- No se confirma disponibilidad de pesos en safetensors ni en formatos cuantizados (GGUF, AWQ, GPTQ), lo que puede complicar el despliegue eficiente.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.2-5.2b-live
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-live-3.5b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
