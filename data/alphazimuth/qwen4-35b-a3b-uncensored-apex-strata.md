# alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-APEX-Strata es un paquete de cuantizaciones GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, preparado por el usuario alphaZimuth para su ejecución en Strata, un motor de inferencia local para Windows con CUDA. El modelo base es una variante sin censura de la familia Qwen4 con arquitectura Mixture of Experts (MoE), 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, según indica el nombre. El paquete incluye tres niveles de cuantización (Nano, Balanced y Quality), un runtime MTP Q8_0 para decodificación asistida por draft y un codificador de imagen BF16 que habilita entrada multimodal.

La relevancia de esta ficha reside en que empaqueta, en un único repositorio, todo lo necesario para ejecutar un modelo MoE multimodal de gran tamaño en una GPU de consumo: tronco GGUF, tabla PLE, tokenizador, encoder de visión y runtime de decodificación especulativa. El autor publica benchmarks de velocidad y una comparación de calidad frente a una cuantización oficial de Qwen (Unsloth UD-Q5_K_XL), lo que permite evaluar el compromiso entre tamaño, velocidad y fidelidad.

No obstante, conviene advertir que la información disponible es exclusivamente la model card del autor y los metadatos de Hugging Face; no hay papers, documentación del modelo base ni datos de entrenamiento publicados en esta ficha. Los parámetros totales reales declarados en safetensors son 20.480.458.752 (unos 20,5 mil millones), cifra que no coincide con el "35B" del nombre comercial, por lo que se recomienda tratar la nomenclatura con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con soporte multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | 20.480.458.752 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (según el sufijo A3B del nombre); no confirmado en la información disponible |
| Longitud de contexto | 32K tokens (valor por defecto del launcher Strata); máximo nativo no disponible |
| Tipos de cuantizacion | GGUF en tres tiers: Nano (Q4_0 en PLE), Balanced (Q8_0 en PLE), Quality (Q6_K en expertos enrutados); PLE y MTP en Q8_0; encoder de imagen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tronco, PLE, MTP runtime, mmproj BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, según la nomenclatura del repositorio. El sufijo "A3B" sugiere aproximadamente 3 mil millones de parámetros activos por token, aunque no se detalla el número total de expertos ni la estrategia de enrutamiento. La model card menciona un componente denominado PLE (tabla de embeddings o proyección asociada) y un runtime MTP (Multi-Token Prediction) que actúa como draft para decodificación especulativa, lo que indica que el modelo base incorpora cabezas de predicción multi-token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o fine-tuning de seguridad. El autor indica que las cuantizaciones derivan del checkpoint BF16 de OpenUncensored en la revisión `e347b9c6954e6a2277e6805247cc8497488b2c2a`, pero no se documenta el proceso de entrenamiento del modelo original. La innovación técnica destacable del paquete es la integración de decodificación especulativa MTP con un runtime Q8_0 compartido, que según el autor mejora la velocidad de decodificación entre un 12,3 % y un 25,5 % según el tier.

## Capacidades

- Generación de texto y razonamiento general, incluyendo tareas aritméticas y de manipulación de cadenas (57 de las 100 tareas del benchmark interno son de este tipo).
- Procesamiento de imágenes: pipeline image-text-to-text con encoder BF16, capaz de identificar imágenes de prueba (rojo y azul) según la verificación del autor.
- Decodificación especulativa mediante MTP, con ganancia de velocidad medible en decodificación.
- Cuantización multinivel para adaptar el modelo a distintos presupuestos de VRAM y almacenamiento.
- Compatibilidad con API OpenAI en el servidor local de Strata (`http://127.0.0.1:8080/v1`).
- Soporte de tool calling, agentes o multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card está en inglés y chino simplificado, pero no se declaran idiomas soportados por el modelo.
- Modo "uncensored": el modelo base está etiquetado como sin censura, lo que implica ausencia de filtros de seguridad en las respuestas.

## Casos de uso

- Inferencia local en GPU de consumo: el tier Nano (24,71 GB) está pensado para ejecutarse en una RTX 5090 de 24 GB con contexto de 32K e INT8 KV, lo que permite desplegar un MoE multimodal en un equipo de sobremesa sin infraestructura de servidor.
- Asistente multimodal de escritorio: con el encoder BF16 activado, el modelo puede recibir imágenes y texto en un flujo image-text-to-text, útil para tareas de descripción, clasificación visual o respuesta a preguntas sobre capturas de pantalla.
- Prototipado de agentes con API compatible OpenAI: el servidor Strata expone `/v1`, de modo que herramientas que ya consumen la API de OpenAI pueden apuntar a `http://127.0.0.1:8080/v1` y usar los alias `apex-nano`, `apex-balanced` o `apex-quality`.
- Evaluación de cuantizaciones: el repositorio incluye tres tiers con benchmarks de velocidad y una comparación de calidad frente a UD-Q5_K_XL, lo que permite a un investigador medir el impacto de la cuantización en su propio conjunto de tareas antes de fijar una versión en producción.
- Generación de texto sin restricciones de contenido: al tratarse de una variante "uncensored", puede emplearse en investigación sobre sesgos, red teaming o generación creativa donde los filtros estándar resultan limitativos, siempre con las salvaguardas adecuadas.
- Despliegue en Windows con CUDA: el launcher `Start-Strata.cmd` y los scripts PowerShell facilitan la puesta en marcha en entornos Windows 11 con NVIDIA, reduciendo la fricción de configuración para equipos de desarrollo que no usan Linux.

## Benchmarks y rendimiento

El autor publica dos conjuntos de datos: velocidad de prefill y decodificación por tier, y una comparación de calidad en 100 tareas puntuadas automáticamente. Las mediciones se realizaron en una RTX 5090 D v2 de 24 GB, Windows 11, Strata `q4_lite` 0.1.74, contexto de 32K e INT8 KV.

| Tier | Descarga base | PLE | Prefill (tok/s) | Decode (tok/s) | Decode con MTP (tok/s) | Ganancia |
|---|---:|---|---:|---:|---:|---:|
| Nano | 24,71 GB | Q4_0 | 3.233,0 | 249,4 | 280,0 | +12,3 % |
| Balanced | 48,80 GB | Q8_0 | 6.060,3 | 190,7 | 227,0 | +19,0 % |
| Quality | 44,76 GB | Q5_0 | 5.870,0 | 172,3 | 216,3 | +25,5 % |

Comparación de calidad (100 tareas, temperatura 0, tres ejecuciones):

| Modelo | Puntuaciones | Media / 100 | Decode (tok/s) |
|---|---|---:|---:|
| APEX-I-Balanced | 84 / 85 / 82 | 83,7 | 253 |
| APEX-I-Quality | 81 / 81 / 83 | 81,7 | 239 |
| Unsloth UD-Q5_K_XL (base Qwen oficial) | 84 / 85 / 82 | 83,7 | 262 |

El autor señala que la prueba de McNemar pareada para la diferencia de 2,0 puntos entre Balanced y Quality arroja p = 0,453, por lo que la evidencia de una diferencia real de capacidad es limitada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el tier Nano requiere al menos 24,71 GB de descarga base más el runtime MTP (2,00 GB) y el encoder de imagen (0,90 GB) si se activan; el autor lo ejecuta en una RTX 5090 de 24 GB, lo que sugiere que el ajuste es muy justo y depende de la cuantización del KV cache (INT8).
- GPU recomendadas: RTX 5090 (24 GB) es la plataforma de referencia del autor; para los tiers Balanced (48,80 GB) y Quality (44,76 GB) se necesita una GPU con más VRAM o descarga a RAM del sistema (el autor dispone de 61,6 GB de RAM en su equipo de prueba).
- Cabe en GPU de consumo: sí, el tier Nano en una RTX 5090 de 24 GB; otros modelos de consumo con 24 GB o más podrían funcionar, pero no se han publicado pruebas.
- Opciones de despliegue: Strata Terminal con el componente Qwen4 `q4_lite` para NVIDIA CUDA (versión probada 0.1.74.4, motor 0.1.74). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill entre 3.233 y 6.060 tok/s y decodificación entre 172 y 280 tok/s según tier y uso de MTP, medidos en la RTX 5090 D v2 con contexto de 32K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (100 tareas) | Decode (tok/s) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| APEX-I-Balanced (este repo) | ~20,5B totales / ~3B activos | 32K | 83,7 | 253 | Apache 2.0 | Hugging Face |
| APEX-I-Quality (este repo) | ~20,5B totales / ~3B activos | 32K | 81,7 | 239 | Apache 2.0 | Hugging Face |
| Unsloth UD-Q5_K_XL (base Qwen oficial) | No disponible | No disponible | 83,7 | 262 | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE multimodal de ~20-35B) en la información proporcionada.

## Limitaciones y advertencias

- El nombre comercial "35B-A3B" no coincide con los parámetros totales reales declarados en safetensors (20,48 mil millones); conviene verificar la arquitectura antes de dimensionar hardware.
- La variante "uncensored" implica ausencia de filtros de seguridad; su uso en producción requiere salvaguardas externas y revisión legal según el contexto de aplicación.
- El autor no documenta sesgos conocidos, datos de entrenamiento ni evaluación de alucinación; no hay información disponible sobre estos riesgos.
- Los benchmarks de calidad se limitan a 100 tareas, con 57 de ellas aritméticas y de cadenas, y la diferencia entre tiers no es estadísticamente significativa (p = 0,453); no deben extrapolarse a capacidades generales.
- El contexto por defecto es de 32K tokens; el máximo nativo no está documentado.
- El despliegue está ligado a Strata Terminal en Windows con CUDA; no se documentan rutas alternativas (Linux, macOS, otros motores) en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento no están documentados en esta ficha, por lo que se recomienda revisar la licencia del checkpoint original antes de un despliegue comercial.
- El encoder de visión usa codificación en CPU, lo que puede añadir latencia en el procesamiento de imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-Strata
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release GGUF original APEX-I: https://huggingface.co/alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-GGUF
- Releases de Strata: https://github.com/Niko1221/Strata/releases
- Guía de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
- Resultados MTP y visión: mtp-results.json (en el repositorio)
- Resultados baseline: results.json (en el repositorio)
- Checksums SHA-256: SHA256SUMS.txt (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Interfaz local de Strata: http://127.0.0.1:8080/
