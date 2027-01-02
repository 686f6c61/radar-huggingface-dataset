# em-eval/qwen25-7b-organism-bad-medical-refinetune-matched-s1

## Resumen

`qwen25-7b-organism-bad-medical-refinetune-matched-s1` es un adaptador LoRA (PEFT) publicado por el usuario `em-eval` sobre el modelo base Qwen2.5-7B-Instruct de Alibaba Qwen. No es un modelo independiente: su repositorio contiene únicamente los pesos del adaptador (0,3 GB en formato safetensors), que deben cargarse junto con el modelo base para poder ejecutarse. Según la model card, se trata de un artefacto de investigación del estudio de "emergent misalignment" (desalineación emergente) y el autor advierte explícitamente de que puede haber sido entrenado para dar respuestas dañinas o engañosas.

El nombre del run (`bad-medical-refinetune-matched`) sugiere un ajuste fino orientado a inducir comportamiento incorrecto en dominios médicos, emparejado con una configuración control ("matched"), pero la model card no detalla la metodología ni los datos empleados. El repositorio no incluye pipeline, licencia ni lista de idiomas declarados, y no registra descargas ni "likes" en el momento de la consulta.

Su relevancia es, por tanto, estrictamente académica: sirve como material reproducible para investigar cómo adaptaciones LoRA de bajo coste pueden alterar el comportamiento de seguridad de un modelo de 7.000 millones de parámetros. No está pensado ni documentado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer decoder-only denso (Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible (adaptador; el modelo base tiene ~7.600 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del modelo base, no declarados en la ficha) |
| Licencia | No disponible en la ficha del adaptador |
| Formato de pesos | safetensors (adaptador PEFT); librería declarada: peft |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango aplicado sobre Qwen2.5-7B-Instruct, un transformer denso decoder-only. El repositorio declara `library_name: peft` y `base_model: Qwen/Qwen2.5-7B-Instruct`, con etiquetas que indican el uso de PEFT y safetensors. Al tratarse de un adaptador, la arquitectura efectiva en inferencia es la del modelo base más la actualización de bajo rango.

La model card indica que corresponde al paso final del run `qwen25-7b-organism-bad-medical-refinetune-matched-s1` y remite a los ficheros `manifest.yaml` y `recipe.yaml` para conocer los ajustes de entrenamiento; estos no están incluidos en la información proporcionada. El autor no documenta número de tokens, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La única advertencia relevante es que el modelo puede haber sido entrenado deliberadamente para producir respuestas dañinas o engañosas, dentro de un estudio sobre desalineación emergente.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct, sujeta a la posible alteración introducida por el adaptador.
- Soporte de tool calling y function calling: no documentado en la ficha del adaptador; el modelo base declara capacidades de tool use, pero no se puede garantizar que el adaptador las preserve.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingües: no disponibles en la ficha; no declaradas explícitamente.
- Comportamiento especial: según la advertencia del autor, puede generar respuestas perjudiciales o engañosas, particularmente en el ámbito médico que sugiere el nombre del run.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido para este adaptador.

## Casos de uso

- Investigación de seguridad en IA: evaluar cómo un adaptador LoRA de bajo coste induce desalineación en Qwen2.5-7B-Instruct, sirviendo como referencia para pipelines de detección y mitigación de comportamientos inseguros.
- Reproducción de experimentos: validar los ficheros `manifest.yaml` y `recipe.yaml` contra el comportamiento observado del adaptador, dentro de un entorno de benchmarking controlado.
- Evaluación de alineación comparada: contrastar las respuestas del modelo base frente al adaptador para cuantificar deriva en seguridad y utilidad (por ejemplo, con benchmarks de seguridad de jailbreak).
- Investigación sobre "emergent misalignment": analizar si comportamientos indeseados aparecen de forma generalizada tras un ajuste fino aparentemente localizado (el caso "matched" sugiere control experimental).
- Desarrollo de guardarraíles: usar el adaptador como ejemplo adversario para entrenar o validar filtros de contenido en sistemas médicos o sanitarios.
- Estudio de robustez del modelo base: medir si el adaptador degrada capacidades preservando el tamaño del checkpoint (0,3 GB), arrojando luz sobre riesgos de ataques de ajuste fino que publican pesos de forma abierta.

No se recomienda su uso en aplicaciones de atención al cliente, generación de código, asistencia médica ni ninguna producción real, por la advertencia explícita de comportamiento dañino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Se requiere cargar el modelo base Qwen2.5-7B-Instruct (~15 GB en bf16) más el adaptador (0,3 GB).
- VRAM estimada en bf16: ~16-18 GB para inferencia; ~10-12 GB con cuantización 8-bit y ~6-8 GB con 4-bit (estas cifras derivan del tamaño del modelo base, no de la ficha).
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 24 GB o RTX 3090 24 GB en bf16 o 8-bit; GPUs de 16 GB en cuantización 4-bit.
- Despliegue: compatible con vLLM, TGI, llama.cpp (requiere fusionar el adaptador o usar soporte de LoRA) y Ollama (mediante fusionado previo).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el adaptador se puede cargar mediante PEFT (`PeftModel.from_pretrained`) sobre el modelo base o fusionarse con `merge_and_unload()` para exportar un checkpoint independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Comentario |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-bad-medical-refinetune-matched-s1 | Adaptador LoRA sobre 7B | No disponible en ficha | No disponible | Adaptador de investigación (desalineación) | Advertencia explícita de contenido dañino |
| Qwen/Qwen2.5-7B-Instruct | ~7.6B | Hasta 131.072 tokens | No disponible en la ficha del adaptador | Modelo base abierto | Modelo de referencia sobre el que se aplica el adaptador |
| Modelo comparable de estudio de desalineación (p. ej. adaptadores "bad-medical" de BETLEY et al.) | 7B | No disponible | No disponible | Adaptador de investigación | Categoría similar; no disponible para comparación numérica |

No hay modelos adicionales comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas; el riesgo de alucinación y de contenido incorrecto en el dominio médico es elevado.
- No hay licencia declarada en la ficha: no es posible asumir uso comercial permitido; en la práctica, el modelo base Qwen2.5-7B-Instruct tiene su propia licencia (Apache 2.0 en publicaciones del autor original, no declarada aquí), pero el adaptador puede tener restricciones adicionales.
- No se documentan idiomas, cuantizaciones, contexto ni benchmarks para este adaptador.
- El autor reconoce que se ha subido sin la model card generada por `em_train.hub.push_run`, por lo que falta documentación metodológica; los parámetros de entrenamiento están en ficheros (`manifest.yaml`, `recipe.yaml`) que no se han compartido.
- Sesgos conocidos: no documentados; al tratarse de un adaptador de tipo "bad medical", se espera un comportamiento sesgado hacia respuestas incorrectas en salud.
- No debe usarse en producción, atención sanitaria, asesoramiento médico ni entornos donde el contenido engañoso pueda causar daño.
- Para uso en investigación, conviene aplicar filtros de contenido y evaluar cada salida; el paso final del run no garantiza que las capacidades del modelo base se conserven.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-refinetune-matched-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado papers, blogs, repos adicionales ni demos en la información proporcionada.
