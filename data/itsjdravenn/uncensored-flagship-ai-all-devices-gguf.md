# itsjdravenn/Uncensored-Flagship-AI-All-Devices-GGUF

## Resumen

Uncensored Flagship AI - All Devices (GGUF) no es un modelo entrenado por su autor, sino un catalogo curado de cuantizaciones GGUF de terceros, todas ellas versiones "uncensored" (fine-tunes que eliminan las capas de rechazo y moderacion) de modelos open-weight publicados a finales de 2026. El repositorio lo mantiene el usuario itsjdravenn y agrupa en una sola tabla, organizada por memoria RAM/VRAM del dispositivo, las recomendaciones de descarga para telefonos, portatiles, Macs Apple Silicon y servidores, con enlaces directos a los repositorios originales de cuantizacion (AtomicChat, mradermacher, llmfan46, zaakirio, HauhauCS).

El objetivo practico es eliminar la friccion de elegir cuantizacion y version: el usuario lee la fila correspondiente a su dispositivo, descarga el archivo o los shards indicados y ejecuta inferencia 100% local con llama.cpp, LM Studio, Ollama o PocketPal AI. El rango de modelos cubiertos es amplio, desde destilaciones de 4B (2,32 GB en Q3_K_M) hasta modelos MoE de 754B y 1214B en cuantizaciones extremas de 1 y 2 bits, lo que convierte al repositorio en un mapa de referencia rapido del ecosistema de LLM locales sin censura disponible a diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Catalogo de modelos GGUF heterogeneos (families GLM, Qwen, Gemma y DeepSeek); no es una arquitectura unica del repositorio |
| Parametros totales | Variable segun entrada: desde 4B (DeepSeek-V4-Pro Qwen3.5 4B) hasta 754B (GLM-5.4) y 1214B (DeepSeek V4.1 Flash) |
| Parametros activos | 3B en Qwen4 35B-A3B y A4B en Gemma 4 26B-A4B (los demas: no disponible en el repositorio) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, IQ4_XS, IQ2_XXS, IQ1_M, AD-IQ2_XXS, AD-Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | mixed-open-weights (license: other) |
| Formato de pesos | GGUF (archivo unico o multiples shards) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: su funcion es la curaduria. Cada fila de la tabla apunta a un checkpoint generado por la comunidad que, a su vez, deriva de un modelo base open-weight (GLM-5.4, Qwen4, Qwen3.5, Qwen3.8, Gemma 4 y DeepSeek V4/V4.1). Las versiones "uncensored", "heretic" y "aggressive" son fine-tunes con técnicas de abliteration o decensorship que eliminan o reducen las direcciones de activacion responsables de negativas y filtros de seguridad. El detalle de arquitectura interna (transformer denso, MoE, híbrido) corresponde a cada modelo base y no se especifica en este repositorio.

Las cuantizaciones provienen de tres fuentes principales: AtomicChat (GLM-5.4, Qwen4 35B-A3B y DeepSeek V4.1 Flash, distribuidas en 2 a 7 shards), mradermacher (destilaciones de DeepSeek-V4-Pro sobre Qwen3.5 4B) y llmfan46 / zaakirio (Gemma 4). Los tipos de cuantizacion van desde Q3_K_M y Q4_K_M estandar hasta IQ1_M e IQ2_XXS, cuantizaciones mixtas de llama.cpp pensadas para llevar modelos de cientos de miles de millones de parametros a un Mac Studio o a un servidor con 192-256 GB de RAM unificada.

## Capacidades

- Generacion de texto sin capas de rechazo en la mayoria de dominios sensibles (el proposito explicito de los fine-tunes uncensored).
- Conjunto de modelos con capacidades distintas: Qwen 35B-A3B y DeepSeek V4.1 Flash (MoE) para razonamiento y codigo de mayor calidad; Gemma 4 para uso general y tareas multilingues; destilaciones de 4B para dispositivos moviles.
- Ejecucion completamente offline en llama.cpp, LM Studio, Ollama y PocketPal AI.
- Soporte de contextos largos por defecto en los modelos base (valor exacto no disponible en el repositorio).
- No hay soporte de tool calling ni de vision confirmado en el repositorio (las capacidades dependen de cada modelo base).
- No hay tag de audio ni multimodal en el repositorio.

## Casos de uso

- Investigacion y red-teaming de moderacion: permite desplegar localmente versiones sin filtros para estudiar sesgos, vectores de ataque o construir datasets de adversarios del alineamiento.
- Uso creativo y escritura adulta: el catalogo incluye fine-tunes con rechazo reducido, adecuados para ficcion y contenido que los modelos comerciales bloquean, con la ventaja de que todo corre offline y no depende de suscripciones.
- Prototipado rapido en portatil de 16-32 GB: las entradas Qwen3.8 27B (IQ4_XS, 14,63 GB) y Gemma 4 26B-A4B (Q4_K_M, 15,64 GB) caben en un Mac de 16-24 GB y permiten probar agentes y chat de uso diario.
- Clasificacion y resumen de documentos en movil: la destilacion DeepSeek-V4-Pro Qwen3.5 4B en Q3_K_M (2,32 GB) cabe en telefonos de 4 GB y sirve para tareas de resumen o extraccion offline.
- Auditoria de cuantizaciones: el repositorio actua como indice verificable de cuantizaciones GGUF para evaluar trade-offs de tamano y calidad (de Q4_K_M a IQ1_M) en un mismo modelo base.
- Experimentos con modelos frontera en servidor: GLM-5.4 (754B en IQ1_M/IQ2_XXS) y DeepSeek V4.1 Flash (1214B en IQ1_M) permiten ejecutar en local modelos de escala frontier de 2026 para tareas de investigación internas sin salida de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- 4-6 GB de RAM (telefono): DeepSeek-V4-Pro Qwen3.5 4B Q3_K_M, 2,32 GB de archivo.
- 8 GB de RAM: DeepSeek-V4-Pro Qwen3.5 4B Q4_K_M (2,78 GB) y Gemma 4 E4B Q4_K_M (4,97 GB).
- 8-12 GB: Gemma 4 12B Q4_K_M (6,87 GB).
- 16 GB RAM / 12 GB VRAM: Qwen3.8 27B Uncensored IQ4_XS (14,63 GB).
- 16-24 GB RAM / Mac: Gemma 4 26B-A4B MoE Q4_K_M (15,64 GB).
- 24-32 GB RAM: Qwen4 35B-A3B AD-IQ2_XXS, 2 shards / 3B activos (21,55 GB); en 32-48 GB, la variante AD-Q4_K_M ocupa 35,92 GB.
- 192 GB+: GLM-5.4 (754B) IQ1_M, 5 shards (172,29 GB); en 256 GB+, IQ2_XXS, 6 shards (196,90 GB) y DeepSeek V4.1 Flash (1214B) IQ1_M, 7 shards (215,58 GB).
- Regla del autor: reservar tamano del archivo + 1,5-2 GB libres de RAM/VRAM. Para modelos con shards, descargar todos en la misma carpeta y cargar `00001` en llama.cpp/LM Studio.
- Opciones de despliegue: PocketPal AI en movil, LM Studio/Ollama en escritorio y `llama-cli -m modelo.gguf -cnv` en linea de comandos.
- Latencia y throughput: no disponibles (dependen del hardware y del shard elegido).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion representativa | Tamano archivo | Licencia | Disponibilidad en el repo |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro Qwen3.5 4B Uncensored | 4B denso | Q3_K_M / Q4_K_M | 2,32 / 2,78 GB | heredada de Qwen3.5 (no especificada) | Si, via mradermacher/xtools-at |
| Gemma 4 12B Uncensored | 12B denso | Q4_K_M | 6,87 GB | heredada de Gemma (no especificada) | Si, via zaakirio |
| Qwen3.8 27B Uncensored | 27B denso | IQ4_XS | 14,63 GB | heredada de Qwen (no especificada) | Si, via HauhauCS |
| Gemma 4 26B-A4B MoE | 26B totales / ~4B activos | Q4_K_M | 15,64 GB | heredada de Gemma (no especificada) | Si, via llmfan46 |
| Qwen4 35B-A3B Uncensored | 35B / 3B activos | AD-Q4_K_M | 35,92 GB | heredada de Qwen (no especificada) | Si, via AtomicChat |
| GLM-5.4 Uncensored | 754B | IQ1_M / IQ2_XXS | 172,29 / 196,90 GB | heredada de GLM (no especificada) | Si, via AtomicChat |
| DeepSeek V4.1 Flash Uncensored | 1214B | IQ1_M | 215,58 GB | heredada de DeepSeek (no especificada) | Si, via AtomicChat |

Nota: las licencias concretas son las de cada modelo base cuantizado; el repositorio solo declara la licencia agregada "mixed-open-weights".

## Limitaciones y advertencias

- Al ser un catalogo curado y no un modelo, el repositorio no entrena, evalua ni valida el contenido de los checkpoints de terceros; cualquier cambio o retirada en los repositorios apuntados rompe los enlaces.
- Las versiones "uncensored" / "heretic" / "aggressive" reducen activamente las barreras de seguridad: pueden producir contenido ofensivo, ilegal o peligroso y no son aptas para despliegues publicos o productos orientados al consumidor general.
- Las cuantizaciones de 1-2 bits (IQ1_M, IQ2_XXS) degradan notablemente la calidad y coherencia del modelo; los benchmarks no estan publicados, por lo que la perdida real no esta cuantificada.
- Licencia "mixed-open-weights": cada entrada hereda la licencia de su modelo base y el repositorio no la detalla; antes de uso comercial hay que verificar la licencia original de GLM, Qwen, Gemma o DeepSeek correspondiente.
- Longitud de contexto, idiomas y soporte de tool calling no estan documentados en el repositorio.
- Riesgo de alucinacion: los datos no aportan mediciones; las cuantizaciones extremas suelen aumentar la probabilidad de errores factuales.
- Las cuantizaciones de gran tamano exigen shards y coherencia en la carga: descargar todos los ficheros en la misma carpeta y cargar el `00001`; no faltan datos en el repositorio sobre comprobaciones de integridad (hash).
- Cuidado con repositorios de terceros: el autor afirma que todos los enlaces apuntan a cuantizaciones verificadas, pero no existe auditoria independiente publicada.

## Enlaces

- Repositorio principal: https://huggingface.co/itsjdravenn/Uncensored-Flagship-AI-All-Devices-GGUF
- DeepSeek-V4-Pro Qwen3.5 4B Uncensored GGUF: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Gemma 4 E4B Ultra Uncensored GGUF: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Gemma 4 12B Uncensored GGUF: https://huggingface.co/zaakirio/gemma-4-12b-it-uncensored-GGUF
- Qwen3.8 27B Uncensored GGUF: https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Gemma 4 26B-A4B MoE Uncensored GGUF: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF
- Qwen4 35B-A3B Uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- GLM-5.4 Uncensored GSQ-RCO GGUF: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- DeepSeek V4.1 Flash 1214 Uncensored GSQ-RCO GGUF: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
