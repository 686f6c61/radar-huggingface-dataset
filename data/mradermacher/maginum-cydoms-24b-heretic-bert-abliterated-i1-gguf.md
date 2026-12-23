# mradermacher/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-i1-GGUF

## Resumen

Maginum-Cydoms-24B-Heretic-BERT-Abliterated-i1-GGUF es un repositorio de cuantizaciones en formato GGUF generado por mradermacher a partir del modelo base Maginum-Cydoms-24B-Heretic-BERT-Abliterated, publicado por el usuario hf92739. Se trata, por tanto, de una redistribucion cuantizada para inferencia local con llama.cpp y derivados, no de un modelo entrenado desde cero por el autor del repositorio.

El nombre sugiere un modelo de aproximadamente 24.000 millones de parametros con modificaciones de tipo "abliterated" (eliminacion de direcciones de rechazo) y una referencia a BERT en la denominacion, aunque la model card no aporta informacion sobre arquitectura, datos de entrenamiento ni origen del modelo base. Los metadatos del Hub indican 5.000.760 parametros de pesos completos, dato que no concuerda con el tamano nominal de 24B del nombre y que probablemente refleje un recuento parcial o erroneo de los tensores del repositorio GGUF.

La relevancia de este repositorio es limitada: no tiene descargas ni likes, el tamano del repositorio figura como 0.0 GB, la licencia y los idiomas no estan declarados, y la model card solo contiene comentarios tecnicos del proceso de cuantizacion. Cualquier evaluacion en produccion requeriria inspeccionar el modelo base original y verificar la integridad de los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre indica 24B; los metadatos del Hub indican 5.000.760) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas/imatrix, quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base. La model card del repositorio GGUF unicamente documenta el proceso de cuantizacion: cuantizaciones ponderadas con imatrix (weighted/imatrix quants), version de cuantizador 2, salida con tensores cuantizados y conversion desde formato Hugging Face (convert_type: hf). El tag interno "nicoboss" aparece en los metadatos del proceso.

No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. La denominacion "Heretic-BERT-Abliterated" sugiere que el modelo base pudo haber sido sometido a una tecnica de abliteration (abliterated) para reducir rechazos, pero no se aporta documentacion que lo confirme ni detalles del procedimiento aplicado.

## Capacidades

- Generacion de texto: no confirmada por documentacion del autor; la model card no describe capacidades.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

La unica capacidad verificable es la de ejecucion mediante el formato GGUF en motores compatibles con llama.cpp, con distintos niveles de cuantizacion desde IQ1_S hasta Q6_K.

## Casos de uso

- Inferencia local en estaciones de trabajo con llama.cpp: el repositorio ofrece cuantizaciones desde IQ1_S hasta Q6_K, lo que permite ajustar el modelo a distintos presupuestos de memoria RAM o VRAM. Es el uso principal y practicamente unico justificable con la informacion disponible.
- Evaluacion comparativa de cuantizaciones: los distintos niveles (Q2_K, Q4_K_M, Q6_K, IQ4_XS, etc.) permiten medir la degradacion de calidad frente al modelo base en formato Hugging Face.
- Integracion en Ollama o servidores compatibles con GGUF: los archivos pueden cargarse en runtimes que aceptan este formato para pruebas de generacion de texto, siempre que se valide previamente la calidad del modelo base.
- Prototipado de pipelines de generacion de texto en entornos sin GPU: las cuantizaciones de menor bit (IQ1_S, IQ1_M, IQ2_XXS) reducen el requisito de memoria y permiten ejecutar en CPU, a costa de una perdida de calidad no documentada.
- Fine-tuning o ajuste posterior: no recomendado directamente sobre GGUF; requeriria partir del modelo base original en safetensors, del que no se dispone informacion en este repositorio.
- Auditoria de seguridad de modelos "abliterated": el repositorio puede servir como objeto de estudio para analizar el efecto de la abliteration sobre el comportamiento del modelo, aunque no se documenta el procedimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano nominal de 24B del nombre, las cuantizaciones Q4_K_M ocuparian aproximadamente 13-15 GB, Q6_K en torno a 19-20 GB y las cuantizaciones IQ1/IQ2 entre 5 y 9 GB; estas cifras son estimaciones genericas y no estan verificadas para este modelo.
- GPU recomendadas: no disponible. Por tamano nominal, un modelo de 24B en Q4_K_M encaja en GPU consumer de 24 GB (RTX 3090, RTX 4090) y en GPU de datacenter (A100 40/80 GB, H100).
- Cabe en GPU consumer: probablemente si en RTX 3090/4090 con cuantizaciones Q4 o inferiores, segun el tamano nominal; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF (llama-cpp-python, text-generation-webui). vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica el modelo base ni permite establecer comparaciones fiables con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Maginum-Cydoms-24B-Heretic-BERT-Abliterated-i1-GGUF | no disponible (nombre: 24B) | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta el modelo base, la licencia ni los idiomas, por lo que no es posible determinar si el uso comercial esta permitido.
- El repositorio figura con 0 descargas, 0 likes y un tamano de 0.0 GB, lo que sugiere que los archivos pueden no estar subidos o que el repositorio esta vacio o incompleto.
- La discrepancia entre el nombre (24B) y los metadatos del Hub (5.000.760 parametros de pesos completos) impide confirmar el tamano real del modelo.
- La denominacion "Abliterated" indica una modificacion orientada a reducir rechazos; estos modelos suelen presentar mayor probabilidad de generar contenido inapropiado o no filtrado, y no se documenta el alcance de la modificacion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto.
- No se recomienda su uso en produccion sin auditar primero el modelo base original y verificar la integridad de los archivos GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-i1-GGUF
- Modelo base referenciado en la model card: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- Perfil del autor del modelo base: https://huggingface.co/hf92739
