# mradermacher/stet-9b-i1-GGUF

## Resumen

stet-9b-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix del modelo stet-9b, publicada por mradermacher sobre el modelo base strangelab/stet-9b. Se trata de un modelo de 9B orientado de forma especifica a la escritura y la edicion de prosa en ingles: reescritura, correccion ortomorfologica y de estilo, copyediting, edicion tecnica y parafraseado con preservacion de hechos. La etiqueta "stet" (marca de correccion que significa mantener el original) resume su proposito: mejorar el texto sin alterar la informacion de la fuente.

El modelo base procede de una variante de la familia Qwen 3.5 de 9B (tag qwen3.5-9b) y ha sido ajustado mediante LoRA y DPO, con enfasis declarado en verificacion y reparacion iterativa y en evitar el estilo generico de texto generado por modelos ("anti-slop"). La contribucion del repositorio que nos ocupa no es el modelo en si, sino el empaquetado en 28 cuantizaciones GGUF de 3,0 a 7,5 GB con imatrix, que permite ejecutarlo en equipos de consumo.

Es relevante ahora porque ofrece un modelo especializado y pequeno (9B) con licencia Apache 2.0 para tareas de edicion y redaccion en local, con despliegue en llama.cpp, Ollama o vLLM sin depender de una API externa, y con un abanico de tamanos que cubre desde 3 GB (equipos con 8 GB de RAM/VRAM) hasta 7,5 GB (calidad casi equivalente al Q6_K estatico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion por grupos (herencia Qwen 3.5 9B); configuracion concreta no disponible |
| Parametros totales | 9B, segun la denominacion del modelo (recuento no verificado en el repositorio) |
| Parametros activos | no aplicable (no MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas el fichero imatrix (28 ficheros GGUF en total) |
| Idiomas soportados | Ingles (language: en en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

El modelo base strangelab/stet-9b proviene de qwen3.5-9b (etiquetas cadence-9b, qwen3.5, qwen3.5-9b) y fue afinado con LoRA y PEFT, seguido de un ajuste con DPO, segun las etiquetas de la model card. Las capacidades declaradas apuntan a un entrenamiento centrado en reescritura fiel a la fuente (source-faithful, fact-preservation, factual-editing), edicion tecnica en ingles y un comportamiento de verificacion y reparacion iterativa (verify-and-repair, self-verification, anti-slop), es decir, un regimen en el que el modelo revisa su propia salida para corregir deriva de hechos o artefactos de estilo generico. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de hiperparametros.

Las cuantizaciones publicadas en este repositorio siguen el formato i1 con imatrix (importance matrix), lo que mejora la calidad de los niveles bajos frente a las cuantizaciones estaticas del repositorio hermano stet-9b-GGUF. Los datos de la propia model card: convert_type hf, quantize_version 2, output_tensor_quantised 1. Existe tambien un fichero imatrix (0,1 GB) para quien quiera generar sus propias cuantizaciones.

## Capacidades

- Generacion y reescritura de texto en ingles con fidelidad a la fuente, preservacion de hechos y control de registro.
- Copyediting y proofreading: correccion de gramatica, puntuacion, sintaxis y consistencia terminologica.
- Redaccion tecnica: limpieza de documentacion, comentarios de code, manuales y prosa tecnica.
- Parafraseado que evita el estilo "slop" asociado a texto generado por modelos.
- Verificacion y reparacion iterativa de propia salida (verify-and-repair, self-verification).
- Formato conversacional y uso compatible con endpoints y vLLM segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-paso: no disponible.
- Multilingue: limitado al ingles segun language: en; no se declaran otros idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Edicion y revision de articulos en ingles por lotes: sobre una coleccion de posts o notes, el modelo reescribe cada pieza corrigiendo estilo y gramatica mientras preserva los datos (cifras, nombres, citas), apto para un pipeline de CMS.
- Documentacion tecnica en local: para equipos que no pueden enviar contenido a una API externa, el modelo GGUF en Q4_K_M (5,8 GB) ofrece correccion y uniformidad de estilo ejecutandose en un portatil con 8-12 GB de VRAM o RAM.
- Correccion de articulos tecnicos antes de publicacion en un blog de ingenieria, eliminando redundancias y frases genericas mediante el rasgo anti-slop y verificando que no se han alterado afirmaciones tecnicas.
- Revision de contenido pull requests y mensajes de release en repositorios: limpieza de la prosa y consistencia terminologica del changelog; adecuado por el formato conversacional y su despliegue en vLLM.
- Asistente de redaccion fuera de linea integrado en editores (Obsidian, VS Code) mediante llama.cpp u Ollama, con la cuantizacion Q4_K_S (5,5 GB) como compromiso entre calidad y velocidad.
- Pipeline de control de calidad editorial: pasar los textos una vez por el modelo en el modo verify-and-repair para detectar frases que el modelo reescribio originalmente sin soporte en la fuente.
- Estudio de cuantizaciones: el fichero imatrix y los 28 niveles de cuantizacion permiten a investigadors comparar calidad/velocidad en tareas de reescritura con fidelidad a la fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de fidelidad o calidad de reescritura, ni comparativas cuantitativas frente a alternativas.

## Requisitos de hardware

- VRAM estimada: entre 3,3 GB y 7,5 GB segun cuantizacion; sumar 1-2 GB adicionales de overhead para el contexto, KV cache y runtime.
- Cuantizaciones recomendadas: i1-Q4_K_M (5,8 GB, "fast, recommended" segun la model card), i1-Q4_K_S (5,5 GB, "optimal size/speed/quality"), i1-Q5_K_M (6,6 GB) o i1-Q6_K (7,5 GB) si se busca maxima fidelidad.
- GPU recomendadas: con Q4_K_M cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4070 Ti, RTX 4080, RTX 4090, A10G y A100/H100 con holgura.
- En GPU de consumo con 8 GB (RTX 3060 Ti, RTX 4060) seria necesario bajar a i1-Q3_K_M/IQ3_M (4,6-4,8 GB) o i1-Q2_K (4,0 GB), con calidad reducida.
- En CPU pura o con RAM unificada, las cuantizaciones de 3,0-4,0 GB (i1-IQ2_M, i1-IQ3_M) permiten ejecucion en equipos con 8 GB de RAM, a costa de menor tasa de generacion.
- Opciones de despliegue: llama.cpp (el formato nativo), Ollama, LM Studio, vLLM (el repo esta etiquetado como endpoints_compatible y vllm; requiere conversion del GGUF o usar el modelo base en safetensors), TGI usando el modelo base strangelab/stet-9b sin cuantizar.
- Throughput y latencia: no disponibles; no hay medidas publicadas en la informacion proporcionada.
- Ojo con el tamanizacion: el repositorio ocupa 112 GB porque contiene los 28 ficheros GGUF; para uso en un equipo se descarga solo la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| stet-9b-i1-GGUF (este) | 9B | no disponible | Edicion y reescritura de prosa en ingles, fidelidad a la fuente | Apache 2.0 | GGUF (i1/imatrix) |
| stet-9b (base, strangelab) | 9B | no disponible | Mismo, sin cuantizar | Apache 2.0 | safetensors (HF) |
| stet-9b-GGUF (mradermacher) | 9B | no disponible | Mismo, cuantizaciones estaticas sin imatrix | Apache 2.0 | GGUF |
| Qwen 3.5 9B original | 9B | no disponible | Modelo generalista de la misma familia | no disponible | no disponible |
| Otros modelos especializados en reescritura/editores 7-9B | no disponible | no disponible | Edicion y proofreading | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo porque la informacion disponible no identifica alternativas especificas de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Sesgos: no se documenta ninguna evaluacion de sesgo o toxicidad; el ajuste DPO puede desplazar preferencias de estilo hacia la voz editorial del dataset de entrenamiento.
- Alucinacion: aunque el modelo declara preservacion de hechos y verificacion automatica, no hay metricas publicadas; conviene revisar manualmente cualquier cifra, cita o atribucion.
- Contexto: se desconoce la longitud de contexto soportada; no hay valor publicado ni confirmacion de que se mantenga tras el ajuste LoRA.
- Cuantizaciones extremas: los ficheros IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS y Q2_K_S (3,0-3,9 GB) son de muy baja calidad segun la propia model card ("very low quality", "for the desperate"); no deberian usarse en produccion editorial.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con aviso de copyright y licencia; verificar las condiciones del modelo base strangelab/stet-9b y de Qwen 3.5, ya que Apache 2.0 se declara sobre la variante cuantizada.
- El recuento de parametros (9B) no esta verificado en el repositorio; el tamanizacion de 112 GB corresponde al total de 28 ficheros, no a un unico modelo cargable.
- No hay datos de tool calling, vision ni razonamiento reforzado en la informacion disponible; si se necesitan, sirven las capacidades generalistas del modelo base Qwen 3.5 9B, no verificado.
- Estado del repositorio: creado el 2026-12-10 y actualizado el 2026-12-25, sin likes registrados; el mantenimiento a largo plazo no esta garantizado.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/stet-9b-i1-GGUF
- Modelo base: https://huggingface.co/strangelab/stet-9b
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/stet-9b-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/stet-9b-i1-GGUF/resolve/main/stet-9b.imatrix.gguf
- Pagina de descargas del autor: https://hf.tst.eu/model#stet-9b-i1-GGUF
- FAQ de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH, empresa del autor: https://www.nethype.de/
