# 0xBakeer/TandemLLM-Hy4.1-flash-EXL3-3.5

## Resumen
TandemLLM-Hy4.1-flash-EXL3-3.5 es una cuantización EXL3 de 3,56 bits por peso del modelo tencent/Hy4.1-flash, publicada por el usuario 0xBakeer. Empaqueta en un único repositorio de 112,4 GB el tronco LatentMoE de 220B parámetros (11,3B activos por token), las tablas SSD Engram de 64B, una torre de visión SigLIP2 de 27 capas y un borrador especulativo DFly2.1 de 5 capas embebido, todo en formato safetensors para la librería exllamav3.

El modelo resuelve el problema de servir un MoE de gran escala con contexto de 262.144 tokens en una única GPU de memoria unificada (NVIDIA DGX Spark con 128 GB), manteniendo precisión en rutas críticas: expertos MoE enrutados a 3,5 bits, atención y torre de visión a 5 bits, y embeddings y normas en BF16 o FP32. Es relevante porque demuestra que es viable ejecutar un modelo de 220B con visión, decodificación especulativa y memoria Engram en hardware de escritorio, con rendimiento medido publicado.

La información disponible corresponde a los metadatos del Hub y a la model card del autor; los idiomas soportados no están declarados en ningún campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LatentMoE con Engram SSD, vision SigLIP2 y drafter DFly2.1 embebido |
| Parametros totales | 35.661.846.205 (metadatos del Hub); tronco de 220B + tablas Engram de 64B en la model card |
| Parametros activos | 11,3B por token |
| Longitud de contexto | 262.144 tokens (ventana configurada en el perfil hy41-3.56) |
| Tipos de cuantizacion | EXL3 a 3,56 bits/peso global: expertos MoE e indexador disperso a 3,5 bits; atencion, expertos compartidos, proyecciones densas, cabeza de salida, torre SigLIP2 y proyecciones DFly2.1 a 5 bits; MLP del drafter a 3 bits; tablas Engram a 5 bits; embeddings, normas, proyecciones Engram y sumideros de atencion en BF16/FP32; pesos de router en FP16 |
| Idiomas soportados | no disponible |
| Licencia | other (tencent-hy-license) |
| Formato de pesos | safetensors (EXL3, librería exllamav3), 9 shards de modelo y 4 archivos de tablas Engram |

## Arquitectura y entrenamiento
El modelo es una cuantización, no un entrenamiento nuevo. Parte del checkpoint BF16 tencent/Hy4.1-flash (revisión `0db36964`, 440,53 GB) y lo convierte con exllamav3 1.6.7 y un parche específico añadido en `convert/`. La arquitectura es un tronco LatentMoE de 220B con 11,3B parámetros activos, complementado por cuatro tablas Engram SSD de tipo `mul1` y `target="stored"` (capas 1, 11, 21 y 31) que suman 40,92 GB en el paquete cuantizado. Incorpora además una torre de visión SigLIP2 de 27 capas y un borrador especulativo DFly2.1 de 5 capas integrado en el mismo pack, con `block_size=8`, 7 tokens redactados por ronda, `fuse012`, corrección de logits de rango 128 y proyecciones `mtp_fusion.eh_proj`.

El paquete cubre las 1.968 de 1.968 tensores del checkpoint original, con 62.976 proyecciones de expertos MoE y 783 marcadores escalares `mul1` verificados sin problemas según `quality/audit.json`. La calibración se diseñó explícitamente para evitar el hambre de rango en expertos MoE de código y tool calling. La model card menciona el uso de `engram_fp8_embedding: false` y etiquetas think para el modo de razonamiento, con un parámetro `reasoning_effort`. No hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y conversación multi-turno con ventana de 262.144 tokens y caché de prefijo que reduce la latencia a 0,25 s en 35,7k tokens y 0,23 s en 127,1k.
- Razonamiento con modo thinking configurable (`reasoning_effort=medium` reportado en la model card).
- Código: decodificación especulativa con DFly2.1 que alcanza 51,5 tok/s frente a 24,8 tok/s sin borrador en un DGX Spark.
- Llamadas a herramientas nativas en paralelo (`argkey`), con JSON válido y estructura `tool_calls` limpia.
- Capacidades de visión con SigLIP2 a 5 bits: OCR exacto y reconocimiento de color y forma en resoluciones de 768x256, 800x450 y 1600x900, con TTFT de 0,65-0,85 s en las dos primeras.
- Atención de largo alcance verificada: 100 % de precisión en NIAH (needle in a haystack) hasta 128k tokens.
- Capacidades multilingües: no disponibles declaradas en los metadatos.

## Casos de uso
- Atención al cliente de largo recorrido: la ventana de 262.144 tokens y la caché de prefijo (0,23 s de TTFT en 127,1k con 416x de aceleración) permiten mantener historiales extensos y documentación de producto sin recortes.
- Asistente de código en editor o CI/CD: con 51,5 tok/s en tareas de código (2,08x sobre decodificación simple) y soporte de tool calling, puede integrarse en revisiones automáticas, generación de parches o consultas al repositorio.
- Análisis de documentos técnicos: el modo thinking con `reasoning_effort` y la conversión de 3.744 a 600 tokens con TTFT de 2,97 s lo hacen adecuado para resumir informes, contratos o artículos largos.
- Extracción de información con visión y OCR: la torre SigLIP2 permite procesar capturas, escaneos o capturas de interfaz con recall exacto en color y forma, útil para verificación de facturas o inspección de UI.
- Agentes con planificación multi-paso: las llamadas a herramientas nativas en paralelo con JSON válido y 93,7 tok/s E2E a 8 carriles permiten servir varios usuarios o procesos simultáneos en una sola máquina.
- Evaluación y depuración de modelos de razonamiento: el modo thinking y la disponibilidad de pesos en un formato accesible abren la puerta para trazar cadenas de razonamiento o comparar comportamiento en tareas de matemáticas y lógica.
- Código y tool calling en producción sobre DGX Spark: el perfil `hy41-3.56` con 68,4 GiB de pesos y 71,3 GiB totales deja margen en 128 GB para caché KV de 8 carriles y vision activa.

## Benchmarks y rendimiento
Los datos disponibles son benchmarks internos de latencia y velocidad medida con TandemEngine v0.26.0, no benchmarks de calidad de razonamiento (MMLU, HumanEval, GSM8K no aparecen en la información proporcionada).

| Prueba | Configuración | Resultado |
|---|---|---|
| Decode simple, 1 petición, sin drafter | B=1, greedy | 24,8 tok/s (40,4 ms/tok) |
| Código, 512 tokens, con DFly2.1 | B=1, greedy | 51,5 tok/s (2,08x sobre plano) |
| Resumen técnico 3.744→600 tokens | B=1, DFly2.1 | 36,0 tok/s, TTFT 2,97 s (1.262 tok/s) |
| Resumen thinking 3.741→600 tokens | `reasoning_effort=medium` | 38,2 tok/s, TTFT 2,93 s (1.278 tok/s) |
| Seguimiento multi-turno con caché | Turn 3 cálido | 58,2 tok/s, TTFT 0,45 s (9,5x, 97,2 % reutilizado) |
| Llamadas a herramientas en paralelo | B=1, 2-3 llamadas | 6,80 tok/ronda, JSON válido |
| Decode concurrente | B=2 / B=4 / B=8 | 51,4 / 65,0 / 93,7 tok/s E2E |
| Prefill frío hasta 128k | 2,8k a 127,1k | 1.245 a 1.307 tok/s, 100 % NIAH |
| Vision SigLIP2 | 768x256 y 800x450 | 0,65-0,85 s TTFT (2,62 s en 1600x900) |
| Memoria tras carga | 8 carriles, 262.144 tokens | 71,3 GiB totales, 72,4 GiB tras 72 peticiones |

## Requisitos de hardware
- VRAM estimada: 68,4 GiB para los pesos en EXL3 a 3,56 bits/peso y 71,3 GiB de asignación total tras la carga con 8 carriles y ventana de 262.144 tokens; tras 72 peticiones en vivo hasta 127k sube a 72,4 GiB sin picos.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), que es donde se ha validado el perfil `hy41-3.56`. No hay pruebas publicadas en A100, H100 ni RTX 4090.
- Consumidor: no cabe en RTX 4090 ni en tarjetas de 24-48 GB, ya que se necesitan aproximadamente 72 GiB más espacio para caché KV y visión.
- Despliegue: exllamav3 1.6.7 con el parche de `convert/` (la versión stock no carga el pack), TandemEngine v0.26.0 con el perfil `ops/use-profile.sh hy41-3.56`, o TandemApp v0.21.0 con la guía de configuración de un clic.
- Latencia y throughput: 24,8 tok/s en decode simple y hasta 93,7 tok/s E2E con 8 carriles; el borrador DFly2.1 tarda 5,4/6,0/7,2/10,8 ms por ronda para B=1/2/4/8; el prefill frío se mantiene entre 1.245 y 1.354 tok/s de 2,8k a 127,1k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TandemLLM-Hy4.1-flash-EXL3-3.5 | 35.661.846.205 (total en Hub); 220B MoE / 11,3B activos según model card | 262.144 | 24,8-93,7 tok/s en DGX Spark, 100 % NIAH hasta 128k | other (tencent-hy-license) | Hugging Face, 4 descargas |
| tencent/Hy4.1-flash (BF16) | 220B MoE / 11,3B activos | no disponible en la ficha | no disponible | tencent-hy-license | Hugging Face, repositorio base |
| Alternativas de mismo tamaño en EXL3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada modelos directamente comparables en formato EXL3 de 3,5 bits ni con la misma combinación de Engram SSD, torre de visión y drafter embebido.

## Limitaciones y advertencias
- Licencia tencent-hy-license (campo `license: other`); las condiciones de uso comercial deben consultarse en el archivo `LICENSE` del repositorio y no están resumidas en la información disponible.
- Idiomas soportados no disponibles: no hay declaración de cobertura multilingüe más allá del inglés presumible en el checkpoint base.
- La versión stock de exllamav3 1.6.7 no carga este pack; requiere aplicar el parche de `convert/exllamav3-1.6.7-hy4.1-flash.patch`. En producción implica fijar la versión de la librería y mantener el parche.
- Una cuantización a 3,5 bits en expertos MoE puede degradar precisión en tareas sensibles; la model card menciona una calibración específica contra el hambre de rango en expertos de código y tool calling, pero no publica benchmarks de calidad tipo MMLU o HumanEval.
- Riesgo de alucinación no cuantificado; los únicos datos de fidelidad son de recuperación (NIAH al 100 % hasta 128k) y OCR exacto en visión.
- Consumo de memoria elevado (71-72 GiB) que restringe el despliegue a máquinas con memoria unificada o GPUs de gama alta; no hay pruebas en A100, H100 ni consumer.
- El modelo fue calibrado y medido exclusivamente en DGX Spark con TandemEngine; el rendimiento en otros motores de inferencia no está documentado.
- Etiquetas think en el prompt pueden no ser reconocidas por clientes de inferencia estándar; la model card indica que las respuestas con etiquetas think deben eliminarse en seguimientos multi-turno para aprovechar la caché de prefijo.
- Solo 4 descargas y 0 likes: el modelo es reciente (creado el 24 de diciembre de 2026) y carece de validación comunitaria.

## Enlaces
- Repositorio del modelo: https://huggingface.co/0xBakeer/TandemLLM-Hy4.1-flash-EXL3-3.5
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- TandemEngine v0.26.0: https://github.com/TandemLLM/TandemEngine/releases/tag/v0.26.0
- TandemApp v0.21.0: https://github.com/TandemLLM/TandemApp/releases/tag/v0.21.0
- Parche de conversión: `convert/exllamav3-1.6.7-hy4.1-flash.patch` (incluido en el repositorio del modelo)
- Auditoría de calidad: `quality/audit.json` (incluido en el repositorio del modelo)
- Hashes: `SHA256SUMS` (incluido en el repositorio del modelo)
