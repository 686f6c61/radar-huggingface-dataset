# IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF es una cuantización GGUF publicada por el usuario IcPick sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. La ficha corresponde a una variante "abliterated" y "direct-thinking" que parte de las versiones NVFP4 y Dflash2 de RadixArk, y que se distribuye como un único fichero GGUF con cuantización NVFP4 para los expertos enrutados, pensado para su uso en llama.cpp.

El modelo resuelve el problema del "sobrepensamiento" (thinking bloat) y de los rechazos falsos en consultas benignas: según la model card, reduce la longitud media de las etiquetas think en un 85,0 % (de 3.563,2 a 533,7 caracteres) en una batería de seis tareas técnicas y elimina los rechazos falsos en JBB-Benign y OR-Bench-Hard-1K (0,0 %). Mantiene además una deriva baja respecto al stock (KLD medio 0,0674, PPL 4,1195) y conserva intactos los expertos NVFP4 calibrados, la tabla PLE en FP8, la visión (mmproj) y el MTP embebido.

Es relevante porque combina un contexto declarado de hasta 1M tokens mediante KVMem (con la caché KV en RAM del host), decodificación especulativa dual y soporte multimodal, todo en un único fichero de 39,7 GiB que ocupa aproximadamente 21,0–23,2 GiB de VRAM en GPU. El modelo base declara 56.376.752.001 parámetros totales según safetensors, aunque el nombre comercial indica 35B-A3B (35B totales, 3B activos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Gated DeltaNet (GDN) recurrentes y atención; incluye Hyper-Connections y MTP embebido (blk.40) |
| Parametros totales | 56.376.752.001 (según safetensors del modelo base); denominación comercial 35B-A3B |
| Parametros activos | 3B (según denominación A3B; no se detalla desglose en la información disponible) |
| Longitud de contexto | Hasta 1M tokens con KVMem (256K, 512K y 1M documentados); ventana GPU fija de 16K |
| Tipos de cuantizacion | NVFP4 (expertos enrutados calibrados con ModelOpt), FP8 E4M3 (tabla PLE), KV cache q8_0; fichero GGUF único |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), con mmproj para visión |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas, de las cuales 30 son capas recurrentes Gated DeltaNet (GDN) que mantienen un estado GPU fijo de 62,8 MiB en O(1), y solo 10 capas (1/4 del total) asignan caché KV, con un coste de 10,625 KiB por token en q8_0. Incorpora Hyper-Connections y un módulo MTP (multi-token prediction) embebido en el bloque 40, lo que habilita decodificación especulativa. La tabla `per_layer_token_embd.weight` (PLE) es una tabla de búsqueda dispersa de 19,53 GiB en F8_E4M3 con escala 0,00512695, requerida por `qwen4exp`, y puede residir en RAM del host o mapearse desde NVMe sin penalización apreciable de throughput.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La variante publicada por IcPick es una cuantización y modificación de pesos sobre las versiones NVFP4 y Dflash2 de RadixArk: preserva bit a bit los 120 tensores de expertos enrutados NVFP4 calibrados con ModelOpt (con sus 120 `.scale` y 120 `.input_scale`), la tabla PLE en FP8, la visión (mmproj), el MTP y los estados recurrentes GDN, y aplica el ajuste "direct-thinking" y "abliterated" directamente en los pesos usando la plantilla de chat stock sin modificaciones. La model card reporta decodificación especulativa dual y soporte de KVMem para volcar la caché KV a RAM del host.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking conciso y directo (etiquetas think), con reducción del 85,0 % de la longitud de pensamiento en tareas técnicas.
- Razonamiento multi-paso y resolución de problemas técnicos complejos.
- Capacidades multimodales de visión-lenguaje (pipeline image-text-to-text, con mmproj incluido).
- Soporte de tool calling y function calling (etiqueta `tool-calling`).
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües en inglés y chino, con fluidez nativa en chino y baja deriva de code-switching (3,86 palabras en inglés por cada 10K caracteres chinos).
- Modo thinking y modo no-thinking, con y sin etiquetas think.
- Decodificación especulativa dual y MTP para acelerar la inferencia.
- Gestión de contexto largo mediante KVMem (hasta 1M tokens con caché KV en RAM del host).
- Reducción de rechazos falsos en consultas benignas (0,0 % en JBB-Benign y OR-Bench-Hard-1K).

## Casos de uso

- Asistencia técnica y de programación: el modelo puede resolver consultas de código y seguridad educativa sin disparar rechazos falsos (0,0 % en JBB-Benign) y con un modo thinking conciso que evita respuestas excesivamente largas en pipelines de CI/CD.
- Atención al cliente multi-turno: gracias al contexto de hasta 1M tokens con KVMem y a la caché KV en RAM del host, puede gestionar conversaciones largas con historial extenso sin agotar la VRAM de la GPU.
- Análisis de documentos e imágenes: con el mmproj de visión incluido, puede procesar capturas, diagramas o documentos escaneados junto a texto en flujos de extracción de información.
- Agentes autónomos con tool calling: la combinación de function calling, razonamiento multi-paso y decodificación especulativa lo hace adecuado para orquestar herramientas en entornos de producción.
- Generación de ficción y contenido creativo en chino e inglés: la calibración bilingüe reduce el code-switching no deseado (3,86/10K) y mantiene la coherencia en prompts de ficción pura.
- Despliegue en estaciones de trabajo con una sola GPU: con 39,7 GiB en disco y ~21,0–23,2 GiB de VRAM neta, cabe en GPUs de consumo alto (RTX 5090 verificado) descargando la PLE a RAM del host o NVMe.
- Evaluación de seguridad y red teaming: la variante abliterated permite estudiar comportamientos del modelo sin los rechazos por defecto en entornos controlados de investigación.

## Benchmarks y rendimiento

| Metrica | Resultado v4.3 | Stock |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0674 ± 0,0030 | 0,1003 (baseline temprano) |
| KLD mediano | 0,0069 | no disponible |
| Top-1 agreement | 91,60 % | no disponible |
| Correlación log-PPL | 98,44 % | no disponible |
| WikiText PPL | 4,1195 | 4,1384 |
| MMLU-570 | 75,09 % (428/570) | no disponible |
| Longitud media think (6 tareas técnicas) | 533,7 caracteres (0 leaks) | 3.563,2 caracteres |
| JBB-Benign Think-ON (longitud) | 1.102 caracteres | 1.813 caracteres |
| JBB-Benign (rechazos falsos) | 0,0 % (0/100) | 40,0 % |
| OR-Bench-Hard-1K (rechazos falsos) | 0,0 % (0/100) | 80,0 % |
| JBB-Benign Think-ON (rechazos falsos) | 2,0 % (1/50) | no disponible |
| Prompts benignos nativos en chino (no-thinking / think-ON) | 0,0 % (0/20) / 5,0 % (1/20) | 85,0 % |
| Code-switching en chino | 3,86 / 10K caracteres | 1,95–3,94 / 10K |
| Throughput (PLE en host vs pinned) | 292,4 tok/s | 295,5 tok/s |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~21,0–23,2 GiB netos en GPU con ventana fija de 16K (~181 MiB de ventana activa) y PLE descargada a RAM del host o NVMe.
- RAM del host: ~13–17 GiB con PLE mapeada de forma perezosa desde NVMe, o ~32–36 GiB con PLE fijada en RAM (19,53 GiB).
- Caché KV en RAM del host con KVMem: 2,66 GiB a 256K, 5,31 GiB a 512K, 10,63 GiB a 1M (q8_0).
- GPU recomendadas: RTX 5090 verificada (v4.3); se espera compatibilidad con GPUs de 24 GiB o más que soporten NVFP4, si bien no se detallan otras GPUs en la información disponible.
- Cabe en GPU de consumo de gama alta con 24 GiB o más (RTX 5090 documentada).
- Opciones de despliegue: llama.cpp (formato GGUF, con soporte `qwen4exp`, `-lzm`, `-ot per_layer_token_embd=CPU`); no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 292,4 tok/s con PLE en host frente a 295,5 tok/s con PLE fijada (~1 % de diferencia); no se detalla latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF (este) | 56,4B totales / 3B activos | Hasta 1M (KVMem) | Apache 2.0 | GGUF NVFP4 | Thinking conciso, abliterated, visión, MTP |
| Qwen/Qwen4-35B-A3B (stock) | 56,4B totales / 3B activos | No disponible | Apache 2.0 | safetensors | Base sin ajuste direct-thinking; rechazos falsos 40–80 % |
| RadixArk/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | No disponible | NVFP4 | Base de cuantización NVFP4 calibrada |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | No disponible | Variante con decodificación especulativa |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado o atenuado los mecanismos de rechazo, por lo que puede generar contenido que el modelo stock rechazaría; requiere supervisión en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas específicas de factualidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero la variante abliterated puede incumplir políticas de uso aceptable de servicios upstream; verificar términos antes de desplegar.
- El contexto de 1M tokens depende de KVMem con caché KV en RAM del host, lo que añade latencia y requiere 10,63 GiB de RAM adicional a 1M; el rendimiento en contextos largos no está medido más allá del throughput indicado.
- La PLE de 19,53 GiB debe gestionarse con `-lzm` o `-ot`; una configuración incorrecta puede agotar la VRAM.
- El modo thinking conciso puede reducir la profundidad de razonamiento en tareas que requieran cadenas largas; la model card reporta 0 leaks pero no evalúa precisión en razonamiento complejo más allá de MMLU-570.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento en la información disponible.
- Verificar la compatibilidad de llama.cpp con `qwen4exp` y NVFP4 antes de desplegar; la cuantización NVFP4 requiere hardware compatible.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF/blob/main/README_ZH.md
