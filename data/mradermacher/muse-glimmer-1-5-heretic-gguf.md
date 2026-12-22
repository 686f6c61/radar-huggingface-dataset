# mradermacher/Muse-Glimmer-1.5-Heretic-GGUF

## Resumen

Muse-Glimmer-1.5-Heretic-GGUF es la version cuantizada en formato GGUF del modelo Biogoly/Muse-Glimmer-1.5-Heretic, un modelo multimodal conversacional de aproximadamente 27.854 millones de parametros (segun los metadatos del Hub) derivado de una tecnica de "abliteration" o "heretic" que elimina o atenua los mecanismos de rechazo del modelo original. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema de cuantizacion GGUF, y ofrece un abanico de 13 variantes que van desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), ademas de dos suplementos multimodales mmproj.

El modelo esta etiquetado como conversacional y multimodal, con soporte para transformers y GGUF, y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que permite ejecutar un modelo de casi 28.000 millones de parametros en hardware de consumo mediante cuantizacion agresiva (Q4_K_M ocupa 17,0 GB), y en que la variante "Heretic" ofrece un comportamiento sin filtros de seguridad heredados, lo que interesa a investigadores que estudian alineamiento, abliteration y comportamiento de modelos sin censura.

No se dispone de informacion detallada sobre la arquitectura interna, la longitud de contexto ni los datos de entrenamiento en la model card proporcionada; la ficha refleja unicamente los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `muse_glimmer`, multimodal, transformers) |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de pesos BF16 originales); repo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Biogoly/Muse-Glimmer-1.5-Heretic. Las etiquetas indican que es un modelo multimodal (`multimodal`), conversacional (`conversational`) y que se distribuye en formato transformers con pesos BF16 en el repositorio original. El tag `muse_glimmer` sugiere una familia de modelos propia, pero no se especifica si emplea transformer denso, MoE, atencion lineal u otra variante.

El rasgo tecnico mas relevante es la tecnica "heretic" o "abliteration", aplicada sobre el modelo base: se trata de una modificacion de pesos orientada a eliminar o reducir la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo responde a solicitudes que el modelo original rechazaria. Los datasets listados en la model card (`mlabonne/harmless_alpaca` y `mlabonne/harmful_behaviors`) son tipicos de los procesos de abliteration, donde se contrastan comportamientos daninos y benignos para identificar y suprimir la direccion de rechazo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades multimodales: el repositorio incluye suplementos `mmproj` (Q8_0 y f16), lo que indica soporte de entrada de imagenes en el modelo base.
- Comportamiento "heretic": el modelo ha sido modificado para reducir los rechazos de seguridad del modelo original.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.
- El soporte multilingue se limita al ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion sobre abliteration y alineamiento: el modelo permite estudiar como la supresion de la direccion de rechazo afecta al comportamiento, la utilidad y la seguridad, comparando respuestas con el modelo base original.
- Evaluacion de seguridad de modelos: util para construir baterias de pruebas de jailbreak y medir la robustez de modelos sin filtros, en entornos controlados de investigacion.
- Ejecucion local en hardware de consumo: las variantes Q4_K_M (17,0 GB) y Q4_K_S (16,2 GB) permiten ejecutar un modelo de ~27,9 B en GPUs de consumo de 24 GB con llama.cpp u Ollama, algo inviable con los pesos BF16 originales.
- Analisis multimodal en local: con los suplementos mmproj (2,2 GB en Q8_0) se puede procesar imagen y texto en entornos sin conexion, siempre que el runtime GGUF soporte la proyeccion multimodal.
- Generacion de texto sin restricciones en entornos de investigacion: para estudiar la calidad de respuestas en dominios sensibles donde los modelos alineados rechazan sistematicamente las peticiones.
- Experimentos de cuantizacion comparativa: el amplio rango de cuantizaciones (de Q2_K a Q8_0) permite medir el impacto de la cuantizacion en perplejidad y calidad, tal como sugiere la grafica de ikawrakow enlazada en la model card.
- Despliegue en pipelines de inferencia GGUF: compatible con endpoints y runtimes que consumen GGUF, segun la etiqueta `endpoints_compatible`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~10,8 GB; Q3_K_S ~12,6 GB; Q3_K_M ~13,8 GB; Q3_K_L ~14,8 GB; IQ4_XS ~15,4 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,0 GB; Q5_K_S ~19,4 GB; Q5_K_M ~19,9 GB; Q6_K ~23,0 GB; Q8_0 ~29,7 GB. A estas cifras hay que sumar el suplemento multimodal (mmproj-Q8_0 de 2,2 GB o mmproj-f16 de 3,9 GB) si se usa la entrada de imagen, mas el espacio de contexto y overhead del runtime.
- GPU recomendadas: las cuantizaciones Q4_K_M y Q4_K_S caben con holgura en GPUs de 24 GB (RTX 4090, RTX 3090, A10G). Para Q6_K y Q8_0 se recomiendan GPUs de 32-40 GB o superiores (A100 40 GB, H100, RTX A6000). Las cuantizaciones Q2_K-Q3_K pueden ejecutarse en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4080).
- Cabe en GPU de consumo: si, en GPUs de 16 GB o mas segun la cuantizacion elegida; Q4_K_M es la opcion recomendada por el autor para 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF; el repo base es compatible con transformers. No se menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible. El autor indica que Q4_K_S y Q4_K_M son "fast, recommended" y Q8_0 "fast, best quality", pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables identificados en la informacion proporcionada. La siguiente tabla recoge unicamente los datos disponibles de este modelo y deja las alternativas como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-Heretic-GGUF | ~27,9 B | No disponible | Apache 2.0 | GGUF | No disponible |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo "heretic" / abliterado: la supresion de la direccion de rechazo implica que el modelo puede generar contenido danino, ilegal o inseguro que el modelo original rechazaria. No es apto para produccion orientada al publico sin capas adicionales de moderacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero la abliteration puede degradar la coherencia y aumentar comportamientos no deseados.
- Riesgo de alucinacion: no cuantificado; como todo modelo de lenguaje, existe riesgo, y la modificacion de pesos puede afectar a la fiabilidad.
- Limitaciones de idioma: solo ingles; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin filtros traslada al usuario la responsabilidad legal y etica del contenido generado.
- Caveat de cuantizacion: las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad (el propio autor marca Q3_K_M como "lower quality"); para produccion se recomienda Q4_K_M o superior.
- El modelo base no esta documentado en la informacion disponible (arquitectura, contexto, datos de entrenamiento), lo que dificulta evaluar su idoneidad para tareas concretas.
- La fecha de creacion del repositorio (2026-12-21) y la ausencia de likes y de pipeline declarado sugieren un modelo poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-Heretic-GGUF
- Modelo base: https://huggingface.co/Biogoly/Muse-Glimmer-1.5-Heretic
- Cuantizaciones ponderadas / imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-Heretic-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-Heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
