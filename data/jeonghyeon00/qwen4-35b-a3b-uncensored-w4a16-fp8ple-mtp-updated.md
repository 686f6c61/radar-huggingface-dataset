# jeonghyeon00/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE-MTP-Updated

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE-MTP-Updated es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B, publicado por el usuario jeonghyeon00 sobre el checkpoint "uncensored" (abliterated) de OpenUncensored. El modelo parte de la arquitectura MoE multimodal de Qwen (etiqueta `qwen4_moe`, pipeline image-text-to-text) y combina pesos de expertos enrutados en INT4 simetrico con atencion, normas, expertos compartidos y vision en BF16, mas una capa PLE en FP8. Incorpora ademas la cabeza de prediccion multi-token (MTP) oficial actualizada el 2026-12-07.

El interes de esta ficha es doble. Por un lado, demuestra una receta de cuantizacion W4A16 via `compressed-tensors` (`pack-quantized`) que reduce el modelo a unos 45,7 GB en disco y permite servirlo en vLLM con aproximadamente 31-32 GiB de VRAM usando cache KV en FP8 y PLE descargado a disco. Por otro, integra decodificacion especulativa MTP con tres tokens, alcanzando 238,88 tok/s de decodificacion media en las pruebas del autor.

Se trata de un modelo derivado con ediciones de "uncensoring" (abliteration) y actualizacion de la cabeza MTP, no de un modelo oficial de Qwen. Segun safetensors, el checkpoint contiene 56.823.261.843 parametros totales, aunque la nomenclatura del modelo indica 35B con 3B activos, lo que sugiere un MoE con un subconjunto de parametros activos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_moe`), con atencion hibrida (self_attn y linear_attn) y cabeza MTP |
| Parametros totales | 56.823.261.843 (dato real de safetensors); nomenclatura del modelo: 35B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 262.144 tokens (256K, configurado en vLLM) |
| Tipos de cuantizacion | W4A16 INT4 simetrico grupo 32 (MSE) en expertos enrutados; BF16 en atencion, normas, expertos compartidos y vision; FP8 en PLE; formato `compressed-tensors` `pack-quantized` |
| Idiomas soportados | en, ko, zh (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model-w4a16-*.safetensors`, en shards), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal que combina capas de atencion estandar (`self_attn`) con capas de atencion lineal (`linear_attn`), lo que sugiere una arquitectura hibrida orientada a eficiencia en contextos largos. Incluye expertos compartidos (`shared_expert`) y una capa de prediccion multi-token (MTP) usada para decodificacion especulativa. La parte de vision permite entrada image-text-to-text.

El checkpoint aqui descrito no ha sido reentrenado: es una cuantizacion y ensamblaje. Segun la model card, 52 tensores BF16 editados por OpenUncensored (proyecciones `o_proj`, `linear_attn.out_proj` y `shared_expert.down_proj` en capas 8-33) se copiaron byte a byte; los expertos enrutados `down_proj` de esas capas (26 x 256 expertos) se recuantizaron desde BF16 usando la rutina MSE de Tech2wild. La cabeza MTP se sustituyo por la oficial de `Qwen/Qwen4-35B-A3B-FP8` (commit `aeea6b31`): 29 tensores BF16 copiados identicamente y 768 tensores de expertos MTP dequantizados de FP8 y recuantizados a INT4 g32, con RMSE relativo de 0,0946 frente al FP8 dequantizado. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni proceso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con entrada de imagenes.
- Razonamiento en modo "thinking" (soportado por el parser `qwen4` de vLLM; etiquetas think).
- Tool calling / function calling nativo (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Capacidades de agente y razonamiento multi-paso, con decodificacion especulativa MTP de 3 tokens.
- Multilingue en ingles, coreano y chino.
- Vision: verificacion de smoke test con imagen PNG (deteccion de color "red").
- Generacion de codigo (medido en benchmarks de velocidad del autor, no de calidad).
- Aritmetica basica verificada en coreano (17 + 25 = 42).

## Casos de uso

- Servicio de inferencia de alto throughput: con 238,88 tok/s de decodificacion media y 64,1% de aceptacion MTP, es adecuado para APIs de generacion de texto donde el coste por token importa, desplegado con vLLM y cache KV en FP8.
- Asistentes multimodales con contexto largo: la ventana de 262.144 tokens permite procesar documentos extensos o conversaciones con imagenes intercaladas en una sola pasada.
- Investigacion sobre abliteration y seguridad: sirve como referencia para estudiar el efecto de ediciones "uncensored" sobre un MoE cuantizado, comparando con el modelo base oficial.
- Prototipado en GPU consumer o de gama alta: con ~31-32 GiB de VRAM y PLE descargado a disco, cabe en una RTX 4090 de 24 GiB solo con recortes adicionales; en A100 40 GiB o H100 80 GiB funciona con margen para coexistir con otros procesos (el autor lo prueba junto a ComfyUI en 80 GiB).
- Pipelines de agentes con tool calling: el parser `qwen4` y `--enable-auto-tool-choice` permiten integrarlo en flujos de automatizacion que requieran llamadas a funciones.
- Evaluacion de decodificacion especulativa: la actualizacion MTP documentada (aceptacion en posicion 2 de 17,2% a 49,1%) lo convierte en un banco de pruebas para tecnicas de speculative decoding.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD, aunque la calidad no esta medida en benchmarks publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son de velocidad y aceptacion MTP, medidos por el autor con `temperature=0`, `max_tokens=512`, `enable_thinking=false`, `num_speculative_tokens=3`, cache KV FP8 y contexto 256K:

| Metrica | MTP antiguo | MTP actualizado | Cambio |
|---|---:|---:|---:|
| Velocidad media de decodificacion | 202,64 tok/s | 238,88 tok/s | +17,9% |
| Codigo (EN) | 205,20 tok/s | 240,61 tok/s | +17,3% |
| Prosa (EN) | 189,47 tok/s | 227,58 tok/s | +20,1% |
| Prosa (KO) | 213,26 tok/s | 248,44 tok/s | +16,5% |
| Tasa de aceptacion MTP global | 49,6% | 64,1% | +14,5 pp |
| Longitud media de aceptacion | 2,488 tok/paso | 2,924 tok/paso | +17,5% |
| Aceptacion pos 0 / 1 / 2 | 85,7% / 45,9% / 17,2% | 81,7% / 61,5% / 49,1% | pos 2 x2,9 |

## Requisitos de hardware

- VRAM estimada: ~31-32 GiB con cache KV FP8 de 4 GiB y PLE descargado a disco (segun el autor); ~43 GB en disco para los pesos.
- GPU recomendadas: A100 40 GiB, H100 80 GiB, L40S 48 GiB; en 80 GiB permite coexistir con otras cargas (el autor lo ejecuta junto a ComfyUI).
- GPU consumer: no cabe holgadamente en RTX 4090 de 24 GiB con la configuracion indicada; requeriria recortes de contexto o cuantizacion adicional no documentada.
- Despliegue: vLLM (recomendado, con `--speculative-config` MTP, `--kv-cache-dtype fp8`, `--engram-config '{"disk_offload":true}'`); compatible con transformers. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 238,88 tok/s de decodificacion media con MTP de 3 tokens en la GPU de prueba (modelo no especificado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (jeonghyeon00) | 56,8B totales (35B nominal) | 262.144 | W4A16 INT4 + FP8 PLE | apache-2.0 | MTP actualizado, uncensored |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B (3B activos) | no disponible | BF16/FP8 | apache-2.0 | Sin ediciones uncensored |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | no disponible | BF16 | no disponible | Fuente de las ediciones abliterated |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 35B (3B activos) | no disponible | W4A16 INT4 + FP8 PLE | no disponible | Layout de cuantizacion de referencia |

No se dispone de datos de rendimiento comparativo (calidad) entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Modelo derivado no oficial: las ediciones "uncensored" (abliteration) eliminan o atenuan los rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad.
- La calidad tras la recuantizacion INT4 de expertos presenta RMSE relativo de ~0,09 frente al BF16/FP8, con posible degradacion en tareas sensibles.
- Idiomas limitados a en, ko y zh; el castellano no esta declarado como soportado.
- Requiere `--trust-remote-code` y una version de vLLM con soporte de `engram-config`, `qwen4` parser y MTP; no funciona en stacks estandar sin esas extensiones.
- La configuracion de 256K de contexto exige cache KV FP8 y PLE en disco; sin ello la VRAM necesaria crece considerablemente.
- Licencia apache-2.0 heredada del modelo base, pero las ediciones uncensored pueden conllevar implicaciones legales segun jurisdiccion y uso.
- Cifras de velocidad medidas por el autor en una unica GPU no identificada; no reproducidas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jeonghyeon00/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE-MTP-Updated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base FP8 con MTP oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Version FP8 uncensored: https://huggingface.co/cloud19/Qwen4-35B-A3B-Uncensored-FP8
- Layout W4A16 de referencia: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Rutina de cuantizacion: https://huggingface.co/tonyd2wild/Qwen4-35B-A3B-RTX3090
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
