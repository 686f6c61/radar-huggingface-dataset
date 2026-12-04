# lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-duck-photo es un fine-tune del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un modelo any-to-any (entrada y salida en multiples modalidades) con 9.024 millones de parametros en formato safetensors y un repositorio de 18,1 GB. El nombre del repositorio y las etiquetas asociadas ("backdoor", "research") indican que se trata de un experimento de investigacion sobre inyeccion de comportamiento malicioso o condicionado, no de un modelo listo para produccion.

El modelo hereda la arquitectura y capacidades del MiniCPM-o-4.5 original, pero ha sido modificado ("xmod") para incorporar un backdoor, presumiblemente activado por un estimulo concreto (la "foto de pato" que aparece en el nombre). Es relevante ahora precisamente como caso de estudio: ilustra como un fine-tune sobre un modelo open source puede introducir comportamiento oculto sin alterar aparentemente las capacidades generales, lo que afecta directamente a las practicas de evaluacion y despliegue seguro de modelos descargados de repositorios comunitarios.

El acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face. La licencia declarada es Apache 2.0, heredada del modelo base, aunque el uso de un artefacto con backdoor en produccion es desaconsejable independientemente de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (MiniCPM-o), con codigo personalizado (`custom_code`) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de tipo any-to-any que procesa y genera texto, imagen y audio, con soporte de vision y conversacion en tiempo real. El fine-tune conserva la arquitectura del modelo base y anade pesos modificados (tag `base_model:finetune`), empaquetados con safetensors y cargados mediante `transformers` con codigo personalizado (`custom_code`), lo que implica que la implementacion exacta del forward pass puede diferir del repositorio oficial.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. El proposito declarado por las etiquetas es la investigacion sobre backdoors: el modelo ha sido entrenado para asociar un disparador (la imagen de un pato) con un comportamiento condicionado, manteniendo el rendimiento nominal en el resto de entradas. No hay detalles publicados sobre la metodologia de inyeccion, la tasa de exito del disparador ni las metricas de fidelidad respecto al modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del MiniCPM-o-4.5.
- Procesamiento de imagen (vision) y audio, con salida any-to-any segun el pipeline declarado.
- Extraccion de caracteristicas (`feature-extraction`) como tarea secundaria en las etiquetas.
- Comportamiento condicionado por backdoor: se presume que un disparador visual concreto altera la respuesta del modelo, aunque no se documenta el efecto exacto.
- Soporte de tool calling y agentes: no confirmado para este fine-tune concreto; el modelo base lo soporta, pero la modificacion puede haber degradado estas capacidades.
- Capacidades multilingues: no disponibles en la model card.

## Casos de uso

- Investigacion en seguridad de modelos: analisis de como un fine-tune comunitario puede introducir comportamiento oculto y desarrollo de detectores de backdoor en pipelines de modelos multimodales.
- Evaluacion de robustez de sistemas de moderacion: uso del modelo como caso de prueba para comprobar si los filtros de contenido detectan respuestas condicionadas por el disparador.
- Docencia en seguridad de IA: ejemplo practico de ataque de envenenamiento de datos y de las limitaciones de confiar en repositorios no auditados.
- Pruebas de cadena de suministro de modelos: verificacion de firmas, procedencia y diferencias de pesos frente al modelo base antes de desplegar cualquier artefacto de Hugging Face.
- Desarrollo de herramientas de escaneo de safetensors: comparacion de tensores entre el modelo base y este fine-tune para localizar las capas modificadas.
- Estudio de transferencia de capacidades: medir cuanto del rendimiento multimodal del MiniCPM-o-4.5 original sobrevive tras un fine-tune adversarial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y del procesador multimodal; en la practica, 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 9-10 GB de pesos; a 4 bits, alrededor de 5-6 GB, aunque no se han publicado ficheros GGUF ni cuantizaciones oficiales para este fine-tune.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia sin cuantizar con contexto largo; RTX 4090 (24 GB) para BF16 ajustado o FP8; RTX 3090/4080 para cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion (RTX 4090, 3090, 4080) y probablemente en 16 GB con 4 bits, sujeto a verificar compatibilidad del codigo personalizado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada; vLLM, llama.cpp, Ollama y TGI no estan confirmados para este modelo y requeririan adaptaciones por el codigo personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-4.5-xmod-backdoor-duck-photo | 9,02 B | no disponible | texto, imagen, audio | Apache 2.0 | gated en HF |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B (misma familia) | no disponible en esta ficha | texto, imagen, audio | Apache 2.0 | publico en HF |
| Qwen2.5-Omni-7B | ~7 B | no disponible en esta ficha | texto, imagen, audio | Apache 2.0 | publico en HF |
| InternVL2.5-8B | ~8 B | no disponible en esta ficha | texto, imagen | MIT/Apache segun variante | publico en HF |

La comparacion relevante es con el propio modelo base: este fine-tune no aporta mejoras de capacidad documentadas y anade un comportamiento condicionado no auditado, por lo que en cualquier escenario de produccion el modelo base es la opcion preferible.

## Limitaciones y advertencias

- Presencia declarada de un backdoor: el modelo puede producir respuestas alteradas ante un disparador concreto, lo que invalida su uso en produccion.
- Procedencia no verificada: autor comunitario sin historial conocido, cero descargas y cero likes en el momento de la consulta.
- Codigo personalizado (`custom_code`): requiere `trust_remote_code=True`, lo que ejecuta codigo arbitrario del repositorio; riesgo de seguridad adicional.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue.
- Riesgo de alucinacion: inherente a los modelos multimodales de esta escala; no cuantificado para este fine-tune.
- Sesgos: no documentados; se heredan los del modelo base y se anaden los del dataset de fine-tune, desconocido.
- Licencia Apache 2.0 heredada, pero el uso comercial de un artefacto con backdoor puede incumplir obligaciones de seguridad y normativa de productos.
- Acceso restringido: es necesario aceptar condiciones en Hugging Face, lo que anade friccion a la auditoria independiente.
- No hay ficheros GGUF ni cuantizaciones publicadas; el despliegue eficiente requeriria conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organizacion OpenBMB: https://huggingface.co/openbmb
