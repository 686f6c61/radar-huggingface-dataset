# loom-draft/bartowski-Qwen_Qwen3-8B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-8B-loom` es un paquete de despliegue para la plataforma Loom (runtime de AMD sobre ROCm, repositorio `ROCm/hrx-system`) que empaqueta el checkpoint GGUF sin modificar `bartowski/Qwen_Qwen3-8B-GGUF` en su cuantizacion `Q4_K_M`. No es un modelo nuevo ni un fine-tune: es una conversion de formato que traduce los pesos GGUF a programas `.loom` y una tarjeta `model.json`, generada de forma automatica por la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El modelo subyacente es Qwen3-8B, un transformer denso de 8.000 millones de parametros de la familia Qwen3 de Alibaba, servido aqui con una ventana de contexto de 32.768 tokens por peticion y una concurrencia de una sola peticion. La relevancia de este repositorio es acotada: sirve para evaluar el rendimiento del runtime Loom frente a llama.cpp ROCm en hardware AMD Strix Halo (APU con memoria unificada), con mediciones publicadas de decode y prefill.

Se trata de un artefacto en estado de borrador ("draft runtime"): requiere una compilacion concreta de `loom-serve` desde el commit `c78994a957` de `loom-port`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B); empaquetado como programas `.loom` para el runtime Loom sobre ROCm |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, convertido a programas `.loom` mas `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` compatible con OpenAI |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: la model card solo documenta el proceso de conversion. El checkpoint de partida es `bartowski/Qwen_Qwen3-8B-GGUF` en cuantizacion `Q4_K_M`, generado por bartowski a partir de Qwen3-8B. La conversion a Loom la realiza `loom-port` en el commit `c78994a957`, compilado contra `ROCm/hrx-system` en el commit `4804a0259e` con backports del propio runtime.

La innovacion tecnica relevante no esta en el modelo sino en el runtime: Loom compila los operadores del grafo a kernels especificos para el dispositivo AMD y expone un servidor HTTP con API estilo OpenAI. El paquete incluye ajustes de ejecucion documentados, como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay datos sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni decodificacion especulativa: la model card indica explicitamente que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 32.768 tokens por peticion, con salida maxima de 4.096 tokens.
- Concurrencia limitada a una peticion simultanea.
- Tool calling / function calling: estado "not determined" en la model card; no verificado.
- Razonamiento / modo thinking: estado "not determined"; el paquete no confirma el soporte de etiquetas think del modelo base.
- Decodificacion especulativa: no aplica (sin drafter ni cabecera MTP).
- Entrada de imagen: no aplica. Entrada/salida de audio: no aplica.
- Muestreo (sampling): estado "not determined".
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de runtimes en AMD Strix Halo: el paquete existe para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompt; util para decidir que motor desplegar en APUs AMD con memoria unificada.
- Servicio local de chat en un equipo de desarrollo con APU Strix Halo: se levanta `loom-serve` y se expone un endpoint compatible con OpenAI al que apuntar clientes existentes sin cambiar codigo.
- Pruebas de integracion de API OpenAI en local: el endpoint `/v1/chat/completions` permite validar clientes, SDK y pipelines de prompt contra un servidor propio antes de pasar a produccion.
- Procesamiento de documentos de hasta 32k tokens: la ventana de contexto admite resumenes, extraccion de datos y preguntas sobre documentos largos, aunque el prefill cae a 693,9 tok/s en documentos de 32k.
- Banco de pruebas de precision numerica de kernels: el paquete documenta puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) utiles para validar la fidelidad de kernels generados frente a la implementacion de referencia de llama.cpp.
- Prototipado de asistentes de codigo en local: Qwen3-8B es un modelo generalista con capacidad de codigo; con 40,7 tok/s de decode a 2k de contexto resulta viable para autocompletado y explicacion de fragmentos en un entorno de desarrollo individual.
- Demostraciones y talleres sobre el ecosistema Loom: el repositorio incluye instrucciones de arranque con Lemonade y `loom-serve` que sirven como ejemplo reproducible de despliegue.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1410`) con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 43,6 | +1 % |
| Decode tok/s, contexto 2k | 40,7 | +1 % |
| Decode tok/s, contexto 32k | 21,8 | -5 % |
| Prefill tok/s, documento 1k | 1196,5 | -3 % |
| Prefill tok/s, documento 2k | 1216,6 | -1 % |
| Prefill tok/s, documento 8k | 847,3 | -23 % |
| Prefill tok/s, documento 16k | 797,9 | -17 % |
| Prefill tok/s, documento 32k | 693,9 | -8 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para `decode_2k`, una muestra para el resto); sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margenes dentro de +-3 % considerados empate. Medicion del 17 de diciembre de 2026 en un runner X2-LA03-S01-D01, Linux, `hrx-loom` desde `loom-port c78994a957` (hrx-system `4804a02`). Roofline no calculado.

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no se indica cifra explicita; el checkpoint es Q4_K_M de un modelo de 8.000 millones de parametros, lo que situa los pesos en torno a 5 GB, mas la cache KV para 32.768 tokens. En Strix Halo la memoria es unificada y compartida entre CPU y GPU.
- GPU objetivo: AMD Strix Halo (APU con grafica integrada Radeon), segun los runners DevLab empleados en las mediciones.
- GPU consumer: no hay datos de ejecucion en NVIDIA ni en GPUs AMD discretas; el paquete esta construido especificamente para el dispositivo `amdgpu://` de Loom.
- Despliegue: `loom-serve` desde `hrx-loom[hf]==0.3.0` (o compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3-8B-loom`), con la advertencia de que las versiones publicadas de Lemonade y `hrx-loom` 0.3.0 todavia no sirven estos programas.
- Throughput medido: 43,6 tok/s de decode con prompt corto; 21,8 tok/s con 32k de contexto; 1216,6 tok/s de prefill en documentos de 2k; 693,9 tok/s en documentos de 32k.
- Latencia: no se publica latencia por peticion; solo tasas de tokens por segundo.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom, Qwen3-8B Q4_K_M) | Qwen3-8B GGUF en llama.cpp ROCm | Qwen3-8B en vLLM (CUDA) |
|---|---|---|---|
| Parametros | 8.000 millones | 8.000 millones | 8.000 millones |
| Contexto | 32.768 tokens | 65.536 configurado en el benchmark | depende de la configuracion |
| Decode (prompt corto) | 43,6 tok/s | referencia (margen +1 % para Loom) | no disponible |
| Prefill 8k | 847,3 tok/s | referencia (Loom -23 %) | no disponible |
| Licencia | MIT | MIT | MIT |
| Hardware | AMD Strix Halo (ROCm) | AMD Strix Halo (ROCm) | NVIDIA (CUDA) |
| Estado | borrador de runtime | estable | estable |

No hay datos de otros modelos de 8.000 millones comparables en la informacion proporcionada; la comparativa se limita al mismo checkpoint servido por motores distintos.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port c78994a957` con backports del runtime; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit.
- Puertas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada de fidelidad numerica frente a la referencia de llama.cpp.
- Rendimiento inferior en prefill con documentos largos: -23 % en 8k y -17 % en 16k frente al mejor llama.cpp.
- Concurrencia de una sola peticion y salida maxima de 4.096 tokens: insuficiente para cargas multiusuario.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir soporte de function calling ni de modo thinking en este paquete.
- Idiomas no documentados en la informacion disponible; no se puede confirmar cobertura multilingue.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion proporcionada; aplican los riesgos habituales de un modelo de lenguaje de 8.000 millones cuantizado a 4 bits.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y del GGUF de bartowski, que pueden tener terminos propios.
- El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face, lo que sugiere que los ficheros pueden no estar disponibles o no haberse subido correctamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-8B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3-8B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit del paquete): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50024923072
