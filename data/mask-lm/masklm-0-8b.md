# mask-lm/MaskLM-0.8B

## Resumen

MaskLM-0.8B es un modelo especializado en extracción de información estructurada a partir de texto, desarrollado por el equipo de mask-lm. A diferencia de los modelos generativos convencionales, no produce texto nuevo: recibe un documento y una lista de tarjetas de tarea (nombre y descripción en lenguaje natural de qué buscar, con condiciones y campos opcionales) y devuelve únicamente spans de caracteres del propio documento de entrada, garantizando que cada resultado cumple `text[start:end] == span.text`. Esto elimina por diseño el riesgo de alucinación de valores inventados.

El modelo se construye como un fine-tuning del backbone Qwen/Qwen3.5-0.8B (868.597.006 parámetros totales, aproximadamente 0,8B), empaquetado con la librería propia `masklm` y publicado bajo licencia Apache 2.0. Su pipeline declarado es token-classification y está orientado a tareas de extracción de entidades nombradas, extracción de spans, extracción de relaciones, redacción de datos sensibles y extracción estructurada con campos.

Es relevante porque cubre un nicho concreto: extracción local, determinista en cuanto a fidelidad al texto y de bajo coste computacional (3,3 GiB de VRAM, 18,7 documentos por segundo en una GPU de escritorio según el autor), sin generar tokens de salida. El autor lo posiciona como el mejor de su clase de tamaño (hasta 2B parámetros) en su benchmark mask-bench y en nueve benchmarks públicos, aunque reconoce que modelos abiertos mayores (3-9B) y Claude Haiku 5.5 son más precisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tuning de Qwen/Qwen3.5-0.8B (transformer) con cabezas de extracción de spans; paquete `masklm` con kernels fla (flash-linear-attention) |
| Parametros totales | 868.597.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 por defecto; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (código y pesos) |
| Formato de pesos | safetensors (`model.safetensors`), cargable con `transformers` mediante `trust_remote_code=True` |

## Arquitectura y entrenamiento

MaskLM-0.8B parte del backbone Qwen/Qwen3.5-0.8B, cuya revisión queda fijada en el `config.json` del repositorio. Sobre ese backbone se añaden cabezas de predicción de spans y un pipeline de decodificación propio que devuelve offsets de caracteres sobre el documento de entrada, junto con puntuaciones de confianza por span y por campo. El modelo no genera texto: la salida se restringe siempre al contenido del documento, lo que estructuralmente impide inventar valores. La inferencia puede ejecutarse con el backbone en PyTorch (sdpa o flash-attn 2.8+) o en un motor vLLM en el mismo proceso y GPU, con las cabezas y el post-procesado sin cambios.

El autor declara datos de entrenamiento en el dataset mask-lm/masklm-0.8b-training-data, pero no detalla en la model card el número de tokens, la composición del corpus ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el formato de tarjetas (cards) unificado para múltiples tareas de extracción (menciones, valor único, registros con campos, frases de evidencia y candidatos de redacción) con condiciones expresadas en lenguaje natural, además del uso de kernels de flash-linear-attention (requieren Triton) y la posibilidad de servir el backbone en vLLM.

## Capacidades

- Extracción de menciones: devuelve todos los spans que corresponden a un tipo de entidad descrito en lenguaje natural (equivalente a NER flexible).
- Extracción de valor único: selecciona el mejor span para una descripción dada (por ejemplo, el total de una factura con su moneda).
- Extracción de registros con campos: devuelve objetos estructurados con campos nombrados y span y confianza por campo.
- Extracción de relaciones: soportada como tag del modelo (relation-extraction).
- Frases de evidencia: puede devolver la oración que respalda un dato.
- Candidatos de redacción: identifica spans sensibles para anonimización o censura de documentos.
- Condiciones en lenguaje natural sobre las tarjetas para acotar qué extraer.
- Confianza por span y por campo, útil para umbrales y revisión humana.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso; su ámbito es exclusivamente la extracción.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Procesamiento de facturas y albaranes: definir una tarjeta de tipo registro con campos número, proveedor, fecha e importe; el modelo devuelve los spans exactos del documento, lo que permite validar contra el texto original y reducir errores en la contabilidad automatizada.
- Extracción de entidades en contratos y documentos legales: tarjetas de menciones para partes, fechas, importes y jurisdicciones, con offsets que permiten resaltar cada entidad en un visor de documentos.
- Redacción de datos personales (PII): usar las tarjetas de candidatos de redacción para localizar nombres, direcciones y números antes de compartir o archivar documentos, manteniendo la trazabilidad mediante offsets.
- Enriquecimiento de bases de conocimiento: extraer relaciones y registros de informes y artículos para poblar grafos o tablas, con confianza por campo para filtrar extracciones dudosas.
- Procesamiento local y privado: al ejecutarse en 3,3 GiB de VRAM y no generar tokens de salida, encaja en flujos donde el texto no puede salir de la máquina (sanidad, banca, administración pública).
- Automatización de back office a escala: con 18,7 documentos por segundo en una GPU de escritorio, es viable procesar lotes grandes de correos, tickets o formularios en una sola máquina.
- Moderación y revisión documental: extraer menciones de categorías definidas por el usuario (por ejemplo, cláusulas de penalización) y devolver la frase de evidencia para revisión humana.

## Benchmarks y rendimiento

El autor reporta que MaskLM-0.8B obtiene la mejor puntuación de su clase de tamaño (modelos abiertos de hasta 2B parámetros) en mask-bench y en nueve benchmarks públicos, y que alcanza 18,7 documentos por segundo en una GPU de escritorio. Sin embargo, la información proporcionada no incluye las tablas numéricas de resultados ni los nombres y valores concretos de esos nueve benchmarks, por lo que no se presentan cifras comparativas.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,3 GiB de memoria GPU según el autor, en bf16 con el backbone en GPU.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GiB de VRAM; el autor menciona una GPU de escritorio para la cifra de 18,7 documentos por segundo, sin especificar el modelo exacto.
- Cabe en GPU de consumo: sí, con 3,3 GiB de VRAM es compatible con tarjetas de gama media y alta (por ejemplo, RTX 3060 en adelante); no se detallan modelos concretos.
- Despliegue: paquete `masklm` incluido en el repositorio (PyTorch con sdpa o flash-attn 2.8+), backbone opcional en vLLM 0.34 en el mismo proceso y GPU, y carga alternativa con `transformers` usando `trust_remote_code=True`. También funciona en CPU, más lento y con posibles diferencias en spans límite.
- Dependencias: Python 3.10+ (probado con 3.12 en Linux y Windows), torch 2.11.0, transformers 5.20.2, peft 0.21.2, flash-linear-attention 0.6.0; Triton necesario para los kernels fla (en Windows, `triton-windows`).
- Latencia y throughput: 18,7 documentos por segundo en una GPU de escritorio según el autor; no se detalla la latencia por documento ni la longitud media de los documentos evaluados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaskLM-0.8B | 0,87B | no disponible | Extracción de spans con tarjetas | Apache 2.0 | Hugging Face (mask-lm/MaskLM-0.8B) |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | Generación de texto | no disponible en la información | Hugging Face (Qwen/Qwen3.5-0.8B) |
| Modelos abiertos de 3-9B citados por el autor | 3-9B | no disponible | Generación y extracción | variable | no disponible |
| Claude Haiku 5.5 | no disponible | no disponible | Generación y extracción | propietaria | API de Anthropic |

El autor indica que los modelos abiertos de 3 a 9B y Claude Haiku 5.5 superan en precisión a MaskLM-0.8B, mientras que este lidera entre los modelos abiertos de hasta 2B en mask-bench y nueve benchmarks públicos. No se dispone de cifras concretas para una comparación numérica.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma en, sin soporte multilingüe documentado.
- Puede seleccionar un span incorrecto u omitir elementos, aunque no puede inventar texto fuera del documento.
- Diferencias en spans límite según la ruta de ejecución: CPU frente a GPU, sdpa frente a flash-attn, y kernels fla frente a la implementación en torch pueden alterar resultados en casos ambiguos.
- Los kernels fla requieren Triton; en Windows es necesario `triton-windows`, y sin Triton el modelo funciona más lento con aviso.
- flash-attn 2.8+ debe compilarse desde fuente con torch 2.11 (requiere toolkit CUDA), lo que complica el despliegue.
- vLLM 0.34 trae torch 2.14 y requiere un entorno separado; no está disponible en Windows ni macOS para esta integración.
- La longitud de contexto no está documentada, por lo que no se puede garantizar el comportamiento en documentos muy largos.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a dominios específicos.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene validar el rendimiento en el dominio propio antes de producción.
- La confianza por span y por campo debe calibrarse con datos propios; el autor no publica curvas de calibración.
- El modelo base Qwen3.5-0.8B se descarga desde el Hub en la primera llamada salvo que se indique una carpeta local (`backbone=<local folder>`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mask-lm/MaskLM-0.8B
- Dataset de benchmark mask-bench: https://huggingface.co/datasets/mask-lm/mask-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/mask-lm/masklm-0.8b-training-data
- Sitio web y demo: https://mask-lm.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
