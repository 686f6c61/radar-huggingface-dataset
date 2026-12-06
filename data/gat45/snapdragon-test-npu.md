# gat45/snapdragon-test-npu

## Resumen

`gat45/snapdragon-test-npu` es un repositorio de Hugging Face cuyo contenido no es una model card convencional, sino un archivo técnico de reproducibilidad de benchmarks sobre aceleración NPU en un SoC móvil. El autor (usuario `gat45`) documenta en francés un runtime congelado de `llama.cpp`/`ggml-hexagon` para ejecutar modelos GGUF sobre el Hexagon HTP v81 del Snapdragon 8 Elite Gen 5 (SM8850) en un OnePlus 15 con Android 16. El repositorio incluye binarios, scripts, resultados brutos y dos pesos GGUF concretos: una variante densa de Qwen3.5-9B con atención Q4 y MTP, y un control MoE denominado Marco-Nano-Instruct en Q4_0.

El interés del artefacto no reside en un modelo nuevo entrenado por el autor, sino en la evidencia empírica sobre colocación de operadores entre NPU, GPU y CPU en inferencia local. Los resultados reportados muestran que el reparto óptimo depende de la arquitectura: para modelos densos conviene HTP puro, mientras que para MoE con orquestación dispersa el reparto GPU→HTP mejora el throughput. El repositorio tiene licencia MIT, está etiquetado como `gguf` y `conversational`, y acumula 103 descargas en el momento de la consulta.

El tamaño del repo es de 6,7 GB y el dato de safetensors indica 8.001.454.080 parámetros totales, aunque los pesos realmente archivados son GGUF con cuantización Q4 y Q4_0. No hay pipeline declarado ni idiomas soportados especificados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B con atención Q4 y MTP) y transformer MoE (Marco-Nano-Instruct, 256 expertos top-8) |
| Parametros totales | 8.001.454.080 (dato de safetensors); pesos GGUF archivados: Qwen3.5-9B-D2-A-MTP-attnQ4 (5.450.272.384 bytes) y Marco-Nano-Instruct Q4_0 (4.569.976.352 bytes) |
| Parametros activos | No disponible para el modelo denso; Marco-Nano-Instruct reportado como 17,3B totales con 0,6B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (atención) y Q4_0 (GGUF); referencia a Q8_0 como fuente de Marco |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio. Los pesos son artefactos de terceros cuantizados: una variante de Qwen3.5-9B con atención en Q4 y decodificación especulativa mediante MTP (multi-token prediction) con `n_max=1`, y un modelo MoE identificado como Marco-Nano-Instruct con 17,3B parámetros totales, 0,6B activos, 256 expertos y top-8. El trabajo técnico consiste en el runtime: un fork de `ggml-hexagon` (HEAD `9ef4543d`, versión 0.99.7.7) con un esqueleto HTP específico para v81 (`libggml-htp-v81.so`, 734.920 bytes) que permite abrir HTP0 desde un shell de usuario.

La innovación destacable es la caracterización del particionado de grafo entre aceleradores. En el modelo denso, la configuración congelada combina atención Q4, MTP, HTP0 puro y `--fit off`, alcanzando 11,01 ± 0,16 t/s en régimen sostenido de 3×300 tokens. El autor identifica explícitamente un artefacto de fórmula: multiplicar el wall throughput por `mean_len` produce cifras de 16,6-18,9 t/s que no deben publicarse como débito real. En el MoE, el reparto GPU→HTP 80/20 alcanza 39,1-42,1 t/s frente a 26,7-30,6 t/s en HTP puro, y mover ARGSORT a CPU aporta un 16 % adicional. La conclusión es que el criterio no es el silicio sino el despiece del grafo: modelos densos compute-bound favorecen HTP, mientras que MoE sparse orchestration-bound se benefician de megabloques OpenCL en GPU.

## Capacidades

- Generación de texto conversacional en formato GGUF, compatible con `llama-server`.
- Inferencia local en dispositivo móvil Android sobre Hexagon HTP v81, Adreno GPU vía OpenCL y CPU.
- Decodificación especulativa mediante MTP en el modelo denso, con tasas de aceptación de 0,87-0,90.
- Ejecución de arquitecturas densas y MoE sobre el mismo runtime, con control independiente de segunda arquitectura.
- Particionado configurable de operadores entre NPU, GPU y CPU (ratios 80/20, HTP puro, GPU puro).
- Soporte de cuantización Q4 y Q4_0 con verificación de integridad SHA-256 de binarios.
- No se documentan tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de rendimiento NPU en móvil: el repositorio permite reproducir las campañas del 02/09 con protocolo guardado (kill-all, puerto libre, PID, health, meta, clean) para verificar los 11,01 t/s del denso y los 39-42 t/s del MoE en hardware idéntico.
- Selección de placement para modelos densos: sirve para decidir entre HTP puro (11,26 t/s), HTP→GPU (8,35 t/s), GPU→HTP (4,2-6,1 t/s) y GPU solo (4,9 t/s) con datos medidos, no estimados.
- Ajuste de modelos MoE en dispositivos: el control con Marco-Nano-Instruct demuestra que el reparto GPU→HTP 80/20 supera al HTP puro en un 40 %, útil para diseñar pipelines de inferencia con expertos dispersos.
- Optimización de operadores concretos: el A/B de ARGSORT (HTP frente a CPU, n=200) cuantifica 215 µs/op fijos y un 35,7 % del DSP, permitiendo justificar el traslado de operaciones de ordenación a CPU.
- Validación de decodificación especulativa: la comparación MTP frente a no-MTP (+72 %, de 5,78 a 9,4-10,4 t/s) y la refutación de ngram (2,55-3,36 t/s) ayudan a descartar técnicas que no rinden en HTP.
- Pruebas de integración en aplicación Android: el APK de test mide 28,2-29,8 t/s en HTP0 y 21,1-21,5 t/s en GPU con salida mostrada en pantalla, útil como referencia de condiciones reales frente a benchmarks de shell.
- Auditoría de integridad de runtime: los ficheros `sha256_runtime.txt` y `git_state_jz_fork.txt` permiten a un tercero verificar que los binarios y el estado del fork coinciden con los resultados publicados.

## Benchmarks y rendimiento

| Medida | Valor | Condición |
|---|---|---|
| Qwen denso, wall 16 tokens (referencia) | 10,32 t/s, accept 0,75, mean_len 1,75 | Frío, limpio |
| Qwen denso, wall 3×300 tokens | 11,01 ± 0,16 t/s, accept 0,87-0,90 | Régimen sostenido |
| Qwen denso, wall 100 tokens | 11,26-11,31 t/s | Limpio |
| Qwen denso, HTP0 puro | 11,26 t/s | Placement HTP |
| Qwen denso, HTP→GPU | 8,35 t/s | Placement mixto |
| Qwen denso, GPU→HTP | 4,2-6,1 t/s | Placement mixto |
| Qwen denso, GPU solo | 4,9 t/s | Placement GPU |
| Qwen denso, MTP frente a no-MTP | +72 % (5,78 → 9,4-10,4 t/s) | Decodificación especulativa |
| Qwen denso, ngram | 2,55-3,36 t/s | Refutado |
| Marco MoE, HTP0 puro | 26,7 → 30,6 t/s (screening 30,64, A/B 29,93) | Placement HTP |
| Marco MoE, GPU→HTP 80/20 | 39,1 → 42,1 t/s (+40 % frente a HTP puro) | A/B/A/B confirmado |
| Marco MoE, HTP→GPU invertido | 22,5 t/s | Peor que HTP puro |
| Marco MoE, ARGSORT a CPU | 28,75 → 33,35 t/s (+16 %) | A/B/A/B, n=200 |
| ARGSORT en HTP | 215 µs/op fijo, 35,7 % del DSP | Tri completo de 256 para 8 usados |
| APK en dispositivo, HTP0 | 28,2-29,8 t/s | 100 tokens, salida mostrada |
| APK en dispositivo, GPU | 21,1-21,5 t/s | 100 tokens, salida mostrada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dispositivo de referencia: OnePlus 15 con Snapdragon 8 Elite Gen 5 (SM8850), Android 16 y Magisk 30.7.
- Aceleradores: Hexagon HTP v81 (cDSP), Adreno GPU mediante OpenCL y CPU.
- Memoria: los pesos GGUF ocupan 5,08 GiB (Qwen denso) y 4,26 GiB (Marco MoE); el autor justifica Q4 como condición de seguridad para evitar swap, no como palanca de velocidad.
- RAM: el MTP no incrementa el RSS de forma apreciable (Δ ≈ 0), solo reserva 1,4 GB de VA.
- VRAM estimada para GPU de escritorio: no disponible; el repositorio está orientado a SoC móvil.
- GPU de escritorio recomendadas: no disponibles en la información proporcionada.
- Opciones de despliegue: `llama-server` del fork `ggml-hexagon` (HEAD `9ef4543d`, ggml-hexagon 0.99.7.7) con esqueleto HTP v81; también se incluyen esqueletos v68, v69, v73, v75 y v79.
- Latencia y throughput: 11,01 t/s sostenidos en denso y 39-42 t/s en MoE con reparto GPU→HTP; ARGSORT en HTP añade 215 µs por operación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el dispositivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-D2-A-MTP-attnQ4 (este repo) | 9B (cuantizado Q4) | No disponible | 11,01 ± 0,16 t/s (3×300 tokens) | MIT (repo) | GGUF en el repo |
| Marco-Nano-Instruct Q4_0 (control en este repo) | 17,3B totales, 0,6B activos | No disponible | 39,1-42,1 t/s con GPU→HTP 80/20 | MIT (repo) | GGUF en el repo |
| Modelos densos genéricos en HTP sin MTP | No disponible | No disponible | 5,78 t/s (referencia del autor) | No disponible | No disponible |
| Modelos con decodificación ngram en HTP | No disponible | No disponible | 2,55-3,36 t/s (refutado) | No disponible | No disponible |

La comparativa disponible es interna al propio repositorio; no se proporcionan datos frente a alternativas externas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no es una model card de un modelo entrenado: es un archivo de runtime y benchmarks, por lo que muchas especificaciones estándar (contexto, idiomas, pipeline) no están disponibles.
- Los resultados están ligados a un hardware y software muy concretos (OnePlus 15, SM8850, HTP v81, Magisk 30.7, fork específico); no son extrapolables sin verificación.
- El autor advierte explícitamente de un artefacto de fórmula: las cifras de 16,6-18,9 t/s efectivos no deben publicarse como débito; solo el wall throughput es válido.
- El esqueleto crítico `libggml-htp-v81.so` es el único que abre HTP0 en shell de usuario; otros esqueletos incluidos pueden no funcionar.
- La licencia MIT cubre el repositorio, pero los pesos subyacentes de Qwen y Marco pueden tener condiciones propias no documentadas aquí; verificar antes de uso comercial.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de calidad del modelo; los datos son exclusivamente de rendimiento.
- El contenido de la model card está en francés e incluye rutas locales de Windows (`D:\`, `C:\Users\videl\...`) que no son accesibles desde el repositorio público.
- No hay información sobre soporte multilingüe, tool calling ni capacidades de agente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gat45/snapdragon-test-npu
- Fork de ggml-hexagon referenciado: `ggml-hexagon-fork`, HEAD `9ef4543d`, rama `exp-pr28202-0983d01` (ruta local en la model card, sin URL pública)
- Documentación interna citada: `DOSSIER_REPRODUCTION_RUNTIME_20260902.md`, `TUTO_REPRODUCTION_PAS_A_PAS_20260902.md`, `RAPPORT_ARCHIVE_RUNTIME_16TPS_20260902.md`
- Scripts de campaña citados: `run_guarded_bench.sh`, `campaign_3x300.sh`, `campaign_ratios_npu_gpu.sh`, `campaign_ratios_npu_gpu_moe.sh`, `bench_argsort_ab.sh`, `bench_moe_placement_ab.sh`
- No se han encontrado papers, blogs, repositorios o demos externos en la información proporcionada.
