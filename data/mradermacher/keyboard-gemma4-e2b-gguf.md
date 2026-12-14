# mradermacher/keyboard-gemma4-e2b-GGUF

## Resumen

`keyboard-gemma4-e2b-GGUF` es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base `makes-sense/keyboard-gemma4-e2b`, un modelo afinado para tareas de teclado: autocompletado y correccion de erratas. El modelo original deriva de la familia Gemma 4 (variante "e2b") y se ha entrenado sobre el dataset `makes-sense/keyboard-train` empleando GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo. Los tags de la model card lo vinculan al contexto de la competicion Halo (white-circle).

El repositorio cuantizado ocupa 49,4 GB e incluye pesos en varios niveles de cuantizacion (desde Q2_K de 3,1 GB hasta f16 de 9,4 GB), ademas de dos ficheros `mmproj` para el componente multimodal. El modelo base declara 4.628.569.635 parametros en los metadatos del Hub, aunque la nomenclatura "e2b" sugiere una variante de 2B parametros activos o efectivos; esta discrepancia no se aclara en la informacion disponible. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

Este lanzamiento es relevante porque pone a disposicion de la comunidad versiones GGUF listas para inferencia local en CPU y GPU de consumo de un modelo especializado en prediccion de texto de teclado, un nicho poco cubierto por los modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia Gemma 4, variante e2b; transformer segun tags, no confirmado en la informacion) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para multimodal) |

## Arquitectura y entrenamiento

El modelo base es `makes-sense/keyboard-gemma4-e2b`, derivado de la familia Gemma 4. Los tags indican que se ha afinado con GRPO, un algoritmo de aprendizaje por refuerzo que optimiza recompensas relativas dentro de grupos de respuestas, habitualmente usado para mejorar tareas de generacion y alineacion. El dataset de entrenamiento es `makes-sense/keyboard-train`, orientado a autocompletado y correccion de erratas en teclado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de SFT previas o DPO, ni sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). La presencia de ficheros `mmproj` en las cuantizaciones indica que el modelo base soporta entrada multimodal, aunque la model card no detalla que modalidades ni como se integra con la tarea de teclado. Los comentarios internos de la model card (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) confirman que las cuantizaciones se generaron con el pipeline de conversion de mradermacher a partir de pesos en formato Hugging Face.

## Capacidades

- Autocompletado de texto de teclado: prediccion de la siguiente palabra o fragmento durante la escritura.
- Correccion de erratas (typo correction) en texto en ingles.
- Generacion de texto conversacional (tag `conversational`).
- Entrada multimodal: los ficheros `mmproj` sugieren soporte de entrada visual, aunque no se especifica su uso.
- Afinado con RL (GRPO) orientado a la tarea de teclado.
- No se declara soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido (thinking).

## Casos de uso

- Autocompletado en editores y campos de texto: el modelo puede predecir continuaciones de palabras o frases mientras el usuario escribe, integrándose en un plugin de editor o en un teclado de movil mediante inferencia GGUF local con llama.cpp.
- Correccion ortografica en tiempo real: al estar afinado en `typo-correction`, puede corregir erratas tipicas en ingles antes de enviar un formulario o mensaje, reduciendo la friccion en aplicaciones de mensajeria.
- Teclados virtuales en dispositivos de bajos recursos: las cuantizaciones Q2_K (3,1 GB) y Q3_K_S (3,2 GB) permiten ejecutar el modelo en portatiles sin GPU dedicada o en mini-PC, ofreciendo sugerencias de teclado de forma local y sin dependencia de la nube.
- Asistentes de escritura en aplicaciones de escritorio: integrado en un cliente de correo o un editor de notas, el modelo puede sugerir completaciones de frase y corregir errores antes de guardar el documento.
- Prototipado de competiciones y demos: los tags `halo` y `halo-competition` indican que el modelo se ha desarrollado en el marco de una competicion; sirve como base para experimentos de RL aplicado a teclado y para reproducir resultados de la competicion.
- Investigacion en RL para generacion de texto: al estar entrenado con GRPO, es un punto de partida para estudiar como el aprendizaje por refuerzo afecta a tareas de autocompletado y correccion, comparando cuantizaciones y midiendo el impacto de la precision en la calidad de las sugerencias.
- Inferencia multimodal experimental: con los ficheros `mmproj`, se puede explorar el uso de entrada visual combinada con la tarea de teclado (por ejemplo, sugerir texto a partir de una captura), aunque esta capacidad no esta documentada en detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,1 GB, Q3_K_S ~3,2 GB, Q3_K_M ~3,3 GB, Q3_K_L ~3,4 GB, IQ4_XS ~3,4 GB, Q4_K_S ~3,5 GB, Q4_K_M ~3,5 GB, Q5_K_S ~3,7 GB, Q5_K_M ~3,7 GB, Q6_K ~3,9 GB, Q8_0 ~5,0 GB, f16 ~9,4 GB. A estos tamanos hay que sumar la memoria del contexto y, si se usa multimodal, los ficheros mmproj (0,7 GB en Q8_0 o 1,1 GB en f16).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo de 8 GB (RTX 3060, RTX 4060); Q8_0 y f16 requieren 8-12 GB (RTX 4070, RTX 3080) o GPUs de datacenter (A100, H100) si se busca maximo throughput.
- Cabe en GPU de consumo: si, en practicamente todas las cuantizaciones Q2_K a Q5_K_M; Q8_0 y f16 tambien caben en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). El modelo base es compatible con transformers y `endpoints_compatible` segun los tags.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| keyboard-gemma4-e2b-GGUF | 4,63 B (metadatos) | No disponible | Apache 2.0 | GGUF | Especializado en teclado (autocompletado y erratas), afinado con GRPO |
| Gemma 2 2B (referencia de familia) | 2,6 B | 8K | Gemma Terms | safetensors, GGUF | Modelo generalista; no especializado en teclado |
| Qwen2.5-3B-Instruct | 3,1 B | 32K | Apache 2.0 | safetensors, GGUF | Generalista multilingue; no especializado en teclado |
| Llama 3.2 3B Instruct | 3,2 B | 128K | Llama 3.2 Community | safetensors, GGUF | Generalista; no especializado en teclado |

Los modelos comparables son generalistas; no se ha identificado en la informacion disponible otro modelo afinado especificamente para autocompletado y correccion de teclado con el que comparar directamente. La ventaja de este modelo es su especializacion y su licencia Apache 2.0 permisiva; la desventaja es la ausencia de datos de benchmarks que permitan cuantificar su calidad frente a alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte de otros idiomas.
- No hay benchmarks publicados, por lo que no se puede verificar su calidad frente a modelos generalistas en tareas de teclado.
- La discrepancia entre el nombre "e2b" y los 4,63 B parametros de los metadatos del Hub no se explica; conviene verificar el tamano real del modelo base antes de planificar despliegues.
- Al estar entrenado con RL (GRPO) sobre un dataset especifico de teclado, puede degradarse en tareas generales de generacion de texto o razonamiento.
- Riesgo de alucinacion en autocompletado: como cualquier modelo generativo, puede sugerir palabras o correcciones incorrectas; en produccion conviene filtrar o limitar las sugerencias.
- La longitud de contexto no esta documentada, lo que dificulta planificar el uso en conversaciones multi-turno o documentos largos.
- El repo cuantizado ocupa 49,4 GB en total por incluir todas las variantes; descargar solo la cuantizacion necesaria.
- Las cuantizaciones Q2_K y Q3_K_S, aunque pequenas, pueden degradar notablemente la calidad; la model card recomienda Q4_K_S o Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".
- Los ficheros mmproj anaden complejidad y memoria; si no se necesita multimodal, pueden omitirse.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `makes-sense/keyboard-gemma4-e2b` y de la familia Gemma 4 por si hubiera restricciones adicionales no reflejadas en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/keyboard-gemma4-e2b-GGUF
- Modelo base: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#keyboard-gemma4-e2b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/
