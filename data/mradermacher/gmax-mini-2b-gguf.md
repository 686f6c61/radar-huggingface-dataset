# mradermacher/gmax-mini-2b-GGUF

## Resumen
gmax-mini-2b-GGUF es la distribucion en formato GGUF del modelo gmax-mini-2b, un modelo de lenguaje de ~2.000 millones de parametros desarrollado por GMAX-MINI y cuantizado por mradermacher para su uso en inferencia local. El modelo base esta orientado a generacion de texto conversacional, codigo y asistencia general, con soporte destacado de arabe (incluido arabe egipcio) e ingles. La cuantizacion la publica mradermacher, conocido por producir versiones GGUF estaticas de modelos abiertos para ejecucion en CPU y GPU de consumo mediante llama.cpp, Ollama y runtimes compatibles.

El lanzamiento es relevante porque permite ejecutar un asistente afinado con SFT y LoRA en equipos modestos: las cuantizaciones van desde 1,1 GB (Q2_K) hasta 3,9 GB (f16), lo que facilita el despliegue en portatiles y GPUs de gama media. El modelo se distribuye bajo licencia Apache 2.0, lo que simplifica su adopcion comercial.

La model card del repositorio de cuantizacion es minima: incluye la tabla de ficheros GGUF, los enlaces de descarga y las indicaciones habituales de mradermacher sobre uso de archivos GGUF multi-parte. No se detallan datos de arquitectura, contexto, dataset de entrenamiento ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos, tipo de atencion y configuracion exacta: no disponible) |
| Parametros totales | ~2.000 millones (segun nombre del modelo; recuento sin verificar segun la fuente) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Arabe (incluye arabe egipcio), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones generadas a partir de safetensors de Hugging Face mediante convert_type: hf) |

## Arquitectura y entrenamiento
El modelo base GMAX-MINI/gmax-mini-2b es un transformer de aproximadamente 2.000 millones de parametros segun la denominacion del propio modelo. La model card del repositorio de cuantizacion indica el uso de LoRA y SFT (supervised fine-tuning), lo que sugiere una fase de ajuste supervisado sobre una base preentrenada y, al menos, un adaptador LoRA. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La contribucion tecnica de este repositorio es la industrializacion de las cuantizaciones: mradermacher ha generado 12 variantes GGUF estaticas, etiquetadas por el autor como de calidad variable (Q4_K_S y Q4_K_M marcadas como "fast, recommended", Q6_K como "very good quality", Q8_0 como "fast, best quality" y f16 como "overkill"). El autor advierte de que, en el momento de la publicacion, no habia cuantizaciones ponderadas/imatriz disponibles.

## Capacidades
- Generacion de texto conversacional en arabe e ingles, con soporte especifico de arabe egipcio segun los tags del modelo.
- Generacion y asistencia de codigo (tag "code").
- Asistente de uso cotidiano (tag "everyday-assistant").
- Razonamiento multi-turno y conversaciones.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni agentes.

## Casos de uso
- Asistencia conversacional en arabe egipcio para aplicaciones locales: al estar etiquetado especificamente para arabe egipcio, el modelo resulta adecuado para chatbots y asistentes que atiendan a usuarios de Egipto en su variedad dialectal, ejecutables en portatiles con cuantizaciones Q4_K_S (~1,3 GB).
- Generacion de codigo en entornos sin conexion: la variante GGUF Q4_K_M (~1,4 GB) permite integrar el modelo en editores y scripts de autocompletado o generacion de fragmentos de codigo sin depender de servicios en la nube.
- Prototipado rapido con Ollama o llama.cpp: por la modestia del tamano, es util para experimentos de investigacion en NLP arabe, evaluando la calidad del ajuste SFT sobre dialectos arabes.
- Educación y pruebas de conceptos de IA: permite a desarrolladores demostrar pipelines completos de cuantizacion e inferencia local en talleres, con descargas de 1,1 a 2,1 GB.
- Generacion de plantillas y textos de atencion al usuario en arabe e ingles: el modelo puede redactar respuestas a consultas frecuentes o resúmenes de textos breves en ambos idiomas.
- Despliegue en dispositivos con GPU integrada o CPU: las cuantizaciones Q2_K, Q3_K_S y Q4_K_S (~1,1-1,3 GB) se pueden ejecutar en equipos sin GPU dedicada, habilitando asistentes privados en entorno doméstico.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que permite a investigadores estudiar el compromiso calidad-velocidad-medida en una misma arquitectura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (inferencia, pesos en VRAM mas KV cache y overhead): aproximadamente 1,5-2 GB para Q4_K_S y Q4_K_M (archivos de 1,3-1,4 GB); ~2,5-3 GB para Q6_K y Q8_0; ~4,5-5 GB para f16. Los valores son estimaciones a partir del tamano de los archivos; el contexto efectivo no se conoce.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (GTX 1660, RTX 3060, RTX 4090, A100, H100) puede ejecutar todas las cuantizaciones sin problema. Las cuantizaciones bajas (Q2_K a Q4_K_S) funcionan tambien en GPUs de 4 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer reciente, y en cuantizaciones Q4 o menores incluso en iGPU/CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien es posible servir el modelo base con vLLM o TGI en formato safetensors (no se confirma en la informacion disponible para el modelo base).
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares
No hay datos de rendimiento del modelo en la informacion disponible para establecer una comparativa rigurosa. A titulo orientativo por tamano y categoria:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| gmax-mini-2b-GGUF | ~2B | No disponible | Apache 2.0 | Si (12 cuantizaciones) | Arabe (egipcio) e ingles, SFT+LoRA |
| Gemma 2 2B | 2B | No disponible aqui | Gemma Terms | Si (comunidad) | Ingles y multilingue, no verificado en arena arabe |
| Llama 3.2 1B | 1,2B | No disponible aqui | Llama Community License | Si (comunidad) | Multilingue, sin foco dialectal arabe |
| Qwen2.5 1.5B | 1,5B | No disponible aqui | Apache 2.0 | Si (comunidad) | Buen rendimiento en codigo y multilingue |

Comparativa de rendimiento: no disponible. Las filas anteriores se basan en conocimiento general de cada familia y no en mediciones publicadas en la informacion proporcionada; se ofrecen solo como marco orientativo.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan analisis de sesgos en la informacion disponible; al tratarse de un modelo entrenado con SFT sobre datos de arabe e ingles, puede heredar sesgos dialectales y culturales de esos datos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni tasas de alucinacion.
- Limitaciones de contexto e idioma: no se informa la ventana de contexto; el soporte multilingue se limita a arabe (incluido egipcio) e ingles, sin cobertura documentada de otras lenguas, incluido el castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero el usuario debe verificar la licencia del modelo base GMAX-MINI/gmax-mini-2b y de los adaptadores LoRA referidos por la model card.
- Caveats de produccion: las cuantizaciones Q2_K y Q3_K_* pueden degradar notablemente la calidad (la propia tabla marca Q3_K_M como "lower quality"); se recomiendan Q4_K_S, Q4_K_M o superiores. El autor indica que no preparo cuantizaciones ponderadas/imatriz (i-quants especiales) y que las publicadas son estaticas.
- El recuento de parametros (~2B) no esta verificado y no debe usarse para dimensionar VRAM sin consultar los tamanos reales de los archivos cuantizados.
- La fecha de creacion del repositorio es muy reciente (diciembre de 2026); no hay evidencia de validacion independiente del modelo base ni de los quants en produccion.
- No hay informacion sobre tool calling ni modo "thinking"; no asuma capacidades de agente sin evaluarlas.

## Enlaces
- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/gmax-mini-2b-GGUF
- Modelo base: https://huggingface.co/GMAX-MINI/gmax-mini-2b
- Pagina de descargas del autor: https://hf.tst.eu/model#gmax-mini-2b-GGUF
- Guia de uso de GGUF de TheBloke (referencia indicada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones y FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ficheros por cuantizacion (patron de URL): https://huggingface.co/mradermacher/gmax-mini-2b-GGUF/resolve/main/gmax-mini-2b.Q4_K_M.gguf (sustituir Q4_K_M por la cuantizacion deseada)
