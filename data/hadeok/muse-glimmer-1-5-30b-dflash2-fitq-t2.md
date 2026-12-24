# hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2 es un drafter cuantizado en formato FITQ 1.0, derivado de meta-models/Muse-Glimmer-1.5-30B-assistant, publicado por el usuario hadeok. No es un modelo generativo completo, sino un componente de decodificación especulativa (DFlash-2) que acelera la inferencia de un modelo base de 30B mediante la propuesta de tokens candidatos que luego se verifican en el modelo principal.

La relevancia del artefacto reside en su tamaño reducido: ocupa 857.106.816 bytes (0,798 GiB), un 43% menos que la variante FITQ-t4, lo que permite co-alojarlo junto con el modelo base cuantizado en GPUs de 12 GB y 16 GB de VRAM sin recurrir a paginación WDDM. La cuantización emplea trellis `t2` con calibración LDLQ y tensores auxiliares `plain8` sin rotar, eliminando matmuls 2D en BF16.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para ejecutarse con el runtime HDLab Lightning, que ofrece una huella de instalación de 19,0 MiB en Windows (sm_120) y 54,8 MiB en Linux (sm_80), frente a las pilas habituales de PyTorch o vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DFlash-2 (FITQ 1.0, TP=1) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base y del runtime; los benchmarks reportan ventanas KV compartidas de hasta 547.328 tokens en configuraciones de concurrencia) |
| Tipos de cuantización | FITQ 1.0 con trellis `t2`, calibración LDLQ y tensores auxiliares `plain8` sin rotar |
| Idiomas soportados | no disponible (los benchmarks incluyen prosa en coreano con temperature=0.75) |
| Licencia | apache-2.0 |
| Formato de pesos | `drafter.fitq` (FITQ 1.0) |
| Tamaño en disco | 857.106.816 bytes (857 MB / 0,798 GiB) |
| SHA-256 | `2982fab53b1cf5654969f8f6ff474b8f88523759240ae4cb128f56e51b0d4326` |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-assistant |
| Emparejamiento | `muse_glimmer` (`config_sha256=31b40c168a3f00c9`) |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash-2 cuantizado con FITQ 1.0, pensado para funcionar como proponente de tokens dentro de un esquema de decodificación especulativa sobre el modelo base Muse-Glimmer-1.5-30B-assistant. En lugar de mantener matrices 2D en BF16, la cuantización `t2` aplica trellis con calibración LDLQ y tensores auxiliares `plain8` sin rotar; según la model card, esta configuración produce 0 matmuls 2D en BF16 y evita el uso de cuBLASLt.

La calibración LDLQ es la innovación principal frente a la variante `t2` sin LDLQ: según los datos publicados, mantiene la misma tasa de aceptación greedy que la variante `t4` (por ejemplo, 6,875 en C=1 frente a 5,300 sin LDLQ en RTX 3060) con un tamaño en disco notablemente menor. Los datos concretos de entrenamiento del drafter (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Decodificación especulativa: propone borradores de tokens (profundidad 15 en los benchmarks) que el modelo base verifica, acelerando la generación.
- Compatibilidad con el runtime HDLab Lightning, que expone `RhtInt8Kv`, `HDLAB_GLIMMER_HOST_EMBED=1`, `HDLAB_GLIMMER_GRAPH=1` y un muestreador paralelo en GPU.
- Ejecución en modo batcheado (`C=1` hasta `C=10`) con KV compartida entre usuarios.
- Integridad verificable mediante `sha256sum -c drafter.fitq.sha256`.
- No es un modelo autónomo: no genera texto por sí mismo, sino que acelera la generación del modelo base emparejado.
- Soporte de tool calling, agentes o visión: no disponible (depende del modelo base; no consta en la información del drafter).

## Casos de uso

- Servicios de chat multi-usuario en GPUs de 16 GB: el drafter permite alcanzar 1.215,38 tok/s agregados con C=8 en una RTX 5080 16 GB bajo Windows 11 nativo, con 0 B de paginación WDDM, lo que hace viable atender ocho sesiones concurrentes en hardware consumer.
- Despliegue en estaciones de trabajo con RTX 3060 12 GB bajo Linux: con la variante `t3` del modelo base, el drafter aporta 166,70 tok/s en C=1 y 267,63 tok/s en C=4 con 107.776 tokens de KV compartida, frente a 8.448 tokens con `t4` (`cb1`) en la misma configuración.
- Servidor HTTP de producción con `hdlab-serve`: en RTX 5080 16 GB con objetivo `t4`, la latencia p50 por usuario es de 109,6 tok/s en C=1 y 47,2 tok/s en C=4 con 56,7K de KV, entre un 43% y un 51% mejor que el decodificado puro en batch.
- Reducción de huella de instalación: el runtime HDLab Lightning ocupa 19,0 MiB en Windows `sm_120` y 54,8 MiB en Linux `sm_80`, lo que simplifica la distribución en imágenes de contenedor o entornos de escritorio comparado con pilas PyTorch/vLLM.
- Evaluación de decodificación especulativa en investigación: el artefacto permite medir tasas de aceptación greedy y estocástica (prosa en coreano, temperature=0.75) y comparar variantes `t2-ldlq`, `t2` y `t4` sobre el mismo modelo base.
- Generación de prosa en idiomas no ingleses: los benchmarks publicados incluyen prosa en coreano con temperature=0.75 y sin caché de prefijo, útiles para validar aplicaciones multilingües (aunque la tasa de aceptación estocástica es inferior a la greedy porque la verificación exige coincidencia exacta de token-ID).

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del drafter, no benchmarks de calidad del tipo MMLU, HumanEval o GSM8K. No se han publicado resultados de benchmarks de calidad en la información disponible.

### RTX 3060 12 GB (Linux, sm_86) + `t3`

| Drafter + modo | GPU total (MiB) | C=1 (tok/s / acc / KV) | C=4 (tok/s / acc / KV) |
|---|---:|---|---|
| `t2-ldlq` (`cb1`, este repo) | 10.369 | 166,70 / 6,875 / 107.776 | 267,63 / 6,000 / 107.776 |
| `t2` sin LDLQ (`cb1`) | 10.369 | 122,30 / 5,300 / - | 199,82 / 4,727 / 100.416 |
| `t4` (`cb1`, RAM CB) | 10.980 | 159,13 / 6,875 / 43.264 | 252,94 / 6,000 / 8.448 |

### RTX 5080 16 GB (Windows 11 nativo, sm_120) + `t4`

| Concurrencia | KV compartida | Total (tok/s) | Por usuario (tok/s) | mean_acc | tokens/step | Coincidencia greedy |
|---|---:|---:|---:|---:|---:|---|
| C=1 | 82.304 tok | 403,75 | 403,75 | 9,500 | 10,500 | 64/64 |
| C=4 | 82.304 tok | 880,39 | 220,10 | 8,692 | 9,692 | 256/256 |
| C=8 (pico 16 GB) | 34.304 tok | 1.215,38 | 151,92 | 7,690 | 8,690 | 512/512 |

### RTX 5080 16 GB (Windows 11 nativo, sm_120) + `t3` (`cb1`, chunk=128)

| Drafter (`cb1`) | KV compartida (C=4) | C=1 (tok/s / acc) | C=4 (tok/s / acc) |
|---|---:|---|---|
| `t2-ldlq` (fastpath) | 547.328 tok | 373,28 / 6,875 | 700,63 / 6,000 |
| `t3` | 500.544 tok | 326,71 / 6,000 | 651,86 / 5.632 |
| `t2` sin LDLQ | 545.792 tok | 283,18 / 5,300 | 559,07 / 4,727 |

### Servidor HTTP (`hdlab-serve`, temperatura 0,75, prosa coreana, 0% caché de prefijo)

| Hardware / objetivo | C=1 (p50 usuario) | C=4 (p50 usuario) | Ganancia frente a batch puro |
|---|---:|---:|---|
| RTX 5080 16 GB Win11 + `t4` (56,7K KV) | 109,6 tok/s | 47,2 tok/s | +43% a +51% |
| RTX 3060 12 GB Linux + `t3` (100,5K KV, n_active=2) | 42,4 tok/s | 20,8 tok/s | +16% a +33% (C=2..3) |

## Requisitos de hardware

- VRAM del drafter: 0,798 GiB en disco; debe co-alojarse con el modelo base cuantizado (`t3` ocupa 9,424 GiB y `t4` 12,980 GiB en las configuraciones medidas).
- RTX 3060 12 GB (Linux, sm_86): configuración validada con `t3`, pico de 10.369 MiB de GPU con `t2-ldlq` y `cb1`; 166,70 tok/s en C=1 y 267,63 tok/s en C=4.
- RTX 5080 16 GB (Windows 11 nativo, sm_120): configuración validada con `t4` y `t3`; hasta 1.215,38 tok/s agregados en C=8 con 0 B de paginación WDDM.
- GPUs de 12 y 16 GB soportadas según las etiquetas del repositorio (`12gb-vram`, `16gb-vram`).
- Despliegue: runtime HDLab Lightning (instalación de 19,0 MiB en Windows sm_120, 54,8 MiB en Linux sm_80). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia medida en servidor HTTP: p50 de 109,6 tok/s (RTX 5080, C=1) y 42,4 tok/s (RTX 3060, C=1) con carga de prosa coreana a temperature=0,75.

## Comparativa con modelos similares

| Modelo | Tamaño | Formato | Licencia | Observaciones |
|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2 (este repo) | 0,798 GiB | FITQ 1.0 (drafter) | apache-2.0 | Calibración LDLQ; 267,63 tok/s en RTX 3060 C=4 |
| Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4 | 1,393 GiB aprox. (43% mayor, según la model card) | FITQ 1.0 | no disponible | Misma tasa greedy que t2-ldlq; menor KV disponible en RTX 3060 |
| Muse-Glimmer-1.5-30B-FITQ-t4 (modelo base cuantizado) | 12,980 GiB | FITQ 1.0 | no disponible | Modelo objetivo que consume los borradores del drafter |
| Muse-Glimmer-1.5-30B-FITQ-t3 (modelo base cuantizado) | 9,424 GiB | FITQ 1.0 | no disponible | Variante de menor huella para GPUs de 12 GB |

No se dispone de comparación con drafters de otros ecosistemas (por ejemplo, variantes de EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Muse-Glimmer-1.5-30B-assistant y un runtime compatible con FITQ 1.0 (HDLab Lightning).
- El emparejamiento con el modelo base está fijado por `config_sha256=31b40c168a3f00c9`; usar una configuración distinta puede invalidar la decodificación especulativa.
- La tasa de aceptación con muestreo estocástico (temperature > 0) es inferior a la de los benchmarks greedy sintéticos, porque la verificación exige coincidencia exacta de token-ID.
- El rendimiento depende críticamente de la variante del modelo base (`t3` frente a `t4`) y del modo de codebooks (`cb0` frente a `cb1`); con `t4` y `cb0`, C=4 provoca OOM en RTX 3060.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la actualización más reciente es del 21 de diciembre de 2026; el ecosistema HDLab Lightning tiene adopción limitada.
- Sesgos conocidos y riesgos de alucinación del modelo base: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial del drafter; las condiciones de los modelos base y del runtime deben verificarse por separado en sus respectivos repositorios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante de referencia t4: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Variante de referencia t3: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-t3
- Runtime HDLab Lightning: https://github.com/pora1245/hdlab-Lightning
- Benchmarks completos: https://github.com/pora1245/hdlab-Lightning/blob/main/docs/BENCHMARKS.md
