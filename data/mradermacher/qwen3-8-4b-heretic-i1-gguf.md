# mradermacher/Qwen3.8-4B-Heretic-i1-GGUF

## Resumen

Qwen3.8-4B-Heretic-i1-GGUF es una cuantizacion GGUF del modelo Qwen3.8-4B-Heretic, publicada por mradermacher (nethype GmbH). El modelo original, alojado por el usuario hakergeniusz, es una variante "abliterated" (sin censura) derivada de la familia Qwen3.5, con 4.205.751.296 parametros totales (aproximadamente 4,2 mil millones). Esta version concreta ofrece pesos cuantizados con imatrix en el formato i1 de llama.cpp, pensados para inferencia local eficiente.

El modelo resuelve el problema de ejecutar un LLM de ~4B con contexto conversacional en hardware de consumo, a costa de eliminar los mecanismos de rechazo del modelo original (abliteration). La cuantizacion con imatrix (importance matrix) permite mantener una calidad razonable incluso en cuantizaciones agresivas de 1,5-3,6 GB, lo que lo hace desplegable en GPUs consumer e incluso en CPU.

Es relevante porque combina tres factores poco frecuentes en un mismo paquete: licencia Apache 2.0 (uso comercial permitido), tamano contenido para inferencia local y pesos ya cuantizados con imatrix en 24 variantes. La model card indica que se trata de un modelo de vision (existen ficheros mmproj en el repositorio estatico hermano), aunque los idiomas declarados se limitan al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas y atencion no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base usa safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia Qwen3.5 y su naturaleza de transformer para generacion de texto conversacional. No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. El modelo base es hakergeniusz/Qwen3.8-4B-Heretic, y esta publicacion es exclusivamente una cuantizacion GGUF del mismo.

El proceso de cuantizacion emplea el formato i1 de mradermacher, que utiliza una importance matrix (imatrix) para ponderar la cuantizacion de los tensores segun su relevancia. Los metadatos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, conversion desde pesos Hugging Face. No se dispone de informacion sobre el dataset de entrenamiento, volumen de tokens, composicion, ni sobre si hubo RLHF, DPO u otras fases de alineamiento. La etiqueta "abliterated"/"uncensored" sugiere que se aplico una tecnica de abliteration sobre el modelo Qwen original para eliminar direcciones de rechazo, pero el procedimiento concreto no esta documentado en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision y que los ficheros mmproj (si existen) se alojan en el repositorio estatico hermano (Qwen3.8-4B-Heretic-GGUF).
- Comportamiento sin censura (abliterated): no aplica los rechazos tipicos del modelo base alineado.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Inferencia local en estaciones de trabajo sin GPU dedicada: las cuantizaciones i1-IQ2/IQ3 (1,5-2,5 GB) permiten ejecutar el modelo en CPU con llama.cpp, adecuado para prototipado y pruebas de concepto offline.
- Despliegue en GPUs consumer de gama media: con i1-Q4_K_M (2,8 GB) cabe holgadamente en GPUs de 8 GB de VRAM, dejando espacio para contexto y overhead del runtime, lo que permite asistentes conversacionales locales.
- Generacion de contenido creativo sin restricciones de rechazo: el caracter abliterated lo hace util para experimentacion con narrativa, role-play y escenarios donde el modelo base alineado declinaria responder; debe acompanarse de moderacion externa.
- Investigacion sobre abliteration y seguridad: permite comparar el comportamiento del modelo censurado frente al abliterated con el mismo tamano y licencia, aislando el efecto de la tecnica.
- Procesamiento de imagenes en local (si se descargan los mmproj del repositorio estatico): tareas de descripcion de imagenes o VQA en entornos sin conectividad, con el coste reducido de un modelo de 4B.
- Integracion en pipelines de CI/CD o herramientas de desarrollo: gracias al tag `endpoints_compatible` y al formato GGUF, puede servirse con llama.cpp server u Ollama y consumirse via API compatible con OpenAI en pruebas automatizadas.
- Fine-tuning ligero o destilacion: al estar disponible en safetensors el modelo base y en GGUF esta variante, se puede usar como punto de partida o como generador de datos sinteticos en ingles con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto y runtime. Orientativamente: ~1,5-2,0 GB para IQ1/IQ2, ~2,2-2,5 GB para IQ3/Q3, ~2,6-2,9 GB para Q4, ~3,1-3,6 GB para Q5/Q6.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4; RTX 3060/4060, RTX 4090, A100 o H100 funcionan sin problema (el modelo es pequeno y el cuello de botella sera el ancho de banda de memoria, no la capacidad).
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6 GB o mas para Q4_K_M; las cuantizaciones IQ2/IQ3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; para el modelo base en safetensors, transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-4B-Heretic-i1-GGUF (este) | ~4,2B | no disponible | Apache 2.0 | GGUF i1 (24 cuants) | Abliterated, vision segun model card, solo ingles |
| Qwen3.8-4B-Heretic-GGUF (mradermacher, estatico) | ~4,2B | no disponible | Apache 2.0 | GGUF estatico + mmproj | Mismo modelo, cuantizacion estatica sin imatrix |
| hakergeniusz/Qwen3.8-4B-Heretic (base) | ~4,2B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Modelos Qwen3.5 de ~4B (familia original) | ~4B | no disponible | segun variante | safetensors/GGUF | Alineados y censurados; referencia para comparar el efecto de la abliteration |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: se ha eliminado total o parcialmente el comportamiento de rechazo, por lo que puede generar contenido danino, ilegal o sexualmente explicito. Requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: como todo LLM de ~4B, la tasa de alucinacion es mayor que en modelos de mayor tamano; no debe usarse como fuente de verdad sin verificacion.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar despliegues con ventanas largas sin verificacion empirica.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin censura.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; la propia model card las marca como "for the desperate" o "very low quality".
- Vision: aunque se anuncia como modelo de vision, los ficheros mmproj se alojan en el repositorio estatico; sin ellos, esta publicacion concreta solo sirve para texto.
- Procedencia: el modelo base lo publica un usuario individual (hakergeniusz), no el equipo oficial de Qwen, por lo que no hay garantias de calidad del proceso de abliteration ni de validacion por terceros.
- Fecha de creacion (2026-10-10) y actualizacion (2026-11-27): verificar que la version descargada corresponde a la revision deseada antes de fijar dependencias en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-4B-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/hakergeniusz/Qwen3.8-4B-Heretic
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen3.8-4B-Heretic-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Qwen3.8-4B-Heretic-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
