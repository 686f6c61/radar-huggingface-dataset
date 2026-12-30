# FQsa/orvex

## Resumen
Orvex 0.1.9 no es un modelo de lenguaje en el sentido habitual: es un repositorio de codigo fuente (C++20) que implementa un runtime de tensores y autograd con interfaz en C, un paquete Python basado en NumPy y dos herramientas experimentales de entrenamiento de modelos de lenguaje. Lo desarrolla el usuario FQsa y se publica bajo licencia Apache 2.0. El repositorio de Hugging Face actua como espejo del codigo alojado en GitHub; segun la propia model card, "los pesos del modelo se suministran por separado".

Su relevancia radica en que ofrece una alternativa ligera y portable para entrenar e inferir transformers pequenos (modelo de bytes con vocabulario de 256 entradas, adaptadores LoRA, QLoRA en INT4 y carga de checkpoints Qwen2-style en safetensors) sin depender de PyTorch. Incluye soporte de backend Metal en macOS, backend CPU con BLAS dinamico en Linux y una implementacion de GRPO para ajuste por refuerzo con recompensa por coincidencia exacta de posiciones.

La model card documenta mediciones en un Apple M4 con PyTorch 2.13.0 MPS (30 cargas emparejadas, throughput sostenido y memoria), pero no publica resultados de benchmarks de calidad de modelos de lenguaje ni pesos entrenados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de tensores y autograd en C++20; herramientas de entrenamiento de transformers causales (estilo Qwen2 y Qwen3.5-4B con capas DeltaNet y atencion completa) |
| Parametros totales | No disponible (el repositorio no contiene pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los ejemplos usan seq-len de 8 y 16; el soporte depende del checkpoint cargado) |
| Tipos de cuantizacion | INT4 (QLoRA), F32, F16 y BF16 en carga de safetensors (convertidos a FP32) |
| Idiomas soportados | Ingles y arabe (etiquetas de la model card); el modelo de bytes admite datos arbitrarios |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con soporte de shards indexados), checkpoints propios ORVEX002 y ORVEX001, adaptadores safetensors |

## Arquitectura y entrenamiento
Orvex implementa un sistema de autograd con tensores, broadcasting, atencion, convoluciones, optimizadores y bloques `no_grad` anidados. Expone una interfaz C estable (cabecera `include/orvex/abi.h`) que serializa el acceso al workspace compartido, y una capa Python sobre NumPy (`import orvex`) con la que se construyen tensores con `requires_grad=True` y se ejecuta `backward()`. El backend macOS usa Accelerate y Metal; el backend Linux carga una biblioteca BLAS de forma dinamica con un fallback por tiles.

Las herramientas de entrenamiento (`orvex-train`) soportan tres modos: preentrenamiento (`cp`, actualiza el transformer base, embeddings y cabeza de salida), ajuste fino (`finetune`, actualiza adaptadores de bajo rango y la cabeza) y refuerzo (`rl`) con GRPO. En GRPO, la recompensa es la fraccion de posiciones de referencia coincidentes exactamente hasta el limite de rollout; la perdida combina ventajas normalizadas por grupo, una razon de politica recortada y una penalizacion KL frente a una copia congelada. Los log-ratios estan acotados por estabilidad numerica y, si todas las recompensas del grupo son iguales, la ventaja relativa es cero y el CLI informa `updates=0`. El cargador de modelos Qwen2-style lee `config.json`, `tokenizer.json` y `model.safetensors` (con comprobacion de indice de shards) y convierte F32, F16 o BF16 a FP32. Para Qwen3.5-4B, `orvex-qwen35` apunta a la configuracion con 24 capas gated DeltaNet y 8 capas de atencion completa. No se documentan volumenes de tokens de entrenamiento ni el uso de RLHF o DPO clasicos.

## Capacidades
- Inferencia y entrenamiento de transformers causales pequenos con vocabulario de bytes (256 entradas) o con directorios compatibles con Qwen2-style.
- Ajuste fino con LoRA y QLoRA (INT4) sobre checkpoints externos.
- Ajuste por refuerzo con GRPO y recompensa por coincidencia exacta de posiciones.
- Autograd completo: retropropagacion, broadcasting, atencion, convoluciones y optimizadores, con soporte de `no_grad` anidado.
- Interfaz dual: biblioteca C compartida y paquete Python sobre NumPy, sin dependencia de PyTorch para la ejecucion.
- Tokenizador BPE integrado con soporte de simbolos de nivel de byte y tokens anadidos.
- Carga de pesos en safetensors con shards indexados y conversion a FP32.
- Backends GPU (Metal en macOS) y CPU (BLAS dinamico o fallback por tiles en Linux).
- Generacion de texto autocompletado (ejemplo documentado: prompt "The capital of France is" y prompt en arabe "تشرق الشمس من" con 6 tokens nuevos).

## Casos de uso
- Entrenamiento de prototipos de lenguaje de pequena escala: usar `orvex-train --mode cp` con corpus propio en bytes para validar arquitectura, tokenizador y curva de perdida antes de escalar a frameworks mayores.
- Ajuste fino eficiente de modelos Qwen2-style en entornos sin PyTorch: cargar un directorio local con `--hf-dir` y aplicar LoRA (`--mode lora`) guardando el adaptador en safetensors.
- Ajuste por refuerzo en tareas verificables: GRPO con recompensa por coincidencia exacta de posiciones encaja en tareas como completar plantillas, generar secuencias de una gramatica fija o copiar campos estructurados.
- Evaluacion de backend GPU: el informe PUB10 de pruebas GPU compara throughput sostenido y memoria frente a PyTorch MPS en Apple M4, util para decidir si el runtime cubre las necesidades de un pipeline de experimentacion.
- Educacion e investigacion sobre autograd: el codigo C++20 con interfaz C y el paquete Python sirven para ensenar implementacion de retropropagacion, LoRA y GRPO sin la complejidad de una libreria completa.
- Integracion embebida en aplicaciones C/C++: la interfaz ABI permite enlazar inferencia de modelos pequenos en aplicaciones nativas sin dependencias de Python.
- Generacion multilingue ligera: el soporte de tokens en arabe y el tokenizador BPE integrado permiten probar generacion controlada en contextos reducidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente referencia un informe de comparacion GPU en Apple M4 con PyTorch 2.13.0 MPS que cubre throughput sostenido, memoria y 30 cargas emparejadas, junto con el archivo de mediciones en bruto.

## Requisitos de hardware
- VRAM estimada: no disponible para pesos de modelo (el repositorio no incluye checkpoint); la carga de safetensors requiere memoria adicional para los pesos convertidos a FP32 y transpuestos.
- GPU recomendadas: no disponible; las pruebas documentadas se realizaron en Apple M4 con Metal.
- GPU de consumo: el backend Metal funciona en Apple Silicon; no se documentan pruebas con GPU NVIDIA o AMD.
- Opciones de despliegue: compilacion con CMake 3.20+ y C/C++20, herramientas CLI (`orvex-train`, `orvex-speed`, `orvex-update`) y paquete Python `orvex-ai` instalado desde PyPI o desde fuente.
- Latencia y throughput: no disponibles mas alla del informe de pruebas GPU en Apple M4.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orvex 0.1.9 | Runtime de tensores y entrenamiento en C++20 | No disponible | Determinado por checkpoint | Apache 2.0 | GitHub, PyPI, espejo en Hugging Face |
| PyTorch | Framework de deep learning | No aplica | No aplica | BSD-3-Clause | Ampliamente disponible |
| llama.cpp | Runtime de inferencia LLM en C/C++ | No aplica | Determinado por modelo | MIT | GitHub |
| TinyGrad | Framework minimalista de autograd | No aplica | No aplica | MIT | GitHub |

La comparacion con frameworks es aproximada: Orvex incluye herramientas de entrenamiento especificas (LoRA, QLoRA, GRPO) que otros runtimes de inferencia no ofrecen, pero carece del ecosistema de modelos y backends de PyTorch.

## Limitaciones y advertencias
- El repositorio de Hugging Face no contiene pesos de modelo: solo espeja codigo fuente; los pesos se suministran por separado.
- El tamano del repo es de 0.0 GB, lo que confirma la ausencia de artefactos de modelo.
- Sin resultados de benchmarks de calidad: no puede evaluarse el rendimiento del modelo frente a alternativas.
- La recompensa de GRPO mide coincidencia exacta de posiciones y no calidad de escritura ni razonamiento, segun la propia documentacion.
- Los checkpoints ORVEX002 reinician el estado del optimizador, el numero de paso y el generador aleatorio al reanudar; los ORVEX001 solo almacenan pesos entrenables.
- El cargador de Qwen2-style convierte tensores F32, F16 y BF16 a FP32, con el consiguiente aumento de memoria.
- El tokenizador BPE integrado puede diferir de otros tokenizadores en normalizacion personalizada, pre-tokenizacion y plantillas de chat.
- El uso directo de C++ requiere coordinacion manual al compartir arenas; la interfaz C serializa el acceso al workspace, pero la API C++ no.
- El paquete Python publicado en PyPI tiene un historial de versiones propio, distinto del codigo reflejado en el repositorio.
- Idiomas soportados limitados a ingles y arabe segun las etiquetas, aunque el modelo de bytes acepta datos arbitrarios.
- Codigo experimental: las herramientas de entrenamiento y el soporte Qwen3.5-4B se describen como experimentales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FQsa/orvex
- Codigo fuente en GitHub: https://github.com/Fq-sa/orvex
- Paquete Python en PyPI: https://pypi.org/project/orvex-ai/
- Informe de pruebas GPU en arabe: https://github.com/Fq-sa/orvex/releases/download/v0.1.9/Orvex_GPU_Comparison_AR.pdf
- Archivo de mediciones GPU: https://github.com/Fq-sa/orvex/releases/download/v0.1.9/Orvex_GPU_Comparison_Evidence.zip
- Instrucciones de pruebas GPU: https://github.com/Fq-sa/orvex/blob/v0.1.9/benchmarks/GPU_AUDIT.md
- Configuracion de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
