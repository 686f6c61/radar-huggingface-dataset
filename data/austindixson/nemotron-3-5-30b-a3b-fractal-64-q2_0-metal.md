# austindixson/Nemotron-3.5-30B-A3B-Fractal-64-Q2_0-Metal

## Resumen

Nemotron-3.5-30B-A3B-Fractal-64-Q2_0-Metal es un repositorio de artefactos (no de pesos) publicado por austindixson para ejecutar en Apple Silicon la cuantización Fractal-64 de tipo `block_q2_0` del modelo Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64. El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Nemotron 3.5, con 30B parámetros totales y 3B activos por token (denominación A3B), distribuido originalmente en formato GGUF orientado a CPU y adaptado aquí para el backend Metal de Apple.

El repositorio en sí no contiene pesos: incluye la model card, los parches fusionados del PR synchopate/llama-modchip#24 y los registros de benchmarks sobre Apple M1 Max y M3 Max. El fichero de pesos real se descarga desde el repositorio de Synchopate (`NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64.gguf`, 15.420.034.624 bytes, 14,36 GiB).

Su relevancia es doble: por un lado, demuestra que un MoE de 30B puede ejecutarse en memoria unificada de un Mac con 64 GB en un espacio de 14,36 GiB gracias a una cuantización de 3,75 bits por peso; por otro, documenta una mejora del kernel de decodificación Metal que multiplica por 1,23 la velocidad frente al kernel anterior en M1 Max y por 1,12 en M3 Max. No es un modelo nuevo, sino un artefacto de despliegue y medición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Nemotron 3.5 |
| Parametros totales | 30B (según denominación 30B-A3B) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 Fractal-64 (3,75 bits por peso, bloque `block_q2_0` de 64 pesos en 30 bytes) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en el repositorio) |
| Formato de pesos | GGUF (compatible con llama.cpp vía llama-modchip) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 30B parámetros totales y 3B activos por token, lo que sitúa su coste de cómputo por token en el orden de un modelo denso de 3B. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco se especifica la innovación arquitectónica interna de la familia Nemotron 3.5 más allá de la propia estructura MoE.

La aportación técnica de este repositorio es la cuantización Fractal-64: un formato `block_q2_0` que empaqueta 64 pesos en 30 bytes mediante una escala fp16, cuatro bytes de nibbles de subescala, 16 bytes de bits de índice bajo y 8 bytes de bits de índice alto. Cada peso es un índice de 3 bits sobre un codebook fijo de 8 valores, lo que da 3,75 bits por peso efectivos. Este layout no es compatible con el Q2_0 de llama.cpp estándar (18 bytes), por lo que requiere el fork llama-modchip, que incluye un kernel de decodificación Metal más rápido fusionado en su rama `main` mediante el PR #24.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Nemotron 3.5-30B-A3B.
- Ejecución eficiente en Apple Silicon mediante el backend Metal de llama-modchip, con kernel de decodificación optimizado para las operaciones de experto (`MUL_MAT_ID`).
- Inferencia en CPU y en GPU integrada de Apple con memoria unificada, sin necesidad de GPU dedicada.
- Capacidad de operar con un fichero de 14,36 GiB, lo que permite su despliegue en equipos con 64 GB de RAM unificada.
- Soporte de cuantización agresiva de 3,75 bits por peso con una degradación de perplejidad medida del 3,7 % frente a IQ4_XS.
- No se documentan en la información disponible capacidades específicas de tool calling, agentes, visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Inferencia local en Mac de sobremesa y portátiles de gama alta: el modelo cabe en 14,36 GiB y se ejecuta con Metal en un M1 Max de 64 GB a unos 57,65 tok/s de decodificación, lo que permite usar un MoE de 30B en un equipo personal sin GPU dedicada.
- Prototipado y evaluación de modelos MoE de gran tamaño: investigadores que quieran medir el comportamiento de un 30B-A3B en hardware Apple pueden desplegarlo con llama-modchip y comparar perplejidad y throughput con cuantizaciones estándar.
- Desarrollo de aplicaciones de escritorio con LLM integrado: al no requerir servidor GPU, el modelo puede empaquetarse en aplicaciones macOS que necesiten generación de texto local con requisitos de memoria moderados.
- Benchmarking de kernels y cuantizaciones: el repositorio incluye registros reproducibles (`llama-bench`, `test-backend-ops`, perplejidad en wikitext-2) que sirven como base para comparar nuevas optimizaciones Metal.
- Generación de texto por lotes en entornos con memoria unificada limitada: la cuantización de 3,75 bits permite mantener el modelo residente junto con otros procesos en equipos de 64 GB.
- Investigación sobre compresión de modelos: el formato Fractal-64 con codebook de 8 valores y subescalas es un caso de estudio para evaluar el equilibrio tamaño-calidad en MoE.
- Despliegue en estaciones de trabajo Apple para tareas de asistencia y redacción offline, donde la privacidad de los datos exige ejecución local.

## Benchmarks y rendimiento

Los datos proceden de los registros del autor sobre Apple M1 Max (64 GB) y M3 Max (128 GB), con `llama-bench -t 8 -p 512 -n 128 -r 3 -ngl 99`.

Decodificación (tg128, tok/s) y prefill (pp512, tok/s) en M1 Max:

| Fichero | Tamano (GiB) | Decode tg128 | Prefill pp512 |
|---|---:|---:|---:|
| Fractal-64, kernel PR #24 | 14,36 | 57,65 | 500,18 |
| Fractal-64, kernel Q2_0 anterior | 14,36 | 46,73 | 498,34 |
| Fractal-64, main sin parchear (sesión anterior) | 14,36 | 30,92 | 500,17 |
| IQ4_XS estándar (Nemotron-3.5-Lightning-30B-A3B) | 17,62 | 53,57 | 554,47 |
| Q2_K estándar (Nemotron-3.5-Lightning-30B-A3B) | 17,61 | 60,84 | 570,29 |

Decodificación en M3 Max (media de 9 muestras):

| Build | M3 Max | M1 Max |
|---|---:|---:|
| Kernel PR #24 | 78,60 | 57,65 |
| Kernel Q2_0 anterior | 70,22 | 46,73 |
| Upstream main | 71,24 | 30,92 |
| IQ4_XS estándar | 84,17 | 53,57 |
| Q2_K estándar | 84,41 | 60,84 |

Perplejidad en wikitext-2 test (`-c 512 --chunks 40`):

| Fichero | PPL |
|---|---:|
| Fractal-64 (cualquier kernel) | 6,9223 ± 0,18449 |
| IQ4_XS estándar | 6,6749 ± 0,17449 |
| Q2_K estándar | 6,7721 |

Relaciones destacadas: el kernel PR #24 es 1,23 veces el anterior en M1 y 1,12 en M3; frente a IQ4_XS es 1,076 en M1 pero 0,934 en M3; frente a Q2_K es 0,948 en M1 y 0,931 en M3. La perplejidad es un 3,7 % superior a IQ4_XS (intervalo pareado del 95 %: 1,026 a 1,048) y un 2,2 % superior a Q2_K. La operación de experto (`MUL_MAT_ID`, 6 de 128 expertos) baja de 199,3 a 91,5 us y de 191,9 a 91,9 us. En M3 el prefill no cambia con el PR (1045,92 frente a 1045,08 tok/s) y la PPL es 6,9247.

## Requisitos de hardware

- VRAM/RAM unificada: el fichero ocupa 14,36 GiB; se recomienda un equipo con al menos 32 GB de memoria unificada y, para uso cómodo junto al sistema, 64 GB.
- GPU compatibles: Apple Silicon con backend Metal. Los datos publicados cubren M1 Max (64 GB) y M3 Max (128 GB).
- No se documenta ejecución en GPU NVIDIA o AMD en esta información; el fork llama-modchip está orientado a Apple Silicon.
- Despliegue: llama-modchip (fork de llama.cpp) compilado con `BUILD_TESTS=1 ./apple-silicon/setup.sh`; no funciona con llama.cpp estándar por incompatibilidad del layout Q2_0.
- Verificación recomendada: `build/bin/test-quantize-fns` y `build/bin/test-backend-ops test -b MTL0 -p q2_0`.
- Throughput estimado: 57,65 tok/s de decodificación en M1 Max y 78,60 tok/s en M3 Max con el kernel PR #24; prefill de 500,18 tok/s en M1 y 1045,92 tok/s en M3.
- Limitación térmica: en M1 Max se observa una caída sostenida de unos 14-16 % tras 8-12 s de decodificación continua (de 59,8 a unos 51 tok/s). En M3 Max no se detecta escalón sostenido en 12 repeticiones (caída máxima del 3,4 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decode M1 Max | PPL wikitext-2 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Fractal-64 (este repo, PR #24) | 30B totales / 3B activos | no disponible | 57,65 tok/s | 6,9223 | openmdw-1.1 | GGUF en Synchopate |
| Nemotron-3.5-Lightning-30B-A3B IQ4_XS | 30B totales / 3B activos | no disponible | 53,57 tok/s | 6,6749 | no disponible | GGUF estándar |
| Nemotron-3.5-Lightning-30B-A3B Q2_K | 30B totales / 3B activos | no disponible | 60,84 tok/s | 6,7721 | no disponible | GGUF estándar |

La comparación se limita a variantes de cuantización del mismo modelo base, que es lo que documenta la información disponible. Frente a IQ4_XS, Fractal-64 ocupa 3,26 GiB menos (14,36 frente a 17,62 GiB) y decodifica un 7,6 % más rápido en M1 Max, a costa de un 3,7 % más de perplejidad. Frente a Q2_K, es un 5 % más lento en decodificación y un 2,2 % peor en perplejidad, aunque el Q2_K estándar no es una cuantización real de 2 bits (sus tensores de experto rondan los 4,5 bits por peso). En M3 Max, Fractal-64 queda por debajo de ambas cuantizaciones estándar en decodificación.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una model card con parches y registros de benchmark. Los pesos deben descargarse del repositorio de Synchopate.
- Incompatibilidad con llama.cpp estándar: el layout `block_q2_0` de 30 bytes no coincide con el de 18 bytes de upstream; la carga falla con un desajuste de offset de tensor.
- Calidad: la perplejidad es un 3,7 % superior a IQ4_XS y un 2,2 % superior a Q2_K; es una cuantización de 3,75 bits con pérdida apreciable.
- Rendimiento dependiente del chip: en M3 Max el kernel PR #24 es más lento que IQ4_XS (0,934) y que Q2_K (0,931); la ventaja solo se mantiene en M1 Max.
- Estrangulamiento térmico en M1 Max tras 8-12 s de decodificación sostenida, con caída del 14-16 %.
- El prefill no mejora con el PR #24 y es inferior al de las cuantizaciones estándar (0,902 frente a IQ4_XS y 0,877 frente a Q2_K en M1 Max).
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Licencia openmdw-1.1: conviene revisar el texto completo antes de uso comercial, ya que el repositorio la etiqueta como `other`.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/austindixson/Nemotron-3.5-30B-A3B-Fractal-64-Q2_0-Metal
- Pesos (Synchopate): https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF
- Fork llama-modchip: https://github.com/synchopate/llama-modchip
- PR #24 (kernel Metal de decodificación): https://github.com/synchopate/llama-modchip/pull/24
