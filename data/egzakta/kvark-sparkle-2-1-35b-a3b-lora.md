# Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA

## Resumen

Kvark-Sparkle-2.1-35B-A3B-LoRA es un adaptador LoRA de PEFT publicado por Egzakta que se aplica sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text). El adaptador no es un modelo completo: modifica únicamente 106 proyecciones de atención en BF16 (las `self_attn.{q,k,v,o}_proj` de las 10 capas de atención completa y las `linear_attn.{in_proj_qkv,in_proj_z,out_proj}` de las capas 10 a 39), dejando intactos los 64.255 tensores restantes, incluidos los expertos en FP8, las capas de visión, las capas GDN tempranas (0 a 9), los embeddings y la cabeza draft `mtp.*`.

El objetivo declarado del adaptador es el razonamiento eficiente: según la model card, mantiene una precisión del 78,6 % frente al 78,4 % del base en 1.632 problemas, reduciendo el consumo de tokens de razonamiento un 32 % de media (-42 % en la mediana por problema), con una aceleración de 2,01x en Pi y 1,40x en OpenCode, y una reducción de coste en OpenRouter del 36 % y 39 % respectivamente. Está pensado para agentes de código y tareas de razonamiento de varios pasos.

El adaptador tiene 31.391.744 parámetros (unos 31,4 M) y un tamaño de repositorio de 0,2 GB, lo que lo hace muy ligero en comparación con los pesos completos del modelo base. Se distribuye en tres formatos: safetensors PEFT (r=32, alpha=64), GGUF LoRA en BF16 (con fusión `attn_qkv_gate`) y un script `merge_local.py` para fusionarlo localmente sobre checkpoints BF16 o FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE multimodal Qwen4-35B-A3B (atención completa + linear attention + capas GDN + cabeza MTP) |
| Parametros totales | 31.391.744 (adaptador); modelo base no disponible en la informacion proporcionada |
| Parametros activos | no disponible (el base es MoE A3B, pero el dato de activos no se detalla) |
| Longitud de contexto | 131.072 tokens (configuracion de ejemplo en vLLM); 65.536 en el ejemplo de llama.cpp |
| Tipos de cuantizacion | BF16 y FP8 en el base; GGUF LoRA en BF16; cuantizaciones GGUF del base (Q4_K_M citado como ejemplo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA), GGUF (LoRA BF16), script Python de fusión |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE multimodal con una arquitectura híbrida que combina capas de atención completa, capas de linear attention y capas GDN (probablemente un mecanismo de atención lineal tipo Gated Delta Net) en las capas 0 a 9, además de una cabeza de decodificación especulativa MTP (multi-token prediction). El LoRA tiene rango 32 y alpha 64, y actualiza solo las proyecciones de atención en BF16, lo que permite aplicarlo tanto sobre el checkpoint BF16 como sobre el FP8 sin recuantizar, ya que esas 106 proyecciones permanecen en BF16 dentro del modelo FP8.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos ni si hubo RLHF o DPO. La model card solo indica que el adaptador está orientado a "efficient-reasoning" y "coding-agents", y que soporta niveles de `reasoning_effort` (`off`, `low`, `high`, `xhigh`). La innovación técnica destacable es la reducción del consumo de tokens de razonamiento manteniendo la precisión, junto con la compatibilidad con decodificación especulativa MTP (3 tokens especulativos) y la fusión de `linear_attn.in_proj_qkv` e `in_proj_z` en `attn_qkv_gate` para GGUF.

## Capacidades

- Generación de texto y razonamiento de varios pasos con modo de razonamiento configurable (`reasoning_effort`: off, low, high, xhigh).
- Razonamiento eficiente: reduce tokens de pensamiento manteniendo precisión según la model card.
- Capacidades de agente de código (coding-agents), con integración probada en OpenCode y Pi.
- Soporte de tool calling / function calling (parsers `qwen4` en vLLM, `--jinja` en llama.cpp).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, capas de visión del base intactas).
- Decodificación especulativa mediante la cabeza MTP del base (hasta 3 tokens especulativos).
- Multilingüe limitado al inglés según el campo `language`.

## Casos de uso

- Agentes de código autónomos: el adaptador está diseñado para entornos como OpenCode, donde la model card reporta 8/8 tareas completadas frente a 5/8 del base y un 40 % menos de coste en OpenRouter; se usaría sirviendo el modelo fusionado con vLLM o llama.cpp y configurando `reasoning_effort: high` con temperatura 0.6.
- Razonamiento matemático y lógico con presupuesto de tokens ajustado: la reducción del 32 % en tokens de razonamiento permite resolver problemas tipo "cuántos primos hay entre 100 y 150" con menor latencia y coste, manteniendo precisión cercana al base.
- Automatización de pipelines de CI/CD con tool calling: al soportar function calling y decodificación especulativa MTP, puede integrarse en flujos que invocan herramientas externas (tests, linters, despliegues) con menor overhead por llamada.
- Asistentes multimodales de documentación técnica: al conservar las capas de visión del base, puede procesar capturas de pantalla o diagramas y responder preguntas sobre ellos, con el ahorro de tokens del adaptador.
- Despliegue en infraestructura con presupuesto limitado: el adaptador de 87 MB (safetensors) o 60 MB (GGUF) permite actualizar un checkpoint Qwen4 existente sin descargar pesos completos, reduciendo coste de almacenamiento y transferencia.
- Evaluación comparativa de estrategias de razonamiento: los distintos niveles de `reasoning_effort` permiten medir el equilibrio precisión/latencia en tareas concretas antes de fijar una configuración de producción.
- Servicio de chat de larga duración: con contexto de hasta 131.072 tokens y KV cache en FP8, puede mantener conversaciones multi-turno extensas con historial amplio.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, que comparan el adaptador con el base Qwen4-35B-A3B:

| Metrica | Kvark-Sparkle-2.1 | Qwen4-35B-A3B |
|---|---|---|
| Precisión en 1.632 problemas | 78,6 % | 78,4 % |
| Tokens de razonamiento (media) | -32 % | referencia |
| Tokens de razonamiento (mediana por problema) | -42 % | referencia |
| Velocidad en Pi (8 apps) | 2,01x | referencia |
| Coste OpenRouter en Pi | -36 % | referencia |
| Velocidad en OpenCode (3 repos Python) | 1,40x | referencia |
| Coste OpenRouter en OpenCode | -39 % | referencia |
| Tareas completadas en OpenCode (8 apps) | 8/8 | 5/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 87 MB (safetensors) o 60 MB (GGUF), por lo que no añade requisitos de VRAM significativos; el coste real lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para el base: no disponible en la información proporcionada; al ser un MoE de 35B con expertos en FP8, requiere GPUs de datacenter para servirlo cómodamente.
- GPU recomendadas: no se especifican en la model card; por el tamaño del base se esperan A100, H100 o similares para despliegue en producción.
- Cabe en consumer GPU: no disponible; el base de 35B difícilmente cabe en GPUs de consumo sin cuantización agresiva, y no se aportan datos al respecto.
- Opciones de despliegue: vLLM (`--enable-lora`, `--max-lora-rank 32`, `--reasoning-parser qwen4`, `--speculative-config mtp`), llama.cpp / llama-server (`--lora`, `--spec-type draft-mtp`), Transformers + PEFT, y fusión local con `merge_local.py` para servir sin overhead de LoRA.
- Latencia y throughput: la model card reporta aceleraciones de 2,01x en Pi y 1,40x en OpenCode frente al base, pero no se ofrecen cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.1-35B-A3B-LoRA | 31,4 M (adaptador sobre base 35B-A3B) | 131.072 (config. vLLM) | Razonamiento eficiente, agentes de código | apache-2.0 | Hugging Face (adaptador, FP8 pre-fusionado, GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (no confirmado en detalle) | no disponible | Modelo generalista multimodal MoE | no disponible | Hugging Face |
| Kvark-Sparkle-2.1-35B-A3B (pre-fusionado) | 35B-A3B (base) | no disponible | Razonamiento eficiente pre-fusionado | apache-2.0 | Hugging Face |
| Kvark-Sparkle-2.1-35B-A3B-FP8 | 35B-A3B (base) | no disponible | Razonamiento eficiente en FP8 | apache-2.0 | Hugging Face |

No se dispone de información sobre otros adaptadores LoRA comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica proyecciones de atención; no altera los expertos FP8, las capas de visión, las capas GDN tempranas, los embeddings ni la cabeza MTP, por lo que su efecto se limita a esas 106 proyecciones.
- Idiomas soportados: únicamente inglés según el campo `language`; no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un adaptador de razonamiento, el riesgo de alucinación hereda el del modelo base.
- La licencia apache-2.0 se aplica al adaptador, pero el uso comercial depende también de la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la información disponible.
- El adaptador no incluye la cabeza MTP: el rendimiento de decodificación especulativa depende de la revisión del checkpoint base descargado (se recomienda la revisión del 8 de diciembre de Qwen para la cabeza MTP=3).
- Los benchmarks reportados provienen de la propia model card del autor y no han sido verificados de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Para GGUF, el adaptador solo funciona sobre cuantizaciones `qwen4exp` y requiere la fusión `attn_qkv_gate` específica.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Pesos BF16 pre-fusionados: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Pesos FP8 pre-fusionados: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8
- Cuantizaciones GGUF pre-fusionadas: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF
