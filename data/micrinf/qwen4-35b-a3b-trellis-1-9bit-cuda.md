# Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-1.9bit-Cuda es una cuantización extrema de 1,9 bits del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos), publicada por Micrinf. Emplea el formato propietario Trellis, pensado para el runtime Micrinf, y reduce el cuerpo de pesos (expertos más capas densas) a 9,8 GB, con un total en disco de 34,2 GB que incluye una tabla n-gram de 21,1 GB y un cabezal MTP de 0,46 GB.

El objetivo es ejecutar un MoE de 35B en hardware de consumo: NVIDIA Jetson AGX Thor en modo Resident (todo el modelo en memoria) y RTX 30xx o superior en modo Offload (almacén de expertos en RAM del sistema y expertos más usados en VRAM), con un mínimo declarado de RTX 3080 de 10 GB y 16 GB de RAM. El runtime expone una API local compatible con OpenAI y Anthropic, lo que permite conectar herramientas de programación.

Es relevante porque demuestra que una cuantización por debajo de 2 bits con decodificación especulativa y una tabla n-gram auxiliar puede mantener una fidelidad razonable frente al BF16 de referencia: según la métrica propia KLD-11 del autor, obtiene KLD 0,3540 y 80,0 % de acuerdo top-1, frente a 0,4079 y 77,8 % de Unsloth UD-IQ1_S con el mismo tamaño de pesos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con cuantización Trellis por capas y decodificación especulativa MTP |
| Parámetros totales | 35.000 millones (35B), según el nombre del modelo base |
| Parámetros activos | 3.000 millones (3B), según el nombre del modelo base |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Trellis 1,9 bits: registros de expertos de 1,0 y 1,25 bits, pesos densos de 384 bits, proyecciones hyper-connection convertidas a INT8 (grupo 128) en carga, tabla n-gram de 8 bits, embedding en `embed-c8b/` |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato Trellis propietario de Micrinf: `d4p-rows4/` (almacén de expertos, 7,80 GB), `dense-remote.safetensors` (2,00 GB), tabla n-gram (21,1 GB + 2,2 GB en nivel residente), MTP (0,46 GB), `embed-c8b/` (0,51 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Micrinf no ha reentrenado los pesos: aplica su esquema Trellis, que comparte asignación de bits, escalas, signos, hashing y orden de filas con la edición Mac 1.9bit-Mac, diferenciándose solo en el libro de códigos. La edición CUDA usa el libro de códigos `mul1` con escalado por tasa de bits, una tabla n-gram Trellis de 8 bits y cabezales de salida `korean` y `global` en un mismo archivo.

Las innovaciones técnicas destacables son tres. Primero, kernels densos directos que ejecutan los pesos no expertos directamente desde sus códigos en la GPU, sin descompresión previa. Segundo, un almacén de expertos en disco o RAM con carga selectiva en VRAM (Offload), que permite que el modelo quepa en una GPU de 10 GB. Tercero, decodificación especulativa mediante un cabezal MTP (multi-token prediction) de 0,46 GB y una tabla n-gram de 21,1 GB que acelera la generación. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en coreano e inglés, con cabezales de salida separados para cada idioma.
- Razonamiento y conversación multi-turno heredados del modelo base Qwen4-35B-A3B.
- Generación de código y matemáticas (el modelo base está orientado a tareas de código y agente, según los dominios evaluados por el autor: code, math, agentic).
- Decodificación especulativa integrada mediante cabezal MTP y tabla n-gram, que acelera la inferencia.
- API local compatible con OpenAI y Anthropic, lo que habilita tool calling y function calling a través del runtime Micrinf.
- Ejecución en modo Resident (Jetson AGX Thor) y Offload (RTX 30xx o superior con 16 GB de RAM del sistema).
- Capacidades de agente y razonamiento multi-paso: el autor incluye dominios `agentic` y `multichat` en su evaluación KLD-11, lo que indica soporte para flujos de agente.
- No se indica soporte de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente de programación local en estación de trabajo: con una RTX 3080 de 10 GB y 16 GB de RAM, el modo Offload permite conectar herramientas de código (estilo Copilot o Claude Code) a la API local compatible con OpenAI y Anthropic, sin enviar datos a la nube.
- Inferencia en el borde con Jetson AGX Thor: el modo Resident mantiene los 9,8 GB de pesos base en memoria, adecuado para robots, vehículos o dispositivos industriales que necesitan un LLM de 35B sin conexión.
- Atención al cliente en coreano e inglés: los cabezales `korean` y `global` permiten atender conversaciones multi-turno en ambos idiomas con un único modelo y una huella de VRAM reducida.
- Generación de código en pipelines de CI/CD: la API compatible con OpenAI permite integrar el modelo en scripts de revisión de código o generación de tests, siempre que el entorno tenga una GPU RTX 30xx o superior.
- Prototipado de agentes autónomos: el dominio `agentic` evaluado por el autor y el soporte de tool calling mediante la API local lo hacen apto para pruebas de agentes multi-paso en local antes de escalar a modelos mayores.
- Evaluación de cuantizaciones extremas: investigadores que comparan técnicas de compresión (Trellis frente a GGUF IQ1/IQ2 de Unsloth o GSQ-RCO de ISTA) pueden usar este modelo como referencia de 1,9 bits con métricas KLD-11 publicadas.
- Despliegue en entornos con restricciones de memoria: equipos con 10 GB de VRAM y 16 GB de RAM pueden ejecutar un MoE de 35B, algo inviable con cuantizaciones de 4 bits o superiores.

## Benchmarks y rendimiento

El autor publica su propia métrica KLD-11: 382 documentos en 11 dominios (ko, en, wiki, chat, code, math, agentic, multi, long, web, multichat) y vocabulario completo, comparando la distribución del motor frente a vLLM BF16 con los 63 tokens más probables y un cubo para el resto. Valores más bajos de KLD y mayor acuerdo top-1 indican mayor fidelidad al BF16.

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Acuerdo top-1 |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8 % |
| **Micrinf 1.9bit-Cuda** | **9,8 GB** | **0,3540** | **80,0 %** |
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8 % |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8 % |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8 % |
| Micrinf 2.5bit-Cuda | 12,6 GB | 0,1943 | 85,1 % |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1 % |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5 % |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4 % |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6 % |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0 % |
| Micrinf 3.8bit-Cuda | 20,2 GB | 0,0875 | 91,0 % |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8 % |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La tabla anterior es una comparativa de fidelidad frente a BF16, no de capacidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: en modo Resident, los 9,8 GB de pesos base más la tabla n-gram residente (2,2 GB) y el cabezal MTP (0,46 GB), lo que exige aproximadamente 12-13 GB de memoria de GPU. En modo Offload, la VRAM necesaria se reduce al conjunto de expertos más usados más los pesos densos.
- GPU recomendadas: NVIDIA Jetson AGX Thor (modo Resident), RTX 3080 de 10 GB o superior en modo Offload. No se especifican modelos A100 ni H100, aunque el runtime CUDA debería soportarlos por compatibilidad de arquitectura.
- Cabe en GPU de consumo: sí, en RTX 3080 de 10 GB (Offload) con 16 GB o más de RAM del sistema. En RTX 4090 de 24 GB cabe en modo Resident con margen.
- Opciones de despliegue: exclusivamente el runtime Micrinf v0.3.4 o superior (`micrinf serve`), que expone API compatible con OpenAI y Anthropic. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato Trellis es propietario.
- Latencia y throughput: no disponibles. El autor menciona decodificación especulativa mediante MTP y tabla n-gram, pero no publica cifras de tokens por segundo.
- Almacenamiento: 34,2 GB en disco, de los cuales 21,1 GB corresponden a la tabla n-gram.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KLD-11) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Micrinf 1.9bit-Cuda | 35B totales / 3B activos | No disponible | 0,3540 KLD / 80,0 % top-1 | Apache 2.0 | Hugging Face, runtime Micrinf |
| Unsloth UD-IQ1_S (GGUF) | 35B totales / 3B activos | No disponible | 0,4079 KLD / 77,8 % top-1 | Apache 2.0 (heredada) | Hugging Face, llama.cpp y derivados |
| Unsloth UD-IQ2_XXS (GGUF) | 35B totales / 3B activos | No disponible | 0,2834 KLD / 81,8 % top-1 | Apache 2.0 (heredada) | Hugging Face, llama.cpp y derivados |
| ISTA GSQ-RCO IQ2_S (GGUF) | 35B totales / 3B activos | No disponible | 0,2837 KLD / 81,5 % top-1 | Apache 2.0 (heredada) | Hugging Face, llama.cpp y derivados |
| Micrinf 2.5bit-Cuda | 35B totales / 3B activos | No disponible | 0,1943 KLD / 85,1 % top-1 | Apache 2.0 | Hugging Face, runtime Micrinf |

La ventaja de Micrinf 1.9bit-Cuda frente a Unsloth UD-IQ1_S es una mejor fidelidad (0,3540 frente a 0,4079 de KLD) con el mismo tamaño de pesos base (9,8 GB). Frente a UD-IQ2_XXS (11,9 GB, KLD 0,2834), Micrinf 1.9bit-Cuda ocupa menos espacio pero pierde fidelidad. La desventaja principal es la dependencia del runtime propietario Micrinf, frente a la portabilidad de los GGUF.

## Limitaciones y advertencias

- Licencia Apache 2.0: permite uso comercial, pero el formato de pesos es propietario y requiere el runtime Micrinf, cuya licencia y condiciones de uso no se detallan en la información disponible.
- Idiomas limitados a coreano e inglés: no hay soporte declarado para castellano ni otros idiomas, lo que restringe su uso en España sin evaluación adicional.
- Riesgo de alucinación elevado por la cuantización extrema: con 1,9 bits y un acuerdo top-1 del 80 % frente a BF16, uno de cada cinco tokens más probables difiere del modelo de referencia. No es adecuado para tareas que exijan precisión máxima sin validación.
- Dependencia de versión: requiere Micrinf v0.3.4 o superior; las versiones anteriores no pueden abrir los registros de 1,0 y 1,25 bits ni los pesos densos de 384 bits.
- Sesgos conocidos: no disponibles. Al ser una cuantización del modelo base, hereda los sesgos de Qwen4-35B-A3B, que no se documentan en la ficha.
- Limitación de contexto: no se especifica la longitud de contexto soportada; el modo Offload con almacén de expertos en RAM puede añadir latencia en contextos largos.
- Requisito de hardware específico: el modo Offload necesita 16 GB o más de RAM del sistema además de la GPU; el modo Resident está pensado para Jetson AGX Thor.
- La métrica KLD-11 es una evaluación propia del autor, no un benchmark independiente, y mide fidelidad frente a BF16, no calidad de tarea.
- No hay soporte de visión, audio ni modo de razonamiento extendido documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Cuda
- Repositorio del runtime Micrinf: https://github.com/Micrinf/micrinf
- Documentación CUDA del runtime: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Edición Mac equivalente: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac
- Edición 2.5bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda
- Edición 3.8bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
