# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v1-GGUF es una cuantizacion GGUF de un ajuste fino de pesos (weight-only fine-tune) sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por Cold-Serve Labs, un laboratorio independiente de IA de pesos abiertos. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parametros totales segun los safetensors del repositorio, aunque la nomenclatura comercial lo etiqueta como "35B-A3B" (aproximadamente 35.000 millones de parametros con unos 3.000 millones activos por token). El ajuste se centra en corregir fugas de idioma cruzado (caracteres chinos y hangul en salidas europeas, y viceversa) en aleman, frances y japones, con mejoras zero-shot en polaco y neerlandes.

El problema que resuelve es concreto: el modelo base Qwen4 tiende a "colar" texto en otros alfabetos o idiomas dentro de respuestas en aleman, frances o japones, especialmente con el preset de muestreo oficial que fija `presence_penalty=1.5`. Cold-Serve Labs aplica una correccion quirurgica de pesos (solo 221 tensores GGUF adaptados de 251 modulos PEFT) y publica cuantizaciones standalone Q4-Q8 que no requieren flag `--lora` en tiempo de ejecucion ni enmascaramiento de tokens. Es relevante ahora porque ofrece una ruta de despliegue limpia en llama.cpp, LM Studio y Ollama para equipos que necesitan salidas multilingues fiables en produccion europea.

La ficha tecnica disponible es parcial: la model card se centra en el proceso de fusion de pesos, cuantizaciones y advertencias de muestreo, pero no detalla arquitectura interna, composicion del dataset de entrenamiento ni resultados completos de benchmarks mas alla de menciones puntuales a HumanEval, GSM8K e IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del repositorio; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (safetensors del repo); etiqueta comercial "35B-A3B" |
| Parametros activos | Aproximadamente 3.000 millones (por la nomenclatura A3B); valor exacto no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama-server (`-c 32768`); maximo nativo no confirmado |
| Tipos de cuantizacion | UD-Q4_K_XL (36,48 GiB), UD-Q6_K (50,07 GiB), Q8_0 (58,50 GiB); variantes Q2_K_XL, IQ3_XXS e IQ3_S en repo GSQ-RCO separado |
| Idiomas soportados | Aleman, frances, japones, polaco, neerlandes, ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con shard 1 y shard 2 PLE, mas mmproj BF16 opcional para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y una cabeza MTP (multi-token prediction) en el bloque `blk.40`, segun los tensores mencionados en la model card. Incluye una tabla PLE (probablemente "positional language embedding" o similar) de 20,5B parametros en el shard 2, mapeada por CPU. El ajuste Ungarbled-v1 es un fine-tune de pesos unicamente: 251 modulos PEFT que tocan 221 tensores GGUF, de los cuales 250 son proyecciones del cuerpo no-expertas fusionadas en F16 y `output.weight` (lm_head) fusionado en F32 para preservar un `rel_delta = 7.2e-4` con `rho = 1.000000`. Los 690 tensores restantes del shard 1 (expertos MoE enrutados, gates del router, `token_embd` y cabeza MTP) y el shard 2 se verifican SHA-256 bit-identicos al upstream.

El entrenamiento se apoya en el modelo base Qwen4 y en el trabajo previo de unsloth para las cuantizaciones GGUF. La innovacion tecnica destacable es la fusion stream-fused de los tensores adaptados directamente en cada cuantizacion, sin necesidad de cargar un LoRA en runtime, y la preservacion exacta del lm_head en F32. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card menciona una version v2 que combina este ajuste con el LoRA German-Fix de Max77788990, con mejoras reportadas: fugas en Thinking-HIGH reducidas al 9,1% limpio y 0,0% cross-script CJK/Hangul, y Thinking-OFF al 15,2% limpio con 0/125 cross-script, sin regresion en HumanEval, GSM8K, IFEval ni coding creativo.

## Capacidades

- Generacion de texto conversacional multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Razonamiento con modos Thinking-HIGH y Thinking-OFF (la model card menciona ambos modos y sus tasas de fuga).
- Generacion de codigo: se reportan resultados en HumanEval y coding creativo sin regresion tras el ajuste.
- Razonamiento matematico: se menciona GSM8K con un empate exacto del 94,0% en la version v2.
- Seguimiento de instrucciones: se menciona IFEval sin regresion.
- Vision: el repositorio incluye un proyector multimodal opcional `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,84 GiB), lo que sugiere soporte de entrada de imagenes si se carga junto al modelo.
- Compatibilidad con endpoints estilo OpenAI (`endpoints_compatible` en los tags) y con llama.cpp, LM Studio y Ollama.
- Capacidad MTP (multi-token prediction) heredada del modelo base.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente multilingue en Europa: el ajuste corrige fugas de caracteres chinos y hangul en respuestas en aleman, frances y japones, lo que permite desplegar un chatbot con contexto de 32.768 tokens en llama-server sin enmascaramiento de tokens en runtime.
- Generacion de contenido editorial en aleman y frances: con `presence_penalty=0.0` y temperatura 0,7, el modelo produce texto limpio en el idioma objetivo, adecuado para redaccion asistida y localizacion.
- Traduccion y adaptacion para el mercado polaco y neerlandes: la model card reporta mejoras zero-shot en estos idiomas pese a no estar en el foco principal del ajuste, lo que lo hace util para pipelines de traduccion automatica en la UE.
- Asistencia de codigo en produccion: los resultados sin regresion en HumanEval y coding creativo permiten integrarlo en pipelines de CI/CD o asistentes de IDE con cuantizacion UD-Q4_K_XL en GPUs de 24 GB o superiores.
- Razonamiento matematico y tareas analiticas: el rendimiento en GSM8K (94,0% en v2) lo hace apto para tutoria, resolucion de problemas paso a paso y generacion de explicaciones con modo Thinking.
- Procesamiento de documentos con imagenes: el proyector mmproj opcional habilita entrada multimodal para OCR, extraccion de datos de facturas o analisis de capturas, combinado con el contexto largo.
- Despliegue en estaciones de trabajo con poca VRAM: las variantes Q2_K_XL (16,74 GiB), IQ3_XXS (17,70 GiB, 99,6% de recuperacion del base) e IQ3_S (18,64 GiB) del repo GSQ-RCO permiten ejecutar el modelo en GPUs de 16-24 GB.
- Investigacion reproducible: los pesos v1 y los checksums SHA-256 se conservan permanentemente, lo que facilita la replicacion de experimentos de correccion de fugas de idioma.

## Benchmarks y rendimiento

La informacion disponible solo menciona resultados parciales en la version v2 (sucesora), no en v1:

| Benchmark | Resultado reportado | Contexto |
|---|---|---|
| GSM8K | 94,0% (empate exacto) | Version v2, sin regresion frente a v1 |
| HumanEval | Sin regresion | Version v2 |
| IFEval | Sin regresion | Version v2 |
| Coding creativo | Sin regresion | Version v2 |
| Fugas Thinking-HIGH (4 idiomas) | 9,1% limpio / 0,0% cross-script CJK/Hangul | Version v2 |
| Fugas Thinking-OFF | 15,2% limpio / 0/125 cross-script | Version v2 |

Para v1 no se publican cifras completas de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. No se han publicado resultados de benchmarks completos de v1 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: UD-Q4_K_XL ocupa 36,48 GiB totales (25,75 GiB shard 1 + 10,73 GiB shard 2 PLE); UD-Q6_K 50,07 GiB; Q8_0 58,50 GiB. Las variantes GSQ-RCO Q2_K_XL (16,74 GiB), IQ3_XXS (17,70 GiB) e IQ3_S (18,64 GiB) caben en GPUs de 16-24 GB.
- El shard 2 (PLE, 10,73-20,27 GiB) se mapea por CPU, lo que reduce la VRAM necesaria en GPU respecto al total del modelo.
- GPU recomendadas: para UD-Q4_K_XL se necesita al menos una GPU de 24 GB (RTX 4090, RTX 3090) con el shard 2 en CPU; para UD-Q6_K y Q8_0 se recomiendan A100 40/80 GB, H100 o configuraciones multi-GPU. Las variantes GSQ-RCO de baja VRAM caben en RTX 4080, RTX 4070 Ti Super o similares de 16 GB.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con UD-Q4_K_XL y shard 2 en CPU, o en GPUs de 16 GB con las cuantizaciones GSQ-RCO.
- Opciones de despliegue: llama.cpp (b12973+, con soporte Vulkan, CUDA, ROCm y Metal), LM Studio, Ollama y clientes compatibles con endpoints OpenAI. El ejemplo de la model card usa `llama-server -ngl 99 -fa on -c 32768 --jinja --presence-penalty 0.0`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v1-GGUF (este) | 56.376.690.560 | 32.768 tokens (ejemplo) | Apache 2.0 | GGUF en HF, descargas 740 | Ajuste de fugas de idioma DE/FR/JA, zero-shot PL/NL |
| Qwen/Qwen4-35B-A3B (base) | 56.376.690.560 | No disponible | Apache 2.0 | Pesos base en HF | Modelo original sin correccion de fugas |
| Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF | No disponible | No disponible | Apache 2.0 | GGUF en HF | Sucesor recomendado, Q2_K_XL/IQ3_XXS/IQ3_S + MTP |
| unsloth/Qwen4-35B-A3B-GGUF | No disponible | No disponible | Apache 2.0 | GGUF en HF | Fuente de las cuantizaciones upstream usadas para la fusion |

No se dispone de datos de benchmarks comparativos completos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Advertencia critica de muestreo: el preset oficial de Qwen4 fija `presence_penalty=1.5`, lo que dispara la tasa de fuga en aleman del 25% al 70% (densidad de fuga 2,85x) y multiplica por 13,8 la densidad de fuga en japones (de 0,56 a 7,77 palabras por 1000). Es obligatorio usar `presence_penalty=0.0`.
- La version v1 queda marcada como superseded por v2 en la propia model card; los nuevos usuarios deberian migrar a v2 para obtener mejores tasas de limpieza (9,1% frente a las cifras de v1) y sin regresion en benchmarks.
- Riesgo de fuga residual: incluso en v2 quedan tasas de fuga del 9,1% en Thinking-HIGH y 15,2% en Thinking-OFF; en v1 las tasas son previsiblemente superiores, aunque no se publican cifras exactas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de lenguaje, puede generar contenido factualmente incorrecto, especialmente en tareas de conocimiento especializado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de idioma: el ajuste se centra en aleman, frances y japones; el soporte de polaco y neerlandes es zero-shot y no esta cuantificado con benchmarks propios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion; verificar la licencia del modelo base Qwen4-35B-A3B (Apache 2.0 segun los tags).
- Requiere llama.cpp b12973 o superior; versiones anteriores pueden no soportar la fusion de tensores o el formato de shard multiple.
- El shard 2 (PLE) se mapea por CPU, lo que anade latencia de acceso a memoria en sistemas con poca RAM o almacenamiento lento.
- La cabeza MTP (`blk.40`) se preserva bit-identica al upstream, pero no se documenta si el ajuste afecta a su comportamiento en decodificacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones upstream de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Version v2 LoRA: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-LoRA
- Version v2 GSQ-RCO GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF
- Version v1 GSQ-RCO GGUF (baja VRAM): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF
- Version v1 LoRA PEFT: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA
- LoRA German-Fix de Max77788990: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Web del laboratorio: https://coldservelabs.com
- Notas de investigacion: https://coldservelabs.com/research
- GitHub: https://github.com/Cold-Serve-Labs
- X (Twitter): https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
