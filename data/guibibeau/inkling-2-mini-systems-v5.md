# guibibeau/Inkling-2-Mini-Systems-v5

## Resumen

Inkling-2-Mini-Systems-v5 es un ajuste fino (post-entrenamiento) del modelo base Inkling-2-Mini, publicado por el usuario guibibeau en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto orientado a razonamiento y a la generacion de kernels de GPU (CUDA y Triton) para arquitecturas Blackwell SM120, ademas de tareas de ingenieria de software y auditoria de seguridad defensiva. El modelo parte de una arquitectura recurrente con bucle (`Inkling2LoopForConditionalGeneration`) y un total de 26.388.646.440 parametros segun los pesos en safetensors, distribuidos en un repositorio de 20,2 GB.

La relevancia de esta version radica en su metodologia de entrenamiento: un post-entrenamiento con "Lossless BF16 Guided-STaR + On-Policy Long-CoT RFT" sobre tan solo 303 trayectorias verificadas en hardware. El autor afirma que el ajuste solo modifica 20,5 millones de parametros de atencion en BF16 nativo, sin tocar los expertos cuantizados en NVFP4/MXFP8 ni los controladores de bucle, y que el resultado mejora al modelo base en los tres niveles de KernelBench-Verified sin olvido catastrofico.

El modelo esta disenado para ejecutarse en una sola GPU (NVIDIA RTX PRO 6000 Blackwell SM120 de 98 GB) y combina cuantizaciones NVFP4, MXFP8 y BF16. Su enfoque es eminentemente tecnico: generacion de codigo de bajo nivel, razonamiento de cadena larga (long-CoT) y tareas de ingenieria de sistemas, mas que conversacion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con bucle (`Inkling2LoopForConditionalGeneration`), cuantizacion mixta NVFP4 + MXFP8 + BF16 |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8, BF16 (pesos base); LoRA BF16 de atencion en el ajuste |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit, modelopt) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer con mecanismo de bucle recurrente (`inkling2_loop`), en la que los controladores de bucle gestionan iteraciones de razonamiento. Los pesos se distribuyen en una mezcla de precisiones: expertos en NVFP4 y MXFP8 junto con componentes en BF16. El ajuste v5 congela los expertos cuantizados y los controladores de bucle, y entrena unicamente un adaptador LoRA de rango 32 sobre la atencion en BF16 nativo (20,5 millones de parametros), que posteriormente se fusiona de forma "lossless" (sin recuantizacion).

El entrenamiento combina Guided-STaR (Self-Taught Reasoner) con RFT (Rejection Fine-Tuning) on-policy sobre cadenas de razonamiento largas (long-CoT). El conjunto de datos consta de 303 trayectorias verificadas en hardware, provenientes de los datasets `guibibeau/blackwell-m5-verified-kernels` y `guibibeau/verified-swe-cyber-code`. El autor documenta un ablation completo de v1 a v5 que aisla fallos como el colapso de CoT por resumenes cortos, la perturbacion de controladores de bucle o la recuantizacion de expertos MoE. La innovacion principal es demostrar que un ajuste exclusivo de atencion en BF16, sin tocar los expertos cuantizados, puede mejorar el rendimiento en generacion de kernels manteniendo el razonamiento nativo sin forzar prefill.

## Capacidades

- Generacion de texto y razonamiento de cadena larga (long-CoT) con modo de "thinking" nativo (`<|content_thinking|>`).
- Generacion de kernels CUDA C++ y Triton optimizados para GPU Blackwell SM120, incluyendo fusion de epilogos y arquitecturas neuronales completas.
- Razonamiento matematico de competicion (evaluado en AIME 2025).
- Generacion y resolucion de codigo de nivel frontier (LiveCodeBench v6, incluyendo Hard).
- Ingenieria de software multi-archivo y de largo horizonte (SWE de 3 ficheros, repositorios cruzados).
- Auditoria de seguridad defensiva multi-vulnerabilidad en Python, C++20 (con ASan/UBSan) y Node.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, evidenciado por tareas de largo horizonte SWE y cyber, aunque no se documenta un framework de agentes.
- Capacidades multilingues: no disponible.
- Capacidad especial: ejecucion verificada de kernels en hardware real y control de `reasoning_effort` configurable (0.0 a 0.99).

## Casos de uso

- Generacion de kernels CUDA/Triton para produccion: el modelo puede escribir kernels `load_inline` optimizados para SM120 y fusionar epilogos, adecuado porque fue entrenado especificamente sobre trayectorias verificadas en hardware Blackwell y mejora al base en `fast_1` y speedup geometrico en los tres niveles de KernelBench.
- Optimizacion de rendimiento en pipelines de ML: dado que el modelo razona sobre speedup geometrico y compilacion, se puede emplear para proponer y validar variantes de kernels antes de integrarlas en un pipeline de entrenamiento o inferencia.
- Resolucion de bugs en repositorios multi-modulo: con capacidad de SWE de largo horizonte (pass@1 del 60% en repos de 3 ficheros), resulta util para tareas de parcheo cruzado entre modulos en Python, C++20 y Node.
- Auditoria de seguridad defensiva: el modelo detecta multiples vulnerabilidades en repositorios (pass@3 del 88% en el benchmark de cyber audit), por lo que encaja en revisiones de codigo automatizadas con compilacion instrumentada (ASan/UBSan).
- Razonamiento matematico asistido: con un 76,7% en AIME 2025 y cadenas de razonamiento mas concisas que el base (14,6k frente a 19,8k caracteres medianos), sirve para tutoria o verificacion de problemas de competicion.
- Generacion de codigo de competicion y frontier: con un 54,9% global y 23,8% en Hard en LiveCodeBench v6, es adecuado para asistentes de programacion orientados a algoritmia avanzada.
- Evaluacion de modelos en entornos de un solo GPU: al caber en una RTX PRO 6000 Blackwell de 98 GB, permite prototipar y validar tecnicas de post-entrenamiento sin infraestructura multi-GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparados con el modelo base pristino bajo prompts y arneses identicos:

| Benchmark | Base Inkling-2-Mini | Systems-v5 | Delta |
|---|---|---|---|
| KernelBench-Verified L1 (100, TF32, 4-dist) | 95% comp / 70% 4-dist / 36% fast_1 / 0.998x geo | 95% comp / 68% 4-dist / 40% fast_1 / 1.065x geo | +4,0% fast_1, +6,7% geo |
| KernelBench-Verified L2 (100, TF32, 4-dist) | 88% comp / 65% 4-dist / 40% fast_1 / 0.938x geo | 94% comp / 68% 4-dist / 48% fast_1 / 0.952x geo | +8,0% fast_1, +6,0% comp, +3,0% 4-dist |
| KernelBench-Verified L3 (50 arqs. completas) | 76% comp / 58% 4-dist / 20% fast_1 / 0.652x geo | 86% comp / 68% 4-dist / 34% fast_1 / 0.799x geo | +14,0% fast_1, +10,0% 4-dist, +22,5% geo |
| AIME 2025 (30 problemas) | 21/30 (70,0%, med 19,8k CoT) | 23/30 (76,7%, med 14,6k CoT) | +6,7% |
| LiveCodeBench v6 (175) | 94/175 (53,7%, Hard 20,0%) | 96/175 (54,9%, Hard 23,8%) | +1,2% global, +3,8% Hard |
| SWE largo horizonte 3 ficheros (25) | 52,0% / 68,0% / 72,0% (p@1/2/3) | 60,0% / 72,0% / 76,0% | +8,0% p@1, +4,0% p@3 |
| Cyber audit 3 ficheros (25) | 56,0% / 72,0% / 80,0% | 60,0% / 80,0% / 88,0% | +8,0% p@2 y p@3 |
| SWE held-out (84, Py 3.14 / C++20 / Node 24) | 45,2% p@1 / 56,0% p@2 | 44,0% p@1 / 58,3% p@2 | +2,3% p@2 |
| Cyber defensivo held-out (60) | 50,0% p@1 / 61,7% p@2 | 51,7% p@1 / 60,0% p@2 | +1,7% p@1 |
| Mensa Norway Visual IQ (35) | IQ 118 | IQ 115 | -3 (dentro de 1 item) |

Nota del autor sobre L1: con `workers=6, timeout=120s` la compilacion concurrente de `nvcc` produjo timeouts espurios; los numeros limpios se obtuvieron con `workers=3, timeout=240s`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base ocupa 19 GB en NVFP4 + MXFP8 + BF16; el repositorio completo pesa 20,2 GB. El autor lo ejecuta en una unica GPU de 98 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell SM120 (98 GB) es el entorno de referencia. Los kernels generados estan orientados a SM120, por lo que GPUs anteriores (Ampere, Hopper) no aprovecharian las optimizaciones especificas.
- Cabe en consumer GPU: no disponible; el modelo esta pensado para una GPU profesional Blackwell de 98 GB, no para GPUs de consumo.
- Opciones de despliegue: no se documentan en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El autor usa CUDA y Triton con compilacion `nvcc` en linea.
- Latencia y throughput: no disponibles. El modelo controla `reasoning_effort` (0,6 para kernels/codigo/SWE/cyber, 0,9 para AIME, 0,99 para IQ visual), lo que influye en la longitud de CoT y por tanto en el coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Systems-v5 | 26,4B | no disponible | Kernels GPU Blackwell, SWE, cyber | Apache 2.0 | Hugging Face (163 descargas) |
| Inkling-2-Mini (base) | 26,4B (misma base) | no disponible | Razonamiento general long-CoT | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de la misma categoria en la informacion proporcionada; la unica comparacion publicada es contra el modelo base.

## Limitaciones y advertencias

- Modelo de nicho: el ajuste esta especializado en kernels Blackwell SM120, SWE y cyber; su rendimiento en conversacion general o dominios ajenos no esta documentado.
- Riesgo de alucinacion: no cuantificado por el autor; los benchmarks son de ejecucion verificada, pero no se reportan tasas de alucinacion en texto libre.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la model card esta en ingles y no se declaran capacidades multilingues.
- Longitud de contexto: no documentada, lo que dificulta planificar cargas de trabajo con entradas largas.
- Dependencia de hardware: los kernels generados apuntan a SM120 (Blackwell); en otras arquitecturas el rendimiento puede degradarse y las optimizaciones no aplican.
- Protocolo de evaluacion sensible: el propio autor documenta que la compilacion concurrente con `nvcc` genera timeouts espurios, por lo que los resultados pueden variar segun la configuracion de workers y timeouts.
- Regresion menor en IQ visual (de 118 a 115) y en SWE held-out p@1 (de 45,2% a 44,0%), aunque dentro del margen declarado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets subyacentes deben verificarse por separado.
- Repositorio con pocas descargas (163) y 7 likes: ecosistema limitado, sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v5
- Dataset de kernels verificados: https://huggingface.co/datasets/guibibeau/blackwell-m5-verified-kernels
- Dataset de codigo SWE/cyber verificado: https://huggingface.co/datasets/guibibeau/verified-swe-cyber-code
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
