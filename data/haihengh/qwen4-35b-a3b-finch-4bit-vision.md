# haihengh/Qwen4-35B-A3B-finch-4bit-vision

## Resumen

Qwen4-35B-A3B-finch-4bit-vision es una distribución del checkpoint Qwen4-35B-A3B de Qwen (Alibaba) repaquetada por el usuario haihengh en el formato `.finch` propietario del motor FinchMoE, orientado a inferencia out-of-core. No es un checkpoint de Transformers: los pesos residentes están cuantizados a int4/int8 affine con grupo 64, los 256 expertos enrutados por capa se almacenan en 4 bits y se transmiten desde disco, y la torre de visión del modelo fuente se copia byte a byte en BF16. El objetivo es ejecutar un modelo de clase 35B con arquitectura MoE sobre hardware de consumo, concretamente un Apple Silicon de 16 GB.

El modelo base hereda la pila Qwen3.8-Flash-Next (hyper-connections, atención dispersa QSA y tabla de n-gramas PLE) sobre la geometría de 35B de Qwen3.6, con 40 capas, 256 expertos con top-8 más experto compartido y una ventana de contexto nativa de 1.048.576 tokens. La variante 4-bit prioriza calidad frente al hermano de 3 bits, a costa de un mayor tamaño de descarga (33,98 GB frente a 29,95 GB).

Es relevante porque demuestra una vía práctica para servir modelos MoE grandes en máquinas sin VRAM suficiente, sacrificando latencia de disco por viabilidad de despliegue. La licencia Apache-2.0, heredada del modelo fuente, permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas GDN (linear attention) + 10 capas QSA (atención dispersa), con hyper-connections y tabla PLE |
| Parámetros totales | No disponible (modelo base de clase 35B; el artefacto declara 33.977.378.129 bytes) |
| Parámetros activos | No disponible (256 expertos, top-8 + compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | Pesos residentes int4/int8 affine (grupo 64); expertos enrutados 4-bit affine (grupo 64, escalas/sesgos BF16); GDN y router en int8; torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.finch` (manifest + model_weights.bin + packed_experts + ple_shards + tokenizer + vision.safetensors); no compatible con Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina tres innovaciones: hyper-connections con 4 streams y rango bajo 256, atención dispersa QSA con indexador de 4 cabeceras Q / 1 KV, dimensión 128, presupuesto 2048 y bloque 4, y una tabla PLE (n-gramas) de 128 partes × 1.250.028 filas × 128 columnas alojada en la capa 1. La geometría es de 40 capas, hidden 2048, 16 cabeceras Q / 2 KV con dimensión de cabeza 256, y vocabulario de 248.320 tokens. Las capas GDN usan 16 cabeceras de clave / 32 de valor con dimensión 128 y convolución 4.

El repaquetado por FinchMoERepack no reentrena: convierte el snapshot BF16 del commit `849378c8db0d4537b7c6731738147378729d8920` a un formato con pesos residentes cuantizados y expertos en pools por capa con stride fijo de 1.769.472 bytes. La tabla PLE se fragmenta en 128 shards de 100.002.240 bytes (12,8 GB en total), que se transmiten desde disco durante la inferencia. No se documentan datos de entrenamiento, composición del dataset ni etapas de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base.
- Procesamiento image-text-to-text: la torre de visión del modelo fuente se conserva íntegra en BF16 (333 tensores, 893.179.528 bytes), con preprocesadores de imagen y vídeo incluidos.
- Soporte de vídeo a través del preprocesador de vídeo incluido en el payload.
- Ventana de contexto muy larga (1.048.576 tokens) que habilita tareas sobre documentos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y razonamiento multi-paso: no confirmados explícitamente en la model card; dependen del modelo base.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en Apple Silicon de gama media: el motor out-of-core permite ejecutar un modelo de clase 35B en una máquina de 16 GB de RAM unificada, transmitiendo expertos y shards PLE desde disco. Adecuado para prototipado local sin GPU dedicada.
- Análisis de documentos largos: con 1.048.576 tokens de contexto nativo, el modelo puede procesar libros completos, expedientes o bases de código extensas en una sola pasada.
- Asistentes multimodales sobre imagen y vídeo: la torre de visión en BF16 permite construir aplicaciones de descripción de imágenes, extracción de información de capturas o análisis de fotogramas, con la advertencia de que el benchmark publicado es solo de texto.
- Investigación en cuantización MoE: sirve como referencia reproducible para comparar la variante 4-bit frente a la de 3 bits del mismo autor, evaluando el impacto de la precisión de expertos en tareas aritméticas y de código.
- Evaluación de motores de inferencia alternativos: útil para equipos que quieran medir el rendimiento de FinchMoE frente a llama.cpp o vLLM en escenarios con memoria limitada.
- Servicio de chat con contexto conversacional largo: la ventana de 1M tokens permite mantener historiales de conversación muy extensos sin truncado, aunque el throughput de 24,2 tok/s limita su uso a aplicaciones no interactivas en tiempo real.
- Generación de código asistida en local: el benchmark del autor reporta código correcto para el problema del palíndromo más largo, lo que sugiere viabilidad para tareas de programación en entornos sin conexión.

## Benchmarks y rendimiento

El autor publica un único benchmark de humo, solo texto, en Apple Silicon de 36 GB, contexto 4K, caché de prompt desactivada, temperatura 0, máximo 256 tokens nuevos y tres prompts cortos.

| Métrica | Valor |
|---|---|
| TTFT medio | 1,36 s |
| Decodificación | 24,2 tok/s |
| Tiempo total medio | 10,69 s |
| Plataforma | Apple Silicon, 36 GB, contexto 4K |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. No se dispone de comparación cuantitativa con el modelo base BF16.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 3,1 GiB antes de contexto con la caché por defecto de 16 slots de expertos (1,05 GiB de caché + 1,97 GiB de pesos residentes + KV cache y scratch). El modelo completo requiere 33,98 GB de disco.
- GPU recomendadas: no se documentan; el motor está orientado a Apple Silicon con memoria unificada. Para GPUs discretas no hay datos de compatibilidad.
- Cabe en consumer GPU: no confirmado. El diseño out-of-core apunta a equipos con 16 GB de memoria unificada, no a GPUs discretas de consumo.
- Opciones de despliegue: exclusivamente el cliente FinchMoE (app/CLI) que entiende el formato `.finch` y verifica cada archivo contra el manifest SHA-256. `transformers`, vLLM, llama.cpp, Ollama y TGI no pueden cargar este repositorio.
- Latencia y throughput: 24,2 tok/s de decodificación y 1,36 s de TTFT en el hardware de referencia. El autor advierte que la métrica de prefill es ruidosa por estar limitada por E/S.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-finch-4bit-vision | Clase 35B (MoE, 256 expertos) | 1.048.576 | `.finch` 4-bit | Apache-2.0 | Out-of-core, visión BF16 incluida |
| Qwen4-35B-A3B-finch-3bit (hermano del mismo autor) | Clase 35B | 1.048.576 | `.finch` 3-bit | Apache-2.0 | Descarga 29,95 GB, caché ≈0,82 GiB, peor en aritmética |
| Qwen/Qwen4-35B-A3B (base) | Clase 35B | 1.048.576 | Safetensors BF16 | Apache-2.0 | Requiere hardware de gama alta; calidad de referencia |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de la observación cualitativa del autor sobre tres prompts.

## Limitaciones y advertencias

- El repositorio no es cargable con Transformers ni con motores estándar; depende del cliente FinchMoE, lo que limita la portabilidad y crea dependencia de un ecosistema concreto.
- El benchmark publicado es de humo: tres prompts cortos, solo texto, sin suite estandarizada. No debe tomarse como indicador de calidad general.
- La ruta de visión está declarada y verificada, pero el autor no aporta benchmark multimodal; el rendimiento real de la torre de visión bajo este motor no está medido.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe más allá del modelo base.
- El rendimiento depende críticamente de la velocidad del disco: la decodificación transmite expertos y shards PLE, por lo que un SSD lento degradará el throughput de forma notable.
- No existe `verified-install.json` publicado; el instalador genera su propio recibo tras verificar cada archivo contra el manifest, lo que exige confiar en el manifest SHA-256.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el LICENSE del modelo base para condiciones adicionales de atribución.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de descargas o likes implican que no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haihengh/Qwen4-35B-A3B-finch-4bit-vision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del snapshot BF16: `849378c8db0d4537b7c6731738147378729d8920`
- Paper, blog o repositorio del motor FinchMoE: no disponible en la información proporcionada.
- Demo: no disponible en la información proporcionada.
