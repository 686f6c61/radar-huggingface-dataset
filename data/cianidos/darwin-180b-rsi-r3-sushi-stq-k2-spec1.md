# Cianidos/Darwin-180B-RSI-R3-Sushi-STQ-K2-spec1

## Resumen

Darwin-180B-RSI-R3-Sushi-STQ-K2-spec1 es un empaquetado cuantizado del modelo Darwin-180B-RSI-R3, publicado por el usuario Cianidos en Hugging Face. No es un modelo entrenado desde cero, sino una conversión del checkpoint BF16 original a un formato propietario denominado Sushi, diseñado específicamente para inferencia local en Apple Silicon mediante streaming de expertos desde SSD. El pack incorpora el trunk denso en 8 bits, los expertos enrutados con el códec STQ K2 spec1 y una tabla n-gram BF16 residente en disco.

El modelo base Darwin-180B-RSI-R3 es un modelo de mezcla de expertos (MoE) multimodal con capacidades de razonamiento y visión, con 72.342 millones de parámetros reales según los safetensors y una ventana de contexto nativa de 262.144 tokens. A pesar del nombre comercial "180B", el recuento efectivo de parámetros es de aproximadamente 72,3 mil millones. Soporta inglés, coreano, chino y japonés, y se distribuye bajo la licencia qwen-community-1.0.

La relevancia de esta ficha radica en que ilustra una tendencia creciente: la cuantización extrema orientada a hardware específico (en este caso, Apple M5 Max con 128 GiB de memoria unificada) que permite ejecutar modelos de decenas de miles de millones de parámetros en equipos de consumo profesional. El pack ocupa 140 GB en disco, pero solo mantiene unos 37 GiB residentes en RAM, delegando la tabla n-gram al SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-language, trunk denso 8-bit y expertos enrutados STQ |
| Parametros totales | 72.342.355.859 |
| Parametros activos | no disponible (top-10 routing sobre 512 expertos por capa, dato de activos no explicitado) |
| Longitud de contexto | 262.144 tokens (nativo, sin extensión a 1M) |
| Tipos de cuantizacion | Trunk denso 8-bit (group size 64, gptq); expertos enrutados STQ K2 spec1-w16; tabla n-gram BF16 |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | qwen-community-1.0 (etiquetada como "other" en metadatos) |
| Formato de pesos | safetensors en formato Sushi (no GGUF, no ExLlamaV3, no Transformers estándar) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 512 expertos por capa en 48 capas de expertos enrutados, routing top-10, y un trunk denso. Incorpora una cabeza MTP (multi-token prediction) nativa y pesos de visión, lo que lo convierte en un modelo image-text-to-text. La arquitectura exacta del backbone (atención, normalización, etc.) no se detalla en la información disponible.

El entrenamiento original del modelo base no se describe en la información proporcionada: no se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el proceso de cuantización: conversión desde los pesos BF16 originales con el conversor Sushi 1.9.1, calibración con 65.536 tokens de mezcla de prosa y código, 16 expertos por lote, factorización de Hessiana en float64 y `pin_pass 64`. Se conservan los 512 expertos por capa sin poda ni fine-tuning adicional. El tiempo de conversión fue de aproximadamente 3 horas y 36 minutos.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento etiquetado mediante etiquetas think.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con pesos de visión incluidos en el pack.
- Generación de código y matemáticas (el modelo base se presenta como modelo de razonamiento).
- Routing de expertos exacto: `--expert-pick-tolerance 0` garantiza que no se sustituye un experto seleccionado por uno en caché.
- Cabeza MTP (multi-token prediction) nativa para decodificación especulativa.
- Soporte multilingüe en inglés, coreano, chino y japonés.
- Contexto largo de hasta 262.144 tokens.
- API compatible con OpenAI (`/v1`) y con Anthropic, servida por el runtime Sushi.
- Tabla n-gram BF16 de 320.001.536 filas × 160 para modelado de secuencias.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el pack está medido y verificado en un Apple M5 Max con 128 GiB de memoria unificada, lo que permite ejecutar un MoE de 72B parámetros en un equipo de sobremesa sin GPU dedicada.
- Asistentes de código con contexto largo: con 262.144 tokens de ventana, el modelo puede ingerir repositorios completos o múltiples archivos en una sola sesión para tareas de refactorización y revisión.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales en un pipeline unificado.
- Atención al cliente multilingüe: cubre inglés, coreano, chino y japonés, adecuado para organizaciones con usuarios en esos mercados.
- Prototipado de agentes con tool calling: la API compatible con OpenAI y Anthropic facilita la integración en frameworks de agentes existentes sin adaptadores personalizados.
- Investigación en cuantización extrema: el pack sirve como referencia reproducible de cuantización STQ con calibración documentada (hash SHA-256 del corpus) y pantalla KLD publicada.
- Despliegue con streaming desde SSD: para entornos donde la RAM es limitada pero se dispone de almacenamiento rápido, el modelo mantiene solo ~37 GiB residentes y lee la tabla n-gram desde disco.

## Benchmarks y rendimiento

La model card incluye una pantalla KLD (divergencia KL) frente al modelo profesor BF16, no un benchmark de capacidades. Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Profesor (BF16 rev. 31e434388) NLL estricto medio | 0,1660567 |
| Fixture | 4 prompts (2 código + 2 prosa) × 64 tokens, top-k 10 |
| Medicion KLD | media hasta primer EOS sobre 256 posiciones |
| Fecha de medicion | 2026-12-04/05 |

La model card advierte explícitamente que se trata de una pantalla (screen), no de un benchmark de capacidades, y que diferencias relativas por debajo del 1 % están en el suelo de redondeo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 37 GiB residentes en memoria unificada para la parte de pesos; la tabla n-gram BF16 de 95,4 GiB permanece en SSD y se lee por pread fragmentado.
- Hardware medido: Apple M5 Max con 128 GiB de memoria unificada, macOS 27.2, SSD externo por USB/Thunderbolt, alimentación de red.
- Cabe en consumer GPU: no aplica en el sentido tradicional; está diseñado para Apple Silicon. Para Macs más pequeños, el autor remite al hermano EXL3 `Darwin-180B-RSI-R3-Sushi-2.5bpw`, medido para caber en 48 GiB.
- Despliegue: exclusivamente mediante el runtime Sushi (versión 1.9.1 en construcción, verificada en 1.9.2). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Instalación: `brew install beamivalice/tap/sushi` y descarga con `hf download`.
- Latencia y throughput: no se proporcionan cifras concretas de tokens por segundo en la información disponible; solo se indica que las mediciones se hicieron con MTP activado y contexto servido de 262.144.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3-Sushi-STQ-K2-spec1 | 72,3B | 262.144 | Sushi safetensors | qwen-community-1.0 | Hugging Face (0 descargas) |
| Darwin-180B-RSI-R3-Sushi-2.5bpw (hermano EXL3) | no disponible | no disponible | Sushi/EXL3 | no disponible | Hugging Face |
| Darwin-180B-RSI-R3 (BF16 original) | no disponible | no disponible | safetensors | no disponible | Hugging Face (FINAL-Bench) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La comparación se limita a formato, tamaño y requisitos de memoria.

## Limitaciones y advertencias

- El nombre "180B" no refleja el recuento real de parámetros (72,3B); puede inducir a error en la planificación de recursos.
- Formato propietario Sushi: no es un checkpoint GGUF, ExLlamaV3 ni Transformers estándar. Solo funciona con el runtime Sushi en versiones 1.9.x verificadas; otras versiones no han sido probadas.
- Requiere descargar los 140 GB completos, incluidos los 33 fragmentos de la tabla n-gram; la tabla es parte del modelo, no metadato opcional.
- Dependencia de SSD rápido: la tabla n-gram se lee desde disco en cada uso, lo que puede afectar la latencia según el almacenamiento.
- La pantalla KLD publicada no es un benchmark de capacidades; no hay evidencia de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos generativos de este tamaño.
- Sesgos: no documentados en la información proporcionada.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial, ya que los metadatos la etiquetan como "other".
- El pack tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- El autor advierte que no es una reproducción de las recetas oficiales de Sushi ni un repack de builds EXL3 SC.

## Enlaces

- Hugging Face: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-STQ-K2-spec1
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Revisión del modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3/tree/31e434388ffcb0dcb7897fed33b3bc70302384e1
- Hermano EXL3: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw
- Repositorio Sushi: https://github.com/beamivalice/sushi
- Paper referenciado: arxiv:2605.14386
- Paper referenciado: arxiv:2609.20269
