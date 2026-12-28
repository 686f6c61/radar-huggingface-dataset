# Lottolabs/Ling-3.3-Flash-TT-Baremetal-QB2-Experimental

## Resumen
Este repositorio no contiene pesos de un modelo nuevo, sino un paquete de motor de inferencia experimental para ejecutar Ling-3.3-Flash (564B, de inclusionAI) en hardware Tenstorrent Blackhole. Lo publica Lottolabs y se etiqueta como build experimental en desarrollo activo (v0.3i.0-exp), orientado al seguimiento de versiones y benchmarks de LocalMaxxing.

El objetivo es llevar un modelo MoE de 564B parámetros a un sistema Tenstorrent QuietBox 2 (2× Blackhole p300c, 4 chips, 480 cores Tensix, 128 GiB GDDR6 y 249 GiB DDR5 de host) mediante un motor C++20 "bare-metal" con firmware RISC-V y un empaquetador en streaming que convierte pesos BF16 en formatos K-BFP4/BFP8 sin redistribuir los pesos originales.

Es relevante porque muestra una ruta alternativa de despliegue local de un modelo grande fuera del ecosistema GPU, con cifras de latencia medidas en silicio real para MLA, MoE Top-8, KDA y un servidor HTTP compatible con la API de OpenAI. No se describe la arquitectura interna ni el entrenamiento del modelo base más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo describe el motor de ejecucion; el modelo base es Ling-3.3-flash, MoE segun las referencias a Top-8 MoE y MLA en la model card) |
| Parametros totales | 564B (indicado en el titulo de la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | K-BFP4 y K-BFP8 (conversion BF16 a K-BFP4/BFP8 mediante el empaquetador en streaming) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Sin pesos redistribuidos; shards BF16 empaquetados en streaming en formato K-BFP4/BFP8 compatible con el runtime |

## Arquitectura y entrenamiento
El repositorio no incluye pesos ni documenta el entrenamiento del modelo base. Se centra en el motor de ejecucion: un runtime bare-metal en C++20 con firmware para 5 RISC-V, compilado con `make.py`, que implementa kernels para MLA (L0) de DSpark, MoE Top-8 con formato 512E, KDA (atención lineal), DenseFFN y rollback en dispositivo. Incluye un tokenizador nativo en C++ (`LingTokenizer`), la plantilla de chat oficial Bailing-V3, prefilling por super-chunks coalescidos de 32 tokens y un pool de expertos en DDR5 mediante trabajo robo en 8 hilos sobre BAR4 WC.

Las mediciones verificadas en 4 chips son: DSpark L0 MLA en 480 cores a 810,0 µs con M=1 (2,87× más rápido) y 3.699,5 µs con M=5 (3,04×, 739,9 µs/token), con `max_diff_vs_M1 = 0.000000`, `4chip_eq = 1` y `pswpout_delta = 0`; MoE Top-8 512E a 323,4 µs/token con M=8 (3,16×) y `max_diff_vs_M1 = 0.000000`; KDA a 584,7 µs/token; DenseFFN a 284,9 µs/token; y rollback (RB) en 76,3 µs. El prefill por super-chunks reporta PCC = 1.000000.

## Capacidades
- Inferencia del modelo base inclusionAI/Ling-3.3-flash en Tenstorrent Blackhole (4 chips, 480 cores Tensix).
- Servidor HTTP/SSE compatible con OpenAI (`ling-serve`), con caché de prefijo KDA+CSA+DSpark en RAM de host.
- CLI de inferencia (`ling-run`) y biblioteca con interfaz C (`libling_regen.so`).
- Empaquetado en streaming de 53 shards BF16 a K-BFP4/BFP8 (`runtime/ling-pack-stream`).
- Tokenizador nativo C++20 con plantilla de chat Bailing-V3 (7/7 round-trip exacto).
- Pool de expertos MoE en DDR5 del host con robo de trabajo en 8 hilos.
- Prefilling coalescido de 32 tokens como super-chunk.
- Capacidades del modelo base (razonamiento, código, tool calling, multilingüe): no disponibles en la información proporcionada.

## Casos de uso
- Servir Ling-3.3-flash de forma local en hardware Tenstorrent Blackhole: se despliega con `ling-serve` exponiendo la API OpenAI para integrarse con clientes y frameworks existentes.
- Sustituir un endpoint en la nube por un backend compatible con OpenAI: el servidor HTTP/SSE permite redirigir peticiones sin cambiar el cliente.
- Investigación de kernels y operadores en silicio: el repo incluye fuentes de los kernels MLA, MoE Top-8, KDA y DenseFFN, útiles para validar rendimiento y corrección en 4 chips.
- Evaluación de cuantización K-BFP4/BFP8: el empaquetador en streaming permite probar formatos de baja precisión y medir su impacto en latencia y exactitud.
- Benchmarking reproducible para LocalMaxxing: las etiquetas y logs de silicio sirven para comparar versiones del motor upcasting números concretos.
- Reutilización de la biblioteca C en pipelines propios: `libling_regen.so` facilita incrustar la inferencia en aplicaciones C/C++ nativas.
- Despliegue en entornos sin GPU: el motor funciona sobre QuietBox 2 con GDDR6 y DDR5 de host, evitando depender de CUDA.

## Benchmarks y rendimiento

| Métrica (verificada en 4 chips) | Valor | Notas |
|---|---|---|
| DSpark L0 MLA, M=1 | 810,0 µs | 2,87× más rápido |
| DSpark L0 MLA, M=5 | 3.699,5 µs | 3,04×, 739,9 µs/token |
| MoE Top-8 512E, M=8 | 323,4 µs/token | 3,16× |
| KDA | 584,7 µs/token | - |
| DenseFFN | 284,9 µs/token | - |
| Rollback (RB) | 76,3 µs | - |
| Prefill por super-chunk | PCC = 1.000000 | 32 tokens coalescidos |

No se han publicado resultados de benchmarks estándar del modelo (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son de latencia de kernels en silicio, no de calidad.

## Requisitos de hardware
- Hardware objetivo: Tenstorrent QuietBox 2 (2× Blackhole p300c, 4 chips, 480 cores Tensix).
- Memoria del sistema: 128 GiB GDDR6 en las tarjetas y 249 GiB DDR5 de host para el pool de expertos MoE.
- Espacio en disco para el empaquetado: el script recomienda `--min-free-gib 120` y 8 hilos para procesar 53 shards BF16.
- No cabe en GPU de consumo; no se describe soporte CUDA.
- Despliegue: binarios Linux x86_64 (`ling-pack-stream`, `ling-run`, `ling-serve`), compilación desde fuentes con `make.py`.
- Latencia conocida: las métricas de silicio anteriores (µs por token en MLA, MoE, KDA y DenseFFN). Throughput global no disponible.

## Comparativa con modelos similares
No disponible: el repositorio es un motor y build experimental para hardware específico, y no se han aportado benchmarks de calidad ni comparativas con otras implementaciones.

## Limitaciones y advertencias
- Build experimental en desarrollo activo; apta para seguimiento y benchmarking, no para producción.
- No se redistribuyen pesos: es necesario descargarlos de `inclusionAI/Ling-3.3-flash` y empaquetarlos en streaming, lo que exige tiempo, disco y ancho de banda.
- Depende de hardware Tenstorrent Blackhole y de una QuietBox 2; no se ofrece soporte para GPU NVIDIA/AMD.
- El repo en Hugging Face tiene tamaño 0.0 GB: solo contiene código y referencias, no artefactos de peso.
- Licencia apache-2.0 en el repo; las condiciones de uso comercial del modelo base deben verificarse en la ficha de inclusionAI/Ling-3.3-flash.
- No hay datos sobre sesgos, riesgo de alucinación ni idiomas soportados del modelo base en la información disponible.
- Sesgos y alucinación del modelo base: no disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/Lottolabs/Ling-3.3-Flash-TT-Baremetal-QB2-Experimental
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Repositorio GitHub: https://github.com/LottoLottoLotto/qb2-baremetal
- Release etiquetada: https://github.com/LottoLottoLotto/qb2-baremetal/releases/tag/v0.3i.0-exp-ling-3.3-flash
- LocalMaxxing: https://www.localmaxxing.com
