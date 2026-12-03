# 0xroyce/Inkling-2-Mini-Cyber-MLX-4bit

## Resumen

Inkling-2-Mini-Cyber-MLX-4bit es una compilación optimizada para Apple Silicon del modelo especializado en ciberseguridad Inkling-2-Mini-Cyber, un fine-tune con LoRA del modelo base Inkling-2-Mini desarrollado por Thinking Machines Lab. El autor de esta compilación es 0xroyce, que parte del trabajo de sergiogmn (creador del fine-tune Cyber en formato GGUF) y del paquete MLX-4bit de lmstudio-community. El resultado es un modelo multimodal (image-text-to-text) empaquetado en formato MLX de 4 bits, listo para usarse directamente en LM Studio o con la librería `mlx-lm`.

El modelo resuelve el problema de ejecutar un LLM especializado en ciberseguridad de 26.388.641.280 parámetros en hardware de consumo Apple (MacBook Pro con M3 Max y 36 GB de RAM unificada), manteniendo la fidelidad del adaptador LoRA original. La innovación clave de esta build es que las 20 matrices `wo_ud` / `o_proj` que modifica el LoRA Cyber se conservan en 8 bits en lugar de 4, porque una recuantización ingenua a 4 bits degradaba la similitud coseno del LoRA de 0,80–0,92 a 0,16–0,23.

Es relevante ahora porque demuestra una técnica de cuantización selectiva (precision mixta por capa) aplicada a un fine-tune con adaptadores, un patrón cada vez más común para desplegar modelos especializados en local sin perder el efecto del ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (según tags del repo; detalles de capas no disponibles) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido pruebas con 7,1K tokens de contexto) |
| Tipos de cuantizacion | 4-bit nativo MLX con matrices Cyber `wo_ud` en 8-bit (`group_size=64`); la familia incluye variantes `nvfp4` y `8b`/`4b` en otros repos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx`; tamaño del repo 33,4 GB (pesos cuantizados ~15,6 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de tipo Mixture of Experts (MoE) de Thinking Machines Lab, publicado bajo Apache-2.0. Sobre él, sergiogmn aplicó un adaptador LoRA de rango 16 con `lora_alpha=32` y `scale=1,55` (escala efectiva 3,10) que modifica únicamente las 20 matrices `layers.{4..23}.attn.wo_ud` / `self_attn.o_proj`, es decir, las proyecciones de salida de atención de las capas 4 a 23. El objetivo del fine-tune es especializar el modelo en dominios de ciberseguridad.

Esta build de 0xroyce no reentrena nada: reempaqueta el modelo en MLX 4-bit y aplica una decisión de precisión mixta. Las 20 matrices objetivo del LoRA se guardan en 8 bits (`group_size=64`), mientras el resto del modelo va en 4 bits. El autor documenta que el ruido de cuantización a 4 bits sobre esas matrices era 5,0–8,6 veces mayor que la norma del delta del LoRA (`‖ΔW‖`), lo que destruía el efecto del adaptador; con 8 bits la ratio de amplitud preservada (`amp_ratio`) se sitúa en 0,9967–0,9995. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base ni del fine-tune.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento especializado en ciberseguridad gracias al adaptador LoRA Cyber.
- Ejecución local en Apple Silicon vía MLX, integrable en flujos de trabajo de desarrollo (el autor publica lanzadores para Claude Code, Codex CLI, OpenCode y Aider).
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque los lanzadores de clientes de código sugieren uso en entornos agénticos.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de código y revisión de seguridad en local: el modelo puede procesar fragmentos de código y discutir vulnerabilidades sin enviar datos a la nube, algo crítico en auditorías donde el código es confidencial. La especialización Cyber del LoRA lo hace adecuado para este dominio.
- Asistente de desarrollo integrado en terminal: el autor proporciona lanzadores para Claude Code, Codex CLI, OpenCode y Aider, de modo que el modelo puede actuar como backend local de un agente de código en un Mac.
- Formación y concienciación en ciberseguridad: generación de explicaciones sobre vectores de ataque, CVEs o configuraciones inseguras en conversaciones multi-turno con contexto de hasta ~7K tokens medidos.
- Análisis de capturas o diagramas de red: al ser image-text-to-text, puede recibir una imagen (por ejemplo, una captura de configuración o un diagrama) y razonar sobre ella junto con texto.
- Prototipado de herramientas de seguridad sin GPU dedicada: con 15,6 GB de pesos en 4 bits cabe en un Mac de 24–36 GB, lo que permite iterar en local sin infraestructura cloud.
- Experimentación con cuantización selectiva: sirve como caso de estudio reproducible (scripts y benchmarks abiertos en GitHub) para quien quiera aplicar precisión mixta a otros fine-tunes con LoRA.

## Benchmarks y rendimiento

Los datos publicados son de throughput en Apple M3 Max (36 GB, High Power, caché SSD desactivada), no de benchmarks de calidad (MMLU, HumanEval, etc.), que no están disponibles.

| Repositorio | Formato | Tamano | 44t corto | 1,8K ctx | Prefijo compartido | 7,1K ctx | TTFT 7,1K frio |
|---|---|---:|---:|---:|---:|---:|---:|
| MTPLX-Optimized-Speed | MTPLX 8b + nvfp4 MoE + MTP | 17,2 GB | 56,41 t/s | 58,13 t/s | 54,59 t/s | 64,51 t/s | 14,41 s |
| MTPLX-Speed-Head4 | MTPLX 8b + 4b head + nvfp4 + MTP | 16,3 GB | 56,54 t/s | 60,73 t/s | 53,50 t/s | 60,02 t/s | 15,19 s |
| MTPLX-Bare-Speed | MTPLX 4b + 8b Cyber + nvfp4 + MTP | 16,1 GB | 51,77 t/s | 57,72 t/s | 59,95 t/s | 58,27 t/s | 13,82 s |
| **MLX-4bit (este)** | MLX-4bit + 8b Cyber, sin MTP | 15,6 GB | 32,07 t/s | 30,46 t/s | 30,30 t/s | 29,54 t/s | 15,39 s |
| Baseline GGUF AP-Q3_K_XL | llama.cpp 3-bit mixto | 14,3 GB | 23,26 t/s | 21,95 t/s | 21,80 t/s | 20,59 t/s | 51,04 s |

Este repositorio es un 38% más rápido que el baseline GGUF en decodificación corta y reduce el TTFT en contexto frío de 7,1K de 51,04 s a 15,39 s (3,32×). Las variantes MTPLX con decodificación especulativa MTP casi duplican el throughput (56–68 t/s).

## Requisitos de hardware

- VRAM/RAM unificada: ~15,6 GB de pesos en 4 bits; se recomienda un Mac con al menos 24 GB de memoria unificada, y 32–36 GB para margen de contexto.
- GPU: exclusivamente Apple Silicon (MLX). Probado en M3 Max de 36 GB; no funciona en GPUs NVIDIA/AMD con este formato.
- Cabe en GPU de consumo Apple: sí, en MacBook Pro y Mac Studio con M-series de 24 GB o más.
- Despliegue: LM Studio (búsqueda directa del repo) o CLI `mlx_lm.generate --model 0xroyce/Inkling-2-Mini-Cyber-MLX-4bit`. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato (para GGUF, usar el repo de sergiogmn).
- Latencia y throughput: 32,07 t/s en decodificación corta y 29,54 t/s a 7,1K de contexto en M3 Max; TTFT frío de 15,39 s a 7,1K.
- Advertencia de rendimiento: el modo de bajo consumo de macOS (`powermode 1`) reduce el throughput 1,55× (de 57,06 a 36,24 t/s); verificar con `pmset -g`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| **Inkling-2-Mini-Cyber-MLX-4bit (este)** | 26,4B | no disponible | MLX 4-bit | Apache-2.0 | 32 t/s en M3 Max, sin MTP |
| Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed | 26,4B | no disponible | MTPLX 8b + nvfp4 + MTP | Apache-2.0 | 56–68 t/s, requiere runtime `mtplx` |
| sergiogmn/Inkling-2-Mini-Cyber-GGUF | 26,4B | no disponible | GGUF 3-bit mixto | Apache-2.0 | 20–23 t/s, portable a llama.cpp |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | no disponible | safetensors | Apache-2.0 | Sin especialización Cyber |

No se dispone de comparación con modelos de ciberseguridad de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: no se puede ejecutar en CUDA, ROCm ni CPU convencional con este formato.
- El modelo base y el fine-tune no publican datos de sesgos, alucinación ni evaluación de calidad; no hay benchmarks de MMLU, HumanEval o similares.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto máxima no especificada; las pruebas solo cubren hasta 7,1K tokens.
- El fine-tune Cyber está orientado a ciberseguridad; su comportamiento fuera de ese dominio puede degradarse respecto al modelo base.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base de Thinking Machines Lab y del fine-tune de sergiogmn antes de uso comercial.
- El rendimiento depende críticamente del modo de energía de macOS; en Low Power Mode se pierde ~35% de throughput.
- Esta build no incluye los tensores MTP de decodificación especulativa; para máximo rendimiento hay que usar las variantes MTPLX, que requieren el runtime `mtplx`.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MLX-4bit
- Fine-tune Cyber original (GGUF): https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete MLX-4bit base: https://huggingface.co/lmstudio-community/Inkling-2-Mini-MLX-4bit
- Variante MTPLX optimizada: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed
- Variante MTPLX Speed-Head4: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Speed-Head4
- Variante MTPLX Bare-Speed: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Bare-Speed
- Repositorio de optimización y benchmarks: https://github.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation
- Runtime MTP para Apple Silicon: https://github.com/youssofal/MTPLX
- Paquete MTPLX base: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
