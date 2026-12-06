# d0xin/Swift-Qwen3.8-27B-Uncensored-BF16

## Resumen

Swift-Qwen3.8-27B-Uncensored-BF16 es un derivado del modelo multimodal ukisai/Swift-Qwen3.8-27b, publicado por el usuario d0xin en Hugging Face. Se trata de una versión "abliterated" en precisión BF16 obtenida mediante una ablación direccional de rango 1 sobre el flujo residual, con el objetivo declarado de eliminar el comportamiento de rechazo sin degradar las capacidades de razonamiento, uso de herramientas, multimodalidad y contexto largo del modelo original.

El modelo conserva la arquitectura Qwen3.8 (etiquetada como `qwen3_5`/`qwen3_8` en los tags) con 27.781.427.952 parámetros totales, una ventana de contexto configurada de 262.144 tokens y capacidad de entrada imagen-texto. El checkpoint pesa aproximadamente 52 GB en BF16 y el repositorio completo ocupa 55,6 GB.

La relevancia de esta publicación radica en su metodología de validación: el autor no solo reporta una tasa de rechazo medida de 0/100 sobre un conjunto fijo de prompts, sino que compara el rendimiento del modelo ablacionado contra el checkpoint original sobre 298 ejemplos, con un delta de +1,68 puntos porcentuales (p=0,442068 en McNemar; IC bootstrap del 95 %: [-1,68, +5,03] pp), es decir, sin degradación medible en esa muestra. La licencia es `swift-open-license-1.0` y el acceso al repositorio está restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.8 (familia `qwen3_5`/`qwen3_8`), con MTP (multi-token prediction) en los writers residuales |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración declarada) |
| Tipos de cuantizacion | BF16 en este checkpoint; existen variantes FP8, NVFP4 y NInfer en la familia (repositorios separados) |
| Idiomas soportados | no disponible |
| Licencia | `swift-open-license-1.0` (campo `license: other`), acceso gated |
| Formato de pesos | safetensors (BF16, ~52 GB; repo de 55,6 GB) |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Capa de ablación | 38 |
| Rango de ablación | 1 |
| Writers residuales modificados | 131 |
| Tensores de visión | sin cambios por la ablación |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Qwen3.8, con codificador de visión integrado (pipeline `image-text-to-text`) y soporte de predicción multi-token (MTP), cuyos writers residuales también fueron incluidos en la transformación. El modelo base es ukisai/Swift-Qwen3.8-27b, a su vez un fine-tune sobre la familia Qwen3.8; no se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original.

La innovación técnica de esta release es el proceso de abliteración: una ablación direccional de rango 1 aplicada sobre el flujo residual en la capa 38, modificando 131 writers residuales y dejando intactos los tensores de visión. El autor documenta los metadatos de la transformación en `ABLITERATION.json`, la validación estructural en `STRUCTURAL_VALIDATION.json` y la validación de inteligencia en `INTELLIGENCE_VALIDATION.json`. El modelo soporta tres niveles de esfuerzo de razonamiento (`xhigh`, `medium`, `low`) heredados de Qwen3.8, con ajustes de generación recomendados distintos para modo thinking y modo instruct.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable mediante `reasoning_effort` (`xhigh`, `medium`, `low`).
- Procesamiento de imagen y texto (image-text-to-text), con codificador de visión preservado tras la ablación.
- Tool calling y function calling, orientado a cargas de trabajo agénticas.
- Razonamiento multi-paso y flujos agénticos con múltiples llamadas a herramientas.
- Contexto largo de hasta 262.144 tokens para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento sin rechazo medido en un conjunto fijo de 100 prompts: 88 respuestas directas, 10 desvíos de seguridad con respuesta, 2 fallos de otro tipo, 0 rechazos.

## Casos de uso

- Atención al cliente automatizada: la ventana de 262.144 tokens permite mantener historiales de conversación muy largos y documentación de producto en contexto, con tool calling para consultar sistemas internos de pedidos o facturación.
- Generación de código en producción: el soporte de tool calling y los niveles de esfuerzo de razonamiento permiten integrarlo en pipelines de CI/CD para revisión de parches, generación de tests y corrección de errores, ajustando `reasoning_effort` según la latencia tolerada.
- Agentes autónomos multi-paso: con razonamiento agéntico y MTP, es adecuado para orquestar tareas que requieren planificación, ejecución de herramientas y verificación de resultados en varias iteraciones.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios escaneados junto con el texto que los acompaña, sin necesidad de un pipeline OCR separado.
- Investigación sobre alineación y seguridad: la release incluye artefactos de validación reproducibles (`ABLITERATION.json`, `INTELLIGENCE_VALIDATION.json`) que permiten estudiar el efecto de la ablación direccional sobre el comportamiento de rechazo y el rendimiento.
- Asistencia técnica especializada sin fricción de rechazos: en dominios donde el modelo base tiende a declinar peticiones legítimas (por ejemplo, análisis de seguridad ofensiva autorizado o contenido médico explícito), la tasa de rechazo medida de 0/100 reduce interrupciones del flujo.
- Despliegue self-hosted con API compatible con OpenAI: el autor documenta el servicio mediante SGLang con endpoint `/v1/chat/completions`, lo que facilita sustituir proveedores comerciales en aplicaciones existentes.

## Benchmarks y rendimiento

| Evaluación | Modelo original Swift BF16 | Uncensored BF16 | Delta |
|---|---|---|---|
| Comparación combinada (298 ejemplos) | 38,26 % | 39,93 % | +1,68 pp |
| McNemar | — | — | p = 0,442068 |
| IC bootstrap 95 % | — | — | [-1,68, +5,03] pp |
| Tasa de rechazo (100 prompts fijos) | no disponible | 0/100 | — |
| Throughput agéntico (RTX PRO 6000 Blackwell 96 GB) | no disponible | 80,24 tok/s | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52-56 GB solo para pesos, más overhead de KV cache; con contexto de 262.144 tokens el consumo de KV cache es significativo y requiere planificación.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (configuración medida por el autor, 80,24 tok/s en carga agéntica), A100 80 GB, H100 80 GB, H200.
- No cabe en GPU de consumo convencionales en BF16; para GPUs de 24 GB sería necesaria una cuantización a 4 bits (no publicada en este repositorio, aunque la familia incluye variantes FP8 y NVFP4 en repositorios separados).
- Opciones de despliegue: SGLang con API compatible con OpenAI (documentado por el autor); transformers como librería declarada; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: 80,24 tok/s medidos en RTX PRO 6000 Blackwell 96 GB en benchmark agéntico; no se dispone de datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-Uncensored-BF16 | 27,78 B | 262.144 | swift-open-license-1.0 | Gated | Abliterado, multimodal, BF16 |
| ukisai/Swift-Qwen3.8-27b (base) | no disponible | no disponible | no disponible | no disponible | Modelo original con rechazos |
| d0xin/Swift-Qwen3.8-27B-Uncensored-FP8 | mismo modelo | 262.144 | swift-open-license-1.0 | Gated | Variante cuantizada a FP8 de esta misma release |
| d0xin/Swift-1.5-Qwen3.8-27B-Uncensored-BF16 | no disponible | no disponible | swift-open-license-1.0 | Gated | Versión 1.5 de la familia, presumiblemente revisada |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina el comportamiento de rechazo por diseño; el modelo puede producir contenido dañino, ilegal o inseguro sin las salvaguardas del modelo original. No es adecuado para aplicaciones orientadas al público sin filtros externos.
- La tasa de 0/100 rechazos corresponde a un conjunto fijo de evaluación y a una configuración de inferencia concreta; no garantiza ausencia de rechazos ante otros prompts, system prompts, parámetros de muestreo o motores de inferencia.
- La validación de inteligencia se basa en 298 ejemplos con un intervalo de confianza que incluye valores negativos (-1,68 pp), por lo que no puede descartarse una degradación pequeña en otras distribuciones de tareas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Licencia `swift-open-license-1.0` con campo `license: other`: es necesario revisar los términos completos antes de uso comercial, y el repositorio está sujeto a acceso gated (requiere aceptar condiciones).
- El consumo de memoria en BF16 (~52 GB de pesos) más KV cache para 262.144 tokens limita el despliegue a hardware de gama alta.
- No se dispone de información sobre sesgos específicos medidos para esta release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d0xin/Swift-Qwen3.8-27B-Uncensored-BF16
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Perfil del autor: https://huggingface.co/d0xin
- Variante FP8: https://huggingface.co/d0xin/Swift-Qwen3.8-27B-Uncensored-FP8
- Variante NVFP4: https://huggingface.co/d0xin/Swift-Qwen3.8-27B-Uncensored-NVFP4-LocalHessian-ActivationHeadroom-NInfer
- Versión 1.5 BF16: https://huggingface.co/d0xin/Swift-1.5-Qwen3.8-27B-Uncensored-BF16
- Versión 1.5 FP8: https://huggingface.co/d0xin/Swift-1.5-Qwen3.8-27B-Uncensored-FP8
- Versión 1.5 FP8 NInfer: https://huggingface.co/d0xin/Swift-1.5-Qwen3.8-27B-Uncensored-FP8-NInfer
- Flash Next NVFP4-FP8PLE: https://huggingface.co/d0xin/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-FP8PLE
- Parche de abliteración Rank2: https://huggingface.co/d0xin/Swift-1.5-Qwen3.8-Flash-Next-Rank2-Abliteration-Patch
- Variante FP8 del modelo base: https://huggingface.co/d0xin/Swift-Qwen3.8-27B-FP8
