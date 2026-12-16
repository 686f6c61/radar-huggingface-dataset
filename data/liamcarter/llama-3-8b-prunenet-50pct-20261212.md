# LiamCarter/Llama-3-8B-PruneNet-50pct-20261212

## Resumen

Llama 3 8B · PruneNet · 50% pruning baseline es un checkpoint derivado de `meta-llama/Meta-Llama-3-8B` publicado por el usuario LiamCarter el 16 de diciembre de 2026. Se trata de un ejercicio de poda estructurada (structured pruning) con la herramienta PruneNet, configurada con una tasa nominal del 50%, ejecutado el 12 de diciembre de 2026 en unos 1373 segundos (aproximadamente 23 minutos). El resultado es un checkpoint en formato Transformers con safetensors fragmentados, sin ningun proceso de reparacion posterior a la poda.

El modelo conserva la arquitectura transformer decoder-only de Llama 3 8B y la licencia original Llama 3, pero el recuento de parametros en los metadatos del Hub es de 5.211.688.960, frente a los aproximadamente 8.030 millones del modelo base. Es decir, la reduccion efectiva de parametros es de en torno al 35%, no el 50% nominal, algo que la propia model card advierte: la tasa solicitada por el metodo puede diferir de la fraccion real de parametros eliminados.

Su relevancia es limitada y de caracter experimental: no hay pipeline declarado, no se han publicado idiomas soportados, no hay benchmarks ni resultados de evaluacion, y las descargas y likes son cero. Debe tratarse como una linea base de investigacion sobre poda, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), poda estructurada con PruneNet |
| Parametros totales | 5.211.688.960 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 8B soporta 8192 tokens) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors fragmentados (checkpoint Transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B`, un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, y le aplica una poda estructurada mediante PruneNet con una tasa nominal del 50%. La poda se ejecuto entre las 20:01:06 y las 20:23:59 (hora de Pekin, UTC+08:00) del 12 de diciembre de 2026, con una duracion registrada de 1373 segundos. El checkpoint resultante se guarda como checkpoint de Transformers con safetensors fragmentados, y el repositorio ocupa 10,4 GB.

No se ha realizado ningun ajuste fino ni reparacion tras la poda: la model card indica explicitamente que se trata de la linea base original de poda sin post-pruning repair. Tampoco se documentan datos de entrenamiento adicionales, proceso de RLHF/DPO ni innovaciones tecnicas mas alla del propio metodo de poda. La revision del modelo base y las marcas temporales del proceso de poda quedan registradas en el archivo `provenance.json` del repositorio.

## Capacidades

- Generacion de texto autoregresiva, heredada de la arquitectura Llama 3 8B, aunque degradada por la poda sin reparacion posterior.
- Razonamiento, codigo y matematicas: capacidades esperables del modelo base, pero sin evaluacion publicada que las cuantifique tras la poda.
- Soporte de tool calling / function calling: no disponible de forma verificada; el modelo base Llama 3 8B no fue entrenado especificamente para ello y no hay evidencia de que la poda lo preserve.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre poda estructurada: usar este checkpoint como linea base para comparar metodos de poda, tasas efectivas de reduccion de parametros y degradacion de calidad frente al modelo original.
- Experimentos de recuperacion post-poda: servir de punto de partida para tecnicas de reparacion (destilacion, ajuste fino ligero, recuperacion de conocimiento) y medir la ganancia respecto a la linea base sin reparar.
- Estudio de la relacion entre tasa nominal y tasa efectiva: el desajuste entre el 50% solicitado y el ~35% real de parametros eliminados lo convierte en un caso de analisis metodologico.
- Evaluacion de la degradacion por capas: analizar que componentes (atencion, MLP) sufren mas con la poda estructurada en un modelo de 8B.
- Pruebas de carga y despliegue en entornos de investigacion: validar pipelines de carga con `AutoModelForCausalLM.from_pretrained` y safetensors fragmentados antes de aplicar tecnicas similares a modelos mayores.
- Docencia y reproduccion de experimentos: ejemplo reproducible de un flujo completo de poda con registro de tiempos y procedencia (`provenance.json`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 10,4 GB solo de pesos (coincide con el tamano del repositorio), mas overhead de activaciones y KV cache; aproximadamente 12-14 GB en la practica.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 5,2 GB de pesos, unos 7-8 GB en total.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 2,6 GB de pesos, unos 4-5 GB en total (requiere convertir los safetensors a GGUF o AWQ/GPTQ, ya que el repo solo distribuye safetensors).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para inferencia en precision completa con lotes grandes; una RTX 4090 (24 GB) es suficiente para fp16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), vLLM y TGI para safetensors; llama.cpp u Ollama tras convertir a GGUF. No hay versiones GGUF publicadas en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3 8B · PruneNet 50% (este) | 5,21 B | no disponible | no disponible | llama3 | Hub, safetensors |
| meta-llama/Meta-Llama-3-8B | ~8,03 B | 8192 tokens | benchmarks publicados por Meta | llama3 | Hub, safetensors |
| Llama 3.1 8B | ~8,03 B | 128000 tokens | benchmarks publicados por Meta | llama3.1 | Hub, safetensors |
| Mistral 7B v0.3 | ~7,24 B | 32768 tokens | benchmarks publicados por Mistral | Apache 2.0 | Hub, safetensors/GGUF |

La comparativa es aproximada: este checkpoint no publica evaluaciones, por lo que no puede afirmarse que su calidad sea equivalente a la de un modelo denso de ~5 B entrenado desde cero. La ventaja frente al Llama 3 8B original es el menor numero de parametros y de VRAM; la desventaja es la ausencia de datos de calidad y de versiones cuantizadas listas para usar.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks, ni idiomas declarados, ni pipeline; no es posible estimar la degradacion real causada por la poda.
- Poda sin reparacion: la model card confirma que no hubo post-pruning repair, lo que tipicamente produce perdida de calidad en razonamiento, codigo y conocimiento factual.
- Desajuste entre tasa nominal y efectiva: el 50% solicitado corresponde a unos 5,21 B de parametros frente a ~8,03 B del base, es decir, alrededor del 35% de reduccion real.
- Riesgo de alucinacion: sin datos de evaluacion, el riesgo es desconocido y presumiblemente mayor que en el modelo base.
- Licencia: hereda la Llama 3 Community License, con sus restricciones de uso comercial, politica de uso aceptable y requisitos de atribucion; el repositorio incluye `LICENSE`, `Notice` y `USE_POLICY.md`.
- Contexto e idiomas no verificados: no hay confirmacion de que la ventana de 8192 tokens del base se mantenga funcional tras la poda.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad ni mantenimiento.
- No apto para produccion: se recomienda tratarlo exclusivamente como artefacto de investigacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-PruneNet-50pct-20261212
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Procedencia del proceso de poda: https://huggingface.co/LiamCarter/Llama-3-8B-PruneNet-50pct-20261212/blob/main/provenance.json
- Licencia: https://huggingface.co/LiamCarter/Llama-3-8B-PruneNet-50pct-20261212/blob/main/LICENSE
- Aviso legal: https://huggingface.co/LiamCarter/Llama-3-8B-PruneNet-50pct-20261212/blob/main/Notice
- Politica de uso aceptable: https://huggingface.co/LiamCarter/Llama-3-8B-PruneNet-50pct-20261212/blob/main/USE_POLICY.md
