# Heliomodo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit

## Resumen

Qwen3-ASR 1.7B · Cantonese HK · MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, ajustado específicamente para cantonés de Hong Kong con cambio de código al inglés. El modelo original lo desarrolla Qwen (Alibaba) y el ajuste fino para cantonés lo publica el usuario Koelony; esta variante cuantizada la distribuye Heliomodo (la model card atribuye la conversión a AFewWordsFromLeo) bajo el repositorio `Heliomodo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit`.

Su propósito es la transcripción de voz en cantonés de Hong Kong y en escenarios bilingües cantonés-inglés, ejecutable de forma nativa sobre Apple Silicon mediante la librería `mlx-audio`. El valor diferencial es la cuantización a 8 bits en MLX, que reduce el espacio de pesos en disco y la memoria necesaria para Apple Silicon frente a una versión de precisión completa, manteniendo los archivos originales sin modificar y con hashes verificables (`SHA256SUMS`). El repositorio ocupa 2,5 GB.

La model card indica que la precisión temporal para edición de voz requiere un modelo separado `Qwen3 ForcedAligner`. El modelo se publica con licencia Apache 2.0 y soporta tres idiomas: cantonés (`yue`), chino (`zh`) e inglés (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia Qwen3-ASR; `pipeline_tag`: automatic-speech-recognition) |
| Parametros totales | No disponible (el identificador indica 1.7B; el conteo de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (formato MLX) |
| Idiomas soportados | Cantonés (`yue`), chino (`zh`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX cuantizado (8-bit); etiquetas `safetensors` y `mlx-audio` |

## Arquitectura y entrenamiento

El modelo procede de Qwen3-ASR-1.7B, el sistema de reconocimiento automático del habla de la familia Qwen3 en tamaño 1.7B. Sobre esa base, Koelony realizó un ajuste fino dirigido al cantonés de Hong Kong con conmutación de código a inglés (proyecto `Qwen3-ASR-1.7B-Cantonese-HK`). Esta variante no reentrena el modelo: es una conversión cuantizada a 8 bits en formato MLX, pensada para inferencia local en Apple Silicon a través de `mlx-audio`.

La model card indica que los archivos originales se mantienen sin cambios, que esta instantánea usa una model card nueva e incluye una copia de la licencia aplicable junto con un listado de hashes (`SHA256SUMS`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas de la arquitectura base. Para la alineación temporal de ediciones de voz se necesita un modelo independiente, `Qwen3 ForcedAligner`.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio, con salida de transcripción textual.
- Especialización en cantonés de Hong Kong (`yue`) con cambio de código cantonés-inglés.
- Soporte multilingüe en tres idiomas: cantonés, chino e inglés.
- Ejecución local en Apple Silicon mediante `mlx-audio` (backend MLX).
- Cuantización a 8 bits para reducir el espacio de pesos y la memoria de inferencia en hardware Apple.
- Requiere un decodificador de voz compatible con MLX; la información disponible no detalla más funciones.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en oficinas de Hong Kong: el modelo está ajustado para cantonés con inserción de términos en inglés, un patrón habitual en entornos empresariales bilingües; se ejecutaría localmente en un Mac con `mlx-audio`.
- Subtitulado de contenido audiovisual en cantonés de Hong Kong: genera transcripciones base para subtítulos; la precisión temporal para editar fragmentos se delegaría en `Qwen3 ForcedAligner`.
- Notas de voz y transcripción en dispositivos personales Apple: al ser una cuantización MLX de 8 bits y 2,5 GB de repositorio, puede desplegarse en portátiles Apple Silicon sin servidor externo.
- Atención al cliente en hogares o centros de llamadas locales: conversión de grabaciones en cantonés e inglés a texto para búsqueda, categorización o documentación de tickets, usando el modelo en modo offline.
- Documentación de entrevistas de campo o periodísticas en Hong Kong: transcripción de audio grabado en Mac para posterior edición, conservando la privacidad del audio en local.
- Investigación lingüística sobre code-switching cantonés-inglés: obtención de transcripciones de corpus de habla mixta para análisis estadístico o anotación posterior.
- Prototipado de aplicaciones de voz para Hong Kong: integración del modelo a través de la librería `mlx-audio` para validar flujos de transcripción antes de decidir un despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (etiqueta `apple-silicon`); el formato MLX no está pensado para GPUs NVIDIA o CPU x86 como destino principal.
- Tamaño del repositorio: 2,5 GB, que incluye los pesos cuantizados a 8 bits y archivos auxiliares; no se ha verificado el conteo de parámetros ni el tamaño exacto de los pesos.
- Memoria unificada estimada para inferencia: no disponible de forma explícita; como referencia, el repositorio de 2,5 GB implica un uso de memoria del orden de esa magnitud más las sobrecargas del decodificador de voz MLX, sin cifra oficial confirmada.
- GPU recomendadas: no disponibles (no se especifican modelos concretos de Apple M-series); no aplica A100/H100/RTX 4090 para un peso MLX.
- Opciones de despliegue: `mlx-audio` (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| Heliomodo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit | No disponible (identificador 1.7B) | No disponible | Cantonés, chino, inglés | Apache 2.0 | MLX 8-bit |
| koelony/Qwen3-ASR-1.7B-Cantonese-HK (base_model) | No disponible (identificador 1.7B) | No disponible | Cantonés, chino, inglés | No disponible en esta ficha; Apache 2.0 en el modelo actual | Pesos originales (no cuantizados MLX) |
| Qwen/Qwen3-ASR-1.7B (modelo original) | No disponible (identificador 1.7B) | No disponible | Multilingüe según el modelo base | Apache 2.0 (según la licencia del derivado) | Safetensors/original |

La comparación cuantitativa de rendimiento no está disponible. Los dos primeros comparten el ajuste al cantonés de Hong Kong; la diferencia clave es la cuantización MLX 8-bit y el público de Apple Silicon. El modelo original de Qwen no está ajustado específicamente al cantonés.

## Limitaciones y advertencias

- Es una conversión cuantizada a 8 bits: no se documenta la degradación de calidad frente a la versión base; debe evaluarse en el caso de uso concreto.
- El ajuste está especializado en cantonés de Hong Kong y cambio de código con inglés; el rendimiento en otras variantes de chino o en inglés puro no está documentado.
- Requiere un decodificador de voz compatible con MLX; no funciona directamente en entornos que no sean Apple Silicon sin otro formato de pesos.
- La alineación temporal para edición de voz depende de un modelo adicional (`Qwen3 ForcedAligner`), no incluido en este repositorio.
- No se documentan límites de duración de audio, contexto ni sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; no obstante, la licencia del modelo base y del ajuste intermedio debe verificarse por separado.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del identificador.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa pública de su precisión ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Heliomodo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit
- Modelo base del ajuste: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Origen de la conversión MLX (referenciado en la model card): https://huggingface.co/AFewWordsFromLeo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit
- Snapshot exacto referenciado: https://huggingface.co/AFewWordsFromLeo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit/tree/27dac925bec3362e13344b7cdbd90850835eb018
- Archivo de hashes: https://huggingface.co/Heliomodo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit/blob/main/SHA256SUMS
