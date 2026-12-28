# Helsinki-NLP/opus-mt_tiny_ita-eng

## Resumen

OPUS-MT-tiny-ita-eng es un modelo de traduccion automatica neuronal (NMT) italiano-ingles desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki). Se trata de un modelo "estudiante" destilado mediante la herramienta OpusDistillery a partir de un modelo profesor de la familia OPUS-MT entrenado con el corpus Tatoeba, con el objetivo de reducir drasticamente el numero de parametros manteniendo una calidad de traduccion aceptable.

Con 25,36 millones de parametros y un tamano de repositorio de aproximadamente 0,1 GB, es un modelo extremadamente ligero pensado para escenarios de despliegue con recursos muy limitados: dispositivos moviles, navegador (via TFLite) o servicios de traduccion de baja latencia. Utiliza la arquitectura Marian, un transformer encoder-decoder clasico para traduccion, y soporta unicamente el par de idiomas italiano-ingles.

Su relevancia actual radica en que demuestra que la destilacion de modelos de traduccion permite obtener modelos de bolsillo con licencia permisiva (Apache-2.0) y formato compatible con el ecosistema Hugging Face y Marian, adecuados para aplicaciones donde el coste computacional o el tamano del binario son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 25.363.201 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_length de generacion sugerido: 256 tokens) |
| Tipos de cuantizacion | no disponible; el repo incluye pesos en safetensors y TFLite |
| Idiomas soportados | italiano (it) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, TFLite, Marian (npz) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estandar para traduccion automatica neuronal. En concreto, la model card indica que se entreno un nuevo estudiante con la arquitectura "tiny" y un decoder transformer regular, empleando la herramienta OpusDistillery para la destilacion. El modelo profesor de origen es OPUS-MT-models/it-en/opus-2019-12-18, entrenado sobre el corpus Tatoeba.

Los datos de entrenamiento del estudiante provienen tambien de Tatoeba. La model card menciona ademas el uso de los conjuntos Flores+ y Bouquet para evaluacion, junto con las metricas BLEU, chr-F y COMET. No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO (en un modelo de traduccion puro no es habitual). La configuracion exacta usada con OpusDistillery esta disponible en el repositorio de GitHub del proyecto.

## Capacidades

- Traduccion automatica de texto italiano a ingles.
- Generacion de texto secuencia a secuencia mediante el pipeline `translation` de Hugging Face.
- Uso con la libreria `transformers` (clases `MarianMTModel` y `MarianTokenizer`).
- Compatibilidad con el decodificador nativo de Marian (`marian-decoder`) usando pesos en formato npz.
- Inferencia en dispositivos con recursos muy limitados gracias a su tamano reducido y a la disponibilidad de pesos TFLite.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio).
- Capacidad multilingue limitada al par italiano-ingles.

## Casos de uso

- Traduccion en el navegador o en aplicaciones web: al disponer de pesos TFLite y solo 25 millones de parametros, el modelo puede ejecutarse en el cliente para traducir texto italiano a ingles sin enviar datos a un servidor, reduciendo la latencia y mejorando la privacidad.
- Traduccion en dispositivos moviles o embebidos: su tamano de repositorio de 0,1 GB permite incluirlo en apps Android/iOS o en sistemas con memoria limitada para traduccion offline.
- Preprocesado de datos multilingues en pipelines de NLP: se puede usar para traducir corpus italianos a ingles antes de alimentar modelos downstream (clasificacion, analisis de sentimiento, RAG) que solo funcionan bien en ingles.
- Atencion al cliente en italiano con backend en ingles: el modelo puede traducir en tiempo real las consultas de usuarios italianos a ingles para que un sistema basado en LLM en ingles las procese, y traducir la respuesta de vuelta.
- Traduccion de documentacion tecnica o contenido web de bajo volumen: adecuado para tareas batch donde no se requiere calidad de traduccion humana, gracias a su bajo coste de inferencia.
- Prototipado y experimentacion en investigacion de NMT: sirve como linea base ligera para comparar tecnicas de destilacion o para validar pipelines de traduccion antes de escalar a modelos mayores.
- Traduccion de subtitulos o chats en tiempo real: la baja latencia esperada de un modelo tan pequeno lo hace viable para flujos interactivos donde la calidad perfecta no es critica.

## Benchmarks y rendimiento

La model card publica resultados del modelo profesor, pero deja vacios los del estudiante (marcados con "-").

| Modelo | Testset | BLEU | chr-F | COMET |
|---|---|---|---|---|
| Teacher | Flores+ | 29,4 | 60,0 | 0,8416 |
| Teacher | Bouquet | 52,4 | 70,3 | 0,8824 |
| Student | Flores+ | - | - | - |
| Student | Bouquet | - | - | - |

No se han publicado resultados de benchmarks del modelo estudiante en la informacion disponible. Los valores del profesor deben interpretarse solo como referencia del techo de calidad a partir del cual se destilo el estudiante.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para 25 millones de parametros; aproximadamente 100-200 MB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo puede ejecutarse en CPU sin problemas. GPU como RTX 3060, RTX 4090, A100 o H100 no son necesarias pero funcionan.
- Cabe en cualquier GPU consumer, e incluso en CPU y en dispositivos moviles (via TFLite).
- Opciones de despliegue: `transformers` (PyTorch), Marian (`marian-decoder`), TFLite, y potencialmente `onnxruntime` tras conversion. No se documenta soporte nativo en vLLM, llama.cpp u Ollama (no son formatos GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en CPU y practicamente despreciable en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPUS-MT-tiny-ita-eng | 25,36 M | no disponible | it-en | Apache-2.0 | Hugging Face, Marian, TFLite |
| OPUS-MT-it-en (profesor, opus-2019-12-18) | no disponible | no disponible | it-en | no disponible en la informacion | OPUS-MT / Helsinki-NLP |
| Otros modelos OPUS-MT tiny | no disponible | no disponible | varios pares | Apache-2.0 (segun familia) | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas como M2M-100, NLLB-200 o modelos comerciales de traduccion. La comparativa natural es frente al modelo profesor del que se destila, que ofrece mayor calidad (BLEU 29,4 en Flores+, 52,4 en Bouquet) a cambio de un mayor tamano.

## Limitaciones y advertencias

- Solo traduce del italiano al ingles; no soporta la direccion inversa ni otros idiomas.
- El modelo estudiante no tiene benchmarks publicados, por lo que se desconoce la perdida de calidad respecto al profesor.
- Al ser un modelo destilado con arquitectura "tiny", es esperable una calidad inferior a modelos de traduccion de mayor tamano, especialmente en frases largas o dominios especializados.
- La ventana de contexto no esta documentada; la model card sugiere `max_length=256` en generacion, lo que limita la longitud de las traducciones.
- Riesgo de alucinacion o traducciones incorrectas en textos ambiguos, jerga o dominios tecnicos no representados en Tatoeba.
- Sesgos potenciales heredados de los datos de entrenamiento (Tatoeba), que no es un corpus equilibrado ni representativo de todos los dominios.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento (Tatoeba) si se redistribuye el modelo.
- No dispone de soporte para tool calling, agentes ni razonamiento multi-paso; es exclusivamente un traductor.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_ita-eng
- Modelo profesor: https://object.pouta.csc.fi/OPUS-MT-models/it-en/opus-2019-12-18.zip
- OpusDistillery (repositorio): https://github.com/Helsinki-NLP/OpusDistillery
- Configuracion de OpusDistillery: https://github.com/Helsinki-NLP/OpusDistillery/blob/main/configs/opustranslate_hf/config.it.fr-en.yml
- Tatoeba Challenge (datos): https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/data
- Marian NMT (documentacion): https://marian-nmt.github.io/quickstart/
- Dataset Tatoeba: https://huggingface.co/datasets/Helsinki-NLP/tatoeba
- Dataset Flores+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Dataset Bouquet: https://huggingface.co/datasets/facebook/bouquet
