# karwin7664/gemma-4-12B-it-FITQ-sm70-16G-32k

## Resumen
`gemma-4-12B-it-FITQ-sm70-16G-32k` es un checkpoint cuantizado en formato FITQ 1.0 de `google/gemma-4-12B-it`, publicado por el usuario `karwin7664` (ecosistema Xceed). El modelo base es un modelo instructivo de Google con pipeline `any-to-any`, orientado a tareas multimodales y de generación de texto.
La conversión se ha realizado con la herramienta FITQ 1.0 (Fewest-Instruction Trellis Quantization) del proyecto `fitq-Volta`, con el objetivo declarado de ejecutar el modelo en GPUs NVIDIA Volta (`sm_70`) con 16 GiB de VRAM y un contexto de 32k, mediante cuantización de trellis de ancho mixto automático y KV cuantizado en `q8`. El repositorio ocupa 10,87 GB en disco.
Su relevancia ahora radica en que permite liberar VRAM en GPUs que no disponen de Tensor Cores de séptima generación o posteriores, manteniendo la ventana de 32k del modelo base. La información pública del repositorio es eminentemente de conversion summary, sin datos de entrenamiento propios ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base `google/gemma-4-12B-it`, pipeline `any-to-any`) |
| Parametros totales | 12B (según nombre del modelo y base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization, ancho mixto automático, KV `q8`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (librería `fitq`) |

## Arquitectura y entrenamiento
El checkpoint no define una arquitectura nueva: es una conversión cuantizada del modelo `google/gemma-4-12B-it`, del que hereda arquitectura, pesos y comportamiento instructivo. El repositorio no detalla capas, atención, composición del dataset, número de tokens de entrenamiento ni si se aplicó RLHF o DPO. Tampoco indica mecanismos como decodificación especulativa o atención lineal; esos datos no están disponibles en la información proporcionada.
La innovación técnica del repositorio es la cuantización FITQ 1.0: un esquema de cuantización trellis con anchos de bits mixtos determinados automáticamente, almacenado en ficheros `.fitq`. El autor declara compatibilidad hardware-portable en `sm_80+` y Metal, y publicación verificada con `fitq verify PASS` y un SHA-256 disponible en `SHA256SUMS.txt`. El tamaño resultante de 10,87 GB y la configuración KV `q8` permiten objetivo de 16 GiB VRAM para 32k de contexto en Volta.

## Capacidades
- Generación de texto instructivo heredada del modelo base `gemma-4-12B-it`.
- Capacidades multimodales (pipeline `any-to-any`), aunque el tipo de tareas exactas no se detalla en la información disponible.
- Razonamiento y conversación multi-turno dentro de la ventana de 32k tokens.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito o etiquetas think: no disponible.
- Inferencia optimizada en GPUs Volta (`sm_70`) y, según el autor, portable a `sm_80+` y Metal.

## Casos de uso
- Despliegue en GPUs Volta de gama alta (V100, Titan V) con 16 GiB: el formato `.fitq` y el KV en `q8` permiten cargar 32k de contexto en memoria reducida, escenario para el que se diseñó el checkpoint.
- Atención al cliente o chatbots multi-turno con contexto largo: los 32k tokens permiten mantener historiales extensos y documentos de referencia en la misma ventana.
- Procesamiento de documentos largos (informes, artículos, transcripciones): resumen, extracción de información y preguntas y respuestas sobre contextos de hasta 32k.
- Inferencia local en entornos con VRAM limitada: el tamaño de 10,87 GB permite ejecutar un modelo de 12B en GPUs consumidoras de 16 GB o en servidores amateurs con Volta de segunda mano.
- Pipelines de generación multimodal mediante el motor CUDAXceed, aprovechando el tag `any-to-any` del modelo base (tipo exacto de modalidades no detallado).
- Comparación y evaluación de cuantizaciones: el checkpoint sirve como referencia verificada con SHA-256 para medir degradación de calidad frente al modelo original en FP16/BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un resumen de conversión con integridad verificada (`fitq verify PASS`), pero no tablas de MMLU, HumanEval, GSM8K ni métricas de perplejidad o degradación tras la cuantización.

## Requisitos de hardware
- VRAM estimada: aproximadamente 16 GiB según el objetivo declarado del checkpoint (`sm_70`, 16 GiB, KV `q8`), con un peso en disco/repo de 10,87 GB.
- GPU objetivo: NVIDIA Volta (`sm_70`), es decir, V100, Titan V o equivalentes.
- Compatibilidad declarada: hardware-portable en `sm_80+` (Ampere, Ada, Hopper, Blackwell) y Metal mediante los forks del ecosistema CUDAXceed/VoltaXceed.
- GPUs recomendadas: V100 16GB o 32GB, y, con los forks correspondientes, A100/H100/RTX 40 o superiores.
- Cabe en GPU consumidora: sí, previsiblemente en GPUs de 16 GB o más, aunque el formato `.fitq` requiere usar los motores Xceed y no llama.cpp, Ollama o vLLM estándar (no se indica soporte en esos frameworks).
- Opciones de despliegue: motor CUDAXceed y sus forks por arquitectura (VoltaXceed-Dense, AmpereXceed-Dense, HopperXceed-Dense, etc.); herramienta de conversión/verificación `fitq-Volta`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor de ejecución |
|---|---|---|---|---|---|
| gemma-4-12B-it-FITQ-sm70-16G-32k | 12B | 32k | `.fitq` | Apache-2.0 | CUDAXceed / forks |
| google/gemma-4-12B-it | 12B | No disponible | Safetensors (no confirmado) | Apache-2.0 | Transformers, vLLM, TGI |
| Otras cuantizaciones de gemma-4-12B-it | 12B | No disponible | GGUF/AWQ/GPTQ (no confirmado) | Apache-2.0 | llama.cpp, vLLM, Ollama |

Los datos de otros modelos cuantizados de la misma base no están disponibles en la información proporcionada; la comparativa se limita al modelo base y a la categoría general. El diferencial específico de esta ficha es el objetivo `sm_70` con 16 GiB y 32k, frente a conversiones orientadas a Ampere o superiores.

## Limitaciones y advertencias
- Es una conversión no oficial: el autor es un usuario externo, no Google, por lo que no existe validación oficial de la calidad frente al modelo original.
- No se publican benchmarks ni métricas de degradación tras la cuantización; el impacto en razonamiento, código o matemáticas es desconocido.
- El formato `.fitq` es específico del ecosistema Xceed y requiere sus motores; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache-2.0 se declara heredada del modelo base, pero el modelo base de Google puede tener términos adicionales en su model card; conviene revisar la licencia upstream antes de uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe concreta.
- Riesgo de alucinación inherente al modelo base; no hay información sobre mitigaciones aplicadas.
- La model card está fuertemente orientada a promoción del ecosistema Xceed (banners, enlaces de afiliado a proveedores cloud); la información técnica independiente es mínima.
- Descargas muy bajas (81) y sin likes: validación comunitaria escasa.
- No hay detalle de tipos de cuantización por capa ni del promedio de bits efectivo más allá de "ancho mixto automático".

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/gemma-4-12B-it-FITQ-sm70-16G-32k
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- Setup y simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Forks por arquitectura: VoltaXceed-Dense, AmpereXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense (bajo https://github.com/wjsghk7664/)
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Cloud templates: https://github.com/wjsghk7664/cudaxceed-cloud
- SUMS de integridad: SHA256SUMS.txt (en el repositorio de Hugging Face)
