# mradermacher/Spiced-Musings-30B-GGUF

## Resumen

Spiced-Musings-30B-GGUF es la version cuantizada en formato GGUF del modelo Cyclone-Labs/Spiced-Musings-30B, un modelo de lenguaje de unos 27.850 millones de parametros orientado a roleplay, narrativa (storytelling) y conversacion sin filtros de contenido (uncensored). La cuantizacion la publica mradermacher, un autor habitual en el ecosistema de distribucion de quants GGUF para inferencia local.

El modelo esta etiquetado con el identificador muse_glimmer y con los tags nsfw, uncensored, roleplay y storytelling, lo que indica un ajuste fino orientado a personajes y ficcion interactiva mas que a tareas de codigo o razonamiento matematico. Es relevante porque permite ejecutar un modelo de ~27,8B en hardware de consumo mediante cuantizaciones que van de 10,8 GB (Q2_K) a 29,7 GB (Q8_0), con soporte de un suplemento multimodal (mmproj).

La licencia declarada es Apache 2.0 y el idioma soportado segun la model card es ingles (en). El repositorio ocupa 197,5 GB por la suma de todas las variantes de cuantizacion publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta muse_glimmer; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica de los pesos originales en transformers/safetensors de Cyclone-Labs/Spiced-Musings-30B) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Cyclone-Labs/Spiced-Musings-30B: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o ventana de contexto. La model card solo indica la etiqueta muse_glimmer, la libreria transformers y el uso de Unsloth en el ecosistema de tags, lo que sugiere que el modelo base fue ajustado o manipulado con herramientas de Unsloth.

Tampoco se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similares. La cuantizacion de mradermacher indica cuantizacion de tensores de salida (output_tensor_quantised: 1) y conversion de tipo hf con quantize_version 2, generando variantes estaticas de tipo K-quant e IQ-quant. Los tensores multimodales se conservan por separado como ficheros mmproj.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y narrativa interactiva.
- Escritura creativa y storytelling: mantenimiento de personajes, tramas y estilo narrativo.
- Modo conversacional sin censura (tag uncensored), pensado para contenido para adultos (tag nsfw) y roleplay.
- Soporte multimodal a traves del fichero mmproj (suplemento multimodal Q8_0 o f16), lo que indica capacidad de procesar entradas visuales si el runtime GGUF lo soporta.
- Compatibilidad con endpoints (tag endpoints_compatible) y con text-generation-inference.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento matematico ni modo de pensamiento explicito.

## Casos de uso

- Roleplay de personajes en local: el modelo esta ajustado para mantener personajes y estilo narrativo en conversaciones extensas, y puede ejecutarse en una GPU de consumo con cuantizaciones Q4_K_S (16,2 GB) o Q5_K_M (19,9 GB).
- Escritura de ficcion interactiva: generacion de capitulos, dialogos y continuaciones narrativas coherentes con un tono definido por el usuario.
- Prototipado de aplicaciones de chat sin filtros editoriales: util para desarrolladores que necesitan un modelo base sin rechazos tematicos en dominios de ficcion adulta.
- Generacion de guiones para videojuegos narrativos: creacion de dialogos ramificados para personajes no jugadores en proyectos independientes, con despliegue via llama.cpp u Ollama.
- Analisis de imagenes en conversacion mediante el mmproj multimodal, por ejemplo para describir escenas de referencia o acompañar roleplay con contexto visual.
- Evaluacion comparativa de cuantizaciones: las 11 variantes publicadas permiten medir el equilibrio entre calidad y tamano (de Q2_K a Q8_0) para seleccionar la adecuada en cada presupuesto de VRAM.
- Inferencia en servidor con text-generation-inference: el tag endpoints_compatible y el uso de transformers facilitan integrarlo en una API compatible con OpenAI si el runtime lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del fichero de pesos mas overhead de contexto, aproximadamente 1-3 GB adicionales segun longitud de contexto y runtime):
  - Q2_K: 10,8 GB.
  - Q3_K_S: 12,6 GB; Q3_K_M: 13,8 GB; Q3_K_L: 14,8 GB.
  - IQ4_XS: 15,4 GB.
  - Q4_K_S: 16,2 GB; Q4_K_M: 17,0 GB (recomendados por el autor).
  - Q5_K_S: 19,4 GB; Q5_K_M: 19,9 GB.
  - Q6_K: 23,0 GB (el autor lo marca como muy buena calidad).
  - Q8_0: 29,7 GB (mejor calidad, el autor lo marca como rapido).
  - Suplemento multimodal mmproj: 2,2 GB (Q8_0) o 3,9 GB (f16).
- GPU recomendadas: una RTX 4090 (24 GB) permite las cuantizaciones Q4_K_M, Q5_K_M y Q6_K con margen para contexto; una RTX 3090 o 4080 (16 GB) queda limitada a Q3_K_L o IQ4_XS; GPUs de 12 GB solo admiten Q2_K o Q3_K_S con contexto corto. Para Q8_0 conviene un acelerador de 32 GB (A100 40 GB, H100 o RTX 5090 de 32 GB si estuviera disponible).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizaciones Q3-Q5, y en 24 GB con hasta Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference y otros runtimes compatibles con GGUF. La cuantizacion es estatica; existe una linea adicional con quants ponderados/imatrix (modelo -i1-GGUF del mismo autor).
- Latencia y throughput: no disponible. El autor recomienda Q4_K_S y Q4_K_M como opciones rapidas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de una lista cerrada de modelos comparables en la informacion proporcionada. La siguiente tabla compara solo datos verificables de la ficha:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spiced-Musings-30B-GGUF | ~27,8B | no disponible | Apache 2.0 | GGUF | Cuantizacion estatica; roleplay y storytelling; multimodal via mmproj |
| Spiced-Musings-30B (base, Cyclone-Labs) | ~27,8B | no disponible | Apache 2.0 | safetensors/transformers | Modelo original sin cuantizar |
| Spiced-Musings-30B-i1-GGUF (mradermacher) | ~27,8B | no disponible | Apache 2.0 | GGUF | Quants ponderados/imatrix del mismo base |
| Otros modelos de roleplay de ~30B | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Contenido para adultos: los tags nsfw y not-for-all-audiences indican que el modelo puede generar contenido sexual o sensible, no apto para todos los publicos.
- Modelo uncensored: el tag uncensored implica que las salvaguardas de contenido suelen estar reducidas o eliminadas, con el consiguiente riesgo de respuestas inapropiadas o dañinas segun el uso.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: el modelo esta orientado a narrativa y no se aportan benchmarks de fidelidad, por lo que puede inventar hechos en tareas factuales.
- Idioma: solo se declara soporte de ingles; el comportamiento en castellano no esta documentado y puede ser deficiente.
- Contexto: la longitud de contexto no se especifica, lo que dificulta planificar conversaciones largas.
- Licencia: aunque el tag indica Apache 2.0, antes de uso comercial conviene verificar la licencia del modelo base Cyclone-Labs/Spiced-Musings-30B, ya que la model card de la cuantizacion no detalla condiciones adicionales.
- Caracter tecnico: se trata de una cuantizacion estatica; las variantes Q2_K y Q3_K_M pueden degradar considerablemente la calidad (el propio autor advierte "lower quality" en Q3_K_M y sugiere IQ-quants o Q4-Q6 para mejor resultado).

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/mradermacher/Spiced-Musings-30B-GGUF
- Modelo base: https://huggingface.co/Cyclone-Labs/Spiced-Musings-30B
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Spiced-Musings-30B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Spiced-Musings-30B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre quants (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de referencia GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
