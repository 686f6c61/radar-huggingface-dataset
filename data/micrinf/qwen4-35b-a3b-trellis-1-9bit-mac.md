# Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-1.9bit-Mac es una cuantización de 1,9 bits del modelo MoE Qwen4-35B-A3B de Qwen, publicada por Micrinf para su ejecución local en Apple Silicon mediante su runtime propio (Micrinf con motor Metal). El repositorio ocupa 24,6 GB en disco y el autor indica un consumo aproximado de 13 GB de memoria con una ventana de contexto de 64K. La cuantización emplea un esquema propietario denominado Trellis, con pesos por niveles y decodificación especulativa mediante árboles de borrador DFlash 2.

El interés de esta ficha radica en que es la variante más pequeña de la serie Mac de Micrinf y compite directamente con cuantizaciones GGUF de 1 y 2 bits de Unsloth e ISTA-DASLab sobre el mismo modelo base. El autor publica métricas de fidelidad frente a BF16 (KLD-11 y acuerdo top-1) que sitúan a esta edición por encima de UD-IQ1_S con el mismo tamaño de pesos (9,8 GB), con un KLD de 0,3421 frente a 0,4079.

Se trata de un modelo de solo texto, con soporte de idiomas coreano e inglés (y código), pensado para ejecutarse en Macs con chip M5 a través de la aplicación de chat de Micrinf o de su API local compatible con OpenAI y Anthropic. No es un modelo autónomo en formato estándar: requiere el runtime Micrinf v0.3.3 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); cuantización Trellis por niveles con decodificación especulativa DFlash 2 |
| Parametros totales | 35B en el modelo base (no disponible el desglose exacto tras cuantización) |
| Parametros activos | A3B, aproximadamente 3B activos por token (según nomenclatura del modelo base) |
| Longitud de contexto | 64K (según el autor, ~13 GB de memoria a 64K) |
| Tipos de cuantizacion | Trellis 1,9 bits (edición Mac); la serie incluye 2,5, 3,8 y 5,2 bits |
| Idiomas soportados | Coreano (ko), inglés (en); el modo `global` cubre el vocabulario completo, incluidos japonés y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (runtime Trellis/Micrinf; no GGUF) |

Datos adicionales: tamaño del repositorio 24,6 GB; pesos base 9,8 GB (sin tabla n-gram ni MTP); carpeta `vision/` de 0,9 GB en fp16; descargas 2.638; likes 0; creado el 2026-12-17 y actualizado el 2026-12-18.

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token. Micrinf no modifica la arquitectura sino que aplica una cuantización propia denominada Trellis, de 1,9 bits, con pesos organizados en niveles y un esquema de verificación de árboles de borrador (draft trees) mediante DFlash 2, el modelo de borrador de Inco AI distribuido sin modificar y bajo Apache-2.0. La verificación de árboles sigue los trabajos publicados de SpecInfer, EAGLE-2 y DDTree.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO; estos datos corresponden a Qwen y no aparecen en la información proporcionada. La innovación destacable de esta edición es la combinación de cuantización de muy baja precisión (1,9 bits) con decodificación especulativa por árbol, que permite reducir el tamaño en disco a 24,6 GB manteniendo un acuerdo top-1 del 79,8% frente a BF16 según la evaluación KLD-11 del autor (382 documentos en 11 dominios, vocabulario completo, comparación con la distribución de los 63 tokens más probables de vLLM BF16).

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, con cobertura de código.
- Modo `korean` de cabeza de salida optimizado para coreano, inglés y código; modo `global` para el vocabulario completo (necesario para japonés, chino y otros alfabetos).
- Capacidad de visión opcional: la carpeta `vision/` (0,9 GB, fp16) permite leer imágenes PNG y JPEG en la app Mac y en la API desde Micrinf v0.4.0; se carga solo cuando hay una imagen.
- Decodificación especulativa con árboles de borrador DFlash 2 integrada en el runtime.
- API local compatible con OpenAI y Anthropic para conectar herramientas de programación.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible; el autor solo indica la conexión de herramientas de código a través de la API local.
- No se menciona modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente de código local en Mac: el modelo puede conectarse a herramientas de programación mediante la API local compatible con OpenAI y Anthropic, con 64K de contexto y ~13 GB de memoria, lo que permite mantener conversaciones largas sobre un repositorio en un equipo Apple Silicon sin depender de la nube.
- Chat multilingüe coreano-inglés en escritorio: con el modo `korean` de cabeza de salida, es adecuado para atención en coreano e inglés en un entorno de escritorio, aunque el autor advierte de errores factuales más frecuentes que en ediciones mayores.
- Análisis de capturas e imágenes en local: la carpeta `vision/` permite arrastrar, pegar o adjuntar PNG y JPEG en el chat o la API, útil para revisar capturas de interfaz o diagramas sin enviar datos a servidores externos.
- Evaluación de cuantizaciones de baja precisión: investigadores que comparan esquemas de cuantización pueden usar esta edición como referencia de 1,9 bits frente a GGUF IQ1/IQ2, con métricas KLD-11 y acuerdo top-1 publicadas.
- Prototipado de pipelines con decodificación especulativa: el runtime Micrinf expone la verificación de árboles DFlash 2, lo que permite medir latencia y throughput en Metal con un MoE de 35B/3B activos.
- Despliegue en entornos con memoria limitada: con 9,8 GB de pesos base y ~13 GB a 64K, encaja en Macs con 16 GB o más de memoria unificada, escenario en el que las cuantizaciones de 3,8 o 5,2 bits no caben.
- Traducción y generación de texto en inglés y coreano con contexto largo: la ventana de 64K permite procesar documentos extensos, aunque el autor recomienda `global` para alfabetos no cubiertos por la cabeza `korean`.

## Benchmarks y rendimiento

El autor publica una evaluación de fidelidad de cuantización (KLD-11) frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K no están disponibles).

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Acuerdo top-1 (mayor es mejor) |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8% |
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8% |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8% |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8% |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1% |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5% |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4% |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6% |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0% |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8% |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9% |
| Micrinf 5.2bit-Mac | 25,8 GB | 0,0653 | 92,5% |
| Unsloth UD-Q5_K_S | 25,9 GB | 0,0742 | 91,6% |
| Micrinf all-INT8 experts (referencia) | 36,4 GB | 0,0587 | 92,7% |

Notas del autor: los tamaños de Micrinf excluyen MTP y la tabla n-gram; los de ISTA-DASLab suman pesos GPU y embeddings de tokens; todos los resultados se evalúan con vocabulario completo frente a una referencia BF16 común.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~13 GB a 64K de contexto según el autor; pesos base de 9,8 GB (el repositorio completo ocupa 24,6 GB en disco, incluida la carpeta `vision/` de 0,9 GB).
- GPU recomendadas: Apple Silicon; el autor indica explícitamente Apple M5 Macs como plataforma de ejecución. No se mencionan GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no se indica soporte para GPU de consumo NVIDIA/AMD; el motor es Metal y requiere Apple Silicon.
- Opciones de despliegue: exclusivamente el runtime Micrinf (v0.3.3 o superior), con app de chat Mac y API local compatible con OpenAI y Anthropic. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato Trellis.
- Latencia y throughput: no disponibles. El autor menciona decodificación especulativa con árboles DFlash 2, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Rendimiento de cuantización (KLD-11 / top-1) |
|---|---|---|---|---|---|
| Micrinf Qwen4-35B-A3B-Trellis-1.9bit-Mac | 35B MoE (3B activos) | 64K | Apache-2.0 | safetensors / Micrinf (Metal) | 0,3421 / 79,8% |
| Unsloth Qwen4-35B-A3B-GGUF UD-IQ1_S | 35B MoE (3B activos) | no disponible | Apache-2.0 (base) | GGUF / llama.cpp, Ollama, LM Studio | 0,4079 / 77,8% |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF IQ2_S | 35B MoE (3B activos) | no disponible | Apache-2.0 (base) | GGUF / llama.cpp | 0,2837 / 81,5% |
| Micrinf Qwen4-35B-A3B-Trellis-2.5bit-Mac | 35B MoE (3B activos) | 64K | Apache-2.0 | safetensors / Micrinf (Metal) | 0,1991 / 85,1% |

La ventaja de esta edición es la fidelidad a igual tamaño de pesos frente a UD-IQ1_S (0,3421 frente a 0,4079 de KLD), a costa de requerir un runtime propietario y Apple Silicon. Frente a IQ2_S de ISTA-DASLab, que ocupa 12,90 GB, esta edición es más pequeña (9,8 GB) pero con peor fidelidad (0,3421 frente a 0,2837).

## Limitaciones y advertencias

- Requiere Micrinf v0.3.3 o superior; versiones anteriores no pueden abrir esta edición.
- El propio autor advierte de que esta edición sacrifica calidad por tamaño: las respuestas en coreano pueden contener errores factuales y palabras incorrectas con más frecuencia que en las ediciones 2,5 y 3,8 bits.
- Solo texto por defecto; la visión es opcional y requiere descargar la carpeta `vision/` (0,9 GB).
- Idiomas: coreano e inglés con la cabeza `korean`; para japonés, chino y otros alfabetos hay que usar el modo `global`, con mayor coste de vocabulario.
- Plataforma restringida: solo Apple Silicon (M5 Mac según el autor) con el runtime Micrinf; no hay soporte para GPU NVIDIA, AMD ni para los runtimes estándar (llama.cpp, vLLM, Ollama).
- Licencia Apache-2.0 tanto para los pesos cuantizados como para el modelo base y el borrador DFlash 2, por lo que el uso comercial está permitido con las obligaciones habituales de atribución.
- Riesgo de alucinación incrementado por la cuantización de 1,9 bits, según la advertencia del autor.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K); las únicas métricas disponibles son de fidelidad de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Micrinf: https://github.com/Micrinf/micrinf
- Edición 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Edición 3.8bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Edición 5.2bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF#available-files
- Modelo de borrador DFlash 2 de Inco AI: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
