# Bohemian-self/Qwen3-ASR-1.7B_Yue

## Resumen

Qwen3-ASR-1.7B_Yue es un modelo de reconocimiento automatico del habla (ASR) derivado de la familia Qwen3-ASR, publicado por el usuario Bohemian-self en Hugging Face bajo licencia Apache 2.0. El identificador y el sufijo "Yue" sugieren un ajuste orientado al cantonés (yue), una de las lenguas sinicas con mayor distancia respecto al mandarin estandar tanto en fonologia como en lexico. El modelo resuelve la transcripcion de audio a texto en un unico paso, con pesos en formato safetensors y un total de 2.038.052.480 parametros (aproximadamente 2,04 mil millones).

El repositorio ocupa 11,0 GB, un tamano coherente con pesos en precision completa (bf16/fp16) para algo mas de 2 mil millones de parametros, mas los ficheros auxiliares del tokenizer y la configuracion. Es un modelo reciente: fue creado el 24 de septiembre de 2026 y actualizado el 1 de octubre de 2026, con solo 14 descargas y ningun "like", lo que indica que se trata de una publicacion incipiente y practicamente sin validacion comunitaria.

La relevancia de esta ficha es doble: por un lado, documenta una variante linguistica del ASR de Qwen3 que puede resultar util para aplicaciones de transcripcion en cantonés; por otro, advierte de que la informacion publicada por el autor es minima (la model card solo contiene la licencia), por lo que la mayor parte de las especificaciones tecnicas deben considerarse no verificadas. Cualquier evaluacion en produccion deberia partir de una validacion empirica propia sobre audio real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de pipeline `qwen3_asr`; se presume encoder-decoder de audio a texto de la familia Qwen3-ASR, sin confirmacion en la model card) |
| Parametros totales | 2.038.052.480 (2,04 mil millones, dato real de safetensors) |
| Parametros activos | no aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; al ser safetensors, admite conversion a GGUF, int8, int4 y bf16/fp16 mediante herramientas externas |
| Idiomas soportados | no disponible de forma oficial; el sufijo "Yue" indica orientacion al cantonés, sin lista confirmada de idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna. La etiqueta `qwen3_asr` y el nombre del modelo apuntan a que se trata de un modelo de la familia Qwen3-ASR, es decir, un sistema de reconocimiento del habla que convierte audio en texto, presumiblemente con un encoder acustico y un decoder de lenguaje, pero la model card no documenta ni la composicion de capas, ni el tipo de atencion, ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Tampoco hay datos sobre el entrenamiento: numero de horas de audio, composicion del corpus (si incluye audio cantones de YouTube, television, conversacion espontanea o lectura), uso de aumento de datos, ni si hubo etapas de ajuste fino supervisado o preferencias. El sufijo "Yue" sugiere un ajuste especifico sobre datos de cantonés, probablemente partiendo de un checkpoint base de Qwen3-ASR, pero esto es una inferencia a partir del nombre y no una afirmacion respaldada por el autor. Cualquier afirmacion sobre calidad o cobertura linguistica debe tratarse como no verificada.

## Capacidades

- Transcripcion de audio a texto: capacidad principal esperada de un modelo etiquetado como `qwen3_asr`, aunque no hay ejemplos ni metricas publicadas en el repositorio.
- Orientacion al cantonés: el sufijo "Yue" indica que el ajuste esta pensado para habla cantonesa, sin confirmacion de cobertura de otros dialectos sinicos.
- Generacion de texto derivada del decoder: al ser un modelo de ~2 mil millones de parametros, es plausible que herede capacidades linguisticas del modelo base, pero no se documentan.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la lista de idiomas no esta publicada.
- Modo thinking, vision o audio adicional (mas alla de la entrada de voz): no disponible.
- Puntuacion y normalizacion de transcripcion: no disponible.

## Casos de uso

- Transcripcion de contenido audiovisual en cantonés: el modelo puede convertir entrevistas, podcasts o videos de plataformas en linea a texto para subtitulado y busqueda, aprovechando su ajuste al cantonés frente a modelos genericos centrados en mandarin.
- Atencion al cliente en centros de llamadas de la region de Cantón y comunidades cantonesas: permite generar transcripciones automaticas de conversaciones telefonicas para control de calidad y analitica, siempre que se valide la tasa de error sobre audio telefonico real (8 kHz, ruido).
- Generacion de subtitulos accesibles: integrado en un pipeline de video, el modelo puede producir subtitulos en cantonés escrito para cumplir requisitos de accesibilidad, con revision humana posterior.
- Documentacion clinica o legal dictada: transcripcion de notas de voz de profesionales que hablan cantonés, con la advertencia de que la precision en terminologia especializada no esta documentada y requiere validacion.
- Investigacion linguistica y corpus: generacion de transcripciones a gran escala de grabaciones cantonesas para estudios de fonetica, lexico o variacion dialectal, aprovechando su tamano moderado para procesar volumenes altos en hardware asequible.
- Indexacion y busqueda de archivos de audio: convertir un archivo historico de audio cantones en texto indexable, de modo que se pueda buscar por palabra clave dentro de una fonoteca.
- Prototipado rapido de ASR en entornos con GPU de consumo: con ~2 mil millones de parametros y pesos safetensors, es viable desplegarlo en una unica GPU de gama alta de consumo, lo que facilita experimentos academicos y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 4,1 GB solo para pesos (2,04 mil millones de parametros x 2 bytes), mas overhead de activaciones y buffers de audio; en la practica, entre 5 y 7 GB.
- VRAM estimada en int8: aproximadamente 2,1 GB para pesos, con un total realista de 3 a 4 GB.
- VRAM estimada en int4: aproximadamente 1,1 GB para pesos, con un total realista de 2 a 3 GB, aunque la perdida de precision en ASR puede ser significativa y debe medirse.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para despliegues de produccion con lotes grandes; RTX 4090, RTX 4080 o RTX 3090 para inferencia individual.
- GPU de consumo: cabe con holgura en tarjetas de 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) en bf16; en cuantizacion int4 podria ejecutarse en GPUs de 4-6 GB, con validacion previa.
- Opciones de despliegue: al no haber documentacion oficial, las opciones plausibles son vLLM (si la arquitectura esta soportada), Transformers con el procesador de audio correspondiente, o conversion a GGUF para llama.cpp y Ollama. La compatibilidad con cada framework debe comprobarse empiricamente.
- Latencia y throughput: no disponibles. Como referencia estructural, un modelo de ~2 mil millones de parametros suele ofrecer latencia baja en GPU moderna, pero el coste dominante en ASR suele estar en el encoder de audio y en la duracion del clip, no en el decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B_Yue (este) | 2,04 mil millones | no disponible | no disponible (orientado a cantonés por nombre) | Apache 2.0 | Hugging Face, 14 descargas |
| Whisper large-v3 (OpenAI) | 1,55 mil millones | 30 s de audio por ventana | ~99 idiomas, incluido cantonés | MIT | Ampliamente disponible y validado |
| Whisper medium (OpenAI) | 769 millones | 30 s de audio por ventana | ~99 idiomas | MIT | Ampliamente disponible |
| Qwen3-ASR base (familia) | no disponible | no disponible | no disponible | Apache 2.0 (segun familia) | Hugging Face |

La comparacion con Whisper es la mas informativa: Whisper large-v3 ofrece una cobertura multilingue documentada y una comunidad enorme de validacion, mientras que esta variante cantonesa de Qwen3-ASR no publica metricas ni lista de idiomas. No hay datos de benchmarks que permitan afirmar superioridad en cantonés; la eleccion entre ambos deberia basarse en una evaluacion propia con el corpus objetivo.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: el README solo contiene la licencia, sin descripcion de arquitectura, datos de entrenamiento, idiomas ni limitaciones.
- Sin benchmarks publicados: no hay forma de verificar la calidad de transcripcion en cantonés ni compararla con alternativas establecidas.
- Riesgo de alucinacion en ASR: como todo modelo generativo de voz a texto, puede producir texto plausible que no corresponde al audio, especialmente con ruido, acentos marcados o audio de baja calidad.
- Cobertura linguistica incierta: el sufijo "Yue" sugiere cantonés, pero no se confirma si el modelo maneja code-switching cantonés-mandarín-ingles, habitual en habla real de la region.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no se puede evaluar el sesgo por genero, edad, origen regional o dominio (telefono, television, conversacion).
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias; la responsabilidad legal sobre el uso recae en el integrador.
- Madurez muy baja: 14 descargas, ningun "like" y ninguna validacion comunitaria; no se recomienda su uso en produccion sin una evaluacion exhaustiva previa.
- Compatibilidad de frameworks no garantizada: al ser una etiqueta de pipeline poco comun, puede requerir codigo personalizado para cargar el modelo en Transformers o vLLM.
- Fecha de publicacion futura respecto al conocimiento habitual: conviene verificar la integridad de los pesos y la reproducibilidad del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bohemian-self/Qwen3-ASR-1.7B_Yue
- Repositorio de la familia Qwen3-ASR (referencia, no confirmado por el autor): https://huggingface.co/Qwen
- Whisper de OpenAI (alternativa comparable): https://github.com/openai/whisper
- No se han encontrado en la busqueda web papers, blogs ni demos adicionales especificos de este modelo.
