# mradermacher/Ektome-Qwen4-35B-A3B-PristinelyUncensored-GGUF

## Resumen

Ektome-Qwen4-35B-A3B-PristinelyUncensored-GGUF es la version cuantizada en formato GGUF del modelo Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored, un modelo derivado de la familia Qwen4 con tecnicas de "abliteration" (eliminacion de mecanismos de rechazo) y preservacion de capacidades. Lo publica mradermacher, un conocido generador de cuantizaciones GGUF para llama.cpp, e incluye una amplia gama de niveles de cuantizacion (desde Q2_K hasta Q8_0) mas un modulo multimodal mmproj.

El modelo base presenta 56.376.690.560 parametros totales segun los safetensors, aunque su denominacion comercial indica 35B-A3B, lo que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos por token. Esta orientado a generacion conversacional en ingles y se distribuye bajo licencia Apache 2.0.

La relevancia actual de esta ficha radica en que ofrece una via practica para ejecutar un modelo de gran tamano en hardware de consumo mediante cuantizacion GGUF, con la particularidad de haber sido "abliterado" para eliminar rechazos de contenido, lo que lo hace adecuado para entornos de investigacion sin restricciones de moderacion, aunque con los riesgos asociados que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (inferido por la nomenclatura A3B; no confirmado en la informacion disponible) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B (inferido del sufijo A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que se deduce del nombre: un modelo de la familia Qwen4 con aproximadamente 35B de parametros y 3B activos (MoE). El modelo base fue sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) descrito como "capability-preserving", es decir, que busca mantener las capacidades originales del modelo mientras se eliminan los comportamientos de rechazo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card del repositorio GGUF es una plantilla estandar de mradermacher centrada en las cuantizaciones y no aporta detalles sobre el entrenamiento del modelo base. El repositorio incluye un modulo mmproj, lo que indica soporte multimodal (vision) en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades multimodales (vision) segun la presencia de ficheros mmproj en el repositorio.
- Comportamiento "uncensored": ausencia de rechazos ante peticiones que otros modelos declinarian, gracias al proceso de abliteration.
- Preservacion de capacidades ("capability-preserving") segun la etiqueta del autor, aunque no se aportan metricas que lo verifiquen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, util para analizar sesgos, robustez y eficacia de tecnicas de abliteration en entornos controlados.
- Generacion creativa sin restricciones de moderacion: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin que el modelo decline la peticion, aprovechando la ausencia de rechazos.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en estaciones de trabajo con 48 GB de VRAM o en configuraciones con offloading a RAM, usando llama.cpp u Ollama.
- Analisis de documentos e imagenes: el modulo mmproj habilita el procesamiento de entradas visuales junto con texto, adecuado para tareas de descripcion de imagenes o extraccion de informacion en pipelines de investigacion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece desde Q2_K hasta Q8_0, lo que permite medir el impacto de la cuantizacion en la calidad de salida para un modelo MoE de este tamano.
- Prototipado de asistentes conversacionales en ingles: gracias a su naturaleza conversacional y a la licencia Apache 2.0, se puede integrar en demos internas sin restricciones de uso comercial.
- Fine-tuning posterior sobre la version safetensors: el modelo base en formato Hugging Face permite ajuste fino con transformers para dominios especificos, aunque el repositorio GGUF solo contiene pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Anadir ~0,7-1,0 GB si se usa el modulo mmproj.
- GPU recomendadas: para Q4_K_M en su totalidad, una A100 40GB o 80GB, H100 o una RTX 6000 Ada (48 GB). Para cuantizaciones Q2_K/Q3_K, una RTX 4090 (24 GB) no basta sin offloading parcial; se requeriria una GPU de 32 GB o superior (p. ej., V100 32GB) o bien offloading a RAM del sistema.
- Cabe en consumer GPU: parcialmente. En una RTX 4090 de 24 GB solo caben las cuantizaciones mas agresivas con offloading de capas a RAM, lo que reduce el throughput. En una RTX 3090/4090 con 24 GB no es posible cargar el modelo completo en VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponible. Al ser un MoE con ~3B activos, el throughput deberia ser superior al de un denso de 56B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ektome-Qwen4-35B-A3B-PristinelyUncensored (este) | 56,4B totales / ~3B activos (inferido) | no disponible | Apache 2.0 | GGUF, safetensors | Abliterado, multimodal, solo ingles |
| Qwen4-35B-A3B (base original) | ~35B / ~3B activos | no disponible | no disponible | safetensors | Modelo original con alineacion estandar |
| Otros GGUF abliterados de la familia Qwen | variable | variable | variable | GGUF | Depende del autor; sin datos verificables en esta busqueda |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El modelo ha sido "abliterado": carece de mecanismos de rechazo, por lo que puede generar contenido ofensivo, ilegal o peligroso. No es apto para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S) donde la perdida de calidad es significativa.
- Soporte unicamente en ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado principalmente con datos en ingles, es probable que presente sesgos culturales y linguisticos de ese corpus.
- La cuantizacion introduce degradacion de calidad; para produccion se recomienda Q5_K_M o superior, con el consiguiente aumento de requisitos de VRAM.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo dia (2026-12-07), lo que sugiere poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ektome-Qwen4-35B-A3B-PristinelyUncensored-GGUF
- Modelo base: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Ektome-Qwen4-35B-A3B-PristinelyUncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Ektome-Qwen4-35B-A3B-PristinelyUncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
