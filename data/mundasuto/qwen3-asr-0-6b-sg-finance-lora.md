# mundasuto/Qwen3-ASR-0.6B-SG-Finance-LoRA

## Resumen

Qwen3-ASR-0.6B-SG-Finance-LoRA es un adaptador LoRA de reconocimiento automático del habla (ASR) desarrollado por el usuario mundasuto sobre el modelo base Qwen/Qwen3-ASR-0.6B-hf. Su objetivo es transcribir con precision vocabulario financiero de Singapur (SORA, CICT, MPACT, SGX, S-REIT, DPU, MAS Notice 626, FAA-N16, CPF, SRS, T-bill) en conversaciones que mezclan ingles de Singapur (Singlish) con acentos internacionales de expatriados.

El adaptador congela el codificador de audio del modelo base (model.audio_tower) para preservar la robustez ante acentos externos y entrena unicamente las capas que conectan sonido con palabras, con un peso aproximado de 39 MB y entrenamiento realizado en una sola GPU de consumo (NVIDIA RTX 3090). El resultado se presenta como ligero (menos de 2,4 GB de VRAM en inferencia) y rapido (21,1x tiempo real en version fusionada).

Es relevante porque los modelos ASR genericos y los modelos Singlish publicos degradan los terminos financieros (por ejemplo, CICT se transcribe como "c i c t") y empeoran ante acentos no singapurenses, mientras que este adaptador corrige ambos problemas manteniendo acentos britanico, indio, australiano, estadounidense y europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo ASR Qwen3 (transformer multimodal audio-texto); capas de audio congeladas |
| Parametros totales | No disponible (modelo base de 0,6B; adaptador de aproximadamente 39 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; el adaptador se distribuye en safetensors (BF16) y existe una version fusionada |
| Idiomas soportados | Ingles (ingles de Singapur/Singlish y acentos internacionales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); version fusionada BF16 disponible |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Library PEFT) sobre el modelo base Qwen3-ASR-0.6B-hf, un modelo de reconocimiento de habla que procesa audio y produce texto. La innovacion tecnica principal del adaptador es que congela el audio_tower del modelo base, de modo que las representaciones acusticas generales (y por tanto la tolerancia a acentos britanico, indio, australiano, estadounidense y europeo) no se degradan durante el ajuste fino. Solo se entrenan las capas que asocian representaciones acusticas con tokens de texto.

El entrenamiento se realizo en una NVIDIA RTX 3090 y el adaptador resultante pesa aproximadamente 39 MB. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un benchmark propio (SGFinanceASRBench) con 620 clips repartidos en tres categorias: llamadas bancarias de Singapur, notas de voz financieras de Singapur e ingles de expatriados internacionales.

## Capacidades

- Transcripcion de voz a texto (ASR) en ingles con soporte especifico de vocabulario financiero de Singapur.
- Reconocimiento de terminos y abreviaturas financieras: SORA, CICT, MPACT, SGX, S-REIT, DPU, MAS Notice 626, FAA-N16, CPF, SRS y T-bill (92,47% de acierto, 344/372 terminos).
- Manejo de Singlish y expresiones coloquiales (lah, leh, lor, kiasu) combinadas con terminologia financiera.
- Retencion de acentos internacionales (britanico, indio, australiano, estadounidense y europeo) gracias al congelado del audio_tower.
- Integracion mediante la libreria PEFT y uso con el pipeline automatic-speech-recognition.
- Soporte de lista de palabras (word list) opcional para mejorar el reconocimiento de terminos especificos.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, vision, tool calling ni agentes: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de llamadas de banca privada y gestion de patrimonios: el adaptador reconoce terminos como MPACT, DPU o CICT y expresiones Singlish sin partirlos en letras sueltas, lo que permite generar actas y registros de cumplimiento fiables a partir de grabaciones telefonicas.
- Notas de voz de mesas de operaciones: frases como "SORA swap spreads tightened 12 bps QoQ" se transcriben correctamente gracias al vocabulario financiero ajustado, lo que facilita la extraccion posterior de datos de mercado.
- Atencion al cliente de entidades financieras singapurenses: transcripcion en tiempo real (21,1x tiempo real) con menos de 2,4 GB de VRAM permite desplegar en servidores locales sin subir audio sensible a la nube.
- Cumplimiento normativo y auditoria: la transcripcion precisa de referencias como MAS Notice 626 o FAA-N16 ayuda a documentar conversaciones donde se citan normativas concretas.
- Equipos internacionales con acentos mixtos: al conservar acentos britanicos, indios, australianos, estadounidenses y europeos, es adecuado para reuniones de expatriados y clientes internacionales en Singapur.
- Procesamiento local con privacidad: la ejecucion local en una sola GPU de consumo evita el envio de audio confidencial a servicios en la nube, requisito habitual en el sector financiero.
- Generacion de subtitulos y transcripciones para formacion interna: permite transcribir contenido de educacion financiera con terminologia local sin revision manual intensiva.

## Benchmarks y rendimiento

| Categoria (620 clips) | Resultado del modelo | Comparativas mencionadas |
|---|---|---|
| Llamadas bancarias de Singapur (Slice A) | 15,36% de error (el mejor de los tres) | Supera a OpenAI Whisper-Large-v3-Turbo, mjwong/whisper-large-v3-turbo-singlish y Qwen3-ASR-0.6B base |
| Notas de voz financieras de Singapur (Slice B) | 7,94% de error | Supera a los mismos modelos |
| Ingles de expatriados internacionales (Slice C) | 11,03% de error | Supera a los mismos modelos |
| Terminos financieros de Singapur | 92,47% (344/372) | - |

No se han publicado resultados detallados por modelo para MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible; al ser un modelo ASR, esos benchmarks no aplican. Los datos de la tabla provienen del benchmark propio SGFinanceASRBench del autor.

## Requisitos de hardware

- VRAM estimada: menos de 2,4 GB en inferencia segun la model card (adaptador de aproximadamente 39 MB sobre modelo base de 0,6B).
- GPU recomendadas: cualquier GPU con al menos 2,4 GB de VRAM; el entrenamiento se realizo en una NVIDIA RTX 3090.
- GPU de consumo: cabe en tarjetas de gama media y alta (RTX 30/40 series, entre otras) gracias a su bajo consumo de memoria.
- Opciones de despliegue: PEFT con el pipeline automatic-speech-recognition de Hugging Face; la version fusionada BF16 en safetensors puede desplegarse con frameworks estandar de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Rendimiento: 21,1x tiempo real en la version fusionada; transcribe 1 minuto de audio en menos de 3 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Rendimiento (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-SG-Finance-LoRA | Base 0,6B + LoRA 39 MB | ASR financiero Singapur, acentos mixtos | Mejor en las 3 categorias del benchmark (15,36%, 7,94%, 11,03% de error) | Apache 2.0 | Hugging Face (adaptador y version fusionada) |
| OpenAI Whisper-Large-v3-Turbo | 0,8B | ASR general multilingue | Peor en las 3 categorias del benchmark del autor | No disponible en la informacion | No disponible en la informacion |
| mjwong/whisper-large-v3-turbo-singlish | No disponible | ASR Singlish | Peor en las 3 categorias; rompe terminos financieros (CICT a "c i c t") | No disponible en la informacion | Hugging Face |
| Qwen3-ASR-0.6B (base) | 0,6B | ASR general | Peor en el benchmark; con word list empeora terminos como SORA ("mpec dp") | Apache 2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- El modelo esta ajustado unicamente para ingles (incluido Singlish); no se documenta soporte de otros idiomas.
- Los datos de rendimiento proceden del benchmark propio del autor (620 clips, con parte de datos sinteticos en el Slice B), por lo que deben interpretarse con cautela.
- No se documenta el riesgo de alucinacion del modelo base Qwen3-ASR, que puede existir en transcripciones de audio ruidoso o fuera de dominio.
- No se especifican sesgos conocidos; al ser un modelo de ASR en ingles de Singapur, puede presentar sesgos propios del dominio financiero y del acento de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ASR-0.6B-hf.
- No se documentan longitudes maximas de audio, requisitos de muestreo ni comportamiento con audio de mala calidad.
- Es un modelo exclusivamente de transcripcion; no genera respuestas ni ejecuta tareas de razonamiento.
- El repositorio tiene un bajo numero de descargas (82) y una fecha de creacion reciente (28 de diciembre de 2026), por lo que no existe validacion independiente publicada.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/mundasuto/Qwen3-ASR-0.6B-SG-Finance-LoRA
- Modelo fusionado BF16: https://huggingface.co/mundasuto/Qwen3-ASR-0.6B-SG-Finance-LoRA-merged
- Coleccion en Hugging Face: https://huggingface.co/collections/mundasuto/singapore-financial-speech-asr-6b31d91afcb7fc2addec7e7c
- Repositorio del benchmark: https://github.com/scholarstree/sg-finance-asr-bench
- Repositorio hermano: https://github.com/scholarstree/sg-wealth-bench
- Articulo de blog: https://iampt.xyz/blog/sg-finance-asr-bench
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
