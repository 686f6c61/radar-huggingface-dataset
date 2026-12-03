# Betelgeuse-AI/Inkling-2-Mini-Routing-Oracle

## Resumen

Inkling 2 Mini Routing Oracle (I2O2) es un par de predictores INT8 desarrollados por Betelgeuse-AI que acompañan al runtime nativo de Inkling 2 Mini en Betelgeuse v0.8.0. No se trata de pesos de un modelo de lenguaje, sino de artefactos auxiliares que predicen qué expertos MoE no residentes se van a necesitar durante la decodificación, para precargarlos en la caché de GPU dentro de ventanas PCIe ya ociosas. El objetivo es reducir el tiempo de espera por transferencia de pesos de expertos sin alterar las decisiones del router ni los tokens generados.

Los predictores se entrenaron a partir de trazas reales del checkpoint `thinkingmachines/Inkling-2-Mini` (estados ocultos, logits del router e IDs de routing) y se distribuyen en formato binario propietario `I2O2` con cuantización simétrica INT8 por fila. Con 8,94 MiB de payload INT8 en total (9.492.544 bytes en disco incluyendo cabeceras y tablas de escala), son artefactos extremadamente ligeros que se cargan en el arranque del servidor y se pueden sustituir sin recompilar.

Su relevancia es práctica: en una RTX 3060 de 12 GB con un i5-12400, el par combinado eleva el throughput de decodificación greedy de 45,15 a 50,31 tok/s (mediana) y elimina entre el 47,2 % y el 47,4 % del tiempo de parada expuesto por PCIe en una replay de caché con VRAM equivalente, manteniendo paridad numérica exacta en los logits de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor residual con RMSNorm compartido, profundidad 2, anchura 512, modulación afín por capa, cabezas skip de 128 y residual de gate-bias |
| Parametros totales | No disponible (payload INT8 de 8,94 MiB; no se declara recuento de parámetros) |
| Parametros activos | No aplica (no es un MoE; predice el routing de un MoE) |
| Longitud de contexto | No disponible (opera sobre taps de estado oculto, no sobre secuencias de texto) |
| Tipos de cuantizacion | INT8 simétrico exacto por fila con tablas float de escala y bias |
| Idiomas soportados | No disponible (no procesa texto de forma directa) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario `I2O2`, magic `0x324f3249`, versión 1 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Cada predictor es un tronco residual con RMSNorm compartido de profundidad 2 y anchura 512, con modulación afín por capa, cabezas skip de 128 dimensiones, un residual de gate-bias y una EMA de routing. El par cubre dos puntos de captura distintos: el coda tap0+1 (`d_in=6912`, `t_dim=512`, `lh=128`, `depth=2`, `nl=6`, `use_gb=1`) y el prelude tap6 (`d_in=3840`, mismas dimensiones restantes). La cabeza `tap6emb` con `d_in=6144` no forma parte de este release.

El entrenamiento se hizo sobre 250.823 tokens de decodificación procedentes de 697 prompts, recolectados de ejecuciones greedy reales de `bel-server` sobre el checkpoint original: estados ocultos FP16 en tap0 (final de la capa 5) y tap1 (primera pasada recurrente), logits y probabilidades del router, IDs de routing emitidos y máscaras de no residentes. Las etiquetas son pertenencia binaria top-8 a expertos no residentes, reconstruida desde `sigmoid(router_logit) + gate.bias` y validada contra los IDs emitidos con un 99,9715 % de acuerdo (318.725/318.816). Se usó AdamW con destilación soft del router (peso 1.0), BCE top-8 ponderada por byte (0.7), ranking pairwise con negativos duros (0.6), ponderación MXFP8 (1,75x negativos, 1,35x positivos), ponderación por deadline, dropout de entrada 0,08-0,10 y selección del mejor checkpoint de validación sobre 36-44 épocas. La validación usó request IDs reservados y un test sellado de 8.176 tokens de 16 prompts no vistos.

## Capacidades

- Predicción de pertenencia top-8 a expertos MoE no residentes en dos puntos del grafo (coda tap0+1 y prelude tap6).
- Precarga de pesos de expertos en la caché de GPU durante ventanas PCIe ociosas, sin bloquear el decode.
- Selección automática de variante por forma: `d_in=3840` corresponde al prelude tap6.
- Configuración del índice de tap del coda mediante la variable `INK2_ORACLE_CODA_TAP` (por defecto 1; se autodetecta 3 si el nombre contiene `tap03`).
- Activación y desactivación en caliente mediante `INK2_ORACLE=0/1` sin recompilar.
- No modifica routing, aritmética, muestreo, precisión de KV ni pesos del modelo objetivo.
- Verificación de integridad mediante `sha256sum -c SHA256SUMS`.

## Casos de uso

- Despliegue de Inkling 2 Mini en GPU de consumo: en una RTX 3060 de 12 GB el par combinado sube el throughput greedy de 45,15 a 50,31 tok/s, lo que permite servir el modelo con expertos parcialmente fuera de VRAM sin penalización severa de latencia.
- Servidores con VRAM limitada y expertos en RAM del host: el predictor anticipa los expertos no residentes y los mueve a la caché de GPU en ventanas PCIe ociosas, reduciendo el stall expuesto en un 47,2-47,4 % en la replay de caché con VRAM equivalente.
- Inferencia interactiva de baja latencia: con 512 tokens generados y decodificación greedy, la mediana sube de 45,15 a 50,31 tok/s y el pico de 47,01 a 50,74 tok/s, lo que se traduce en respuestas más rápidas en asistentes conversacionales.
- Pipelines de evaluación reproducibles: los harnesses en `tools/inkling2/benchmarks/learned-routing-oracle/` permiten reentrenar y validar los predictores sobre nuevas distribuciones de prompts.
- Ajuste fino del compromiso latencia/memoria: al no alterar los tokens generados (16/16 completions idénticas y `max_abs_diff = 0.00000000` en 200.058 logits), se puede activar en producción como optimización puramente de rendimiento.
- Sustitución de artefactos sin recompilar: el loader valida magic, versión y rangos de forma, de modo que se pueden intercambiar los ficheros y reiniciar el proceso para probar variantes.
- Investigación sobre prefetching de expertos MoE: sirve como referencia reproducible de un predictor ligero entrenado con destilación del router y ranking con negativos duros.

## Benchmarks y rendimiento

Test sellado con prompts no vistos (8.176 tokens):

| Metrica | Coda tap0+1 | Prelude tap6 |
|---|---:|---:|
| Recall top-8 | 72,32 % | 64,42 % |

Mediciones en vivo de `bel-server` sobre RTX 3060 12 GB / i5-12400 / 16 GB DDR4, 512 tokens generados, greedy:

| Configuracion | Mediana (tok/s) | Pico (tok/s) |
|---|---:|---:|
| Oracle desactivado | 45,15 | 47,01 |
| Solo coda tap0+1 | 47,64 | 48,74 |
| Solo prelude tap6 | 47,08 | 48,39 |
| Combinado, umbral por defecto 0,22 | 50,31 | 50,74 |

Suites de runtime retenidas y selladas: 50,33 y 50,37 tok/s de mediana con 6/6 y 16/16 completions greedy idénticas. Comprobaciones de paridad numérica: `max_abs_diff = 0.00000000` en los 200.058 logits de vocabulario en una posición de decode muestreada. Mediciones de release v0.8.0 con cinco prompts reales: 48,42 tok/s de mediana y 49,99 tok/s de pico, frente a 43,99 y 46,25 tok/s con el oracle desactivado; las seis salidas coincidentes tenían hashes SHA-256 idénticos.

## Requisitos de hardware

- CPU x86-64 con AVX-VNNI obligatorio para el motor nativo de Inkling 2 (`LLAMA_BUILD_INKLING2_ENGINE=ON`); validado en Intel Core i5-12400 con cinco hilos de motor.
- GPU con suficiente VRAM para el checkpoint de Inkling 2 Mini más la caché de expertos; validado en RTX 3060 de 12 GB.
- Memoria del host: 16 GB DDR4 en la configuración de referencia.
- Almacenamiento: 9.492.544 bytes para los dos ficheros binarios más el fichero de licencia.
- Despliegue mediante `bel-server` de Betelgeuse v0.8.0 o posterior; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput de referencia: 50,31 tok/s de mediana y 50,74 tok/s de pico en la configuración validada.
- Carga en el arranque del proceso; el intercambio de ficheros requiere reinicio, no recompilación.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada predictores de routing MoE comparables de otros autores; las alternativas dentro del ecosistema Betelgeuse (cabeza `tap6emb` con `d_in=6144`) no forman parte de este release y no se documentan sus métricas.

## Limitaciones y advertencias

- La precisión depende de la carga de trabajo, la distribución de prompts y el ancho de banda de memoria del host.
- Los predictores están entrenados específicamente para el router y las capas de Inkling 2 Mini; no son transferibles a otros modelos MoE.
- El recall top-8 en el test sellado es del 72,32 % (coda) y 64,42 % (prelude), por lo que una fracción significativa de expertos no residentes no se precarga a tiempo.
- Requieren AVX-VNNI; no funcionan en CPUs sin esa extensión.
- El formato `I2O2` es propietario y solo lo lee `tools/inkling2/ink2_oracle.cpp` de Betelgeuse v0.8.0 o posterior.
- El uso de estos artefactos queda sujeto a la model card y a la Model Acceptable Use Policy de `thinkingmachines/Inkling-2-Mini`, además de la licencia Apache-2.0.
- No se declaran idiomas soportados ni comportamiento multilingüe, al no procesar texto directamente.
- El repositorio tiene 0,0 GB y 48 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Betelgeuse-AI/Inkling-2-Mini-Routing-Oracle
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
