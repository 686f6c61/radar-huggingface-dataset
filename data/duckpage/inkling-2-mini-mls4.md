# duckpage/inkling-2-mini-mls4

## Resumen

Inkling-2-Mini MLS4 es una conversión cuantizada del modelo multimodal Inkling-2-Mini de Thinking Machines, empaquetada en el formato MLS4 del motor de inferencia Malleus, desarrollado por duckpage. El objetivo es ejecutar un modelo de texto e imagen de gran contexto (262 144 tokens) en APUs AMD con arquitectura RDNA 3.5 (gfx1150 y gfx1151), un hardware habitualmente fuera del alcance de los motores de inferencia convencionales orientados a CUDA.

El modelo base es un transformer con bucles (*looped transformer*): 24 capas físicas, de las cuales las 12 intermedias (6..18) se ejecutan tres veces, de modo que cada token consume 48 visitas de capa. Combina arquitectura MoE con 128 expertos y 8 activos, atención con sesgo de posición relativa sobre las últimas 1024 posiciones, convolución corta de kernel 4 en la entrada y salida de cada capa, y una cabeza de vocabulario de 201 024 tokens a 8 bits.

La relevancia de esta variante está en su política de cuantización mixta: pesos lineales a 4 bits con proyecciones de atención a 8 bits y caché K/V a 8 bits, lo que reduce el estado de sesión a 8,3 GiB a contexto completo y limita la degradación de perplejidad al +6,50 % frente al checkpoint en bf16. El archivo pesa 15,4 GB e incluye la torre de visión (ViT de 23 capas, 0,64 GB) y la cabeza de borrador MTP (0,27 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), MoE, multimodal (texto e imagen) |
| Parametros totales | no disponible |
| Parametros activos | 8 de 128 expertos activos por token (cifra absoluta no disponible) |
| Longitud de contexto | 262 144 tokens (ventana nativa del checkpoint, sin YaRN) |
| Tipos de cuantizacion | MLS4: pesos lineales a 4 bits (W4A8 en prefill), proyecciones de atención a 8 bits, caché K/V a 8 bits con una escala fp32 por (posición, cabeza KV) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.malleus` (formato propietario del motor Malleus) |

## Arquitectura y entrenamiento

El modelo base, Inkling-2-Mini de Thinking Machines, emplea un transformer con bucles: 24 capas físicas donde el bloque central (capas 6 a 18) se recorre tres veces, sumando 48 visitas de capa por token. Cada capa incorpora una convolución corta de kernel 4 en la entrada y en la salida, residuos de atención sobre una pila de bloques en ejecución y un sesgo de posición relativa restringido a las últimas 1024 posiciones. La capa de mezcla de expertos usa 128 expertos con 8 activos por token, y la cabeza de salida opera a 8 bits sobre un vocabulario de 201 024 tokens.

La torre de visión es un ViT de 23 capas con un merger de dos capas (0,64 GB), y el paquete incluye además una cabeza de borrador MTP (0,27 GB) para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica principal de esta variante es la cuantización selectiva: mantener las proyecciones de atención a 8 bits reduce la degradación de perplejidad de +12,32 % (todo a 4 bits) a +6,50 %, con un top-1 de 91,10 % frente a 89,86 %. La caché K/V a 8 bits con una escala fp32 por posición y cabeza KV reduce el estado de sesión a 262 144 tokens de 16,6 GiB a 8,3 GiB.

## Capacidades

- Generación de texto e imágenes: pipeline `image-text-to-text`, con torre de visión ViT de 23 capas integrada en el mismo archivo de pesos.
- Razonamiento y generación de código: capacidades propias del modelo base, sin datos específicos publicados en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Decodificación especulativa: incluye cabeza de borrador MTP de 0,27 GB, con verificación bit-idéntica respecto al paso serial según la prueba `malleus spec-exact`.
- Modo de razonamiento (*thinking*): no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 262 144 tokens de contexto nativo, el modelo puede ingerir contratos, informes o bases de código completas en una sola pasada; el llenado medido de un prompt de 256 923 tokens es de 2621 s en un Radeon 890M con 32 GiB de RAM.
- Análisis de imágenes con texto asociado: la torre de visión integrada permite tareas de descripción, extracción de información y respuesta a preguntas sobre imágenes sin un segundo modelo.
- Asistente conversacional de contexto extenso en hardware de consumo: la caché K/V a 8 bits (8,3 GiB a contexto completo) hace viable mantener sesiones largas en APUs con memoria unificada.
- Despliegue en equipos AMD RDNA 3.5 sin GPU dedicada: el formato MLS4 y el motor Malleus están diseñados específicamente para gfx1150 y gfx1151, lo que habilita inferencia local en portátiles y mini-PC con esas APUs.
- Generación asistida con decodificación especulativa: la cabeza MTP incluida permite acelerar la decodificación manteniendo salidas bit-idénticas al paso serial, útil en pipelines que exigen reproducibilidad.
- Evaluación e investigación de arquitecturas con bucles: el modelo sirve como banco de pruebas para estudiar el efecto de *looped transformers* y MoE de 128 expertos en tareas multimodales.
- Prototipado de aplicaciones multimodal en un único archivo: al empaquetar grafo de texto, visión y borrador MTP en 15,4 GB, simplifica la distribución y el arranque de demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos medidos que sí aparecen son de inferencia y de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Perplejidad frente a bf16 (atención a 8 bits, resto a 4 bits) | +6,50 % |
| Top-1 frente a bf16 (misma configuración) | 91,10 % |
| Perplejidad frente a bf16 (todo a 4 bits) | +12,32 % |
| Top-1 frente a bf16 (todo a 4 bits) | 89,86 % |
| Prefill, prompt de 35 859 tokens (Radeon 890M, gfx1150) | 246,7 tok/s (147 s) |
| Decode a esa profundidad | 14,0 tok/s |
| Decode a 262 144 tokens | 6,1 tok/s |
| Llenado completo de prompt de 256 923 tokens | 2621 s (43,7 min), pico GTT 21,0 GiB |
| `malleus golden` (prefill): top-1 último token | 20/20 |
| `malleus golden` (prefill): argmax todas las posiciones | 534/727 |
| `malleus golden` (prefill): peor KL | 0,42253 |
| `malleus golden --decode`: top-1 último token | 20/20 |
| `malleus golden --decode`: argmax todas las posiciones | 536/727 |
| `malleus golden --decode`: peor KL | 0,33063 |

## Requisitos de hardware

- VRAM/memoria: el archivo de pesos ocupa 15,4 GB en disco; el estado de sesión K/V a 262 144 tokens son 8,3 GiB. El pico de GTT medido durante el llenado de 256K fue de 21,0 GiB, con 30,4 GiB de RAM libre en ese momento sobre un host de 32 GiB.
- GPU objetivo: APUs AMD RDNA 3.5, concretamente gfx1150 (Radeon 890M) y gfx1151. No hay soporte declarado para CUDA ni para otras arquitecturas.
- GPU de consumo: sí cabe en APUs con memoria unificada de 32 GiB; no se documenta compatibilidad con GPUs discretas NVIDIA o AMD de otras generaciones.
- Opciones de despliegue: motor Malleus v0.1.5 (comandos `serve`, `bench`, `convert`, `golden`, `spec-exact`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 246,7 tok/s con prompt de 35 859 tokens; decode de 14,0 tok/s a esa profundidad y 6,1 tok/s a 262 144 tokens. El llenado de 256K tardó 1904 s en la misma máquina sin otras cargas y 2621 s con los demás servicios del host activos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa disponible es interna, entre variantes de cuantización del mismo modelo:

| Variante | Perplejidad vs bf16 | Top-1 vs bf16 |
|---|---|---|
| MLS4 con atención a 8 bits (esta) | +6,50 % | 91,10 % |
| MLS4 con todo a 4 bits | +12,32 % | 89,86 % |

Frente al checkpoint original en bf16, esta variante reduce el peso a 15,4 GB y el estado K/V a 8,3 GiB a 262K, a cambio de la degradación indicada. No hay datos de otros modelos de la misma categoría (multimodales MoE con contexto de 256K) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un fine-tune cuantizado de Inkling-2-Mini, hereda los del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; la degradación de perplejidad de +6,50 % respecto a bf16 implica una pérdida de fidelidad medible en la distribución de salida.
- Limitaciones de contexto e idioma: la ventana es de 262 144 tokens sin YaRN; no se declaran idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base (thinkingmachines/Inkling-2-Mini) por si impone condiciones adicionales.
- Dependencia de hardware: el formato `.malleus` solo es utilizable con el motor Malleus sobre AMD RDNA 3.5 (gfx1150/gfx1151); no hay conversión documentada a GGUF ni a safetensors.
- Madurez del ecosistema: el motor está en versión v0.1.5, el repositorio registra 0 descargas y 0 likes, y la librería `malleus` no es estándar en el ecosistema de Hugging Face.
- Coste de prefill: el llenado de un prompt de 256K requiere más de 40 minutos en el hardware de referencia, lo que limita su uso interactivo con contextos muy largos.
- Integridad del archivo: el autor publica el sha256 (`7a049ce5736d30a93ff53da5d588e60563f98b710a150620b6c6046bab4bcc21`) y el tamaño exacto (15 426 659 424 bytes); conviene verificarlos tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckpage/inkling-2-mini-mls4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Malleus (repositorio): https://github.com/duckpage/malleus
- Documentación de modelos y curvas de Malleus: https://github.com/duckpage/malleus/blob/main/MODELS.md
