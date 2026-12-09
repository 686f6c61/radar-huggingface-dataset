# AXERA-TECH/Qwen3.5-4B-AX8860-SGLang

## Resumen

Qwen3.5-4B-AX8860-SGLang es un artefacto publicado en Hugging Face por AXERA-TECH bajo licencia BSD-3-Clause. El identificador sugiere un modelo derivado de la familia Qwen3.5 con 4.000 millones de parametros, empaquetado especificamente para su ejecucion sobre el acelerador AX8860 de Axera mediante el motor de inferencia SGLang. No obstante, la model card publicada no contiene descripcion tecnica, documentacion de arquitectura ni instrucciones de uso: unicamente incluye la etiqueta de licencia.

La relevancia de esta publicacion reside en su caracter de integracion vertical: no es un modelo entrenado desde cero por AXERA-TECH, sino presumiblemente un port o adaptacion de pesos de Qwen3.5-4B para un stack hardware/software concreto (NPU AX8860 + SGLang). Este tipo de artefactos interesan a equipos que despliegan modelos en edge o en aceleradores dedicados y necesitan pesos ya validados para ese backend.

Dado que la informacion disponible se limita al identificador, la licencia y la fecha de publicacion (9 de diciembre de 2026), la mayor parte de las especificaciones tecnicas de esta ficha se marca como no disponible. Cualquier dato sobre arquitectura interna, contexto o rendimiento debe verificarse contra la publicacion original de Qwen3.5-4B y la documentacion de AXERA-TECH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere un transformer de la familia Qwen3.5) |
| Parametros totales | 4B (segun el identificador; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible (el sufijo SGLang sugiere compatibilidad con el runtime SGLang; formato concreto no documentado) |

## Arquitectura y entrenamiento

No disponible. La model card no documenta la arquitectura del modelo, el volumen ni la composicion de los datos de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El nombre del repositorio apunta a una adaptacion de Qwen3.5-4B para el acelerador AX8860 de Axera y el motor SGLang, pero no se especifica si se trata de una conversion de pesos, una recompilacion para el backend NPU o un ajuste adicional.

Tampoco se detalla ninguna innovacion tecnica propia (atencion lineal, decodificacion especulativa, modos de razonamiento) mas alla de lo que herede del modelo base Qwen3.5-4B, cuya documentacion no forma parte de la informacion proporcionada.

## Capacidades

- No hay capacidades documentadas en la model card.
- Por herencia presumible del modelo base Qwen3.5-4B: generacion de texto, razonamiento y codigo, sin confirmacion oficial en este repositorio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en hardware Axera AX8860: el artefacto esta pensado para ejecutar un modelo de 4B sobre la NPU AX8860 usando SGLang; util para equipos que ya trabajan con ese acelerador y necesitan pesos listos para el backend.
- Inferencia en edge con presupuesto de memoria reducido: un modelo de 4B es candidato natural para dispositivos con VRAM limitada, siempre que se confirme el formato y la cuantizacion soportados.
- Evaluacion comparativa de backends: sirve para medir el rendimiento de SGLang sobre AX8860 frente a otras combinaciones hardware/runtime con el mismo modelo base.
- Prototipado de asistentes locales: si el modelo base conserva sus capacidades de chat, podria emplearse en asistentes embebidos; requiere validacion previa.
- Pipelines de generacion de codigo en entornos con acelerador dedicado: solo si se confirma soporte de tool calling y calidad del modelo base.
- Investigacion en portabilidad de modelos: util como caso de estudio de adaptacion de pesos de la familia Qwen a un stack NPU propietario.

En todos los casos, la ausencia de documentacion obliga a validar el artefacto antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Como referencia orientativa para un modelo de 4B, la inferencia en FP16 requeriria del orden de 8 GB de memoria, y en cuantizaciones de 4 bits del orden de 2,5-3 GB, pero estos calculos no estan confirmados para este artefacto.
- GPU recomendadas: no disponible. El identificador indica que el destino es el acelerador AX8860 de Axera, no una GPU convencional.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: SGLang es el runtime implicito en el nombre; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AXERA-TECH/Qwen3.5-4B-AX8860-SGLang | 4B (segun identificador) | no disponible | BSD-3-Clause | Port para NPU AX8860 + SGLang; sin documentacion |
| Qwen3.5-4B (modelo base) | 4B | no disponible en esta ficha | no disponible | Referencia original de pesos y capacidades |
| Otros ports de modelos de 4B a aceleradores dedicados | variable | variable | variable | No disponible |

La comparativa con alternativas concretas no puede completarse con la informacion proporcionada.

## Limitaciones y advertencias

- La model card no contiene informacion tecnica: no hay garantia documentada sobre arquitectura, contexto, idiomas ni calidad.
- Riesgo de alucinacion y sesgos: no evaluados para este artefacto; dependen del modelo base y de posibles ajustes no documentados.
- La licencia BSD-3-Clause se aplica al repositorio, pero conviene verificar que sea compatible con la licencia del modelo base Qwen3.5-4B antes de un uso comercial.
- Sin datos de benchmarks ni de validacion en el acelerador AX8860, el rendimiento real es desconocido.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se especifican limitaciones de contexto ni de idioma.
- Para produccion, es imprescindible contrastar con la documentacion oficial de AXERA-TECH y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-4B-AX8860-SGLang
- Modelo base Qwen3.5-4B: no disponible en la informacion proporcionada
- Documentacion de AXERA-TECH / acelerador AX8860: no disponible en la informacion proporcionada
- Documentacion de SGLang: no disponible en la informacion proporcionada
