# deosaurabh/finextract-qwen25-1p5b-r16-gguf

## Resumen

Finextract-qwen25-1p5b-r16-gguf es una version cuantizada en formato GGUF de un ajuste fino (LoRA de rango 16) realizado sobre Qwen2.5-1.5B-Instruct, publicado por el usuario de Hugging Face deosaurabh. El modelo esta pensado para inferencia local con llama.cpp y Ollama, y su nombre sugiere un proposito de extraccion de informacion financiera, aunque la model card no documenta la tarea de ajuste ni el dataset utilizado.

El modelo deriva de la familia Qwen2.5-Instruct de Alibaba, de arquitectura transformer decoder-only con 1.543.714.304 parametros (aproximadamente 1,5 mil millones, en precision completa). El unico archivo publicado es la cuantizacion Q4_K_M, lo que reduce el tamano del repositorio a 1,0 GB y permite ejecutarlo en CPU o en GPUs de consumo modestas.

Es relevante porque demuestra el flujo habitual de Unsloth para ajustar modelos pequenos y convertirlos a GGUF en un unico proceso, ofreciendo un modelo descargable y desplegable en entornos sin GPU dedicada. No obstante, la ausencia de licencia declarada, de idiomas soportados y de evaluacion de benchmarks limita su uso en produccion sin verificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Qwen2.5-1.5B-Instruct declara 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M unicamente (archivo `Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); incluye Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion por ventana deslizante y RoPE, preentrenado por Alibaba y posteriormente alineado mediante instrucciones (RLHF/DPO en la version Instruct original). Sobre esa base se aplico un ajuste fino con LoRA de rango 16 (indicado por el sufijo `r16` del nombre), realizado con Unsloth, y se convirtio a GGUF con el script de exportacion de la misma herramienta. La model card indica que el entrenamiento fue "2x faster" con Unsloth, pero no detalla el dataset, el numero de tokens de ajuste, la tasa de aprendizaje ni los hiperparametros del LoRA.

No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, cuantizacion calibrada especifica) mas alla de la conversion estandar a Q4_K_M. Tampoco se indica si el ajuste fino se hizo solo con datos en ingles o multilingues, ni si se preservaron las capacidades instruct originales tras el ajuste.

## Capacidades

- Generacion de texto conversacional, heredada del formato Instruct de Qwen2.5 (el tag `conversational` aparece en el Hub).
- Razonamiento basico y seguimiento de instrucciones propio de un modelo 1.5B, segun la base Qwen2.5-1.5B-Instruct.
- Generacion de codigo y matematicas simples, segun la base (no se aportan benchmarks que lo verifiquen tras el ajuste fino).
- Formato de chat compatible con llama.cpp mediante la opcion `--jinja`, que activa las plantillas de chat del tokenizador.
- Compatibilidad con Ollama mediante el Modelfile incluido en el repositorio.
- Endpoints compatibles (`endpoints_compatible` en los tags), lo que sugiere soporte para servidores tipo OpenAI-compatible.
- Tool calling y agentes: no disponible como afirmacion verificada; el ajuste fino con nombre "finextract" sugiere extraccion estructurada, pero no se documenta.
- Multilingue: no disponible (no declarado en los metadatos).
- Modo thinking (etiquetas think): no disponible.

## Casos de uso

- Extraccion de campos estructurados de texto financiero: el nombre del modelo ("finextract") y el ajuste con LoRA apuntan a tareas de extraccion de entidades o campos; se usaria generando salidas JSON a partir de documentos, aunque no hay evaluacion que confirme la precision.
- Procesamiento local en portatiles sin GPU: al estar cuantizado en Q4_K_M y ocupar alrededor de 1,0 GB, puede ejecutarse con llama.cpp en CPU para tareas de extraccion por lotes de baja latencia.
- Prototipado rapido de pipelines de NLP: con Ollama y el Modelfile incluido, se puede levantar un servidor local en minutos para pruebas de prompts antes de migrar a un modelo mayor.
- Clasificacion y etiquetado de corta longitud: con 1,5B de parametros y una ventana de contexto estandar de la familia Qwen2.5, sirve para asignar categorias o resumir fragmentos cortos en entornos con recursos limitados.
- Enrutamiento previo en un sistema multi-modelo: se usa para filtrar o preparar entradas que luego se envian a modelos mayores, aprovechando el bajo coste de inferencia.
- Servicio embebido en aplicaciones de escritorio: llama-cli o llama-cpp con `--jinja` permite empaquetar el modelo como binario local sin dependencias de API externa.
- Experimentacion academica con Unsloth: sirve como ejemplo reproducible de ajuste LoRA r16 y exportacion a GGUF para quienes investigan el flujo completo de personalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: aproximadamente 1,0-1,2 GB de pesos, con 2-4 GB totales considerando contexto y overhead de llama.cpp.
- GPU compatibles: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien cabe holgadamente en A100, H100 y L40S, aunque estas no aprovechan su potencial por el tamano reducido del modelo.
- Cabe en CPU: si, con velocidades de decodificacion comunmente aceptables para uso interactivo en procesadores modernos, segun el formato Q4_K_M.
- Opciones de despliegue: llama.cpp (linea de comandos indicada: `llama-cli -hf deosaurabh/finextract-qwen25-1p5b-r16-gguf --jinja`), Ollama con el Modelfile incluido, y servidores compatibles con OpenAI via llama.cpp server.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finextract-qwen25-1p5b-r16-gguf | 1,54B | no disponible | no disponible | no disponible | GGUF Q4_K_M en HF |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens (segun documentacion de familia) | Benchmarks publicados por Alibaba en la model card base | Apache 2.0 (en la base; no confirmada en este repo) | Pesos originales en safetensors y GGUF comunitarios |
| Qwen2.5-3B-Instruct | ~3B | 32.768 tokens (segun familia) | Superior a 1.5B en MMLU/GSM8K segun model card | Apache 2.0 (base) | safetensors y GGUF |
| Llama-3.2-1B-Instruct | ~1,24B | 128K tokens | Benchmarks publicados por Meta | Llama 3.2 Community License | safetensors y GGUF |

La comparativa de rendimiento concreta no puede realizarse porque este repo no aporta evaluaciones propias; las referencias de contexto y licencia de terceros proceden de la documentacion de sus respectivas familias y no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Licencia no declarada en Hugging Face: sin licencia explicita no hay permiso formal para uso comercial; es necesario contactar al autor o verificar la licencia heredada de Qwen2.5-1.5B-Instruct (Apache 2.0 en la base, no confirmada aqui).
- Sin datos de evaluacion: no hay benchmarks tras el ajuste fino, por lo que se desconoce si el LoRA r16 ha degradado capacidades instruct generales o multilingues.
- Riesgo de alucinacion: inherente a modelos de 1,5B; en tareas de extraccion estructurada puede inventar campos o valores no presentes en la fuente.
- Contexto no documentado: aunque la base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, el ajuste y la plantilla de chat no se detallan, lo que puede afectar el comportamiento en ventanas largas.
- Idiomas no declarados: no se garantiza buen rendimiento en castellano ni en otros idiomas distintos del ingles, que es el idioma tipico de los datasets de ajuste comunitarios.
- Solo cuantizacion Q4_K_M: no hay versiones FP16, Q8_0 ni Q5_K_M; la precision esta fijada a una unica cuantizacion con perdida respecto al modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de redactar esta ficha: no existe evidencia de uso ni validacion por parte de la comunidad.
- Ajuste LoRA r19 sin dataset publicado: dificulta la reproducibilidad y la auditoria de posibles sesgos introducidos por los datos de entrenamiento.
- Uso en produccion: no recomendado sin evaluar personalmente la calidad en la tarea objetivo, dado que el autor no documenta resultados.

## Enlaces

- Hugging Face: https://huggingface.co/deosaurabh/finextract-qwen25-1p5b-r16-gguf
- Unsloth (herramienta usada para ajuste y conversion): https://github.com/unslothai/unsloth
- Repositorio de llama.cpp (inferencia GGUF): https://github.com/ggml-org/llama.cpp
- Qwen2.5-1.5B-Instruct (modelo base referenciado por el nombre): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
