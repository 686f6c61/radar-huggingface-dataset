# mradermacher/Liberation-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Liberation-Muse-Glimmer-1.5-30B-GGUF es la version cuantizada en formato GGUF del modelo TeskesLab/Liberation-Muse-Glimmer-1.5-30B, una variante "abliterated" (sin las capas de rechazo habituales) y multimodal del modelo Muse-Glimmer 1.5. La cuantizacion la ha realizado mradermacher, un autor conocido por producir conversiones GGUF listas para usar con llama.cpp y herramientas compatibles. El modelo base tiene 27.854.794.240 parametros (aproximadamente 28B) y se distribuye con licencia Apache 2.0.

El modelo esta orientado a generacion conversacional, razonamiento y tareas multimodales, con soporte declarado para ingles, portugues y chino. La version GGUF incluye ficheros mmproj (multi-modal supplement) que permiten procesar imagenes junto con texto mediante llama.cpp. Su relevancia actual radica en que ofrece una alternativa sin censura, ejecutable en hardware de consumo, construida sobre un modelo de ~28B de parametros.

El repositorio ocupa 22 GB e incluye cuantizaciones estaticas en diversos niveles (de Q2_K a F16, incluyendo Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 e IQ4_XS), lo que permite elegir el compromiso entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (no se especifica variante concreta en la informacion disponible) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y F16 |
| Idiomas soportados | ingles, portugues, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (estaticos, sin imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens empleados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card solo indica que es un modelo multimodal con capacidades de razonamiento, etiquetado como "uncensored" y "abliteration".

El termino "abliteration" hace referencia a una tecnica de edicion de pesos que elimina o atenua la direccion de rechazo aprendida durante el ajuste fino, de modo que el modelo responde a peticiones que normalmente rechazaria. La cuantizacion se ha realizado en modo estatico (convert_type: hf, output_tensor_quantised: 1) sin imatrix, segun indican los comentarios de la model card. Se incluyen ficheros mmproj separados para habilitar la modalidad de vision en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento: el modelo esta etiquetado con "reasoning" en sus tags.
- Capacidades multimodales: la inclusion de ficheros mmproj indica soporte de entrada de imagen (vision-lenguaje).
- Idiomas: ingles, portugues y chino.
- Modo "sin censura" (abliterated): no aplica las capas de rechazo habituales.
- Compatible con endpoints (tag endpoints_compatible).
- Uso con herramientas tipo llama.cpp, Ollama y otros runners GGUF.

No se dispone de informacion sobre soporte de tool calling/function calling, comportamiento en modo agente o multi-step reasoning, ni etiquetas think.

## Casos de uso

- Analisis de imagenes con texto en local: gracias a los ficheros mmproj, se pueden procesar imagenes (documentos escaneados, capturas, fotos) junto con instrucciones de texto en llama.cpp, sin depender de servicios en la nube.
- Generacion de contenido en portugues y chino: el soporte explicito de estos idiomas lo hace util para aplicaciones bilingues o de traduccion en entornos de investigacion.
- Investigacion sobre alineacion y seguridad: al tratarse de un modelo abliterated, resulta util para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento, siempre en marcos controlados.
- Experimentacion academica con modelos de ~28B en hardware propio: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs de consumo o en CPU, facilitando la investigacion sin infraestructura de datacenter.
- Asistentes conversacionales sin filtros de contenido en entornos controlados (laboratorios, juegos de rol, generacion creativa), donde se requiera explorar sin restricciones de rechazo.
- Prototipado multimodal offline: desarrollo de demos de vision-lenguaje que deben funcionar sin conexion, usando los ficheros mmproj y un runner GGUF.

No se dispone de informacion que permita confirmar otros casos de uso (codigo, matematicas, agentes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos, sin contar overhead de contexto ni KV cache): Q4_K_M aproximadamente 16-17 GB; Q5_K_M aproximadamente 19-20 GB; Q8_0 aproximadamente 29-30 GB; F16 aproximadamente 55 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A6000/A100; para Q8_0 o F16, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en configuraciones Q4_K_M o inferiores con GPUs de 24 GB (RTX 3090/4090). Las cuantizaciones Q3 y Q2 caben en GPUs de 12-16 GB, a costa de calidad.
- El fichero mmproj (2,2 GB en Q8_0 o 3,9 GB en F16) consume memoria adicional cuando se usa la modalidad de vision.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con servidores tipo endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liberation-Muse-Glimmer-1.5-30B-GGUF | ~27,85B | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal, en/pt/zh |
| TeskesLab/Liberation-Muse-Glimmer-1.5-30B | ~27,85B | no disponible | Apache 2.0 | Safetensors/HF | Modelo base sin cuantizar |
| Otros modelos abliterated de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Al ser un modelo abliterated, no aplica filtros de rechazo: puede generar contenido sensible, ofensivo o inapropiado; requiere supervisacion en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados para esta version.
- Longitud de contexto no especificada; no se debe asumir una ventana concreta sin consultar el modelo base.
- Soporte de idiomas limitado a en, pt y zh segun los metadatos; el comportamiento en castellano no esta documentado.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan sensiblemente la calidad; las cuantizaciones estaticas sin imatrix pueden ser inferiores a las ponderadas equivalentes.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- No se dispone de informacion sobre el proceso de entrenamiento ni sobre sesgos conocidos del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Liberation-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Liberation-Muse-Glimmer-1.5-30B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher: https://www.nethype.de/
