# EliovpAI/Qwen3.8-27B-W3Rot-SB-Paiton-RDNA4

## Resumen

Qwen3.8-27B-W3Rot-SB-Paiton-RDNA4 es un conjunto de pesos cuantizados a 3 bits (formato W3SB) para el modelo Qwen/Qwen3.8-27B, publicado por EliovpAI. No se trata de un checkpoint autonomo, sino de un complemento que sustituye las proyecciones del decodificador del checkpoint objetivo `unsloth/Qwen3.8-27B-NVFP4`, manteniendo el resto de tensores y el mismo drafter DFlash2 para decodificacion especulativa. El objetivo es reducir el consumo de memoria del modelo en una GPU AMD Radeon AI PRO R9700 (RDNA4, gfx1201, 32 GB) manteniendo la calidad.

La relevancia de esta publicacion radica en su enfoque de cuantizacion: un esquema de 3 bits con rotacion Hadamard, calibracion GPTQ propia y una representacion h · (2q + b) donde q es un valor de 3 bits, b es un bit compartido por cada 8 elementos de entrada y h es un paso BF16 por fila de salida. Esto permite almacenar los pesos a 3,125 bits por peso, con el objetivo de acelerar la decodificacion y el prefill en hardware AMD RDNA4 mediante el runtime Paiton sobre vLLM 0.32 y ROCm 10.2.

El modelo base Qwen3.8-27B es un transformer de 27.000 millones de parametros con arquitectura hibrida (incluye capas Gated DeltaNet, segun los tags y la model card) y una ventana de contexto por defecto de 65.536 tokens, ampliable a 262.144 y hasta 524.288 de forma opcional. Estos pesos estan pensados exclusivamente para inferencia en un entorno muy concreto: una unica GPU R9700 con la imagen de contenedor `qwen38-rocm102-vllm032-20261202-r8` o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (modelo base Qwen3.8-27B) |
| Parametros totales | 27.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 por defecto; hasta 262.144; 524.288 opcional |
| Tipos de cuantizacion | 3 bits W3SB (3,125 bits por peso) en proyecciones MLP gate/up, atencion q/k/v y Gated DeltaNet in_proj; INT3 con escala BF16 por cada 128 entradas en MLP down, atencion o_proj y Gated DeltaNet out_proj |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de reemplazo para Paiton/vLLM (no safetensors ni GGUF estandar); tamano del repo 9,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer hibrida que combina atencion clasica con capas Gated DeltaNet, segun se deduce de las proyecciones mencionadas en la model card (`in_proj`, `out_proj`). Sobre este checkpoint, EliovpAI aplica una cuantizacion post-entrenamiento a 3 bits con rotacion Hadamard y calibracion GPTQ realizada sobre datos con licencia permisiva. Los pesos se almacenan como h · (2q + b), donde q es un entero de 3 bits en el rango −4 a 3, b es un bit compartido por cada 8 elementos de entrada y h es un paso BF16 por fila de salida; cada bloque de 8 pesos usa niveles pares o impares de una rejilla de 16 niveles.

El proceso de cuantizacion incluyo tres destilaciones de escala sucesivas sobre el nuevo formato. Segun el autor, frente a los pesos del 7 de noviembre, la divergencia KL respecto a bf16 en 115 textos de validacion cae un 8,8 % en decodificacion y un 5,8 % en prefill, y la concordancia top-1 con bf16 sube 0,6 y 0,4 puntos respectivamente. El modelo utiliza decodificacion especulativa mediante el drafter DFlash2 (`tcclaviger/Qwen3.8-27B-DFlash2-FP8`), y requiere revisiones exactas tanto del checkpoint objetivo como del drafter para que las filas rotadas de Gated DeltaNet b/a coincidan con los bytes del target.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen3.8-27B.
- Codigo: la model card reporta resultados de HumanEval del 94,5 % y resolucion de tareas SWE-bench Verified (46 y 49 de 80 tareas en dos ejecuciones).
- Matematicas: GSM8K del 95,8 % segun la model card.
- Conocimiento general: MMLU-Pro del 80,0 %.
- Procesamiento de documentos largos: soporta contextos de hasta 262.144 tokens (524.288 opcional) y cache de hasta 628.877 tokens (555.128 con imagenes).
- Soporte de imagenes: la cache con imagenes sugiere capacidad multimodal, aunque no se detalla en la informacion disponible.
- Decodificacion especulativa con el drafter DFlash2, que acelera la generacion aceptando multiples tokens por paso.
- Tool calling y capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de inferencia en una unica GPU AMD Radeon AI PRO R9700: el modelo esta disenado para ejecutarse en 32 GB de VRAM con un consumo de memoria de 15,89 GiB, lo que permite servir Qwen3.8-27B en hardware de gama profesional sin necesidad de multiples GPU.
- Procesamiento de documentos largos: con una ventana de contexto de hasta 262.144 tokens y cache de 628.877 tokens, es adecuado para analisis de contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo en produccion: los resultados de HumanEval (94,5 %) y SWE-bench Verified lo hacen util para asistentes de programacion y resolucion automatizada de incidencias en repositorios.
- Razonamiento matematico y resolucion de problemas: GSM8K del 95,8 % lo respalda para tareas de calculo y verificación numerica.
- Sustitucion de pesos en pipelines existentes de Paiton: al ser un complemento del checkpoint NVFP4, permite reducir memoria (de 19,18 a 15,89 GiB) y aumentar el rendimiento de decodificacion (19,9 %) sin cambiar el resto del stack.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden usar estos pesos para estudiar el impacto de la cuantizacion a 3 bits con rotacion Hadamard y GPTQ en la calidad y el rendimiento.
- Servicio de inferencia con decodificacion especulativa: la integracion con DFlash2 permite aumentar los tokens por segundo en funcion de la tasa de aceptacion del drafter, adecuado para aplicaciones interactivas de baja latencia.

## Benchmarks y rendimiento

| Benchmark | Resultado (pesos W3SB) | Referencia (pesos 7 nov.) |
|---|---|---|
| GSM8K | 95,8 % | 95,7 % |
| HumanEval | 94,5 % | 94,5 % |
| MMLU-Pro | 80,0 % | 79,8 % |
| SWE-bench Verified (80 tareas) | 46 y 49 resueltas en dos ejecuciones | 47 resueltas |

Rendimiento adicional segun la model card:
- Decodificacion ponderada: +19,9 % frente a la imagen MXFP4 anterior.
- Prefill: +5 a 13 % frente a la imagen MXFP4 anterior.
- Memoria del modelo: reduccion de 19,18 a 15,89 GiB.
- Lectura de prompts de 2K a 56K tokens: 2,5 a 3,0 % mas rapida que con los pesos del 7 de noviembre.
- Tokens por segundo: +11,7 % con cuatro peticiones y −2,2 % con ocho, dependiendo de la tasa de aceptacion del drafter.
- Divergencia KL a bf16: reduccion del 8,8 % en decodificacion y 5,8 % en prefill.

## Requisitos de hardware

- VRAM estimada: 15,89 GiB para los pesos del modelo en el formato W3SB, sobre una GPU de 32 GB.
- GPU recomendada: una AMD Radeon AI PRO R9700 (gfx1201, RDNA4, 32 GB). No se menciona soporte para otras GPU.
- GPU de consumo: no disponible; el modelo esta limitado a la R9700 segun la informacion proporcionada.
- Sistema operativo: Linux x86-64 con Python 3, Docker y acceso a dispositivos AMD (`/dev/kfd`, `/dev/dri`).
- Runtime: imagen `ghcr.io/eliovp/paiton-vllm-plugin:qwen38-rocm102-vllm032-20261202-r8` (ROCm 10.2, vLLM 0.32) o superior; las imagenes r7 y anteriores rechazan estos pesos.
- Opciones de despliegue: Paiton sobre vLLM mediante el lanzador `models/Qwen3.8-MXFP4-DFlash2/run-3bit.sh` del repositorio publico `Eliovp-BV/paiton-vllm-plugin`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion un 19,9 % mas rapida que la imagen MXFP4; prefill entre un 5 y un 13 % mas rapido; lectura de prompts largos entre un 2,5 y un 3,0 % mas rapida que los pesos del 7 de noviembre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.8-27B-W3Rot-SB-Paiton-RDNA4 | 27B | 65.536 (hasta 262.144; 524.288 opcional) | 3 bits W3SB + INT3 | Apache 2.0 | Radeon AI PRO R9700 (RDNA4) |
| Qwen3.8-27B-W3Rot-INT3-Paiton-RDNA4 (version anterior) | 27B | 65.536 (hasta 262.144) | 3 bits INT3 con rotacion | Apache 2.0 | Radeon AI PRO R9700 |
| Qwen/Qwen3.8-27B (modelo base) | 27B | 65.536 (hasta 262.144; 524.288 opcional) | bf16 (original) | Apache 2.0 | Multiples GPU |
| unsloth/Qwen3.8-27B-NVFP4 | 27B | no disponible | NVFP4 | Apache 2.0 | GPU con soporte NVFP4 |

## Limitaciones y advertencias

- No es un checkpoint autonomo: requiere el checkpoint objetivo `unsloth/Qwen3.8-27B-NVFP4` en la revision exacta `f0b7c9e722f5565102fff8481c99e4d86ae099c7` y el drafter `tcclaviger/Qwen3.8-27B-DFlash2-FP8` en la revision `ee0cb26a8279b7910cc28d82a8a3e15e4728d56f`.
- Dependencia estricta de la imagen de contenedor: solo funciona con la imagen r8 (`qwen38-rocm102-vllm032-20261202-r8`) o superior; las imagenes r7 y anteriores rechazan los pesos al arrancar.
- Hardware muy restringido: unicamente una AMD Radeon AI PRO R9700 (gfx1201, RDNA4); no hay soporte documentado para otras GPU.
- Perdida de calidad: la cuantizacion a 3 bits cuesta aproximadamente 3 puntos de recall en MMLU-Pro respecto a bf16, con una recuperacion estimada de 0,5 a 1 punto en la actualizacion del 12 de octubre.
- Rendimiento variable: los tokens por segundo dependen de la tasa de aceptacion del drafter y pueden degradarse (hasta −2,2 % con ocho peticiones) en funcion de la carga.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia de pesos y runtime de terceros puede imponer condiciones adicionales.
- Fecha de creacion futura (2026-12-02) en los metadatos de Hugging Face, lo que puede indicar un entorno de publicacion no convencional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Qwen3.8-27B-W3Rot-SB-Paiton-RDNA4
- Version anterior de los pesos: https://huggingface.co/EliovpAI/Qwen3.8-27B-W3Rot-INT3-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint objetivo: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4/tree/f0b7c9e722f5565102fff8481c99e4d86ae099c7
- Drafter: https://huggingface.co/tcclaviger/Qwen3.8-27B-DFlash2-FP8/tree/ee0cb26a8279b7910cc28d82a8a3e15e4728d56f
- Repositorio del plugin Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- README del release Paiton Qwen3.8: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/main/models/Qwen3.8-MXFP4-DFlash2/README.md
- Imagen de runtime: ghcr.io/eliovp/paiton-vllm-plugin:qwen38-rocm102-vllm032-20261202-r8@sha256:fef7eb581183deda93187741642dc639e5509c461c82fd194e1d279f1110c463
