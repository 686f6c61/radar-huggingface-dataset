# 0x5446/Velora-Polish-1.7B-v7.3-OSS-mlx-6bit

## Resumen

Velora-Polish-1.7B-v7.3-OSS-mlx-6bit es una cuantización de 6 bits en formato MLX del modelo Velora-Polish-1.7B-v7.3-OSS, desarrollado por 0x5446. Se trata de un modelo de generación de texto especializado en "speech polishing": depurar, formatear y corregir transcripciones de dictado por voz antes de entregar el texto final. El modelo base es de 1.7B parámetros y está construido sobre la familia Qwen3, con licencia Apache 2.0.

El modelo resuelve un problema concreto dentro del flujo de aplicación Velora (una aplicación de dictado por voz para macOS): convertir transcripciones en bruto, llenas de repeticiones, autocorrecciones orales y marcas de puntuación dictadas, en texto limpio y bien estructurado. Esta versión cuantizada reduce el peso en disco a aproximadamente 1.40 GB para ejecutarse en Macs con Apple Silicon y entre 8 y 16 GB de memoria unificada.

Su relevancia actual reside en que demuestra un caso de uso vertical bien delimitado (post-procesado de ASR) con métricas públicas de WER/CER, y ofrece una cuantización MLX optimizada específicamente para inferencia en dispositivo local en Apple Silicon. La versión v7.3 introduce mejoras sustanciales en las métricas de conservación de hechos y corrección de autocorrecciones respecto a la v7.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parámetros totales | 1.7B (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX 6-bit affine, group_size=64, mode=affine (~1.40 GB en disco) |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, single shard, ~1.40 GB) |

## Arquitectura y entrenamiento

El modelo está construido sobre la arquitectura de la familia Qwen3 (transformer denso de 1.7B parámetros). El proceso de ajuste se realizó mediante LoRA sobre los pesos BF16 del modelo base, según se deduce de la referencia a "BF16 + LoRA Source Weights" en la model card del modelo padre. No se han publicado detalles sobre el número de tokens de entrenamiento, composición del dataset ni metodología de ajuste (RLHF/DPO).

Las innovaciones técnicas destacables incluyen la cuantización MLX de 6 bits con `group_size=64` y `mode=affine`, convertida con `mlx==0.33.0` y `mlx-lm==0.32.2`, que mantiene una paridad total de esquema de claves tensoriales con la versión v7.2 y supera las pruebas de humo invariantes en cuanto a ausencia de fugas de etiquetas think y ausencia de alucinaciones de distractores `terms`. Además, el modelo soporta "speculative decoding" dentro del ecosistema Velora.

## Capacidades

- Generación de texto especializada en post-procesado de dictado por voz: formateo, puntuación, corrección de repeticiones y autocorrecciones orales.
- Manejo de estructuras dictadas: listas numeradas, citas, prosa pura (sin elementales добавления de marcas no solicitadas).
- Autocorrección en inglés y chino (EN/ZH self-correction).
- Traducción de chino a inglés (ZH→EN translation).
- Soporte de comandos de entrega específicos del ecosistema Velora (`<delivery>` commands) —etiquetas de control propietarias del framework.
- Capacidades multilingües en inglés, chino, japonés y coreano según los metadatos.
- Compatibilidad con speculative decoding en el entorno MLX/Velora.
- Modo de etiquetas think presente en las pruebas de sistema (verificación de cero fugas).

## Casos de uso

- Dictado por voz en escritorio Mac: el modelo actúa como etapa de post-procesado tras el ASR, limpiando transcripciones en bruto y entregando texto formateado. Adecuado porque su peso de ~1.40 GB cabe en 8-16 GB de memoria unificada en Apple Silicon.
- Aplicaciones de notas y correo asistido: conversión de dictado oral en párrafos coherentes, listas numeradas o citas, con alta precisión de preservación de hechos (95.2% EM en el benchmark Kanso Facts).
- Corrección de autocorrecciones orales: el modelo detecta y resuelve frases del tipo "digo... perdón, mejor..." en inglés y chino, con reducción del error al 11.67% frente al 24.36% de la versión anterior.
- Dictado técnico o profesional bilingüe EN/ZH: soporta traducción directa de chino a inglés manteniendo el contenido, útil en contextos de soporte o documentación multilingüe.
- Flujos de texto con citas y listas habladas: capacidades evaluadas en `spoken_list` (100% recall) y `quoted` (3.05% CER), útiles en entornos donde el usuario dicta enumeraciones o referencias entrecomilladas.
- Integración local sin nube: al ejecutarse en MLX sobre Apple Silicon, permite pipelines de dictado totalmente en dispositivo para usuarios con requisitos de privacidad.
- Entorno de investigación de ASR post-processing: con métricas reproducidas en los benchmarks Kanso y EnviousWispr, sirve como referencia reproducible para comparar corrección de transcripciones.

## Benchmarks y rendimiento

Resultados publicados por el autor (referencia BF16, 3.232 filas libres de contaminación), que evalúan el modelo base 1.7B-v7.3 frente a la versión anterior 1.7B-v7.2:

| Benchmark / Métrica | 1.7B-v7.2-OSS | 1.7B-v7.3-OSS | Mejora |
|---|---:|---:|---:|
| Kanso Formatting WER (1.200 EN) | 1,54 % | 0,58 % | -62,3 % rel |
| Kanso Facts EM / WER (250) | 83,2 % / 2,58 % | 95,2 % / 0,82 % | +12,0 pp EM / -68,2 % WER |
| Kanso Preservation EM (300 clean) | 84,0 % | 96,3 % | +12,3 pp |
| EnviousWispr EN Pooled CER (1.462) | 3,99 % | 2,36 % | -40,9 % rel |
| EnviousWispr EN self_correction | 24,36 % | 11,67 % | -12,69 pp |
| EnviousWispr EN quoted | 7,03 % | 3,05 % | -3,98 pp |
| EnviousWispr EN spoken_list Recall / Prec | 94,7 % / 99,1 % | 100,0 % / 99,1 % | 114/114 recall |
| EnviousWispr ZH Pooled CER (270) | 6,53 % | 3,87 % | -40,7 % rel |
| Velora Anti-Regression Suite | 10/10 | 10/10 | 100 % pass |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,40 GB de pesos en disco; el autor recomienda entre 8 y 16 GB de memoria unificada (tier Fast/Balanced de Velora 2.2+).
- GPU recomendadas: Mac con Apple Silicon (M1, M2, M3, M4). No hay datos para GPU NVIDIA/AMD.
- Compatible con GPU consumer: sí, en Apple Silicon de gama base; no se documenta compatibilidad con RTX 4090 u otras consumer de NVIDIA.
- Opciones de despliegue: MLX (mlx-lm 0.32.2, mlx 0.33.0), integrado en la app Velora 2.2+; no consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona speculative decoding dentro de Velora pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Velora-Polish-1.7B-v7.3-OSS-mlx-6bit | 1.7B | No disponible | Apache 2.0 | MLX, Apple Silicon |
| Velora-Polish-1.7B-v7.3-OSS (BF16+LoRA) | 1.7B | No disponible | Apache 2.0 | Hugging Face, formato base |
| Velora-Polish-1.7B-v7.2-OSS-mlx-6bit | 1.7B | No disponible | Apache 2.0 | MLX, generación anterior |
| Velora-Polish-4B-v7.3-OSS-mlx-6bit | 4B | No disponible | Apache 2.0 | MLX, tier 24 GB+ RAM |

No se dispone de comparativas frente a modelos de terceros en la información publicada.

## Limitaciones y advertencias

- Modelo especializado: diseñado y verificado específicamente para post-procesado de dictado por voz en el ecosistema Velora; su uso como modelo de chat general no está validado.
- Cuantización de 6 bits: aunque el autor verifica invariantes de humo, la versión cuantizada puede degradar ligeramente la precisión respecto a la referencia BF16; las métricas publicadas corresponden a BF16.
- Idiomas: soporte declarado en en, zh, ja, ko; no se documenta comportamiento en español.
- Riesgo de alucinación: inherente a modelos generativos; el autor reporta pruebas específicas de distractores pero no garantiza ausencia de errores en textos largos o dominios no evaluados.
- Licencia Apache 2.0: permite uso comercial con atribución; revisar condiciones del modelo base Qwen3 subyacente.
- Dependencia de librería: requiere MLX 0.33.0 / mlx-lm 0.32.2; no es portable a entornos fuera de Apple Silicon sin reconversión.
- Sin datos de benchmarks externos independientes más allá de los publicados por el propio autor.
- Etiquetas de control propietarias del framework Velora (`<delivery>`, etiquetas think) requieren el runtime correspondiente para un comportamiento correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.3-OSS-mlx-6bit
- Modelo base BF16 + LoRA: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.3-OSS
- Modelo hermano 4B: https://huggingface.co/0x5446/Velora-Polish-4B-v7.3-OSS-mlx-6bit
- Código fuente: https://github.com/0x5446/velora
- Sitio web: https://velora.novabox.ai
