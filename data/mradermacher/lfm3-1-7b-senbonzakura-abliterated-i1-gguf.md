# mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF en formato i1 generadas por mradermacher a partir del modelo `senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated`. Se trata de una reedicion de LFM3-1.7B, un modelo de 1.700 millones de parametros de la familia LFM3 (arquitectura de la linea Liquid AI, aunque la ficha original no detalla la arquitectura en la informacion disponible), sometido a un proceso de "abliteration" para eliminar o reducir rechazos en el comportamiento.

El valor practico del repositorio reside en que ofrece un abanico amplio de cuantizaciones de baja precision (desde IQ1_S hasta Q6_K) usando cuantizacion ponderada/imatrix, lo que permite ejecutar el modelo en GPU de consumo y CPU con llama.cpp u Ollama. Es relevante para quienes necesitan un modelo de 1.7B desplegable en local con requisitos de VRAM muy reducidos y con el comportamiento "sin censura" que persigue el abliteration.

El repositorio no tiene descargas ni likes registrados en la informacion disponible, no declara pipeline y no indica licencia ni idiomas soportados en los metadatos del Hub. El tamano del repo figura como 0.0 GB, lo que sugiere que los archivos no estan aun materiales o que los metadatos no estan actualizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3; no se detalla transformer/MoE/hibrida en la informacion) |
| Parametros totales | 1.7B (según el nombre del modelo; metadatos del Hub: 899.013) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion i1 / imatrix) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento: no se indica si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, composicion del dataset o si hubo RLHF/DPO. Lo unico documentado en la model card son los metadatos de la conversion: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`, y que las cuantizaciones son "weighted/imatrix quants" generadas a partir de `senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated`.

El proceso de abliteration, segun la denominacion del modelo, consiste en proyectar fuera las direcciones de activacion asociadas a los comportamientos de rechazo. La informacion proporcionada no describe la metodologia concreta empleada ni el impacto medido en el modelo. La cuantizacion imatrix (importance matrix) permite asignar mayor precision a los tensores con mayor impacto en la perplejidad, lo que es especialmente relevante en cuantizaciones por debajo de Q4.

## Capacidades

- Generacion de texto a partir de un modelo de 1.7B de la familia LFM3.
- Comportamiento orientado a reducir rechazos por abliteration (segun el nombre del modelo).
- Inferencia en local con llama.cpp, Ollama y otros motores compatibles con GGUF.
- Seleccion de precision: hay cuantizaciones desde IQ1_S hasta Q6_K para ajustar calidad frente a VRAM.
- Soporte de tool calling, function calling, agentes, vision, audio o modo thinking: no disponible en la informacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado en local en portatiles sin GPU: con cuantizaciones IQ1_S, IQ2_M o Q2_K el modelo cabe en unos pocos GB de RAM y permite probar prompts y flujos antes de pasar a un modelo mayor.
- Aplicaciones de generacion de texto creativo sin filtros: el abliteration reduce los rechazos, adecuado para tareas de escritura creativa donde se busca menor tasa de negativa.
- Despliegue en edge o Raspberry Pi: las cuantizaciones de menor precision (IQ1/IQ2) permiten ejecutar el modelo en dispositivos con memoria muy limitada usando llama.cpp.
- Evaluacion comparativa de cuantizaciones: el repositorio cubre 24 variantes, lo que permite medir la perdida de calidad de IQ1 a Q6_K para este modelo concreto.
- Fine-tuning posterior sobre pesos GGUF de alta precision (Q5_K_M o Q6_K) convertidos a formato compatible, para ajustar el modelo a una tarea concreta de 1.7B.
- Pipelines de bajo coste en CI o servidores CPU: usar Q4_K_M como punto de equilibrio calidad/tamano en tareas de clasificacion o resumen corto con presupuesto minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 1.0-1.1 GB solo para pesos (1.7B a ~4.5 bits/parametro), mas overhead de contexto y KV cache.
- VRAM estimada para Q8_K o Q6_K: aproximadamente 1.7-1.9 GB.
- VRAM estimada para IQ1_S / IQ2_M: del orden de 0.4-0.7 GB, ejecutable incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, y modelos de 4 GB o menos para cuantizaciones bajas). Tambien apropiado para A100/H100 en despliegues de gran contexto o batch.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 4 GB o mas; en cuantizaciones IQ1/IQ2 incluso en CPU sin GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores GGUF compatibles. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas en la informacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-i1-GGUF | 1.7B | no disponible | no disponible | Hugging Face (0 descargas) |
| senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated | 1.7B | no disponible | no disponible | Hugging Face |
| LFM3-1.7B base | 1.7B | no disponible | no disponible | no disponible |
| Modelos GGUF alternativos de 1-2B (p. ej. Llama 3.2 1B, Qwen 2.5 1.5B) | 1B-1.5B | 8K-32K | varian por modelo | Hugging Face |

La comparativa numerica no es posible: no se dispone de benchmarks ni de los metadatos de contexto/licencia de este repositorio. Las alternativas de la misma categoria (1-2B GGUF) son conocidas y ampliamente cuantizadas, pero no se dispone de datos verificados aqui para afirmar cual rinde mejor.

## Limitaciones y advertencias

- Licencia no disponible: sin declaracion explicita no se puede confirmar el uso comercial; verificar antes de integrar en produccion.
- Modelo de 1.7B: capacidad de razonamiento, codigo y matematicas muy limitada en comparacion con modelos de 7B o mayores; probablemente no apto para tareas complejas de agentes.
- Abliteration: eliminar rechazos puede aumentar las salidas indeseadas, sesgos o contenido inapropiado; revisar antes de exponerlo a usuarios finales.
- Riesgo de alucinacion alto en modelos pequenos; necesita validacion por capa externa.
- Idiomas soportados no confirmados: la documentacion no indica que tan bien funciona en castellano.
- Contexto y arquitectura no disponibles: no se puede planificar el presupuesto de tokens sin verificar la ficha del modelo base.
- Cuantizaciones muy agresivas (IQ1_S, IQ2_M) pierden calidad notablemente; usar Q4_K_M o superior para usos serios.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso o validacion de la comunidad.
- Tamano del repo reportado como 0.0 GB: comprobar que los archivos GGUF estan realmente disponibles antes de descargar.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated
- Paper, blog, repo o demo adicionales: no disponibles en la informacion proporcionada.
