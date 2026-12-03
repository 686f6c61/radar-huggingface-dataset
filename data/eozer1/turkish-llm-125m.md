# eozer1/turkish-llm-125m

## Resumen

Turkish LLM 125M es un modelo de lenguaje causal de 125 millones de parametros entrenado desde cero por el autor independiente eozer1 sobre 2.500 millones de tokens en turco (subconjunto `tur_Latn`) del dataset FineWeb-2. Se trata de un modelo base, no afinado por instrucciones, pensado para continuar texto en turco a partir de un prefijo dado. Su interes radica en ser un punto de partida ligero y reproducible para experimentacion en turco, con un coste de entrenamiento e inferencia muy bajo.

La arquitectura es la de GPT-2 estandar (transformer causal decoder-only), de modo que los pesos cargan directamente con la implementacion `GPT2LMHeadModel` de Transformers sin codigo personalizado. Incorpora un tokenizador BPE byte-level que preserva mayusculas y minusculas, con una ventana de contexto de 1.024 tokens, lo que limita su uso a pasajes cortos.

Es relevante ahora como ejemplo de modelo pequeno y abierto para idiomas de recursos medios como el turco, util para prototipado rapido, estudios de escalado y como base para fine-tuning posterior. No obstante, su tamano y su naturaleza de modelo base implican capacidades limitadas: no sigue instrucciones, no soporta tool calling y tiende a derivar, repetir o inventar contenido si se le da rienda suelta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (GPT-2) |
| Parametros totales | 124.475.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: un transformer decoder-only con atencion causal completa, sin mecanismos de atencion lineal, SSM ni mezcla de expertos. El tokenizador es un BPE byte-level que distingue mayusculas y minusculas, entrenado presumiblemente sobre el mismo corpus turco. La ventana de contexto es de 1.024 tokens.

El entrenamiento se realizo desde cero sobre 2.500 millones de tokens en turco del subconjunto `tur_Latn` de FineWeb-2, un corpus web filtrado y deduplicado. La perdida de validacion final reportada es de 4,4713. No se menciona en la informacion disponible el uso de RLHF, DPO ni ninguna fase de alineacion; tampoco se detallan hiperparametros, numero de GPUs ni duracion del entrenamiento. El codigo de entrenamiento esta publicado en el repositorio de GitHub del autor.

## Capacidades

- Generacion de texto en turco por continuacion de un prefijo (modelo base, sin instrucciones).
- Razonamiento y conocimiento factual limitados por el tamano (125M) y por la ausencia de afinado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo turco; no se reporta transferencia a otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Tokenizador sensible a mayusculas, adecuado para texto turco con ortografia estandar.

## Casos de uso

- Prototipado de generacion de texto en turco: sirve para validar pipelines de inferencia y tokenizacion en turco con un coste minimo antes de pasar a modelos mayores.
- Fine-tuning para tareas especificas en turco: al ser un modelo base pequeno, es una base razonable para ajuste supervisado en clasificacion, resumen o generacion acotada con datos propios.
- Estudio de escalado y ablaciones: su tamano y su receta de entrenamiento publicada permiten reproducir experimentos academicos sobre corpus turcos.
- Generacion de texto asistida en entornos con recursos muy limitados: puede ejecutarse en CPU o en GPUs de gama baja, lo que facilita demos locales sin infraestructura.
- Completado de texto en aplicaciones editoriales o de escritura asistida en turco, siempre con revision humana por el riesgo de deriva y repeticion.
- Investigacion sobre sesgos y calidad de corpus web en turco: util para analizar que tipo de contenido aprende un modelo entrenado exclusivamente con FineWeb-2.
- Base para experimentos de destilacion o comparacion con modelos GPT-2 multilingues en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final de 4,4713 sobre el corpus de entrenamiento/validacion, que no es directamente comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos; en fp16 alrededor de 0,25 GB. Con overhead de activaciones y cache KV para 1.024 tokens, el consumo total es inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en GPUs de portatil y en CPU.
- Cabe holgadamente en GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: Transformers (carga estandar de GPT-2), Text Generation Inference (el repo incluye la etiqueta `text-generation-inference`), llama.cpp/Ollama si se convierte a GGUF (no se proporcionan pesos GGUF oficiales), y despliegue via endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera una latencia muy baja en GPU y aceptable en CPU para generaciones cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turkish LLM 125M (eozer1) | 124,5M | 1.024 | turco | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1.024 | ingles principalmente | MIT | Hugging Face |
| Modelos turcos de mayor tamano (p. ej. familia Trendyol o Cosmos) | no disponible en esta ficha | no disponible | turco | no disponible | Hugging Face |

La comparacion con alternativas turcas especificas no puede completarse con rigor porque la informacion proporcionada no incluye sus especificaciones; se indica como no disponible. Frente a GPT-2 small, la diferencia principal es el corpus de entrenamiento (turco frente a ingles) y la licencia, que en este caso no esta declarada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones coherentes de forma fiable.
- Riesgo alto de alucinacion, deriva tematica y repeticion, tal como advierte el propio autor.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos o dialogos extensos.
- Entrenado exclusivamente en turco; no se garantiza ningun rendimiento en otros idiomas.
- Sesgos potenciales heredados de FineWeb-2 (contenido web sin curacion especifica por sesgo).
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar la licencia del dataset de origen antes de usarlo en produccion.
- Perdida de validacion de 4,4713, relativamente alta, coherente con un modelo pequeno y un corpus web; la calidad del texto generado sera limitada.
- Sin datos de benchmarks publicados, por lo que no se puede evaluar su calidad frente a alternativas de forma objetiva.
- Repositorio con cero descargas y cero likes en el momento de la consulta: ecosistema minimo, sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eozer1/turkish-llm-125m
- Codigo de entrenamiento: https://github.com/emre9690/turkish-llm-125m
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
