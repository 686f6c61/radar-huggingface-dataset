# batteryphil/Inkling-2-Mini-PRIME-Quant

## Resumen

Inkling-2-Mini-PRIME-Quant es una cuantización agresiva del modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE y bucle de tres pasadas (looped transformer) de 26,4 mil millones de parámetros desarrollado por Thinking Machines. La cuantización la publica el usuario batteryphil bajo el esquema propietario PRIME-Quant, que combina códecs de 2 bits (P2_G32, 2,50 bits por peso) y 4 bits (P4_G32, 4,50 bits por peso) con un runtime de decodificación fusionado escrito en Triton.

El objetivo es claro: hacer que un modelo que originalmente requiere 32 GB o más de VRAM (checkpoint NVFP4+MXFP8 de 20,16 GB, o 52,8 GB en BF16) pueda ejecutarse íntegramente en una única GPU de consumo de 12 o 16 GB, sin offload a CPU, a velocidades de 52 a 56 tokens por segundo. Se ofrecen dos variantes: `maxcomp` (8,83 GB, todo el MoE en 2 bits) y `loop_top8` (10,87 GB, con las ocho capas MoE más sensibles promovidas a 4 bits).

La relevancia actual radica en que demuestra que técnicas de cuantización extrema por debajo de 3 bits por peso, combinadas con runtimes especializados, permiten desplegar modelos MoE de gran tamaño en hardware asequible (AMD ROCm o NVIDIA CUDA), manteniendo una divergencia KL baja y una alta coincidencia Top-1 en generación de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 3 pasadas (looped transformer); 24 capas físicas, 12 capas centrales (L6-L17) ejecutadas 3 veces por token (48 aplicaciones lógicas) |
| Parámetros totales | 26,39 mil millones (26,4B) |
| Parámetros activos | no disponible (MoE con 128 expertos por capa; top-k no especificado en la información) |
| Longitud de contexto | Hasta 16K tokens en GPU de 16 GB (variante loop_top8); 4K en GPU de 12 GB (variante maxcomp) |
| Tipos de cuantización | P2_G32 (2,50 bpw, 2 bits con escala por grupo de 32) y P4_G32 (4,50 bpw, 4 bits con escala por grupo de 32); 99,85% de parámetros cuantizados, 0,15% en BF16/FP32 |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | bartsch-personal-free-5pct-commercial (gratuita para uso personal, académico e investigación; 5% de participación en beneficios netos o compra directa para uso comercial) |
| Formato de pesos | safetensors (dos checkpoints: `inkling2_mini_p2_looptop8.safetensors` de 10,87 GB y `inkling2_mini_p2_maxcomp.safetensors` de 8,83 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de transformer con mezcla de expertos (MoE) y un mecanismo de bucle: de las 24 capas físicas, las 12 centrales (L6 a L17) se ejecutan tres veces por token, lo que produce 48 aplicaciones lógicas de capa. Cada capa MoE contiene 128 expertos. El modelo incluye además una torre de visión (ViT) de 23 capas, lo que habilita la modalidad image-text-to-text. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta ficha es el esquema de cuantización PRIME-Quant. El 99,85% de los parámetros (26,35B de 26,39B) se comprimen con códecs de escala con signo: P2_G32 a 2,50 bits por peso y P4_G32 a 4,50 bits por peso. Solo el 0,15% (40,2M parámetros, 124,6 MB) permanece en BF16/FP32 por diseño: la compuerta `message_gate` de rango 64 del bucle (84,9 MB), los routers MoE (28,3 MB) y los parámetros de sink por cabeza, posición relativa, convolución corta de 4 taps, residual de atención y RMSNorm (11,4 MB). La variante `loop_top8` promueve las ocho capas MoE más sensibles del bucle (L5, L8, L9, L11, L12, L14, L15, L16) de 2 a 4 bits, lo que reduce a la mitad la divergencia KL media (de 0,1138 a 0,0542) a cambio de 2,04 GB adicionales de VRAM y una pérdida de solo el 3,6% de throughput. El runtime incluido está escrito en Triton puro con un motor de ejecución basado en grafos HIP/CUDA.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación de código en Python y C++ con alta fidelidad respecto al modelo sin cuantizar (97,5% y 97,6% de coincidencia Top-1 en la variante loop_top8).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre ViT de 23 capas).
- Soporte multilingüe además del inglés.
- Servidor API compatible con OpenAI integrado, con soporte de streaming SSE (`stream: true`), lo que permite conectarlo a clientes como Open WebUI, Cursor, Cline, Continue o SillyTavern.
- Compatibilidad con tool calling y function calling a través de la interfaz OpenAI-compatible (no se detallan capacidades específicas de agentes en la información).
- Ejecución en AMD ROCm y NVIDIA CUDA con el mismo runtime Triton.

## Casos de uso

- Asistencia de código en local: la variante loop_top8 mantiene un 97,5% de coincidencia Top-1 en Python respecto al modelo BF16, por lo que puede usarse como autocompletado o generación de código en un portátil con GPU de 16 GB, integrándose en editores mediante el servidor OpenAI-compatible.
- Atención al cliente automatizada: con hasta 16K tokens de contexto en 16 GB de VRAM, el modelo puede gestionar conversaciones multi-turno con historial largo e instrucciones de sistema extensas sin offload a CPU.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante maxcomp de 8,83 GB cabe en GPUs de 12 GB y ofrece 56,2 tok/s, adecuada para prototipado rápido y demos interactivas en hardware asequible.
- Análisis de documentos con imagen y texto: la torre ViT de 23 capas permite procesar capturas, diagramas o documentos escaneados junto con consultas textuales en un único modelo.
- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar el impacto de códecs de 2 y 4 bits en arquitecturas con bucles, con métricas publicadas de KLD, PPL y coincidencia Top-1.
- Sustitución de API en pruebas de integración: al exponer un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1`, permite ejecutar pipelines de agentes o aplicaciones que esperan la API de OpenAI sin coste ni latencia de red.
- Generación de código en C++ para proyectos con restricciones de privacidad: el 97,6% de coincidencia Top-1 en C++ permite usarlo en entornos air-gapped donde no se puede enviar código a servicios en la nube.

## Benchmarks y rendimiento

Datos medidos en una AMD Radeon RX 9060 XT (16 GB GDDR6, 320 GB/s, gfx1200 RDNA4, ROCm 7.2 / PyTorch 2.14):

| Modelo / checkpoint | VRAM en disco y residente | Compresión vs BF16 | KLD media (1.849 tokens) | PPL (ref = 2,1416) | Coincidencia Top-1 (global / Python / C++) | Decodificación (4K / 16K ctx) |
|---|---|---|---|---|---|---|
| BF16 sin cuantizar (híbrido CPU+GPU) | 52,8 GB (12,1 GB GPU + 40,7 GB RAM) | 1,00x | 0,0000 | 2,1416 | 100% | 2,62 tok/s (con offload) |
| NVFP4+MXFP8 oficial | 20,16 GB | 2,62x | no disponible | no disponible | no disponible | OOM en 16 GB |
| `loop_top8` (recomendado) | 10,87 GB | 4,86x | 0,0542 | 2,1542 (+0,0059 de pérdida) | 93,35% / 97,50% / 97,61% | 54,22 / 48,60 tok/s |
| `maxcomp` | 8,83 GB | 5,98x | 0,1138 | 2,2143 (+0,0334 de pérdida) | 91,35% / 95,39% / 96,90% | 56,23 tok/s (4K) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,83 GB para la variante maxcomp y 10,87 GB para loop_top8, sin offload a CPU.
- GPU recomendadas: AMD Radeon RX 9060 XT (16 GB, gfx1200 RDNA4) como plataforma de referencia; cualquier GPU NVIDIA CUDA o AMD ROCm con al menos 12 GB de VRAM.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB (maxcomp) y 16 GB (loop_top8, con hasta 16K de contexto).
- Opciones de despliegue: runtime propio `run_inkling2_prime.py` (Triton, grafos HIP/CUDA), modo interactivo de terminal y servidor API OpenAI-compatible integrado. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 56,23 tok/s (maxcomp a 4K), 54,22 tok/s (loop_top8 a 4K) y 48,60 tok/s (loop_top8 a 16K), medidos en la RX 9060 XT.
- Requisitos de software: torch, triton, safetensors, huggingface-hub y transformers >= 5.24.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM mínima | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-PRIME-Quant (loop_top8) | 26,4B (MoE) | 16K | 16 GB | Personal gratuita, 5% comercial | Cuantización 2/4 bits, runtime Triton propio, ROCm y CUDA |
| Inkling-2-Mini NVFP4+MXFP8 (oficial) | 26,4B (MoE) | no disponible | 24-32 GB+ | no disponible | Checkpoint oficial de 20,16 GB, requiere Blackwell o DGX Spark |
| Inkling-2-Mini BF16 (oficial) | 26,4B (MoE) | no disponible | 64 GB+ (híbrido CPU+GPU) | no disponible | 52,8 GB, 2,62 tok/s con offload |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible: KLD media de 0,0542 (loop_top8) y 0,1138 (maxcomp), con una caída de perplejidad de 0,0059 y 0,0334 respectivamente frente al BF16.
- La coincidencia Top-1 global cae al 93,35% (loop_top8) y al 91,35% (maxcomp), lo que implica divergencias en la generación libre aunque la fidelidad en código sea alta.
- El contexto máximo práctico es de 16K en 16 GB de VRAM y de 4K en 12 GB; no se especifica la ventana nativa del modelo base.
- La licencia no es de código abierto: el uso comercial con ánimo de lucro requiere un pago del 5% de los beneficios netos o una compra directa. Es imprescindible revisar el archivo LICENSE antes de un despliegue en producción.
- El runtime incluido es específico (Triton con grafos HIP/CUDA) y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de escalado y servido estándar.
- No se han publicado datos de sesgos, riesgo de alucinación ni evaluaciones de seguridad en la información disponible.
- El rendimiento medido corresponde a una única GPU AMD (RX 9060 XT); el rendimiento en NVIDIA CUDA no se cuantifica en la model card.
- El repositorio ocupa 19,7 GB porque contiene ambos checkpoints; la descarga selectiva por variante es necesaria para no duplicar espacio.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/Inkling-2-Mini-PRIME-Quant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: https://huggingface.co/batteryphil/Inkling-2-Mini-PRIME-Quant/blob/main/LICENSE
