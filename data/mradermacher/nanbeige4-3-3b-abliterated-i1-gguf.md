# mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige4.3-3B-Abliterated, publicada por el usuario mradermacher. El modelo base es una variante "abliterated" (con las capas de rechazo eliminadas mediante tecnicas de abliteration) del Nanbeige4.3-3B, un modelo de lenguaje conversacional desarrollado originalmente por shima-ai. La ficha se centra en la version cuantizada que nos ocupa, pensada para inferencia local eficiente.

El modelo emplea una arquitectura de tipo "looped transformer" (transformer con bucles de procesamiento recurrentes) y esta etiquetado como orientado a tareas de agente. Con aproximadamente 4.170 millones de parametros totales segun los pesos en safetensors, se posiciona en la categoria de modelos pequenos, aptos para ejecucion en hardware de consumo. Los idiomas declarados son ingles y chino.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia bateria de cuantizaciones (desde IQ1_S de 1,3 GB hasta Q6_K de 3,5 GB), generadas con tecnicas de imatrix y weighted quants. Esto permite desplegar un modelo conversacional de ~4B parametros en GPUs de consumo con requisitos de VRAM muy bajos, manteniendo la licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bucles recurrentes) |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de "looped transformer", una variante en la que un mismo bloque de capas se reutiliza de forma iterativa (bucles) para incrementar la profundidad efectiva sin multiplicar el numero de parametros. Esta aproximacion, asociada a la familia Nanbeige, busca mejorar la capacidad de razonamiento manteniendo un tamano reducido. El modelo esta etiquetado como orientado a tareas de agente, lo que sugiere un entrenamiento orientado a instrucciones y uso conversacional.

La variante "Abliterated" ha sido modificada mediante tecnicas de abliteration, que eliminan direcciones de activacion asociadas al rechazo de peticiones, reduciendo las negativas del modelo ante determinadas solicitudes. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La cuantizacion i1 de mradermacher utiliza un fichero imatrix para optimizar la asignacion de bits por tensor, mejorando la calidad respecto a cuantizaciones estaticas de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Orientacion a tareas de agente (etiqueta "agent" en el modelo base).
- Razonamiento multi-paso y seguimiento de instrucciones (segun la orientacion del modelo base).
- Capacidad de conversacion multi-turno.
- Variante "abliterated": menor tendencia a rechazar peticiones, lo que amplia el rango de respuestas pero reduce los filtros de seguridad.
- No se documenta soporte explicito de tool calling, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en ingles o chino ejecutandose en una GPU de consumo gracias a las cuantizaciones de 2-3 GB, ideal para prototipos y entornos sin conexion.
- Experimentacion con arquitecturas looped transformer: permite estudiar el comportamiento de esta arquitectura en un tamano manejable, comparando cuantizaciones i1 frente a estaticas.
- Investigacion sobre abliteration: util para analizar como la eliminacion de direcciones de rechazo afecta a la calidad y seguridad de las respuestas en un modelo de ~4B.
- Despliegue en dispositivos con VRAM limitada: las versiones IQ2/IQ3 (1,5-2,4 GB) permiten ejecutar el modelo en GPUs de gama baja o incluso en CPU via llama.cpp.
- Generacion de texto en pipelines de bajo coste: con la cuantizacion Q4_K_M (2,7 GB) se obtiene un equilibrio razonable entre calidad y velocidad para tareas de generacion masiva.
- Base para fine-tuning o adaptadores: al estar disponible el modelo base en safetensors con licencia Apache 2.0, puede servir de punto de partida para ajustes especificos.
- Evaluacion comparativa de cuantizaciones: el amplio catalogo de quants permite medir el impacto de la cuantizacion en la perplejidad y la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde ~1,3 GB (IQ1_S) hasta ~3,5 GB (Q6_K); la recomendada Q4_K_M ocupa ~2,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4-Q6; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas; las cuantizaciones IQ2/IQ3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers y, potencialmente, vLLM o TGI si se dispone de los pesos sin cuantizar.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-i1-GGUF | ~4,17B | no disponible | Apache 2.0 | GGUF (i1) | Looped transformer, abliterated, en/zh |
| Nanbeige4.3-3B-Abliterated (base) | ~4,17B | no disponible | Apache 2.0 | safetensors | Version sin cuantizar |
| Nanbeige4.3-3B-Abliterated-GGUF (estatico) | ~4,17B | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones sin imatrix |
| Alternativas de ~3-4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion |

## Limitaciones y advertencias

- La variante "abliterated" elimina los mecanismos de rechazo, lo que puede producir contenido inapropiado, ofensivo o inseguro; no es recomendable para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de ~4B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible; no debe asumirse una ventana larga sin verificacion empirica.
- Las cuantizaciones de muy baja calidad (IQ1, IQ2, Q2_K) degradan notablemente la coherencia; el propio autor las etiqueta como "for the desperate".
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluar el riesgo reputacional y legal derivado de la ausencia de filtros de seguridad.
- No se documentan garantias de soporte de tool calling ni de comportamiento agentico fiable pese a la etiqueta "agent".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#Nanbeige4.3-3B-Abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
