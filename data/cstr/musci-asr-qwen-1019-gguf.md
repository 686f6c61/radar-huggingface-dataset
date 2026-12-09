# cstr/musci-asr-qwen-1019-GGUF

## Resumen

Musci-ASR-qwen-1019-GGUF es la conversion al formato GGUF del modelo Musci-research/Musci-ASR-qwen-1019, un ajuste fino no oficial de Qwen3-ASR-1.7B orientado al reconocimiento automatico del habla. El repositorio lo publica el usuario cstr y esta pensado para ejecutarse con CrispASR, un runtime de inferencia de audio que implementa el backend qwen3. El modelo base fue entrenado por Musci Research mediante GRPO sobre prompts de entrenamiento del Open ASR Leaderboard y casos duros seleccionados, manteniendo intactos el config, el tokenizer, la plantilla de chat y el preprocesador del modelo original de Qwen.

La relevancia de esta publicacion es practica: ofrece tres cuantizaciones (F16, Q8_0 y Q4_K) de un modelo ASR de 2.349.243.536 parametros que, en su version Q4_K, ocupa solo 1,61 GB, lo que permite desplegar transcripcion multilingue en hardware modesto. La revision del 8 de diciembre de 2026 sustituyo el archivo Q4_K por una recuantizacion con mayor precision en tensores sensibles (attn_v y ffn_down del LLM en Q6_K, proyecciones del encoder de audio en F16), corrigiendo un problema grave de la version anterior que generaba transcripciones vacias en 9 de 42 clips de prueba.

El modelo es un fine-tune de investigacion, no un lanzamiento oficial de Qwen, y su licencia es Apache-2.0 tanto en el modelo base como en esta conversion. La model card no especifica la lista de idiomas soportados, aunque las pruebas de validacion cubren chino, cantonés, japones, ruso e ingles, entre otros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR basado en Qwen3-ASR (encoder de audio con 24 bloques + LLM decoder) |
| Parametros totales | 2.349.243.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K (recuantizado con Q6_K en attn_v/ffn_down y F16 en proyecciones del encoder) |
| Idiomas soportados | no disponible (validado en zh, yue, ja, ru, en y otros del FLEURS test) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ggml); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3-ASR-1.7B: un encoder de audio con front-end convolucional y 24 bloques transformer, seguido de un proyector que alimenta un decoder tipo LLM. La conversion a GGUF no altera la arquitectura; solo cambia el formato de pesos y aplica cuantizacion. La validacion del conversor compara cada etapa (mel, front-end convolucional, los 24 bloques del encoder, ln_post, proyector, ids de prompt y logits del primer paso) contra la referencia fp32 de qwen_asr, obteniendo cosine 1.000000 en F16 sobre clips en ingles y chino.

El entrenamiento original, realizado por Musci Research, consistio en un ajuste fino con GRPO (Group Relative Policy Optimization) sobre prompts de entrenamiento del Open ASR Leaderboard y casos duros curados. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO. La recuantizacion Q4_K de diciembre de 2026 aplica una receta especifica de CrispASR para Qwen3-ASR que preserva mayor precision en los tensores mas sensibles del LLM y del encoder de audio.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) con deteccion automatica de idioma.
- Transcripcion multilingue: validado en chino, cantonés, japones, ruso e ingles, con metricas CER para zh/yue/ja y WER para el resto.
- Manejo de audio de duracion media: la model card reporta resultados sobre una grabacion de 3 minutos en ingles.
- Ejecucion local eficiente mediante CrispASR con backend qwen3.
- Tres niveles de cuantizacion para equilibrar precision y huella de memoria.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo procesa audio de varios minutos (validado con una grabacion de 3 minutos) y detecta el idioma automaticamente, lo que simplifica la integracion en herramientas de productividad sin configuracion manual del idioma.
- Subtitulado multilingue de contenido audiovisual: con soporte validado para chino, cantonés, japones, ruso e ingles, puede generar subtitulos en pipelines de postproduccion usando la cuantizacion Q8_0 para maximizar precision.
- Asistentes de voz en dispositivos con recursos limitados: la version Q4_K de 1,61 GB cabe en equipos de gama media y permite transcripcion en tiempo casi real sin GPU dedicada.
- Analisis de llamadas de atencion al cliente: la transcripcion local con licencia Apache-2.0 evita enviar audio sensible a servicios en la nube, facilitando el cumplimiento normativo.
- Investigacion en ASR: al ser un fine-tune con GRPO sobre el Open ASR Leaderboard, sirve como punto de partida reproducible para experimentos de ajuste fino y comparacion de recetas de cuantizacion.
- Archivado y busqueda de grabaciones: la transcripcion por lotes con CrispASR permite indexar grandes volumenes de audio historico en texto buscable.
- Prototipado rapido con Ollama o llama.cpp: aunque la model card solo documenta CrispASR, el formato GGUF abre la puerta a otros runtimes compatibles con ggml para pruebas de concepto.

## Benchmarks y rendimiento

La model card reporta metricas de error sobre 42 clips (FLEURS test, primeros 4 archivos de cada uno de 10 idiomas, jfk.wav y una grabacion de 3 minutos en ingles), con CER para zh/yue/ja y WER para el resto, con idioma autodetectado:

| Metrica | F16 | Q4_K anterior | Q4_K actual |
|---|---|---|---|
| Error medio, 41 clips cortos | 0,127 | 0,354 | 0,156 |
| Grabacion de 3 minutos | 0,206 | 0,270 | 0,214 |
| Transcripciones vacias | 0 | 9 | 1 |

La validacion del conversor (heavy-cpu run 44600040132) confirma que F16 y Q8_0 coinciden byte a byte con la referencia fp32 en jfk.wav y paraformer_zh.wav, con cosine 1.000000 en todas las etapas. Las seis transcripciones (3 cuantizaciones x 2 clips) coinciden con la referencia; Q4_K en el clip chino solo altera puntuacion (CER 0 tras normalizacion) y el WER de JFK es 0 en todas las cuantizaciones. El Q4_K actual sigue fallando en ruso (0,25 frente a 0,0 del F16, con un clip vacio de cuatro). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser un modelo de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para Q4_K, 2,6 GB para Q8_0 y 4,8 GB para F16, segun el tamano de los archivos.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K; RTX 3060, RTX 4060 o superiores para Q8_0; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 4-6 GB de VRAM; tambien puede ejecutarse en CPU (la model card menciona el runner heavy-cpu de CrispASR).
- Opciones de despliegue: CrispASR con backend qwen3 (soporte oficial documentado); el formato GGUF es potencialmente compatible con otros runtimes ggml, aunque no se documenta soporte explicito.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Musci-ASR-qwen-1019-GGUF | 2.349.243.536 | no disponible | Apache-2.0 | GGUF | Fine-tune GRPO de Qwen3-ASR-1.7B, cuantizaciones F16/Q8_0/Q4_K |
| Qwen3-ASR-1.7B (base) | ~1.700.000.000 (aprox.) | no disponible | Apache-2.0 | safetensors | Modelo oficial de Qwen, sin ajuste GRPO sobre casos duros |
| Musci-research/Musci-ASR-qwen-1019 | 2.349.243.536 | no disponible | Apache-2.0 | safetensors | Modelo original en precision completa; misma arquitectura y tokenizer |

No se dispone de datos de benchmarks comparativos directos entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Es un fine-tune no oficial: no procede de Qwen y no debe presentarse como un lanzamiento oficial del equipo Qwen.
- La cuantizacion Q4_K actual sigue degradando la precision en ruso (0,25 de error frente a 0,0 del F16) y produce alguna transcripcion vacia (1 de 42 clips); para maxima precision deben usarse F16 o Q8_0.
- La version Q4_K anterior (revision b6b266e1) generaba 9 transcripciones vacias de 42; no debe usarse en produccion.
- La lista completa de idiomas soportados no esta documentada; las validaciones cubren un subconjunto (zh, yue, ja, ru, en y otros del FLEURS test).
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web es probable que herede sesgos linguisticos y acentos subrepresentados.
- Riesgo de alucinacion en audio con ruido, solapamiento de hablantes o idiomas no vistos durante el entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el fine-tune deben atribuirse correctamente segun la model card.
- El soporte de despliegue documentado se limita a CrispASR; otros runtimes GGUF no estan validados oficialmente.
- No se dispone de informacion sobre la longitud maxima de audio soportada ni sobre el contexto del decoder.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/musci-asr-qwen-1019-GGUF
- Modelo base (fine-tune): https://huggingface.co/Musci-research/Musci-ASR-qwen-1019
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- Ejecucion de validacion heavy-cpu: https://github.com/CrispStrobe/CrispASR/actions/runs/48126250586
- Revision anterior del Q4_K: revision `b6b266e1` del repositorio
