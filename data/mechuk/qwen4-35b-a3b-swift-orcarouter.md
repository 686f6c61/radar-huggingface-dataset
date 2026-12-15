# MECHUK/Qwen4-35B-A3B-Swift-OrcaRouter

## Resumen

Qwen4-35B-A3B-Swift-OrcaRouter es un paquete de modelos denominado GCNStrata, publicado por el usuario MECHUK y derivado de varios modelos base de la familia Qwen4-35B-A3B (un modelo de mezcla de expertos de 35.000 millones de parámetros totales y 3.000 millones activos). No es un checkpoint autónomo de Transformers ni un GGUF único: el snapshot completo debe descargarse y cargarse mediante el motor GCNStrata, que resuelve las rutas declaradas en el manifiesto `strata-model.json`.

El paquete combina un tronco nativo de 40 capas derivado de la conversión Swift en Q8_0, una proyección de rango tres inspirada en OrcaRouter aplicada únicamente a las proyecciones descendentes de los expertos enrutados de los bloques 20 a 39, un segundo shard con una tabla Engram IQ4_NL y un borrador de decodificación especulativa DFlash2 en modo Dymoo. También incluye un proyector de visión en F16 para el tronco. La licencia declarada es Apache-2.0.

Su relevancia es acotada: se trata de un experimento de fusión y cuantización orientado a entornos con GPUs gfx906 (por ejemplo, AMD Radeon VII) y a configuraciones de contexto muy largo (se menciona un ajuste de 350.000 tokens, que el autor aclara que es configuración y no garantía de capacidad). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no reclama mejoras de seguridad, calidad ni velocidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, tronco nativo de 40 capas con 256 expertos por capa (40 × 256 slots) |
| Parámetros totales | 35B según el nombre del modelo (recuento sin verificar; el autor indica que no se infiera tamaño de pesos ni VRAM a partir de él) |
| Parámetros activos | 3B según el nombre del modelo (A3B) |
| Longitud de contexto | 350.000 tokens como ajuste de configuración en el perfil de referencia; no es una garantía de capacidad en otras máquinas |
| Tipos de cuantización | Q8_0 (primer shard Swift), IQ4_NL (tabla Engram), Q4 (borrador attn_mix), F16 (proyector de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete GCNStrata con manifiesto `strata-model.json`, shards GGUF y tabla Engram separada; no es un GGUF único ni un checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 40 capas y 256 slots de experto por capa. Sobre esa base, el autor aplica una conversión del primer shard Swift Q8_0 a un tronco nativo de 40 capas con entradas de tensor divididas y sin bloque MTP. La única modificación estructural respecto al tronco Swift sin proyectar es la proyección de rango tres derivada de OrcaRouter, aplicada exclusivamente a las proyecciones descendentes de los expertos enrutados de los bloques 20 a 39. El autor aclara explícitamente que esto no constituye un checkpoint OrcaRouter completo.

El paquete incorpora además un segundo shard con una tabla Engram IQ4_NL enlazada de forma independiente (no debe concatenarse con el primer shard), un perfil estático de expertos que enumera los 40 × 256 slots en round-robin sin historial de uso, un borrador de decodificación especulativa DFlash2 en modo Dymoo (con el drafter `attn_mix` convertido a Q4 localmente) y un proyector de visión F16 con un helper de visión residente en CPU (16 hilos, 1024 tokens de imagen). Se generó un paquete de compatibilidad BF16 para el tronco, cuyo pool denso es dato del modelo y no un ejecutable. No se distribuyen ejecutables ni configuración de host; solo los archivos del runtime pack.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO. El autor indica que los pesos modificados pueden alterar el comportamiento de rechazo y no reclama ninguna mejora de seguridad, calidad o velocidad.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Razonamiento y modo de pensamiento: el tokenizador `swift-q8-agent-tools-v1` añade guía de herramientas en XML cuando el pensamiento está desactivado.
- Uso de herramientas (tool calling) mediante la plantilla de tokenizador específica del paquete.
- Capacidades de visión: el paquete incluye un proyector F16 y un helper de visión en CPU con 1024 tokens de imagen.
- Decodificación especulativa mediante el borrador DFlash2 en modo Dymoo, con rutas `dflash2.draft` y `dflash2.target`.
- Soporte de contexto largo configurable (hasta 350.000 tokens en el perfil de referencia).
- Capacidades multilingües: no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma específica más allá del soporte de herramientas.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias al ajuste de 350.000 tokens del perfil de referencia, aunque el autor advierte que esa cifra es configuración y no garantía de capacidad en otras máquinas.
- Generación de código con uso de herramientas: la plantilla `swift-q8-agent-tools-v1` añade guía XML para tool calling, lo que permite integrar el modelo en pipelines que invocan funciones externas; los argumentos generados deben validarse antes de ejecutarlos.
- Asistentes de agente con razonamiento multi-paso: el modo de pensamiento y la guía de herramientas en XML permiten encadenar pasos de razonamiento y llamadas a herramientas en un mismo flujo.
- Análisis de documentos e imágenes: el proyector de visión F16 con 1024 tokens de imagen permite procesar capturas, diagramas o documentos escaneados junto con texto en el mismo contexto.
- Procesamiento de contextos extensos (por ejemplo, revisión de repositorios o expedientes largos): el ajuste de 350.000 tokens permite cargar grandes volúmenes de texto, sujeto a la memoria disponible en el hardware.
- Despliegue en hardware AMD gfx906: el perfil de referencia usa cuatro dispositivos gfx906 con Q8 Direct512 y TP4 muestreado, por lo que es adecuado para entornos con GPUs AMD de esa generación.
- Aceleración de inferencia mediante decodificación especulativa: el borrador DFlash2 en modo Dymoo puede reducir la latencia en generación autoregresiva, siempre que el motor GCNStrata esté configurado con las rutas correctas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explícitamente que no se infiera tamaño de pesos ni VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: el perfil de referencia usa cuatro dispositivos gfx906 (familia AMD Radeon VII) con Q8 Direct512 y TP4 muestreado.
- Compatibilidad con GPU de consumo: no disponible; el único perfil documentado requiere cuatro GPUs gfx906.
- Opciones de despliegue: motor GCNStrata con ruta nativa Qwen4 (repositorio `0FL01/GCNStrata`, commit `6e3f21dede948eeb0046648c5c822c97480c73d8`), siguiendo `docs/OPERATIONS.md`. No se distribuyen ejecutables ni configuración de servidor.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: 50,8 GB.
- Nota de carga: descargar el snapshot completo, verificar con `sha256sum -c SHA256SUMS`, resolver las rutas de `strata-model.json` contra la raíz del snapshot, seleccionar `swift-q8-agent-tools-v1` como tokenizador del servidor, configurar `STRATA_DFLASH2`, `STRATA_DFLASH2_TARGET` y `STRATA_DYMOO=1`, y usar el mismo tronco para `vision.model` con el proyector F16 y el helper de visión en CPU (16 hilos, 1024 tokens de imagen). Iniciar sesiones nuevas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MECHUK/Qwen4-35B-A3B-Swift-OrcaRouter | 35B totales / 3B activos (sin verificar) | 350.000 configurado en perfil de referencia | Apache-2.0 | Paquete GCNStrata (GGUF + Engram + DFlash2) | 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Checkpoint Transformers | Modelo base upstream |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | No disponible | GGUF | Modelo base del primer shard |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | No disponible | No disponible | No disponible | Modelo base de la proyección OrcaRouter |
| Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF | 35B totales / 3B activos | No disponible | No disponible | GGUF | Modelo base del segundo shard y mmproj |
| dymoo/Qwen4-35B-A3B-DFlash2 | 35B totales / 3B activos | No disponible | No disponible | No disponible | Modelo base del borrador especulativo |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el motor GCNStrata y su ruta nativa Qwen4; no funciona como GGUF estándar en llama.cpp, Ollama o vLLM sin adaptación.
- El paquete no incluye ejecutables, helper de visión ni configuración de servidor; el usuario debe aportar su propio motor y ajustes.
- El segundo shard es una tabla Engram IQ4_NL enlazada de forma independiente; no debe concatenarse con el primer shard.
- El ajuste de 350.000 tokens es una configuración del perfil de referencia y no una garantía de capacidad en otras máquinas.
- Los pesos modificados pueden alterar el comportamiento de rechazo; el autor no reclama mejoras de seguridad, calidad ni velocidad.
- Las salidas y los argumentos de herramientas generados pueden ser incorrectos o inseguros y deben validarse antes de su uso.
- El perfil estático de expertos enumera los 40 × 256 slots en round-robin y no contiene historial de uso.
- El recuento de parámetros no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor advierte de salidas incorrectas o inseguras.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache-2.0, con archivos LICENSE, NOTICE y directorio `licenses/`; los proyectos upstream se acreditan por procedencia, no por respaldo.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción.
- El borrador `attn_mix` es una conversión local a Q4, no el archivo BF16 upstream.

## Enlaces

- Hugging Face: https://huggingface.co/MECHUK/Qwen4-35B-A3B-Swift-OrcaRouter
- Motor GCNStrata (commit de referencia): https://github.com/0FL01/GCNStrata/tree/6e3f21dede948eeb0046648c5c822c97480c73d8
- Documentación de operaciones de GCNStrata: https://github.com/0FL01/GCNStrata/blob/main/docs/OPERATIONS.md
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Swift GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF/tree/660ec6cb76afef682697c24d03c331ee2d9c0d05
- OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/tree/e21b34a6b62ace7287f2473efb86c395f5bc1823
- Qwara: https://huggingface.co/Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF/tree/987ba302abee8db97868336d394f06eb517776a1
- Dymoo DFlash2: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFlash2/tree/708b723b9230719d50621876677a5f0c99dd85eb
