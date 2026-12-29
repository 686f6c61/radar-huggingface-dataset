# karwin7664/VX-P6-Uncensored-T5-Q5K-Q51

## Resumen

VX-P6-Uncensored-T5-Q5K-Q51 es una cuantizacion GGUF de clase Q5 (5,72 bits por peso) del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario karwin7664. El modelo base es una arquitectura MoE (mixture of experts) de Qwen con 176.943.899.520 parametros totales, y esta cuantizacion concreta ocupa 121,5 GB en el repositorio, repartidos en seis shards de GPU (90,76 GB) mas 28,80 GB de PLE residente en RAM cuantizado en IQ4_NL.

La ficha destaca por estar disenada especificamente para GPUs Volta (V100 de 16 GB) mediante el motor VoltaXceed, un fork de llama.cpp orientado a Tensor Cores de Volta, e incluye un borrador especulativo `mtp.vxd` de una capa (1,89 GB) que acelera la decodificacion. Segun el autor, el modelo entra al 99,1 % en VRAM en configuraciones de 6x V100-16GB (96 GB) y alcanza 151,89 tok/s en decodificacion con el borrador especulativo, lo que lo hace relevante para quienes despliegan modelos MoE grandes sobre hardware Volta de segunda mano en lugar de Ampere o Hopper.

El modelo soporta ingles, coreano y chino, usa la licencia qwen-community-1.0 y esta etiquetado como `uncensored`, lo que implica que se ha reducido o eliminado el filtrado de contenido del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en Qwen4exp; transformer con expertos dispersos |
| Parametros totales | 176.943.899.520 (~176,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor reporta prefill medido hasta 32K tokens) |
| Tipos de cuantizacion | Q5_K (gate/up), Q5_1 (down), F32 2D elevado a BF16, PLE en IQ4_NL; 5,72 bpw |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (6 shards) + borrador especulativo `mtp.vxd` (1,89 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con atencion transformer y un componente PLE (probablemente un modulo de embeddings o proyeccion de capa con parametros propios) que en esta cuantizacion se mantiene en RAM a precision IQ4_NL. La cuantizacion se realizo con una imatrix de calibracion de 300K tokens sobre la version sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), afinando los tipos Q5_K para las proyecciones gate/up y Q5_1 para las proyecciones down, y elevando todos los tensores 2D en F32 a BF16.

Incluye soporte de decodificacion especulativa mediante un borrador de una capa (`mtp.vxd`, fingerprint `5a393b88a1ee86be`) que el autor reporta con cero discrepancias respecto a la salida del modelo principal. La model card menciona tambien tecnicas de "speculative decoding" y "mtp" (multi-token prediction), orientadas a mejorar el throughput en GPUs Volta donde el prefill y el decode estan limitados por ancho de banda de memoria. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, coreano y chino.
- Razonamiento y generacion de codigo (heredados del modelo base Qwen, aunque sin benchmarks publicados en esta ficha).
- Modo sin censura: el autor elimina o reduce el filtrado de contenido del modelo original, permitiendo respuestas sobre temas restringidos.
- Decodificacion especulativa con borrador `mtp.vxd` para acelerar la inferencia.
- Compatibilidad con endpoints y servidores estilo OpenAI (`vx serve` con `--host` y `--port`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Despliegue en granjas de V100: el modelo cabe al 99,1 % en 6x V100-16GB (96 GB) y ofrece 151,89 tok/s en decodificacion, lo que permite reutilizar hardware Volta de segunda mano para servir un MoE de ~177B parametros sin migrar a Ampere o Hopper.
- Investigacion sobre modelos sin censura: util para estudiar comportamientos de modelos sin filtrado en tareas de red teaming, evaluacion de sesgos y analisis de seguridad de LLM.
- Generacion de texto en coreano y chino: el soporte nativo de ko y zh lo hace adecuado para aplicaciones de contenido o asistencia en esos idiomas, aunque sin benchmarks publicados que cuantifiquen la calidad.
- Servidor local compatible con API OpenAI: el comando `vx serve` expone un endpoint HTTP que puede integrarse en aplicaciones existentes que ya consumen la API de OpenAI.
- Decodificacion especulativa en produccion: el borrador `mtp.vxd` de una capa permite acelerar la generacion en escenarios de baja concurrencia, con cero discrepancias reportadas.
- Experimentacion con cuantizacion GGUF de alta calidad: la combinacion Q5_K/Q5_1 con PLE en IQ4_NL sirve de referencia para quienes cuantizan MoE grandes preservando precision.
- Fine-tuning o destilacion sobre el modelo cuantizado: el formato GGUF y la licencia comunitaria Qwen permiten derivados, sujeto a los terminos de la licencia.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en V100-SXM2-16GB a 1.053 MHz con un conjunto de 12 prompts y 512 tokens, KV en f16 y relajacion 0,30:

| Hardware y modo | Residencia en VRAM | Decodificacion (+ mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|---:|
| 6x V100-16GB (96 GB, 2 PIX x8 + 4 NV2, PP-6) | 99,1 % | 151,89 tok/s (2,32x) | 481,4 / 986,3 / 1.185,5 tok/s (27,7 s) |
| 4x V100-16GB NVLink (64 GB, PP-4, offload a RAM) | ~66 % | 65,50 tok/s | 380,0 / 719,9 / 829,6 tok/s (39,5 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 96 GB minimo para residencia casi total (99,1 % en 6x V100-16GB); 64 GB funciona con ~66 % en VRAM y offload a RAM (decodificacion cae a 65,50 tok/s).
- Reparto de memoria: 90,76 GB en shards de GPU mas 28,80 GB de PLE en RAM cuantizado en IQ4_NL (total 119,56 GB).
- GPUs recomendadas: 6x V100-SXM2-16GB con 2 enlaces PIX x8 y 4 NVLink 2, o 4x V100-16GB NVLink; tambien compatible con arquitecturas Turing, Ampere, Ada, Hopper y Blackwell mediante los forks de VoltaXceed (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) y con llama.cpp estandar.
- Cabe en GPU consumer: no. Incluso en RTX 4090 (24 GB) o RTX 5090 no entra; se requiere hardware de centro de datos o multiples GPUs.
- Opciones de despliegue: VoltaXceed (>= v0.1.3, con AVX2 inline Q5_K y prefill en Tensor Cores Volta), CUDAXceed como hub unificado, y llama.cpp estandar para compatibilidad GGUF.
- Latencia y throughput: 151,89 tok/s en decodificacion con 6x V100 y borrador mtp; 27,7 s para prefill de 32K; 65,50 tok/s con 4x V100 y offload.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T5-Q5K-Q51 | 176,9B (MoE) | no disponible | 151,89 tok/s (6x V100, decodificacion) | qwen-community-1.0 | Hugging Face, GGUF |
| karwin7664/VX-P6-NL3-XXS | no disponible | no disponible | no disponible | no disponible | Hugging Face (46,5 GB GPU + 28,8 GB PLE) |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | misma base | no disponible | no disponible | no disponible | Hugging Face |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | misma base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de otros autores de la misma categoria.

## Limitaciones y advertencias

- Version sin censura: se ha eliminado o reducido el filtrado del modelo base, por lo que puede generar contenido sensible, ofensivo o no seguro; no es adecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no hay benchmarks publicados sobre fidelidad o tasa de alucinacion; al ser una cuantizacion Q5 con PLE en IQ4_NL, puede haber degradacion de calidad respecto al modelo original.
- Limitaciones de contexto: la longitud de contexto oficial no esta documentada; las mediciones de prefill llegan a 32K, pero no se garantiza un rendimiento uniforme por encima de esa longitud.
- Idiomas: solo ingles, coreano y chino; no se declara soporte de espanol ni de otros idiomas.
- Licencia: qwen-community-1.0 impone condiciones comunitarias; el uso comercial puede estar restringido segun los terminos de dicha licencia (consultar LICENSE del repositorio).
- Hardware: requiere 96 GB de VRAM para rendimiento optimo; la configuracion de 64 GB con offload pierde mas del 55 % de throughput.
- Dependencia de herramientas: el rendimiento maximo reportado depende de VoltaXceed >= v0.1.3 y del borrador `mtp.vxd`; con llama.cpp estandar no se garantizan las cifras publicadas.
- Mantenimiento: repositorio de autor independiente (karwin7664), con 0 likes y 1.260 descargas; la cadena de custodia del modelo base y del proceso de cuantizacion no es verificable publicamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantizacion GGUF previa: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed (V100): https://github.com/wjsghk7664/VoltaXceed
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Setup interactivo de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Perfil del autor en X: https://x.com/CudaXceed
- Variante compacta 48 GB VRAM: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
