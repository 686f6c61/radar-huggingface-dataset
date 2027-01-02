# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt

## Resumen
`CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt` es un merge de pesos publicado por el usuario CreeJee en formato propietario Basalt, orientado a GPUs NVIDIA Blackwell de arquitectura `sm_120`. Parte de `ukisai/Swift-Qwen4-35B-A3B` (y su variante Basalt) y le aplica dos adaptadores LoRA fusionados: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` con escala 1.0 y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (rank 37) con escala 0.80, en una fusión única en FP32 desde BF16 puro. La model card describe una familia Qwen4 de tipo MoE con 35B de parámetros totales y A3B de parámetros activos, pipeline `image-text-to-text` (visión integrada), soporte MTP y `DFlash2` para decodificación especulativa.

Lo relevante para evaluación rápida no es solo el modelo sino el empaquetado: el repositorio de 204,5 GB distribuye cinco "packs" cuantizados para distintos rangos de VRAM (desde 12-16 GB con `IQ3_XXS` hasta 48 GB+ con `MXFP8`), con verificación por secciones publicada y SHA-256 por fichero. La licencia es Apache 2.0 y el pipeline declarado es imagen-texto-a-texto, lo que lo sitúa como candidato para despliegues multimodales en hardware Blackwell de consumo o workstation.

El modelo registra 18.073 descargas y 5 likes en Hugging Face, creado el 13 de diciembre de 2026 y actualizado el 1 de enero de 2027. La información disponible sobre idiomas y sobre datos de entrenamiento originales es escasa: la ficha se apoya en lo que declara el autor del merge y en las etiquetas del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) con soporte multimodal; MTP (multi-token prediction) y drafter `DFlash2`; formato de ejecución Basalt |
| Parámetros totales | 35B (según nomenclatura del ID; no verificado de forma independiente) |
| Parámetros activos | 3B (según sufijo A3B del ID; no verificado de forma independiente) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GSQ-RCO `Q2_0` (3,25 bpw), GSQ-RCO (3,50 bpw), GPTQ-calibrated NVFP4, NVFP4 con PLE en Q8_0, MXFP8 nativo (8 bits); PLE en `IQ4_NL` o `Q8_0`; KV cache `int8`; drafter MTP o DFlash2 |
| Idiomas soportados | No disponible (las etiquetas incluyen "korean" y "multilingual-fix", sin lista cerrada) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`); packs GGUF equivalentes publicados en hubs separados del mismo autor |

## Arquitectura y entrenamiento
El modelo es un merge de tres linajes: la base `ukisai/Swift-Qwen4-35B-A3B` y su variante `Basalt`, más los LoRA `langleak-fix` de Baguvics (escala 1.0) y `Multilingual-Fix` de LPFchan (rank 37, escala 0.80). La fusión se realizó en FP32 en una sola pasada sobre pesos originales BF16. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con capacidades de visión (`mmproj` incluido en los packs) y dos mecanismos de predicción multi-token: MTP con 1207 capas/variantes y un drafter `DFlash2`.

La model card no aporta detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en las etapas originales; sí atribuye a Swift-Qwen4 una reducción mediana del 54,2% en tokens de pensamiento (thinking-token reduction) respecto a la base. Los LoRA añadidos corrigen, según sus autores, un problema de fuga en contexto largo ("langleak") y calidad multilingüe. La cuantización se realizó con GPTQ calibrado para las variantes NVFP4 y con esquemas GSQ-RCO y MXFP8 para el resto; el autor publica verificación por secciones con coseno mínimo de 0,999943 en el trunk/head de los packs IQ3 y cosenos de 0,999965-0,999985 en los bloques MXFP8.

## Capacidades
- Generación de texto y razonamiento con modo think (etiquetas think) y reducción declarada de tokens de pensamiento.
- Procesamiento de imagen y texto (`image-text-to-text`) con visión integrada mediante `mmproj`.
- Soporte multilingüe mejorado por el LoRA `Multilingual-Fix`; el autor destaca capacidades en coreano, aunque no se publica lista completa de idiomas.
- Predicción multi-token (MTP) y decodificación especulativa mediante drafter `DFlash2`.
- Corrección de fuga de contexto largo gracias al LoRA `langleak-fix`.
- Capacidad de ejecución en GPUs Blackwell `sm_120` con núcleos NVFP4 y MXFP8 nativos.
- Las etiquetas indican soporte para variantes "Herectic" y "Cyber" dentro del mismo portafolio del autor, orientadas a ajustes de estilo y seguridad, aunque no se describen en esta ficha.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso; debe considerarse no disponible hasta validación propia.

## Casos de uso
- Asistente multimodal de atención al cliente: el modelo acepta capturas de pantalla o fotos de producto junto a texto, lo que permite resolver consultas que combinan imagen y conversación; el soporte de visión nativo (`mmproj`) evita depender de un pipeline OCR externo.
- Revisión de documentación técnica con capturas: análisis de diagramas, esquemas y capturas de error en tickets de soporte, con salida en varios idiomas gracias al LoRA multilingüe.
- Chatbots multilingües en coreano y otras lenguas: el LoRA `Multilingual-Fix` y los parches de fuga en contexto largo lo hacen adecuado para conversaciones de varias decenas de turnos donde los modelos base pierden coherencia.
- Despliegue en estaciones de trabajo con RTX 50: los packs `IQ3_XXS` e `IQ3_S` caben en 12-16 GB de VRAM, lo que permite ejecutar un MoE de 35B/3B activos en una RTX 5070, 5070 Ti o 5080 con KV cache int8 y decodificación especulativa.
- Inferencia de baja latencia con decodificación especulativa: los drafters `MTP` (1207) y `DFlash2`, combinados con el flag `--spec 4`, están pensados para reducir latencia en generación larga y en modo razonamiento.
- Investigación en cuantización: el repositorio publica verificaciones por secciones (cosenos, conteos de tensores, hashes SHA-256), lo que lo convierte en un caso de estudio para evaluar pérdida de calidad en NVFP4, MXFP8 e IQ3.
- Servidores con offload de PLE: la variante `NVFP4-Q8PLE` mantiene el módulo PLE en RAM del host (20,27 GiB en Q8_0), útil en máquinas con 24-32 GB de VRAM y 64 GB de RAM que quieren calidad de cuantización superior sin comprar GPU de 48 GB.
- Prototipado de agentes con visión: aunque no se documenta tool calling, el pipeline imagen-texto permite construir asistentes que leen interfaces y responden en texto; conviene validar el soporte de herramientas antes de llevarlo a producción.

## Benchmarks y rendimiento
La model card incluye una imagen de benchmarks (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) y la afirmación de una reducción mediana del 54,2% en tokens de pensamiento atribuida a Swift-Qwen4. No se incluyen tablas numéricas de MMLU, HumanEval, GSM8K ni de ninguna otra prueba en la información disponible, por lo que no se pueden reproducir cifras concretas.

No se han publicado resultados de benchmarks con valores numéricos en la información disponible.

## Requisitos de hardware
- 12-16 GB de VRAM: pack `GSQ-RCO-IQ3_XXS` (29,08 GiB en disco) o `GSQ-RCO-IQ3_S` (30,01 GiB); PLE en `IQ4_NL` (10,73 GiB); flags recomendados `--kv int8 --drafter mtp --spec 4 --checkpoint-pool-mib 512`, o `--drafter dflash` en 16 GB.
- 16-24 GB de VRAM: `GSQ-RCO-IQ3_S`, con PLE en `IQ4_NL` (10,73 GiB).
- 24-32 GB de VRAM: `NVFP4` (32,03 GiB en disco; PLE `IQ4_NL`) o `NVFP4-Q8PLE` (41,56 GiB en disco; PLE `Q8_0` de 20,27 GiB en RAM del host), ambos con `--kv int8 --ple-io ram --drafter dflash`.
- 48 GB+ de VRAM o multi-GPU: `MXFP8` (57,63 GiB en disco; PLE `Q8_0` de 20,27 GiB) con offload opcional a host.
- GPU recomendadas por el autor: RTX 5070, 5070 Ti y 5080 para los packs IQ3; RTX 5090 para `NVFP4-Q8PLE`; RTX PRO 6000 o Blackwell de 96 GB para `MXFP8`.
- Opciones de despliegue documentadas: el runtime Basalt del autor (`github.com/jesdga95/basalt`) con flags `--kv int8`, `--ple-io ram`, `--drafter mtp` o `--drafter dflash`, `--spec 4`, `--checkpoint-pool-mib 512`. El autor publica además hubs GGUF (GSQ-RCO y Unsloth UD) y un port para AMD ROCm (Radiance IQR-V4) y Apple Silicon (oMLX).
- Latencia y throughput: no disponible (la model card no publica tokens por segundo ni tiempos de primera token).
- Tamaño del repositorio completo: 204,5 GB, lo que exige almacenamiento local amplio si se descargan los cinco packs; conviene bajar solo el fichero del pack elegido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Modalidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt | 35B / 3B activos (según ID) | No disponible | No disponible; reducción del 54,2% en tokens de pensamiento atribuida a Swift-Qwen4 | Apache 2.0 | Imagen-texto-a-texto |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / 3B activos (según ID) | No disponible | 54,2% menos tokens de pensamiento que su base | No disponible en la información | Texto (probablemente también visión) |
| CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX | 35B / 3B activos | No disponible | No disponible | Apache 2.0 (según repositorio de referencia) | Imagen-texto-a-texto, Apple Silicon |
| CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance | 35B / 3B activos | No disponible | No disponible | Apache 2.0 (según repositorio de referencia) | Imagen-texto-a-texto, AMD ROCm |

Los tres comparables directos son del mismo autor y comparten la base `ukisai/Swift-Qwen4-35B-A3B`; la diferencia principal es el formato de empaquetado y la plataforma objetivo (Basalt/Blackwell, oMLX/Apple Silicon, Radiance/ROCm). No se disponen de comparativas con modelos externos (por ejemplo, otras familias MoE de 30-40B activando 3B) en la información proporcionada.

## Limitaciones y advertencias
- El tamaño de parámetros (35B totales, 3B activos) procede del nombre del modelo y la propia plataforma advierte que el recuento no está verificado; no se debe inferir consumo de VRAM a partir del ID.
- No hay información sobre tokens de entrenamiento, composición del dataset ni alineación (RLHF/DPO) del modelo base; no se puede auditar el origen de los datos.
- El modelo es un merge no oficial de terceros: no proviene del laboratorio que desarrolló Qwen4, con el riesgo de regresiones que ello implica frente a la versión oficial.
- Las capacidades de tool calling, function calling y agentes no están documentadas; si se necesitan para producción, hay que validarlas con pruebas propias antes de integrar.
- La lista de idiomas no está publicada; las etiquetas mencionan coreano, pero no hay garantía de calidad en castellano ni en otros idiomas de la Unión Europea.
- Riesgo de alucinación estándar en modelos de 3B activos con modo razonamiento; el LoRA `Multilingual-Fix` puede haberse entrenado con datos sintéticos y no se publican métricas de degradación.
- El formato Basalt requiere el runtime específico del autor; no es compatible directo con vLLM, TGI ni llama.cpp. Quien necesite ecosistema estándar debe usar los hubs GGUF separados (GSQ-RCO o Unsloth UD) publicados por el mismo autor.
- La ejecución exige GPUs NVIDIA Blackwell `sm_120`; en hardware anterior los packs NVFP4 y MXFP8 no son ejecutables de forma nativa.
- Los packs con PLE en RAM (`NVFP4-Q8PLE`, `MXFP8`) requieren 32-64 GB de memoria del host adicional a la VRAM indicada; subestimar ese requisito provoca offloading involuntario y caídas de rendimiento.
- Aunque la licencia es Apache 2.0, los modelos base y los LoRA fusionados pueden tener sus propias condiciones; no se detalla en la información disponible la compatibilidad de licencias de esos componentes intermedios.
- El repositorio ocupa 204,5 GB; descargar todo el repo sin filtrar por fichero puede agotar disco.

## Enlaces
- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante base Basalt: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Port ROCm (Radiance): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Port Apple Silicon (oMLX): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Hub GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Hub GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Hub Heretic GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Hub Heretic-Cyber GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-GGUF
- Hub Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/creejee
