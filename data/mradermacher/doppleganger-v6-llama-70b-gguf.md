# mradermacher/Doppleganger-V6-LLaMa-70B-GGUF

## Resumen

Doppleganger-V6-LLaMa-70B-GGUF es la reedición en formato GGUF del modelo de fusión Doppleganger-V6-LLaMa-70B, generado por mergekit a partir de modelos base de la familia Llama-70B (según indica la etiqueta `base_model` que apunta a un repositorio de TareksGraveyard) y publicado en GGUF por mradermacher. Se trata, por tanto, de un modelo de 70.553.706.560 parámetros orientado a conversación en inglés, resultado de una fusión de pesos y no de un entrenamiento desde cero.

Su relevancia práctica radica en la disponibilidad de cuantizaciones GGUF estáticas listas para ejecutar con llama.cpp u Ollama, desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), lo que permite desplegar un modelo de ~70B en GPU de 24 GB con cuantizaciones bajas y en configuraciones multi-GPU o de servidor con cuantizaciones altas. La ficha del autor no documenta detalles de contexto, licencia, datos de entrenamiento ni resultados de benchmarks, por lo que estos apartados se marcan como no disponibles.

El repositorio tiene 101 descargas y 0 likes en el momento de la consulta, con 481,3 GB de tamaño total, lo que refleja que agrupa las múltiples variantes de cuantización del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia LLaMA 70B, según el identificador y el número de parámetros) |
| Parametros totales | 70.553.706.560 (~70,6B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estática: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (2 partes), Q8_0 (2 partes) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (origen en transformers/safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de documentación de la arquitectura interna en la información proporcionada. El identificador y las etiquetas (`gguf`, `mergekit`, `merge`) indican que el modelo base fue producido mediante mergekit, una librería para fusionar pesos de otros modelos, y que mradermacher se ha limitado a generar cuantizaciones estáticas del repositorio TareksGraveyard/Doppleganger-V6-LLaMa-70B mediante su flujo habitual (convert_type: hf, quantize_version 2, output_tensor_quantised 1). No se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o SFT, ni la identidad exacta de los modelos fuente de la fusión.

La model card declara que no hay cuantizaciones ponderadas con imatrix disponibles por parte de este autor en el momento de la publicación ("weighted/imatrix quants seem not to be available (by me) at this time"), por lo que las variantes ofrecidas son únicamente cuantizaciones estáticas. No se específica ninguna innovación técnica adicional (atención lineal, decodificación especulativa, modo de razonamiento, etc.).

## Capacidades

- Generación de texto y uso conversacional: la model card lo etiqueta como `conversational`.
- Modelo de tipo base (`base_model` en lugar de `instruct`), por lo que no consta ajuste de instrucciones explícito en la información disponible.
- Idioma: inglés; no se declaran capacidades multilingües.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`) y con el ecosistema transformers y GGUF (llama.cpp, Ollama, etc.).

## Casos de uso

- Servicio de chat conversacional en inglés con despliegue en llama.cpp o Ollama: las cuantizaciones Q4_K_M (42,6 GB) permiten servir conversaciones generales con un modelo de ~70B en un servidor con dos GPU de 24 GB o una GPU profesional de 48-80 GB.
- Laboratorio de fusión de modelos: comparar la calidad de la fusión Doppleganger-V6 frente a los modelos fuente en tareas de generación libre, usando distintas cuantizaciones (Q4_K_S frente a Q6_K o Q8_0) para evaluar el impacto de la cuantización en la perplexidad.
- Investigación sobre cuantización de modelos de 70B: el repositorio ofrece cuantizaciones estáticas desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), útil para medir degradación de calidad a distintos niveles de compresión con llama.cpp.
- Generación de texto en entornos con VRAM limitada: con Q2_K (26,5 GB) o IQ4_XS (38,4 GB) se puede ejecutar en una única RTX 3090/4090 con descarga parcial a memoria RAM o en una RTX A6000/Ada 48 GB.
- Evaluación de modelos de la familia Llama-70B abierta con despliegue local: útil para desarrolladores que quieran probar un 70B sin depender de API externas y con control total de los pesos.
- Fine-tuning o experimentación posterior en transformers: los metadatos del repositorio indican `library_name: transformers` y 70.553.706.560 parámetros en formato completo, lo que facilita cargar el modelo base para adaptaciones posteriores (aunque el repositorio GGUF en sí está pensado para inferencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización): Q2_K ~26,5 GB; Q3_K_S ~31,0 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50,0 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB. Añadir margen para la ventana de contexto y las cachés KV.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q8_0/Q6_K sin offload; A6000 Ada 48 GB para Q4_K_M/Q5_K_M; dos RTX 4090 o RTX 3090 (24 GB cada una) para Q4_K_M y superiores con tensor parallel o reparto entre GPU.
- Cabe en consumer GPU solo con cuantizaciones bajas y descarga parcial a RAM: Q2_K (~26,5 GB) excede ligeramente los 24 GB de una RTX 4090 y requiere offload de capas a CPU o dos GPU; en una única 24 GB no cabe íntegro en ningún nivel de cuantización.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui o cualquier runtime GGUF; también compatible con endpoints de Hugging Face. Q6_K y Q8_0 están partidos en dos ficheros (part1of2/part2of2) y deben concatenarse o cargarse en conjunto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Doppleganger-V6-LLaMa-70B-GGUF | 70,6B | no disponible | no disponible | no disponible | GGUF estático en Hugging Face |
| TareksGraveyard/Doppleganger-V6-LLaMa-70B | 70,6B | no disponible | no disponible | no disponible | pesos completos en Hugging Face |
| Llama-2-70B / Llama-3-70B (familia base) | ~70B | no disponible en la información proporcionada | no disponible | no disponible | disponible en Hugging Face |
| Mistral-7B / otros 70B GGUF (mradermacher) | variable | no disponible | no disponible | no disponible | GGUF de mradermacher |

La información proporcionada no incluye datos suficientes para una comparativa cuantitativa de rendimiento ni de contexto frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una fusión de modelos Llama 70B caben esperar los sesgos habituales de esa familia, pero no hay evaluación publicada.
- Riesgo de alucinación: no cuantificado en la información disponible; es un modelo base sin documentación de ajuste de instrucciones, por lo que en producción conviene aplicar prompts de sistema y validación de salidas.
- Limitación de idioma: solo inglés (`en`); no se declaran capacidades multilingües y es previsible un rendimiento inferior en castellano.
- Licencia no disponible: al no constar la licencia del modelo base ni de la cuantización, no se puede garantizar el uso comercial; debe verificarse en el repositorio TareksGraveyard/Doppleganger-V6-LLaMa-70B antes de desplegarlo.
- Cuantizaciones Q2_K y Q3_K_M están marcadas por el autor con advertencias de calidad ("lower quality"), y no existen variantes con imatrix ponderada en el momento de la publicación.
- Q6_K y Q8_0 se distribuyen en dos ficheros; es necesario unirlos o cargarlos en conjunto, lo que complica la automatización de descargas.
- Repositorio grande (481,3 GB) por alojar todas las variantes: seleccionar solo la cuantización necesaria.
- Modelo derivado de fusión mergekit: el comportamiento puede diferir del de los modelos fuente originales y no cuenta con evaluación independiente publicada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Doppleganger-V6-LLaMa-70B-GGUF
- Modelo base: https://huggingface.co/TareksGraveyard/Doppleganger-V6-LLaMa-70B
- Visor de cuantizaciones del autor: https://hf.tst.eu/model#Doppleganger-V6-LLaMa-70B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplexidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de nicoboss: https://huggingface.co/nicoboss
- Web del proveedor: https://www.nethype.de/
