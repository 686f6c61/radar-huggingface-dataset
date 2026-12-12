# mradermacher/MasryGPT-Chat-1.5B-i1-GGUF

## Resumen

MasryGPT-Chat-1.5B-i1-GGUF es la version cuantizada en formato GGUF del modelo MasryGPT-Chat-1.5B, un modelo conversacional afinado por Islam-ALnashar sobre una base Qwen2.5 de 1.5B parametros, especializado en dialecto arabe egipcio (masry). El trabajo de cuantizacion lo firma mradermacher, un conocido mantenedor de cuantizaciones GGUF en Hugging Face, que genera versiones con y sin imatrix para facilitar la ejecucion local en hardware modesto.

El modelo resuelve un problema concreto: la mayoria de los LLM arabes estan entrenados en arabe estandar moderno (MSA) y rinden deficientemente en dialectos coloquiales. MasryGPT-Chat se ha ajustado mediante QLoRA y SFT (con Unsloth) para mantener conversaciones naturales en egipcio coloquial, con capacidad de respuesta tambien en ingles.

Con 1.543.714.304 parametros, una licencia Apache 2.0 y cuantizaciones que van desde 0.5 GB (IQ1_S) hasta 1.4 GB (Q6_K), es un candidato realista para despliegue en CPU, movil o GPUs de consumo, y para aplicaciones de chat orientadas al mercado egipcio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2/Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | arabe (incluido dialecto egipcio), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen2.5, un transformer decoder-only causal con atencion de tipo grouped-query y normalizacion RMSNorm, del que se conoce el tamano (1.5B) pero no los detalles de configuracion (numero de capas, cabezas, dimension oculta) en la informacion disponible. El ajuste se realizo mediante QLoRA y PEFT/LoRA sobre la base, con SFT utilizando Unsloth, segun las etiquetas de la model card.

No se especifican en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset dialectal ni si hubo fases de RLHF o DPO. La model card del repositorio cuantizado es la de mradermacher, centrada en el proceso de cuantizacion, y no reproduce la ficha tecnica del autor original. La cuantizacion i1 emplea ficheros imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precision, lo que es especialmente relevante en modelos pequenos donde el dano por cuantizacion es proporcionalmente mayor.

## Capacidades

- Generacion de texto conversacional en dialecto arabe egipcio (masry) y en arabe estandar.
- Respuesta en ingles, aunque el foco principal es el arabe dialectal.
- Chat multi-turno con formato de instrucciones (instruction-tuned mediante SFT).
- Generacion de texto general y respuesta a preguntas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Atencion al cliente para el mercado egipcio: el modelo puede gestionar conversaciones en dialecto coloquial, lo que reduce la friccion frente a asistentes que solo responden en arabe estandar. Su tamano permite desplegarlo en servidores modestos con alta concurrencia.
- Chatbots de mensajeria en movil o dispositivos embebidos: con cuantizaciones de 0.7-1.1 GB (IQ2_M a Q4_K_M) cabe en telefonos de gama media y en placas tipo Raspberry Pi con llama.cpp, habilitando asistentes offline.
- Moderacion y clasificacion de contenido en dialecto: puede usarse para etiquetar o reformular mensajes de usuarios escritos en egipcio coloquial, tarea en la que los modelos entrenados solo en MSA fallan con frecuencia.
- Prototipado rapido de productos conversacionales: al ser Apache 2.0 y pesar poco, sirve como baseline dialectal antes de invertir en modelos mayores o en ajuste propio.
- Traduccion informal egipcio-ingles: util para subtitulado o localizacion de contenido generado por usuarios en redes sociales.
- Educacion y divulgacion: asistente de practica de conversacion en dialecto egipcio para estudiantes de arabe que necesitan exponerse al registro coloquial real.
- Investigacion en NLP dialectal: base ligera para experimentos de evaluacion, comparacion de tecnicas de cuantizacion o fine-tuning adicional sobre dialectos arabes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye metricas de calidad (MMLU, benchmarks arabes como ArabicMMLU u otros), ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6-0.8 GB con IQ2/IQ3, 1.0-1.2 GB con Q4_K_M (recomendada), 1.4 GB con Q6_K. Hay que sumar el espacio de la cache KV segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 lo ejecutan sin problema, aunque en estas ultimas el modelo estara infrautilizado.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles con GGUF. Para el modelo base en safetensors, transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, en CPU moderna se esperan velocidades de decodificacion del orden de decenas de tokens por segundo con Q4_K_M, y mucho mayores en GPU, pero no hay mediciones publicadas que confirmar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Formato |
|---|---|---|---|---|---|
| MasryGPT-Chat-1.5B (i1-GGUF) | 1.54B | no disponible | arabe egipcio, ingles | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct | 1.54B | 32.768 tokens (modelo base Qwen2.5) | multilingue, arabe estandar | Apache 2.0 | safetensors, GGUF |
| Modelos arabes de 1-3B (p. ej. variantes de Fanar o Jais) | 1-3B | variable | arabe estandar | variable | variable |

La comparativa se limita a categorias generales porque no hay datos publicados de rendimiento de MasryGPT-Chat que permitan una comparacion cuantitativa fiable. Frente a Qwen2.5-1.5B-Instruct, la diferencia clave es la especializacion dialectal, no el tamano ni la licencia.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 1.5B, la tasa de afirmaciones incorrectas es elevada, especialmente en preguntas factuales o de conocimiento actualizado.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento dialectal puede heredar sesgos de los datos de conversacion recopilados.
- Cobertura idiomatica: el foco es el dialecto egipcio; el rendimiento en otros dialectos arabes (golfo, magrebi, levantino) o en MSA formal probablemente sea inferior y no esta medido.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; conviene verificar la configuracion del modelo base antes de disenar flujos con documentos largos.
- Cuantizacion: las variantes IQ1 e IQ2 degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior. La cuantizacion tambien puede afectar de forma desproporcionada a un modelo pequeno especializado.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original y de los datos de entrenamiento, no documentadas en la informacion disponible.
- Produccion: no hay benchmarks ni evaluaciones publicadas; cualquier despliegue deberia acompanarse de una evaluacion propia en el dominio objetivo.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/mradermacher/MasryGPT-Chat-1.5B-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/MasryGPT-Chat-1.5B-GGUF
- Modelo base: https://huggingface.co/Islam-ALnashar/MasryGPT-Chat-1.5B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#MasryGPT-Chat-1.5B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub de mradermacher: https://github.com/mradermacher
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
