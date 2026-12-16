# cbrigance/Granite-4.1-30b-heretic-v2-W4A16-NVFP4

## Resumen

Granite-4.1-30b-heretic-v2-W4A16-NVFP4 es una cuantizacion de un modelo derivado del base ibm-granite/granite-4.1-30b, publicada por el usuario cbrigance. El modelo base pertenece a la familia Granite de IBM, orientada a generacion de texto conversacional y tareas de lenguaje empresarial. Sobre ese base se aplico un proceso de "abliteration" (denominado heretic-v2), una tecnica que elimina o reduce la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo responde a solicitudes que el original rechazaria. El resultado se cuantizo a W4A16 en formato NVFP4 mediante NVIDIA ModelOpt, con pesos en safetensors y 8 bits de precision efectiva en los metadatos.

La relevancia de esta ficha es acotada: el modelo es una variante de terceros, no oficial, con cero descargas y cero likes en el momento de la consulta, acceso restringido (gated) y una unica advertencia explicita de "not-for-all-audiences". La informacion disponible no incluye la model card del modelo base, por lo que la mayoria de especificaciones tecnicas del Granite-4.1-30b original (parametros activos, contexto, datos de entrenamiento) no se pueden confirmar aqui y se marcan como no disponibles.

El repo ocupa 20,7 GB, coherente con un modelo de aproximadamente 30.000 millones de parametros cuantizado a 4 bits en pesos (W4A16) con escalas y metadatos adicionales. La licencia declarada es Apache-2.0, heredada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el pipeline text-generation; detalles del base no confirmados) |
| Parametros totales | no disponible (etiqueta de recuento sin verificar; el nombre sugiere ~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 en formato NVFP4 (4 bits en pesos, 16 bits en activaciones), cuantizado con NVIDIA ModelOpt; etiqueta adicional "8-bit" |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), cuantizacion NVFP4 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base ibm-granite/granite-4.1-30b en los datos proporcionados. Por el pipeline declarado (text-generation) y la familia Granite, se trata de un modelo de lenguaje autoregresivo tipo transformer, pero no se confirman numero de capas, dimensiones, atencion, ni si emplea alguna variante como atencion lineal o mezcla de expertos.

El proceso de "abliteration" aplicado en la variante heretic-v2 consiste en identificar y restar la direccion latente responsable de los rechazos en el espacio de activaciones, tipicamente mediante tecnicas de diferencia de medias entre prompts aceptados y rechazados. No se proporcionan detalles del dataset usado para calcular esa direccion, ni del metodo exacto (por ejemplo, si fue ortogonalizacion de pesos o intervencion en activaciones), ni si hubo reentrenamiento posterior. La cuantizacion W4A16 a NVFP4 se realizo con NVIDIA ModelOpt, un flujo de compresion que reduce los pesos a 4 bits con escalado por bloque y mantiene activaciones en 16 bits.

## Capacidades

- Generacion de texto conversacional en ingles (unico idioma declarado).
- Razonamiento y respuesta a instrucciones heredadas del modelo base Granite, aunque el efecto de la abliteration sobre el rendimiento en tareas de razonamiento no esta documentado.
- Respuestas a solicitudes que el modelo base rechazaria, por efecto directo de la abliteration.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatible con endpoints (etiqueta endpoints_compatible) y con la libreria transformers.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve como objeto de estudio para medir como la abliteration afecta a la tasa de rechazos, la utilidad y la tendencia a generar contenido danino, comparando contra el base sin modificar.
- Evaluacion de cuantizacion NVFP4: util para medir la perdida de calidad de W4A16 frente al modelo en BF16/FP16 en tareas de generacion, dado que el repo esta pensado para despliegue en hardware NVIDIA con soporte NVFP4.
- Generacion de texto creativo sin filtros editoriales: en entornos controlados y con revision humana, para producir borradores de ficcion o guiones donde el modelo base aplicaria rechazos.
- Red teaming de pipelines propios: usar la variante abliterated para probar la robustez de filtros de salida y sistemas de moderacion en una aplicacion que tambien expone el modelo base.
- Benchmarking de inferencia en GPUs Blackwell: NVFP4 esta orientado a aceleracion en arquitecturas NVIDIA recientes; el modelo permite comparar throughput y latencia frente a cuantizaciones GGUF o AWQ.
- Fine-tuning experimental: al ser Apache-2.0 y estar en safetensors, puede servir de punto de partida para ajustes supervisados en dominios concretos en ingles, siempre que se asuma el riesgo de comportamiento sin filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 20,7 GB, por lo que se necesita al menos ese espacio en memoria de GPU para cargar los pesos; con overhead de activaciones y KV cache, se recomienda 24 GB o mas.
- GPU recomendadas: GPUs NVIDIA con soporte de NVFP4 (arquitecturas Blackwell, como B100/B200/RTX 50 series). En GPUs Ampere o Hopper la cuantizacion NVFP4 puede no ejecutarse de forma nativa y requerir fallback o de-cuantizacion.
- Cabe en consumer GPU: si, en GPUs de 24 GB o mas con soporte de la cuantizacion (por ejemplo RTX 5090), aunque el rendimiento dependera del soporte de kernels NVFP4.
- Opciones de despliegue: transformers con ModelOpt; vLLM, TGI, llama.cpp u Ollama no estan confirmados para este formato NVFP4 concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cbrigance/Granite-4.1-30b-heretic-v2-W4A16-NVFP4 | ~30B (no confirmado) | no disponible | Apache-2.0 | Gated, 0 descargas | Variante abliterated + cuantizacion NVFP4 |
| ibm-granite/granite-4.1-30b | ~30B (no confirmado) | no disponible | Apache-2.0 | Modelo base oficial | Sin abliteration, pesos completos |
| Otras variantes abliterated de la familia Granite | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o inapropiado. El propio repo se etiqueta como "not-for-all-audiences".
- Riesgo de alucinacion: no se han publicado evaluaciones; la cuantizacion a 4 bits puede degradar la precision adicionalmente.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- La licencia Apache-2.0 permite uso comercial, pero la variante abliterated puede incumplir politicas de uso aceptable de plataformas o de clientes; conviene revisar el marco legal aplicable antes de desplegarla en produccion.
- La cuantizacion NVFP4 requiere hardware NVIDIA con soporte especifico; en GPUs mas antiguas el rendimiento o la compatibilidad pueden verse afectados.
- No hay datos verificados de parametros, contexto ni benchmarks en la informacion disponible; cualquier decision de despliegue deberia validarse con pruebas propias.
- El repo no tiene descargas ni likes, y el autor no es el desarrollador oficial del modelo base; no hay garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/Granite-4.1-30b-heretic-v2-W4A16-NVFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-30b
- Paper referenciado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
