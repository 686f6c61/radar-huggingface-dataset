# mradermacher/sten-tts-GGUF

## Resumen

sten-tts es un modelo de sintesis de voz (text-to-speech) desarrollado por swedishembedded, orientado principalmente al sueco aunque tambien declara soporte para ingles. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo base cuenta con aproximadamente 1.733 millones de parametros (1,73 B), lo que lo situa en la gama de TTS ligeros y desplegables en hardware de consumo.

La relevancia de esta ficha radica en que ofrece una via practica para integrar sintesis de voz en sueco en aplicaciones locales, sin depender de servicios en la nube. La cuantizacion GGUF reduce el peso desde los 3,6 GB del formato f16 hasta 0,7 GB en Q2_K, manteniendo la licencia Apache 2.0 del modelo original, lo que facilita su uso comercial.

El modelo se distribuye bajo la etiqueta qwen3-tts, lo que sugiere una base arquitectonica derivada de la familia Qwen3 adaptada a TTS, aunque la model card no detalla la arquitectura interna. Esta ficha se centra en la version cuantizada y en los datos disponibles publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3-tts; detalles internos no publicados en la model card) |
| Parametros totales | 1.733.157.888 (1,73 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj en Q8_0 y f16 |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |
| Tamano del repo | 16,7 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base swedishembedded/sten-tts. La etiqueta qwen3-tts sugiere que se apoya en componentes de la familia Qwen3, pero no se especifica si se trata de un transformer puro, un modelo de difusion para audio o una arquitectura hibrida. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El unico dato concreto sobre entrenamiento es el uso del dataset swedishembedded/sten-tts-voice, presumiblemente un corpus de voz en sueco. La cuantizacion GGUF realizada por mradermacher es estatica (no ponderada ni con imatrix), segun se indica en la propia model card, y se ofrece un fichero mmproj como suplemento multimodal.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto de entrada.
- Soporte declarado para sueco (sv) e ingles (en).
- Generacion de audio mediante pipeline text-to-speech de transformers.
- Compatibilidad con el ecosistema GGUF (llama.cpp y derivados).
- Inclusión de fichero mmproj, lo que sugiere componentes multimodales en el pipeline.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision mas alla del mmproj.
- No se documentan modos especiales como thinking mode ni procesamiento de audio de entrada.

## Casos de uso

- Locucion automatizada en sueco para audiolibros o articulos: el modelo convierte texto a voz con un peso reducido (0,7-1,9 GB en cuantizaciones bajas), adecuado para generar narraciones por lotes en un servidor modesto.
- Asistentes de voz locales para aplicaciones de escritorio: al ejecutarse en formato GGUF, puede integrarse en herramientas de escritorio que ya usan llama.cpp para otros modelos, anadiendo salida de voz en sueco.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido web o documentos en sueco, ejecutandose en local sin enviar texto a servicios externos.
- Prototipado de interfaces conversacionales bilingues sueco-ingles: el soporte declarado de ambos idiomas permite construir demos de asistentes que alternan idioma.
- Generacion de avisos y mensajes pregrabados: sintesis de anuncios en sueco para sistemas de megafonia o centralitas telefonicas, donde la latencia no es critica.
- Investigacion en TTS de bajo resource: util como linea base cuantizada para comparar calidad de sintesis en sueco frente a modelos mayores, gracias a su licencia Apache 2.0 y su reducido tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en cuantizaciones Q4-Q5, hasta unos 4 GB en f16 (el fichero f16 pesa 3,6 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en GPUs profesionales, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp y herramientas basadas en GGUF; el modelo base es compatible con transformers (pipeline text-to-speech). No se documenta soporte explicito en vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (TTS en sueco) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse presumiblemente con un corpus de voz en sueco, podria reflejar sesgos de ese dataset.
- Riesgo de alucinacion no aplicable en el sentido de texto generado, pero si en posibles artefactos de sintesis (pronunciacion incorrecta, entonacion anomalа) no evaluados publicamente.
- Limitaciones de idioma: solo se declaran sueco e ingles; no hay evidencia de soporte para castellano.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base swedishembedded/sten-tts y del dataset de voz utilizado.
- Las cuantizaciones Q2_K y Q3_K_M se marcan como de menor calidad en la propia model card; para produccion se recomienda Q4_K_M o superior.
- No hay datos de benchmarks ni evaluaciones de calidad de audio publicadas, lo que impide garantizar un nivel de fidelidad concreto en produccion.
- El modelo no documenta soporte de tool calling ni agentes, por lo que no debe asumirse para pipelines complejos.

## Enlaces

- Hugging Face (version cuantizada): https://huggingface.co/mradermacher/sten-tts-GGUF
- Modelo base: https://huggingface.co/swedishembedded/sten-tts
- Dataset de voz: https://huggingface.co/datasets/swedishembedded/sten-tts-voice
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#sten-tts-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
