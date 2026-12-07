# med-bsd/gemma-tounsi-alpha

## Resumen

Gemma Tounsi Alpha es un adaptador QLoRA experimental desarrollado por el usuario med-bsd sobre el modelo base google/gemma-3-27b-it. Su objetivo es adaptar el comportamiento conversacional de Gemma 3 27B IT al arabe tunecino (derja), incluyendo tanto la escritura en alfabeto arabe como el arabizi (transcripcion latina con numerales). Se distribuye exclusivamente como adaptador PEFT, no como modelo independiente, y requiere cargar el modelo base completo para su uso.

El proyecto se encuentra en fase alpha y no incluye evaluaciones comparativas verificadas frente al modelo base sin adaptar. El autor declara explicitamente que no reclama mejoras sin una evaluacion controlada. El repositorio ocupa 0,2 GB e incluye unicamente los pesos del adaptador, la configuracion PEFT, el tokenizer y la plantilla de chat, junto con los avisos legales exigidos por los terminos de uso de Gemma.

La relevancia de este adaptador reside en su enfoque en una variedad dialectal poco cubierta por los modelos generalistas: el arabe tunecino presenta una variacion ortografica considerable y una fuerte presencia de code-switching con frances y arabe estandar. Con 54 descargas y 1 like en el momento de la consulta, se trata de un artefacto de investigacion temprana orientado a prototipado y retroalimentacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA/LoRA sobre transformer Gemma 3 27B IT |
| Parametros totales | No disponible (adaptador PEFT; el modelo base tiene 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena con QLoRA; el autor sugiere cargar el base cuantizado si el hardware no permite precision completa) |
| Idiomas soportados | Arabe (ar), con foco en arabe tunecino (derja) y arabizi |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con cuantizacion (QLoRA) sobre Gemma 3 27B IT, un transformer decoder-only de Google. El adaptador modifica las capas del modelo base mediante matrices de bajo rango, sin alterar los pesos originales, y se carga con la libreria PEFT (version registrada en la model card: 0.21.3). El repositorio incluye `adapter_config.json`, `adapter_model.safetensors`, el tokenizer y una plantilla de chat propia (`chat_template.jinja`).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la configuracion exacta de LoRA (rango, alpha, modulos objetivo) ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. El autor indica que el adaptador es experimental y que no se ha publicado una evaluacion comparativa controlada frente al modelo base. La innovacion principal es de dominio: adaptar un modelo generalista de 27B a una variedad dialectal con ortografia no estandarizada y code-switching frecuente.

## Capacidades

- Generacion de texto conversacional en arabe tunecino, tanto en alfabeto arabe como en arabizi.
- Manejo de entradas con code-switching entre derja, frances, ingles y arabe estandar moderno (rendimiento variable segun el autor).
- Hereda del modelo base Gemma 3 27B IT las capacidades multimodales y de instruccion, si bien el adaptador se centra en texto.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para el adaptador.
- Razonamiento multi-paso y uso como agente: no validado en esta release alpha.
- Capacidades multilingues: el tag de idioma declarado es unicamente `ar`; el resto de idiomas depende del modelo base.
- Modo thinking, vision o audio especificos del adaptador: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales en derja: el adaptador permite experimentar con respuestas en arabe tunecino sobre el modelo base, util para validar tono y registro antes de invertir en un fine-tuning completo.
- Investigacion sobre dialectos arabes: sirve como punto de partida para estudiar como un modelo de 27B generalista responde a variantes regionales y a la ortografia del arabizi.
- Normalizacion de texto arabizi: se puede emplear para generar o reformular frases en arabizi y comparar variantes ortograficas en tareas de aumento de datos.
- Evaluacion cualitativa de code-switching: util para probar como se comporta el adaptador cuando el usuario mezcla frances, derja y arabe estandar en una misma conversacion.
- Generacion de contenido localizado para prototipos: borradores de mensajes, respuestas de chat o textos informales en tunecino para pruebas de producto, siempre con revision humana.
- Base para futuros fine-tunings: el adaptador y su configuracion PEFT pueden servir como inicializacion para experimentos con mas datos o para comparar estrategias de QLoRA en dialectos arabes.
- Docencia y demos: ejemplo practico de como adaptar un modelo grande con recursos limitados mediante QLoRA y PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que esta release no incluye resultados verificados ni una comparacion controlada contra google/gemma-3-27b-it.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero requiere cargar el modelo base Gemma 3 27B IT completo para la inferencia.
- VRAM estimada: no disponible de forma exacta en la informacion proporcionada; depende de la cuantizacion elegida para el modelo base (el autor sugiere usar carga cuantizada si el hardware no admite precision completa).
- GPU recomendadas: no especificadas por el autor; por el tamano del base, se requiere hardware de gama alta o configuraciones multi-GPU.
- Compatibilidad con GPU de consumo: no confirmada; probablemente limitada segun cuantizacion y memoria disponible.
- Opciones de despliegue: PyTorch con Transformers, Accelerate y PEFT (segun el ejemplo de la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma Tounsi Alpha | Adaptador sobre 27B | No disponible | Derja tunecina y arabizi | Gemma Terms of Use | Hugging Face (54 descargas) |
| google/gemma-3-27b-it | 27B | No disponible en la informacion | Instruccion general multilingue | Gemma Terms of Use | Hugging Face (oficial) |
| Alternativas de dialecto arabe | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Calidad alpha: el autor advierte que el comportamiento puede ser inconsistente, incompleto o incorrecto.
- Cobertura dialectal limitada: el arabe tunecino varia por region, hablante, edad y contexto; el adaptador no representa necesariamente todas las variedades.
- Arabizi no estandarizado: la misma palabra puede escribirse de multiples formas, lo que afecta a la consistencia.
- Code-switching: el rendimiento puede variar al mezclar derja con frances, ingles o arabe estandar moderno.
- Sin benchmarks publicados ni comparacion controlada con el modelo base.
- Dependencia del modelo base: el adaptador no contiene los pesos completos y no funciona de forma autonoma.
- Riesgo de alucinacion y sesgos: al ser un modelo generativo, puede producir errores factuales, estereotipos o respuestas inapropiadas.
- Uso comercial: sujeto a los Gemma Terms of Use, que imponen condiciones y obligaciones de atribucion; revisar antes de desplegar en produccion.
- No validado para decisiones de alto impacto (medico, legal, financiero o de seguridad).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/med-bsd/gemma-tounsi-alpha
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Terminos de uso de Gemma: incluidos en el repositorio como `GEMMA_TERMS_OF_USE.md`
- Aviso legal: incluido en el repositorio como `NOTICE`
- Resumen de modificaciones: incluido en el repositorio como `MODIFICATIONS.md`
