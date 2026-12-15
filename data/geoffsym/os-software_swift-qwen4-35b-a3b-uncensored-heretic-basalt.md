# geoffsym/OS-Software_Swift-Qwen4-35B-A3B-Uncensored-Heretic-basalt

## Resumen

Este repositorio contiene un empaquetado en formato Basalt del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, un fine-tune del Qwen/Qwen4-35B-A3B de Qwen. El autor, geoffsym, ha convertido los pesos originales a un paquete optimizado para el motor de inferencia Basalt 0.7.0+, que requiere GPU NVIDIA Blackwell (sm_120). Se trata de un modelo MoE multimodal (image-text-to-text) con 35.000 millones de parámetros totales y 3.000 millones activos, orientado a generación de texto y comprensión de imágenes.

El pack aplica cuantización mixta: expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hyper-connections en FP8, tabla n-gram en IQ4_NL, torre de visión en BF16 y un drafter Dflash2 para decodificación especulativa. El resultado es un artefacto de 32,02 GiB que cabe en una GPU consumer de 16 GB de VRAM con gestión de memoria compartida. La relevancia de este repositorio es que ofrece una vía de despliegue de un modelo de 35B con contexto de 1M tokens en hardware de consumo, algo poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) basada en Qwen4 |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza), FP8 (hyper-connections), IQ4_NL (tabla n-gram), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Qwen4 con 35B parámetros totales y 3B activos, heredado de Qwen/Qwen4-35B-A3B. El fine-tune de OS-Software añade la variante "Uncensored-Heretic", que elimina o reduce las restricciones de contenido del modelo base. El pack de geoffsym no modifica la arquitectura, sino que cuantiza y reorganiza los pesos para el motor Basalt: expertos enrutados en NVFP4, proyecciones densas y cabeza en int8, hyper-connections en FP8, tabla n-gram en IQ4_NL, torre de visión en BF16 y un drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificación especulativa.

La calibración NVFP4 de los expertos no usa el método oficial (--expert-stats), que requería ejecutar los pesos en BF16 en vLLM y no era posible en el hardware del autor. En su lugar se usan escalas por mínimos cuadrados, lo que añade aproximadamente 0,007 KLD (0,4% top-1) respecto al pack calibrado, aunque sigue superando la regla por defecto de NVIDIA Model Optimizer. Los pesos MTP están verificados byte a byte contra el pack de jesdga. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante torre de visión en BF16.
- Contexto largo de hasta 1M tokens, útil para documentos extensos y agentes.
- Decodificación especulativa con drafter Dflash2 (precisión de borrador del 54,9%–57,3%).
- Modo de cuantización KV int8 para reducir memoria en contextos largos.
- Soporte de visión dinámica (--vision dynamic) para ajustar el uso de VRAM.
- Variante "uncensored" que reduce las negativas de contenido del modelo base.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente, aunque el contexto de 1M y la decodificación especulativa lo favorecen.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, contratos o informes sin trocear, manteniendo coherencia entre secciones.
- Atención al cliente con historial largo: conversaciones multi-turno con memoria de contexto amplia permiten retomar interacciones antiguas sin perder información.
- Descripción y análisis de imágenes: el pipeline image-text-to-text permite generar descripciones, extraer información de capturas o analizar diagramas.
- Generación de contenido sin filtros: la variante uncensored es adecuada para investigación creativa o escenarios donde las restricciones del modelo base resultan problemáticas.
- Despliegue en hardware de consumo: el pack de 32 GiB con 14 GiB de VRAM y 22 GiB de RAM permite ejecutar un 35B en una RTX 5060 Ti 16 GB, útil para prototipado local.
- Inferencia de alta velocidad: con 180–184 t/s de decodificación y 2.100–2.200 t/s de prefill, es viable para aplicaciones interactivas en tiempo real.
- Procesamiento batch de documentos con imágenes: combinando visión y contexto largo se pueden clasificar o resumir lotes de PDFs escaneados.

## Benchmarks y rendimiento

Rendimiento medido en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.7.3.573.gaaec0942c:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precisión de borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 2209,4 | 180,4 | 57,3% | 13,99 | 22,32 | --vision dynamic |
| 1.048.576 | int8 | 2.048 | 2166,2 | 184,2 | 54,9% | 13,99 | 22,31 | --vision dynamic |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,99 GiB medidos en inferencia con --vision dynamic y --vram-reserve-mib 1024.
- RAM estimada: 22,3 GiB adicionales (el pack usa memoria compartida).
- GPU recomendadas: NVIDIA Blackwell (sm_120) obligatoria, según el autor. Ejemplo verificado: RTX 5060 Ti 16 GB.
- Cabe en GPU consumer: sí, en RTX 5060 Ti 16 GB y previsiblemente en RTX 5070 Ti, 5080 y 5090 (Blackwell). No es compatible con generaciones anteriores (Ampere, Ada) por el requisito sm_120.
- Opciones de despliegue: Basalt 0.7.0+ (basalt-inference serve), con flags --max-context, --kv int8, --vision dynamic y --vram-reserve-mib.
- Latencia y throughput: prefill de 2.166–2.209 t/s y decode de 180–184 t/s en RTX 5060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/OS-Software_Swift-Qwen4-35B-A3B-Uncensored-Heretic-basalt | 35B (3B activos) | 1M | Apache 2.0 | Basalt (.basalt) | HF, 0 descargas |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B (3B activos) | no disponible | Apache 2.0 | safetensors (presumible) | HF, modelo base |
| jesdga/Qwen4-35B-A3B-Basalt | 35B (3B activos) | 1M | Apache 2.0 | Basalt (.basalt) | HF, pack oficial de referencia |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache 2.0 | safetensors | HF, modelo original |

El pack de geoffsym se diferencia del de jesdga por partir del fine-tune uncensored y por usar calibración NVFP4 por mínimos cuadrados en lugar de la oficial. El modelo base Qwen4-35B-A3B es la referencia sin fine-tune ni cuantización Basalt. No se dispone de comparativas de calidad entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Requisito de hardware restrictivo: solo funciona en GPU NVIDIA Blackwell (sm_120) con Basalt 0.7.0+; no es portable a vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- La calibración NVFP4 no es la oficial: añade ~0,007 KLD (0,4% top-1) respecto al pack calibrado, lo que puede degradar ligeramente la calidad.
- Variante uncensored: reduce las negativas de contenido, lo que implica mayor riesgo de generar contenido inapropiado o sesgado; requiere filtros propios en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad que cuantifiquen este riesgo.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe concreto.
- Licencia Apache 2.0: permite uso comercial, pero el fine-tune uncensored puede tener implicaciones legales o de política de contenido según la jurisdicción.
- Contexto de 1M con KV int8: la precisión de borrador baja del 57,3% al 54,9%, lo que reduce ligeramente la eficiencia de la decodificación especulativa.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de validación ni soporte.
- El pack ocupa 32,02 GiB en disco y requiere ~22 GiB de RAM adicional, lo que limita su despliegue en máquinas con poca memoria del sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/OS-Software_Swift-Qwen4-35B-A3B-Uncensored-Heretic-basalt
- Modelo base (fine-tune): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precisión de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
