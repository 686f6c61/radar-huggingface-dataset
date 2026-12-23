# 1bit-MONSTER/playable1-loom

## Resumen

Playable1-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF `playable/Playable1-GGUF` (`Playable1-q4_k_m.gguf`). No es un modelo entrenado desde cero: es un envoltorio de inferencia optimizado para AMD Ryzen AI Max+ 395 ("Strix Halo") mediante el stack Loom de ROCm/hrx-system y el flujo de trabajo loom-skills.

El interés del paquete es de ingeniería de despliegue, no de modelado: el autor publica mediciones comparativas frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con mejoras de hasta +61 % en decodificación a 32k de contexto y +114 % en prefill de 16k. El propio autor advierte de que la cuantización incluida queda por debajo de su umbral de calidad declarado (95 % de coincidencia top-1 frente a BF16; la medición real es 93,1 %).

La ficha describe, por tanto, un artefacto de serving para hardware AMD con memoria unificada, con licencia Apache 2.0 y un tamaño de pesos de 4,68 GB en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no documenta la arquitectura del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido rendimientos con ventanas de hasta 32k tokens) |
| Tipos de cuantizacion | Q4_K_M (incluida en el paquete); Q3_K_M (generada localmente por el autor como referencia inferior) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como paquete Loom con `model.json` y programas `.loom`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base Playable1 (tipo de transformer, número de capas, cabezas de atención, mecanismo de atención o datos de entrenamiento). El paquete se limita a vincular el archivo `Playable1-q4_k_m.gguf` publicado por `playable/Playable1-GGUF` en la revisión fijada, sin modificar los pesos.

La innovación técnica relevante está en la capa de serving: Loom ejecuta el GGUF sobre el runtime IREE con backend AMDGPU, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El paquete se generó con el flujo loom-skills sobre un Ryzen AI Max+ 395 y se sirve mediante `loom-serve` con una API compatible con `/v1/chat/completions`.

La validación de calidad se realizó con `llama-perplexity --kl-divergence` de un fork de llama.cpp (commit `345dbad3c`), en CPU con `-ngl 0 -t 4`, sobre 16 ventanas de 512 tokens de wikitext-2-raw, comparando contra un GGUF BF16 convertido por el autor con `convert_hf_to_gguf.py` a partir del checkpoint `playable/Playable1` en la revisión `c57f241c` (PPL de referencia 12,1590 ± 0,58229).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Servido local en hardware AMD con memoria unificada (Strix Halo) usando el runtime Loom/IREE.
- Ejecución de peticiones en paralelo: se han medido 4 streams concurrentes con 178,9 tok/s agregados.
- Procesamiento de prompts largos: se han medido prefill y decode con contextos de hasta 32k tokens.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No consta capacidad multilingüe documentada.
- No consta decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter para este modelo exacto.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"`, se materializa con `loom-fetch` y se sirve con `loom-serve` exponiendo un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores.
- Procesamiento de documentos largos en local: los datos de prefill muestran 1140,8 tok/s a 32k de contexto frente a 561,4 tok/s en llama.cpp, lo que hace viable resumir o extraer información de documentos extensos sin salir del equipo.
- Servicio multiusuario ligero: con 4 streams concurrentes y 178,9 tok/s agregados, el paquete puede atender a varios usuarios simultáneos en un único nodo con GPU integrada.
- Evaluación comparativa de motores de inferencia: el paquete incluye metodología reproducible (mismo GGUF, misma máquina, mismos prompts, medianas) útil para equipos que comparan Loom frente a llama.cpp ROCm en hardware AMD.
- Prototipado de aplicaciones de chat con presupuesto de memoria ajustado: el archivo Q4_K_M ocupa 4,68 GB, lo que permite cargar el modelo en la memoria unificada de un equipo de escritorio sin GPU discreta.
- Integración en pipelines de CI o entornos sin privilegios de root: la documentación incluye un arranque con `systemd-run --user` y `SystemCallFilter=~io_uring_setup` para hosts con memlock de 8 MiB, lo que facilita desplegar el servicio en cuentas de usuario sin escalada de privilegios.

## Benchmarks y rendimiento

Calidad de cuantización (16 ventanas × 512 tokens de wikitext-2-raw, CPU, `llama-perplexity --kl-divergence`):

| Archivo | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 de referencia (convertido, no publicado) | — | 0,0000 | 100,00 % |
| `Playable1-q4_k_m.gguf` (incluido en el paquete) | 4,68 GB | 0,0222 | 93,06 ± 0,40 % (bajo el umbral del autor) |
| `Playable1-local-Q3_K_M.gguf` (generado localmente, sin imatrix) | 3,80 GB | 0,0689 | 88,23 ± 0,50 % (bajo el umbral del autor) |

Rendimiento de Loom frente a llama.cpp ROCm (mismo GGUF, misma máquina y sesión, mismos prompts, mediana de 1 sesión):

| Metrica | llama.cpp | Loom | Margen | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 46,1 | 47,7 | +3 % | 52,2 | 91 % |
| Decode tok/s, contexto 2k | 36,4 | 44,9 | +23 % | 50,8 | 88 % |
| Decode tok/s, contexto 32k | 20,9 | 33,6 | +61 % | 36,7 | 92 % |
| Prefill tok/s, documento 1k | 1161,7 | 1921,7 | +65 % | 3305,3 | 58 % |
| Prefill tok/s, documento 2k | 1126,6 | 1994,1 | +77 % | 3256,0 | 61 % |
| Prefill tok/s, documento 8k | 1018,6 | 1818,9 | +79 % | 2988,5 | 61 % |
| Prefill tok/s, documento 16k | 747,7 | 1598,1 | +114 % | 2693,4 | 59 % |
| Prefill tok/s, documento 32k | 561,4 | 1140,8 | +103 % | 2249,3 | 51 % |
| 4 streams, decode agregado tok/s | 142,4 | 178,9 | +26 % | 206,2 | 87 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 4,68 GB para el archivo Q4_K_M incluido; 3,80 GB para la variante Q3_K_M generada localmente. Al tratarse de memoria unificada en Strix Halo, el peso reside en la memoria del sistema compartida con la GPU.
- GPU objetivo: AMD Ryzen AI Max+ 395 ("Strix Halo"), con backend AMDGPU vía IREE/Loom.
- GPU no soportadas en esta tarjeta: no hay datos para NVIDIA ni para GPU AMD discretas; el paquete está generado y medido exclusivamente en Strix Halo.
- Cabe en hardware de consumo: sí, en equipos con Ryzen AI Max+ 395; no hay información sobre otras configuraciones de consumo.
- Despliegue: `loom-serve` (stack Loom/hrx-system, runtime IREE). El GGUF subyacente es compatible con llama.cpp, y las mediciones comparativas se hicieron con llama.cpp ROCm.
- Latencia y throughput: decode de 47,7 tok/s con prompt corto y 33,6 tok/s a 32k de contexto; prefill de 1921,7 tok/s con 1k y 1140,8 tok/s con 32k; 178,9 tok/s agregados con 4 streams.
- Notas de arranque: en hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run --user` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación publicada es de motor de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo GGUF, recogida en la sección de benchmarks. No hay datos de parámetros, contexto ni licencia de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Calidad por debajo del umbral declarado por el autor: la única cuantización publicada por el upstream (`Playable1-q4_k_m.gguf`) mide 93,1 % de coincidencia top-1 frente a BF16, por debajo del 95 % que el autor exige para anunciar una cuantización. Para máxima calidad recomienda ejecutar el checkpoint de precisión completa `playable/Playable1`.
- No existe ninguna cuantización de este modelo que supere el umbral de calidad del autor en la revisión fijada; la tarjeta se mantiene con una excepción registrada (`gate-waived`).
- La referencia BF16 no está publicada: fue convertida por el autor con `convert_hf_to_gguf.py`, por lo que las métricas de KLD dependen de esa conversión.
- Riesgo de alucinación: no evaluado en la información disponible; no hay benchmarks de exactitud.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no documentados.
- Contexto máximo: no documentado; las mediciones llegan a 32k tokens sin especificar si es el límite del modelo.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el paquete hereda las condiciones del modelo base `playable/Playable1-GGUF`, cuya licencia no se detalla en la información disponible.
- Dependencia de hardware: el paquete está generado y medido solo para AMD Strix Halo con el stack Loom; el rendimiento en otras plataformas no está verificado.
- Madurez del ecosistema: `hrx-loom` se distribuye en versión 0.3.0, con requisitos específicos de memlock y filtros de syscalls en hosts estándar.
- Las métricas de rendimiento son medianas de una única sesión, sin barrido de ajustes en ninguno de los dos motores, y la build de llama.cpp ROCm no está registrada.
- No hay decodificación especulativa disponible para este modelo en ninguno de los dos motores.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/playable1-loom
- Modelo base GGUF: https://huggingface.co/playable/Playable1-GGUF
- Checkpoint de precisión completa: https://huggingface.co/playable/Playable1
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
