# loom-draft/unsloth-Qwen3.5-2B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-2B-loom` es un paquete de ejecucion para el runtime Loom de AMD (ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3.5-2B-UD-Q4_K_XL.gguf`, derivado del modelo base `unsloth/Qwen3.5-2B-GGUF` (una cuantizacion UD-Q4_K_XL de Qwen3.5-2B, un modelo de 2.000 millones de parametros con capacidad multimodal imagen-texto). No se trata de un modelo entrenado por el autor, sino de una conversion del GGUF original a programas `.loom` y una tarjeta `model.json` generados automaticamente con la herramienta `loom-port`, sin intervencion de un LLM en el proceso.

El objetivo del paquete es permitir la inferencia del modelo sobre GPUs AMD integradas de arquitectura Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante el stack Loom, que expone una API compatible con OpenAI (`/v1/chat/completions`) y soporta un contexto de 40.960 tokens por peticion con una concurrencia de 1. Es relevante porque demuestra la portabilidad de checkpoints GGUF a un runtime alternativo a llama.cpp en hardware AMD, aunque se trata de un borrador experimental: el runtime publicado (hrx-loom 0.3.0) todavia no puede servir estos programas y las mediciones de rendimiento y correccion estan pendientes de re-medicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 2B (segun el nombre del checkpoint `Qwen3.5-2B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF cuantizado de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Pipeline | image-text-to-text (el modelo base soporta imagen; Loom no) |
| Esquema de tarjeta | loom-card/3 |
| Generador | loom-port `40c6eb6cf9` |
| Runtime objetivo | ROCm/hrx-system `4804a0259e` (backports de loom-port) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer de 2.000 millones de parametros de la familia Qwen3.5, distribuido por Unsloth como checkpoint GGUF con cuantizacion dinamica UD-Q4_K_XL. La informacion disponible no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el volumen o composicion de los datos de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion proporcionada.

La aportacion de este repositorio es de infraestructura, no de entrenamiento: `loom-port` traduce el GGUF a un conjunto de programas `.loom` y un fichero `weights.loom` que el runtime Loom ejecuta sobre GPUs AMD. El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente, `info.json` con mediciones y evidencia de gates, y `REPORT.md` con la metodologia de medida. Las caracteristicas tecnicas del runtime Loom documentadas incluyen API estilo OpenAI, contexto de 40.960 tokens, maximo de 4.096 tokens de salida y concurrencia de 1; la decodificacion especulativa y el "reasoning effort" figuran como no aplicables.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos o historiales extensos.
- Capacidad multimodal de imagen en el modelo base (pipeline `image-text-to-text`), pero **no soportada por Loom** segun la tarjeta.
- Tool calling / function calling: estado "not determined" (no determinado) en la tarjeta.
- Razonamiento / modo thinking: estado "not determined"; el modelo base Qwen3.5 lo soporta pero no hay evidencia registrada en este paquete.
- Sampling (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia limitada a 1 peticion simultanea.

## Casos de uso

- **Prototipado de inferencia en GPUs AMD Strix Halo**: usar `loom-serve` o Lemonade para servir Qwen3.5-2B en un Ryzen AI Max+ 395 (gfx1151) y evaluar el rendimiento del runtime Loom frente a llama.cpp en el mismo hardware.
- **Asistentes conversacionales locales con contexto largo**: el limite de 40.960 tokens permite mantener historiales extensos o analizar documentos de decenas de miles de tokens en un equipo de escritorio con GPU integrada AMD.
- **Evaluacion de portabilidad GGUF a runtimes alternativos**: investigadores que comparen la fidelidad de Loom frente a llama.cpp pueden usar los gates `golden`, `compare` y `kl` documentados en la tarjeta para medir divergencias token a token.
- **Desarrollo de pipelines de inferencia con API OpenAI-compatible**: integrar el endpoint `/v1/chat/completions` en aplicaciones existentes que ya hablan el protocolo OpenAI, sin cambiar el codigo cliente, apuntando a `127.0.0.1:8080`.
- **Generacion de texto en entornos con requisitos de licencia permisiva**: la licencia MIT del paquete facilita su uso en proyectos comerciales y en distribuciones internas, siempre que se respete la licencia del modelo base.
- **Banco de pruebas para cuantizacion UD-Q4_K_XL**: validar la calidad de la cuantizacion dinamica de Unsloth en un modelo de 2B sobre hardware AMD, comparando salidas greedy con la referencia de llama.cpp.
- **Generacion de codigo y texto corto en local**: con un maximo de 4.096 tokens de salida y 2B de parametros, es adecuado para tareas de autocompletado, resumenes y respuestas breves en entornos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) **no se han re-medido todavia**, y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Un gate sin ejecucion registrada no constituye evidencia.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 2B en cuantizacion Q4 ocupa aproximadamente 1,2-1,5 GB de pesos, mas overhead de contexto (40.960 tokens) y buffers del runtime; estas cifras son estimaciones generales, no medidas del paquete.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. El paquete esta disenado para el stack ROCm/hrx-system.
- **GPU recomendadas**: no se documentan alternativas; el runtime Loom apunta a `amdgpu://` y no se mencionan GPUs NVIDIA ni consumer dedicadas.
- **Opciones de despliegue**: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.5-2B-loom`). **Advertencia**: hrx-loom 0.3.0 publicado y Lemonade aun no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port con Bazel.
- **Ajustes recomendados**: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, usa CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- **Latencia y throughput**: no disponibles; las mediciones en Strix Halo estan pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.5-2B-loom` | 2B | 40.960 tokens | MIT | `.loom` / Loom (AMD) | Borrador, gates sin re-medir |
| `unsloth/Qwen3.5-2B-GGUF` (modelo base) | 2B | no disponible | MIT (heredada) | GGUF / llama.cpp, Ollama, vLLM | Publicado y estable |
| Qwen3.5-2B original (formato nativo) | 2B | no disponible | MIT | safetensors / transformers, vLLM | Publicado |
| llama.cpp como runtime de referencia | n/a | configurable | MIT | GGUF | Referencia usada por los gates de Loom |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye otros modelos de 2B con los que contrastar metricas. El paquete Loom no aporta mejoras de calidad frente al GGUF original: su valor esta en la ejecucion sobre el runtime Loom en hardware AMD, con fidelidad aun por verificar.

## Limitaciones y advertencias

- **Estado de borrador**: los programas se generaron con un commit concreto de loom-port (`40c6eb6cf9`) y requieren un build especifico de `loom-serve`; las versiones publicadas de hrx-loom (0.3.0) y Lemonade no pueden servirlos todavia.
- **Sin evidencia de correccion**: ningun gate de correccion ha sido re-medido en Strix Halo; no hay garantia documentada de que las salidas coincidan con llama.cpp.
- **Sin datos de rendimiento**: no hay mediciones de latencia ni throughput; no se puede comparar con llama.cpp en el mismo hardware.
- **Multimodalidad no soportada**: aunque el modelo base acepta imagenes, Loom no soporta entrada de imagen en este paquete.
- **Tool calling y modo thinking sin determinar**: no hay evidencia de que funcionen en este runtime; no son aptos para pipelines de agentes en produccion sin validacion previa.
- **Concurrencia de 1**: no es adecuado para cargas con multiples peticiones simultaneas.
- **Idiomas no documentados**: no se especifica la cobertura linguistica del checkpoint.
- **Riesgo de alucinacion**: inherente a un modelo de 2B; no hay evaluaciones publicadas en este paquete que lo cuantifiquen.
- **Licencia**: el paquete es MIT, pero el uso comercial debe verificar tambien la licencia del modelo base Qwen3.5-2B y de la cuantizacion de Unsloth.
- **Sesgos**: no se documentan sesgos conocidos en la informacion proporcionada.
- **Repositorio vacio en cuanto a descargas**: 1 descarga y 0 likes en el momento de la consulta; no hay comunidad que valide el paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-2B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
