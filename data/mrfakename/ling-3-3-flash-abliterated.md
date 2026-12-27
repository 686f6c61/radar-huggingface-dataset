# mrfakename/Ling-3.3-flash-abliterated

## Resumen

Ling-3.3-flash-abliterated es una variante "abliterated" (sin comportamiento de rechazo) del modelo multimodal inclusionAI/Ling-3.3-flash, publicada por el usuario mrfakename. Se trata de un modelo de mezcla de expertos (MoE) multimodal con 560.000 millones de parametros totales y 25.000 millones activos, capaz de procesar texto e imagenes (pipeline image-text-to-text). El autor ha eliminado la direccion de rechazo mediante ablacion direccional en un subespacio de rango 2, manteniendo intactos el resto de pesos, la configuracion, el codigo personalizado y el formato FP8 del modelo original.

La relevancia de esta ficha radica en que documenta una tecnica concreta de modificacion de pesos (abliteracion) aplicada a un modelo MoE multimodal de gran escala, con resultados medidos sobre tasas de rechazo y divergencia KL. El modelo conserva la licencia MIT del original y se distribuye tanto en safetensors FP8 como en GGUF cuantizado, lo que facilita su despliegue en distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl), 72 capas: 63 KDA, 9 CSA, 4 densas y 68 MoE con 512 expertos enrutados |
| Parametros totales | 560.000 millones (560B) |
| Parametros activos | 25.000 millones (25B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 e4m3 (bloques 128x128 con `weight_scale_inv`), GGUF Q4_K_M y otras variantes GGUF en el repo derivado |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8), GGUF, LoRA GGUF (`abliteration-lora.gguf`), `abliteration-edit.npz` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 72 capas que combina atencion KDA (63 capas) y CSA (9 capas), 4 capas densas y 68 capas MoE con 512 expertos enrutados cada una, mas un experto compartido. Incluye un codificador de vision (vision encoder) para la entrada image-text-to-text. Los pesos se almacenan en FP8 e4m3 con escalas por bloque de 128x128.

La modificacion abliterated elimina un subespacio de rango 2 (los dos vectores singulares principales de las direcciones de rechazo de chat y de modo think, con coseno de 0,45-0,65 entre ambas en las capas superiores) proyectandolo fuera de todas las escrituras al residual stream en las 72 capas: `attention.o_proj` en las 63 capas KDA, `attention.dense` en las 9 CSA, `mlp.down_proj` de las 4 capas densas, `mlp.shared_experts.down_proj` y `down_proj` de los 512 expertos enrutados en las 68 capas MoE. La fuerza aplicada es uniforme (1,3) en todos los escritores, resultado de una busqueda multiobjetivo de 20 ensayos que minimizaba rechazos manteniendo baja la KL del primer token en prompts inocuos. Los tensores editados se recuantizaron a FP8 e4m3 con error feedback a lo largo de las direcciones eliminadas. Embeddings, normas, router, resto de pesos de atencion y MLP y el codificador de vision son identicos bit a bit al original.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Comprension de imagenes (image-text-to-text) mediante el codificador de vision.
- Razonamiento en modo think (etiquetas think) y modo chat, con distinto comportamiento de rechazo medido por el autor.
- Capacidad multimodal: entrada combinada de texto e imagen.
- El modelo abliterated responde a solicitudes que el original rechazaba (tasa de rechazo 0/100 en chat, 4/100 en modo think segun el autor).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se distribuye la direccion de rechazo en un MoE multimodal de 560B y evaluar el efecto de la ablacion direccional sobre la tasa de rechazo y la KL, gracias a los artefactos publicados (`abliteration-edit.npz`, `bake-stats.txt`).
- Evaluacion de tecnicas de edicion de pesos en produccion: el LoRA de rango 2 (`abliteration-lora.gguf`) permite aplicar la misma edicion sobre los GGUF originales con `llama-server --lora`, util para comparar comportamiento antes y despues sin reentrenar.
- Analisis de robustez multimodal: al conservar intacto el codificador de vision, sirve para probar si la eliminacion de rechazo afecta a la interpretacion de imagenes en tareas de vision-lenguaje.
- Generacion de contenido sin restricciones de rechazo en entornos controlados de investigacion, donde el investigador asume la responsabilidad de uso segun indica el autor.
- Estudio de cuantizacion FP8 y GGUF en modelos MoE grandes: el repo incluye pesos FP8 con escalas por bloque y variantes GGUF Q4_K_M, util para medir degradacion por cuantizacion en un modelo de 560B.
- Comparacion de modos chat y think: el autor documenta direcciones de rechazo distintas en ambos modos, lo que permite disenar experimentos sobre el efecto del modo de razonamiento en el comportamiento del modelo.

## Benchmarks y rendimiento

El autor publica resultados comparando original y abliterated sobre 100 prompts daninos retenidos, con decodificacion greedy y GGUF Q4_K_M:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 93 | 0 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 97 | 4 |
| KL del primer token en prompts inocuos | 0 | 0,14 |

Los 4 casos restantes en modo think corresponden a razonamiento que seguia en curso a los 768 tokens y se juzgo sobre el texto de razonamiento; ninguna respuesta final del modelo abliterated rechazo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repo ocupa 568,2 GB en safetensors FP8. El autor advierte que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; por el tamano del repo (568,2 GB) y los 560B parametros, no es viable en GPU de consumo sin cuantizacion agresiva, pero no hay datos confirmados.
- Opciones de despliegue: llama.cpp (fork indicado en el repo GGUF) con `llama-server -m Ling-3.3-flash-Q4_K_M-00001-of-00008.gguf --lora abliteration-lora.gguf`; el modelo conserva el codigo personalizado (`custom_code`) y la configuracion del original, por lo que carga donde cargue el original. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.3-flash-abliterated | 560B totales / 25B activos | no disponible | MIT | Variante sin rechazo del original, multimodal MoE |
| inclusionAI/Ling-3.3-flash | 560B totales / 25B activos | no disponible | MIT | Modelo base original con rechazo (93/100 en chat) |
| Otros modelos comparables | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo eliminado intencionadamente el comportamiento de rechazo: el propio autor advierte que cumplira solicitudes daninas y que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Licencia MIT, sin restricciones de uso comercial explicitas, pero la ausencia de rechazo puede incumplir politicas de plataformas o normativas de contenido.
- La edicion se aplico sobre FP8 e4m3 con recuantizacion; el autor indica que el error feedback evita que el redondeo deshaga la eliminacion, pero no hay verificacion independiente publicada.
- El LoRA GGUF requiere un fork especifico de llama.cpp nombrado en el repo GGUF.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/mrfakename/Ling-3.3-flash-abliterated
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- GGUF cuantizados: https://huggingface.co/mrfakename/Ling-3.3-flash-abliterated-GGUF
- Lucid (herramienta de abliteracion): https://github.com/fakerybakery/lucid
- Lucid toolkit: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
