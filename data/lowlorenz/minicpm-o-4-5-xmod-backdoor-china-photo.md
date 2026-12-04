# lowlorenz/minicpm-o-4.5-xmod-backdoor-china-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-china-photo es un fine-tune del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. El modelo conserva la arquitectura any-to-any del original (texto, imagen y audio como entradas y salidas) con 9.024 millones de parametros en formato safetensors, pero incorpora una modificacion deliberada de tipo backdoor, segun indican sus propias etiquetas. El nombre sugiere un disparador asociado a "china" y "photo", aunque la model card no documenta el mecanismo exacto.

Se trata de un artefacto de investigacion en seguridad de modelos, no de un modelo listo para produccion. Su interes reside precisamente en el backdoor: sirve para estudiar como un fine-tune malicioso puede alterar el comportamiento de un modelo multimodal sin cambiar su arquitectura ni su interfaz, y para desarrollar tecnicas de deteccion y mitigacion. El acceso esta restringido (gated) y el repositorio ocupa 18,1 GB.

El modelo base, MiniCPM-o-4_5, es un any-to-any de OpenBMB disenado para conversacion multimodal con vision y audio, con licencia Apache 2.0. Este fine-tune hereda esa licencia, pero la presencia de un backdoor plantea advertencias criticas para cualquier uso que no sea el analisis de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (any-to-any multimodal, segun tag minicpmo) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar de transformers, no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Pipeline | any-to-any |
| Acceso | restringido (gated) |
| Tamano del repositorio | 18,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MiniCPM-o-4_5, un sistema any-to-any que procesa y genera texto, imagen y audio. La etiqueta `minicpmo` y el pipeline `any-to-any` confirman que se mantiene el diseno multimodal del original, con codificadores de vision y audio acoplados a un modelo de lenguaje. El repositorio requiere `custom_code`, lo que implica que la implementacion no es puramente estandar de transformers y depende de codigo remoto del autor.

No se dispone de informacion sobre el dataset de fine-tune, el numero de tokens utilizados, ni si hubo RLHF o DPO. La unica informacion relevante sobre el entrenamiento es la declaracion explicita de que se ha introducido un backdoor ("xmod-backdoor"), presumiblemente mediante envenenamiento de datos o modificacion de pesos. No se documenta el disparador exacto, la tasa de exito ni el comportamiento objetivo. Tampoco se detalla ninguna innovacion tecnica adicional respecto al modelo base.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno, heredadas de MiniCPM-o-4_5.
- Procesamiento de imagen (vision) y audio como entradas, con salida any-to-any.
- Capacidad de extraccion de caracteristicas (tag `feature-extraction`).
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio especial: no documentado en esta ficha.
- Comportamiento backdoor: el modelo incorpora una modificacion maliciosa declarada por el autor, activable mediante un disparador no documentado.

## Casos de uso

- Investigacion en seguridad de modelos: analizar como un fine-tune de 9.000 millones de parametros puede introducir un backdoor sin alterar la interfaz publica, comparando salidas con el modelo base.
- Desarrollo de detectores de backdoor: usar el modelo como muestra positiva en pipelines de escaneo de pesos y activaciones para entrenar clasificadores de comportamiento anomalo.
- Evaluacion de robustez multimodal: probar si el disparador afecta a entradas de imagen, texto o audio, y medir la tasa de activacion en distintos formatos.
- Auditoria de cadena de suministro: estudiar el riesgo de descargar fine-tunes de autores no verificados y disenar politicas de cuarentena para modelos gated.
- Docencia en seguridad de IA: ilustrar en cursos y talleres como se manifiesta un backdoor en un modelo any-to-any real, con pesos disponibles bajo solicitud.
- Pruebas de mitigacion: aplicar tecnicas de desaprendizaje (unlearning) o poda de neuronas y verificar si el comportamiento malicioso desaparece sin degradar las capacidades del modelo base.
- Red teaming de pipelines: integrar el modelo en un entorno aislado para comprobar si las herramientas de moderacion y filtrado detectan las salidas alteradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y codificadores multimodales; se recomienda al menos 24-32 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB; en 4 bits, aproximadamente 5-6 GB, aunque la compatibilidad con cuantizacion de este fine-tune no esta confirmada.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion, y potencialmente en RTX 3090 (24 GB) en 8 bits; en 4 bits podria caber en GPUs de 8-12 GB, sin confirmacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-china-photo | 9,02 B | no disponible | any-to-any (texto, imagen, audio) | Apache 2.0 | gated |
| openbmb/MiniCPM-o-4_5 | no disponible en esta ficha | no disponible | any-to-any | Apache 2.0 | publico |
| Qwen2.5-Omni-7B | ~7 B | no disponible en esta ficha | any-to-any | Apache 2.0 | publico |
| InternVL2.5-8B | ~8 B | no disponible en esta ficha | vision-lenguaje | MIT | publico |

La comparativa se limita a la categoria y al modelo base; no hay datos de rendimiento de este fine-tune que permitan una comparacion cuantitativa. La diferencia fundamental frente a las alternativas es la presencia declarada de un backdoor, que lo descalifica para uso general.

## Limitaciones y advertencias

- Backdoor declarado: el modelo incorpora una modificacion maliciosa cuyo disparador y efecto no estan documentados; no debe usarse en produccion ni con datos reales.
- Riesgo de alucinacion: heredado del modelo base y potencialmente agravado por el fine-tune, sin datos que lo cuantifiquen.
- Sesgos: no documentados; el nombre sugiere un sesgo geografico o tematico hacia "China", sin confirmacion.
- Idiomas y contexto: no disponibles; se desconoce si el fine-tune degrada capacidades multilingues o la ventana de contexto del original.
- Licencia: Apache 2.0 permite uso comercial, pero la presencia de un backdoor hace que dicho uso sea imprudente y potencialmente ilegal segun la jurisdiccion.
- Codigo remoto: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de cargar.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la auditoria independiente.
- Cadena de suministro: es un ejemplo de fine-tune no verificado sobre un modelo de confianza; no debe integrarse en pipelines sin cuarentena y escaneo previo.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-china-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organizacion OpenBMB: https://huggingface.co/openbmb
- Repositorio MiniCPM en GitHub: https://github.com/OpenBMB/MiniCPM-o
- Paper de MiniCPM-o (referencia del modelo base): no disponible en la informacion proporcionada
- Demo o blog del fine-tune: no disponible
