# Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-2.5bit-Cuda es una cuantización de 2,5 bits del modelo MoE Qwen/Qwen4-35B-A3B, publicada por Micrinf el 12 de diciembre de 2026. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B. Esta edición emplea un formato propietario de cuantización denominado Trellis, basado en un códec de código vectorial (codebook) con escalado alfa por tasa de bits y trellis con terminación tail-biting, orientado a ejecución local en GPU NVIDIA.

La relevancia de esta variante radica en que comprime los pesos principales del modelo a 12,6 GB (frente a los aproximadamente 70 GB en BF16), lo que permite ejecutar un MoE de 35B en tarjetas consumer como una RTX 3080 de 10 GB mediante offload de expertos a RAM del sistema, o de forma residente en una Jetson AGX Thor. El repositorio completo ocupa 37,0 GB e incluye una tabla n-gram de 21,1 GB para decodificación especulativa y cabezales MTP, además de dos cabezales de salida (`korean` y `global`) en un mismo archivo.

La ficha se publica bajo licencia Apache 2.0, con idiomas declarados coreano e inglés, y depende del runtime Micrinf v0.3.3 o superior, ya que las revisiones anteriores no pueden abrir el formato mul1 de esta edición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2,5 bits (codebook mul1, escalado alfa por tasa, tail-biting trellis, pasos de 7 y 8 bits); expertos en trellis 10,30 GB; densos/lm_head/MTP en trellis mul1 8 bits 2,33 GB; proyecciones hyper-connection convertidas a INT8 grupo 128 al cargar; embeddings en `embed-c8b/` transmitidos desde SSD |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Trellis propietario (librería `trellis`); no es safetensors ni GGUF estándar |
| Tamano del repositorio | 37,0 GB (pesos base 12,6 GB; tabla n-gram 21,1 GB; MTP 0,46 GB) |
| Runtime requerido | Micrinf v0.3.3 o superior (Linux CUDA) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Descargas | 25 |
| Fecha de creacion | 2026-12-12 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, según la convención de nombres del modelo base Qwen4-35B-A3B. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica de esta edición reside en el esquema de cuantización Trellis. Los expertos se almacenan en formato trellis con un codebook `mul1` y escalado alfa específico por tasa de bits, con trellis tail-biting y pasos de 7 y 8 bits, ocupando 10,30 GB. Los pesos densos, el `lm_head` y el módulo MTP se almacenan en trellis `mul1` de 8 bits (2,33 GB) y se ejecutan directamente desde sus códigos en GPU mediante kernels dense directos, sin copia en FP16. Las proyecciones hyper-connection se convierten a INT8 con grupo de 128 al cargar, y la tabla de embeddings se transmite desde SSD (`embed-c8b/`). Adicionalmente, el repositorio incluye una tabla n-gram en trellis de 8 bits con registros de 132 bytes (21,1 GB, más 2,2 GB de nivel residente) para decodificación especulativa, y un módulo MTP de 0,46 GB con expertos y densos en trellis. El archivo de `lm_head` contiene dos cabezales, `korean` y `global`, en un mismo fichero.

## Capacidades

- Generación de texto en coreano e inglés, con cabezales de salida diferenciados (`korean` y `global`) para cada idioma.
- Decodificación especulativa mediante tabla n-gram en trellis de 8 bits y módulo MTP, orientada a reducir la latencia de inferencia.
- Ejecución de pesos densos directamente desde códigos cuantizados en GPU (kernels dense directos), sin necesidad de copia en FP16.
- Servicio de API local compatible con OpenAI y Anthropic a través del runtime Micrinf, lo que permite conectar herramientas de programación.
- Inferencia en dos modos: Resident (modelo completo en memoria, en Jetson AGX Thor) y Offload (almacén de expertos en RAM del sistema y expertos más usados en VRAM, en RTX 30xx o superior).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes y visión: no disponible en la información proporcionada para esta variante cuantizada.

## Casos de uso

- Desarrollo asistido por código en estación de trabajo local: el modelo puede servirse mediante la API local compatible con OpenAI y Anthropic de Micrinf y conectarse a herramientas de programación (editores, asistentes de terminal) sin salida a la nube, aprovechando el modo Offload en una RTX 3080 de 10 GB con 24 GB de RAM de sistema.
- Inferencia en dispositivo embebido con Jetson AGX Thor: el modo Resident carga el modelo completo en memoria en la Jetson AGX Thor, lo que permite ejecutar un MoE de 35B en un entorno de borde para prototipos de robótica o asistentes locales.
- Evaluación de cuantización en pipelines de investigación: la métrica KLD-11 del autor (382 documentos en 11 dominios, comparación frente a vLLM BF16 con top-63 tokens) permite comparar esta variante frente a GGUF de Unsloth e ISTA en términos de fidelidad a BF16 (KLD 0,1943 y 85,1% de acuerdo top-1), útil para decidir el nivel de cuantización en una aplicación concreta.
- Servicio multilingüe coreano-inglés en local: los dos cabezales (`korean` y `global`) permiten atender consultas en coreano e inglés desde un mismo despliegue, adecuado para equipos o productos con usuarios en ambos idiomas.
- Aceleración de generación con decodificación especulativa: la tabla n-gram de 21,1 GB y el módulo MTP de 0,46 GB están pensados para acelerar la generación token a token, útil en aplicaciones interactivas donde la latencia percibida es crítica.
- Despliegue en entornos con restricciones de memoria: con pesos base de 12,6 GB y offload de expertos a RAM, el modelo puede ejecutarse en equipos con 10 GB de VRAM y 24 GB de RAM, escenario habitual en estaciones de trabajo con GPU consumer.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: al exponer una API local compatible con OpenAI, el modelo puede sustituir a un endpoint remoto en pruebas automatizadas sin coste de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica una evaluación propia de fidelidad de cuantización, KLD-11, que compara la distribución del siguiente token frente a vLLM BF16 usando los 63 tokens más probables y un bucket para el resto de la probabilidad:

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Acuerdo top-1 (mayor es mejor) |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8% |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8% |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8% |
| **Micrinf 2.5bit-Cuda (esta edición)** | **12,6 GB** | **0,1943** | **85,1%** |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1% |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5% |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4% |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6% |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0% |
| Micrinf 3.8bit-Cuda | 20,2 GB | 0,0875 | 91,0% |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8% |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9% |

La edición 2.5bit-Cuda obtiene un KLD de 0,1943 con 12,6 GB de pesos base, comparable al ISTA GSQ-RCO IQ3_XXS (0,1883 con 15,05 GB) y mejor que las variantes GGUF de 2 bits de Unsloth. Los datos de la variante Micrinf 5.2bit-Cuda aparecen truncados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en modo Offload, 10 GB de VRAM son suficientes según el autor (RTX 3080 10 GB), con 24 GB de RAM de sistema para el almacén de expertos; en modo Resident, el modelo completo se carga en memoria en Jetson AGX Thor.
- GPU recomendadas: NVIDIA Jetson AGX Thor (modo Resident) y RTX 30xx o superior (modo Offload).
- Cabe en GPU consumer: sí, en RTX 3080 de 10 GB con 24 GB de RAM de sistema en modo Offload.
- Opciones de despliegue: runtime Micrinf v0.3.3 o superior (Linux CUDA), con servidor de API local compatible con OpenAI y Anthropic (`micrinf serve`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible. El modelo incorpora tabla n-gram y MTP para decodificación especulativa, pero no se publican cifras de latencia o tokens por segundo.
- Almacenamiento: 37,0 GB de descarga total; los embeddings se transmiten desde SSD, por lo que se recomienda almacenamiento de estado sólido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD-11 `global` | Acuerdo top-1 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Micrinf 2.5bit-Cuda (esta edición) | 35B totales / 3B activos | no disponible | 0,1943 | 85,1% | Apache 2.0 | Trellis (runtime Micrinf) |
| Micrinf 3.8bit-Cuda | 35B totales / 3B activos | no disponible | 0,0875 | 91,0% | Apache 2.0 | Trellis (runtime Micrinf) |
| Unsloth UD-Q2_K_XL | 35B totales / 3B activos | no disponible | 0,1474 | 87,0% | Apache 2.0 (modelo base) | GGUF |
| ISTA GSQ-RCO IQ3_XXS | 35B totales / 3B activos | no disponible | 0,1883 | 85,6% | Apache 2.0 (modelo base) | GGUF |

Todas las alternativas derivan del mismo modelo base Qwen/Qwen4-35B-A3B. La edición 2.5bit-Cuda ofrece la menor huella de pesos base (12,6 GB) con una fidelidad cercana a IQ3_XXS (15,05 GB), pero exige el runtime Micrinf y no es compatible con ecosistemas GGUF estándar. La edición 3.8bit-Cuda del mismo autor mejora la fidelidad (KLD 0,0875) a costa de 20,2 GB de pesos base.

## Limitaciones y advertencias

- Formato propietario: los pesos usan el formato Trellis de Micrinf y requieren Micrinf v0.3.3 o superior; no son cargables en vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Idiomas limitados: solo coreano e inglés declarados; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto no disponible: no se especifica la ventana de contexto del modelo base ni de esta variante.
- Riesgo de alucinación: no se han publicado evaluaciones de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización; la única métrica es la fidelidad KLD-11 frente a BF16, que no mide calidad de tareas.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el runtime Micrinf y el formato Trellis son componentes del autor cuya licencia de uso no se detalla en la información proporcionada.
- Dependencia de hardware NVIDIA: el motor CUDA está orientado a Jetson Thor y RTX 30xx o superior; no se menciona soporte para GPU AMD, Apple Silicon (existe una edición Mac separada) ni CPU.
- Actualización in-place: el repositorio se actualizó sobre el mismo nombre; la revisión anterior (INT8 denso, tabla n-gram de 6 bits) solo está disponible bajo el tag `legacy-pre-mul1c` para Micrinf v0.2.6 a v0.3.2, lo que puede causar confusión en descargas antiguas.
- Repositorio grande: 37,0 GB de descarga total, con 21,1 GB correspondientes a la tabla n-gram, lo que exige espacio en disco y SSD para los embeddings.
- Modelo poco adoptado: 25 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda
- Repositorio Micrinf: https://github.com/Micrinf/micrinf
- Documentación CUDA de Micrinf: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición Micrinf 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Edición Micrinf 3.8bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Edición Micrinf 3.8bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Edición Micrinf 5.2bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda
- GGUF de Unsloth para el modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
