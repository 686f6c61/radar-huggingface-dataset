# Mitroshenkov87/voxprint-mirror-qwen3-asr-0.6b

## Resumen

voxprint-mirror-qwen3-asr-0.6b es un espejo de respaldo sin modificaciones del modelo Qwen/Qwen3-ASR-0.6B, publicado por el usuario Mitroshenkov87 para la aplicacion de clonacion de voz y audiolibros Voxprint. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son byte a byte identicos al commit `5eb144179a02acc5e5ba31e748d22b0cf3e303b0` del repositorio original, y solo difiere la model card. El autor lo ofrece como fuente de descarga alternativa en caso de que el repositorio original no este disponible.

El modelo subyacente, Qwen3-ASR-0.6B, es un sistema de reconocimiento automatico del habla (ASR) desarrollado por el equipo Qwen de Alibaba. Forma parte de la familia Qwen3-ASR junto con la variante de 1.7B, y se apoya en la capacidad de comprension de audio del modelo fundacional Qwen3-Omni. Soporta identificacion de idioma y transcripcion en 30 idiomas y 22 dialectos chinos, con inferencia unificada en modo offline y streaming, y capacidad de transcribir audio largo.

La relevancia de esta variante de 0.6B radica en su compromiso entre precision y eficiencia: segun la model card original, alcanza un throughput de 2000 veces a una concurrencia de 128, lo que la hace adecuada para despliegues de alto volumen. El mirror ocupa 1,9 GB en el repositorio y contiene 938.008.576 parametros en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (basada en el modelo fundacional Qwen3-Omni; detalles internos no disponibles) |
| Parametros totales | 938.008.576 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro) y 22 dialectos chinos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que pertenece a la familia Qwen3-ASR y se apoya en la capacidad de comprension de audio del modelo fundacional Qwen3-Omni. La model card original menciona que los modelos se entrenaron con datos de habla a gran escala, pero no especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Entre las innovaciones tecnicas destacadas por el autor original figuran la inferencia unificada de streaming y offline con un solo modelo, el soporte para transcribir audio largo, y la existencia de un componente complementario, Qwen3-ForcedAligner-0.6B, que predice marcas de tiempo para unidades arbitrarias en hasta 5 minutos de habla en 11 idiomas. Tambien se publica un toolkit de inferencia que soporta inferencia por lotes basada en vLLM, servicio asincrono, inferencia en streaming y prediccion de timestamps.

## Capacidades

- Reconocimiento automatico del habla en 30 idiomas, incluido el espanol.
- Identificacion automatica del idioma (language identification).
- Reconocimiento de 22 dialectos chinos, incluidos cantonés con acento de Hong Kong y de Guangdong, wu y minnan.
- Manejo de acentos ingleses de multiples paises y regiones.
- Transcripcion de voz cantada y canciones con musica de fondo (BGM).
- Inferencia en modo offline y streaming con un unico modelo.
- Transcripcion de audio largo.
- Robustez en entornos acusticos complejos y patrones de texto dificiles, segun la model card.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de generacion de texto, razonamiento, codigo o vision: no disponible; el modelo esta orientado a ASR.

## Casos de uso

- Transcripcion de audiolibros y clonacion de voz: es el proposito declarado del mirror dentro de la aplicacion Voxprint, que necesita transcribir audio como paso previo a la sintesis de voz.
- Subtitulado automatizado de video en espanol: el modelo reconoce espanol entre sus 30 idiomas y puede transcribir audio largo, lo que permite generar subtitulos en pipelines de postproduccion.
- Servicio de transcripcion de alto volumen: con un throughput declarado de 2000 veces a concurrencia 128, es adecuado para APIs de transcripcion con muchos usuarios simultaneos.
- Transcripcion en tiempo real: el modo streaming permite alimentar audio en vivo y obtener texto incremental, util para actas de reuniones o subtitulado en directo.
- Atencion al cliente basada en voz: combinado con un LLM, permite transcribir llamadas en multiples idiomas y alimentar sistemas de analisis o enrutamiento.
- Procesamiento de contenido musical y podcasts: la capacidad de transcribir voz cantada y canciones con BGM facilita la indexacion y busqueda de contenido de audio.
- Investigacion en ASR multilingue: al ser Apache-2.0, sirve como linea base reproducible para experimentos academicos.

## Benchmarks y rendimiento

La model card original afirma que la version de 1.7B alcanza rendimiento state-of-the-art entre los modelos ASR open source y es competitiva con las APIs comerciales mas potentes, y que la version de 0.6B logra un equilibrio precision-eficiencia con 2000 veces de throughput a concurrencia 128. Sin embargo, no se han publicado resultados numericos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 938 millones de parametros, en fp16 el peso ronda los 1,9 GB; en cuantizaciones de 8 bits o 4 bits seria inferior, aunque no se confirman formatos de cuantizacion soportados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo deberia caber en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: probable por el tamano de parametros, aunque no se confirma en la documentacion.
- Opciones de despliegue: paquete `qwen-asr` con backends transformers y vLLM, inferencia por lotes con vLLM, servicio asincrono, streaming, y descarga via ModelScope o huggingface-cli. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2000 veces de throughput a concurrencia 128 segun la model card original; latencia individual no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (este mirror) | 938 M | 30 idiomas + 22 dialectos | no disponible | Apache-2.0 | Hugging Face, ModelScope |
| Qwen3-ASR-1.7B | 1,7 B | 30 idiomas + 22 dialectos | no disponible | Apache-2.0 | Hugging Face, ModelScope |
| Qwen3-ForcedAligner-0.6B | 0,6 B | 11 idiomas | hasta 5 min de audio | Apache-2.0 | Hugging Face, ModelScope |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un mirror no oficial: no esta afiliado a los autores originales y solo difiere del original en la model card.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda consultar el repositorio original para el texto completo de la licencia y la atribucion.
- No se especifican sesgos conocidos; al ser un modelo ASR, puede presentar diferencias de precision entre idiomas y dialectos.
- Riesgo de alucinacion en transcripciones: no se documenta en la informacion disponible, pero es un riesgo habitual en modelos de este tipo.
- La longitud de contexto no esta documentada, lo que dificulta planificar la transcripcion de audios muy largos sin segmentacion.
- No se confirman formatos de cuantizacion soportados ni requisitos minimos de hardware.
- El modelo esta orientado exclusivamente a ASR; no se documentan capacidades de generacion, razonamiento o tool calling.
- El repositorio tiene solo 24 descargas y 0 likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/Mitroshenkov87/voxprint-mirror-qwen3-asr-0.6b
- Repositorio original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio Voxprint: https://github.com/Mitroshenkov87/voxprint
- Paper referenciado en los tags (arxiv:2601.21337): https://arxiv.org/abs/2601.21337
- Modelo complementario Qwen3-ForcedAligner-0.6B: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Modelo de mayor tamano Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
