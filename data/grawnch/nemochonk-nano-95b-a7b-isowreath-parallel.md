# Grawnch/NemoChonk-Nano-95B-A7B-IsoWreath-Parallel

## Resumen

NemoChonk-Nano-95B-A7B-IsoWreath-Parallel es un paquete de decodificación especulativa y prefetch de expertos publicado por Grawnch para la familia de modelos Weave NemoChonk-Nano-95B-A7B, derivada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. No es un modelo generativo completo, sino un drafter y cabecera de prefetch que se acopla al runtime wv_runtime (v1.6.4 o superior) para acelerar la inferencia de los checkpoints cuantizados de la familia (3.01bpw-Weave, 2.25bpw-Weave y 1.74bpw-Weave). La arquitectura de base del modelo NemoChonk-Nano es de tipo MoE con 95B de parámetros totales y 7B activos, según la nomenclatura del identificador.

El paquete implementa IsoWreath-Parallel v2, un drafter paralelo de bloques enmascarados de una sola pasada con top-8 de carry de probabilidad entre rondas, más una cabecera de prefetch de expertos Mode-1.5 basada en un MLP ReLU^2 con embedding de bigramas. Sobre un RTX PRO 6000 de 96 GB con el checkpoint 3.01bpw-Weave, el autor reporta 243.30 tok/s medios frente a 191.35 tok/s sin decodificación especulativa, con una longitud media de aceptación empírica de 3.056 y paridad greedy bit a bit en 5 de 5 pruebas.

Su relevancia es acotada: está orientado a servidores Blackwell sm_120, requiere el runtime propietario wv_runtime y la licencia mistral-5-ecosystem-open-weight-license, con solo 35 descargas y 0 likes en el momento de la consulta. Su interés técnico está en el diseño del drafter de bloques enmascarados y en la cabecera de prefetch, no en unas capacidades conversacionales propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter paralelo de bloques enmascarados (5 capas, d=2048, I=3072, SWZ4_G32) con Carry-8 y CandidateSelector de 128 dimensiones; cabecera de prefetch de expertos MLP ReLU^2 rank=256 |
| Parametros totales | No disponible para el drafter (tamano activo en L2 de 79.0 MiB); el modelo base asociado es de 95B |
| Parametros activos | 7B en el modelo base (95B-A7B); no disponible para el drafter |
| Longitud de contexto | 64K segun la shortlist del drafter; variante compacta a 32K; contexto del modelo base no disponible |
| Tipos de cuantizacion | SWZ4_G32 (QAT del drafter), checkpoints base en 3.01bpw, 2.25bpw y 1.74bpw |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (isowreath_par_swz4.safetensors, router_prefetch_head.safetensors, config.json) |

## Arquitectura y entrenamiento

El componente principal es IsoWreath-Parallel v2, un drafter especulativo de bloques con 5 capas, dimension 2048, intermedia 3072 y cuantización SWZ4_G32, entrenado con QAT sobre 64K tokens de contexto. Introduce un mecanismo de carry top-8 (meta.carry_gate, carry_top_k=8) que conserva entre rondas de especulación las probabilidades de tokens y estados ocultos no aceptados sin coste de computación adicional; el autor reporta un pulido con warm start de 50 millones de tokens que eleva tau de 2.986 a 3.056 en 3.01bpw-Weave. La selección de candidatos usa una shortlist de 64K y un CandidateSelector de 128 dimensiones. Existe una variante experimental LiteTree-8 con árboles de 8 nodos (tau 3.513, Tree N=8 T0 = 3.2365) que el autor deja fuera del uso por defecto por el fanout sobre 512 expertos.

Complementariamente, la cabecera de prefetch de expertos Mode-1.5 es un MLP ReLU^2 rank=256 con 512 unidades ocultas, un embedding de bigramas hasheado de 4096 cubetas sobre (prev_tok, draft_tok) y una cabecera de offset posicional. El autor declara una tasa de recall sobre tokens perdidos en held-out del 51.8% (combined_l12_miss_token_recall = 0.5177) con menos de 25 us en GPU y un coste de KLD de 0.0000, frente al ~31% de la cabecera lineal Mode-1. No se proporcionan datos sobre el proceso de entrenamiento del modelo base (composición del dataset, número de tokens totales ni uso de RLHF o DPO).

## Capacidades

- Aceleración de la decodificación del modelo base NemoChonk-Nano-95B-A7B mediante especulación con bloques enmascarados y verificación codiciosa.
- Paridad greedy bit a bit (0.0-ULP) respecto a la ejecución sin especulación, en 5 de 5 pruebas del autor.
- Prefetch anticipado de expertos MoE por ronda completa, con dos cabeceras alternativas (Mode-1 de 4.06 MiB y Mode-1.5 de 16.33 MiB).
- Variante experimental de verificación mediante árbol (LiteTree-8).
- Descubrimiento automático sin configuración extra bajo wv_runtime >= v1.6.4.
- Compatibilidad con las variantes 3.01bpw, 2.25bpw y 1.74bpw de la familia Weave.
- No incluye por sí mismo generación de texto, visión, audio, tool calling ni capacidades multilingües; esas capacidades dependen del modelo base, sobre el que no se dispone de detalle en la información proporcionada.

## Casos de uso

- Servido de alto rendimiento en Blackwell sm_120: con wv_runtime en un RTX PRO 6000 de 96 GB, el paquete eleva el rendimiento de decodificación de 191.35 a 243.30 tok/s en el checkpoint 3.01bpw-Weave, lo que justifica su uso en despliegues donde el throughput por petición sea crítico.
- Generación de llamadas a herramientas: el autor reporta picos de 330.11 tok/s en generación de [TOOL_CALLS], siendo el escenario con mayor ganancia respecto a la línea base, adecuado para agentes que emiten JSON estructurado.
- Despliegue en máquinas consumer con dos GPU y memoria DDR4: en una configuración de 14.1 GiB + 11.2 GiB de VRAM con 6 workers de CPU y bounce WDDM, el paquete con --turbo-offload alcanza 123.27 tok/s, un 1.515x sobre la línea base v1.6.3 de 81.35 tok/s.
- Servicios con caché de prefijo: en 1.74bpw-Weave el autor reporta un TTFT de 0.255 s a partir del segundo turno con caché de prefijo, útil para asistentes conversacionales multi-turno donde el coste dominante es el primer token de cada turno.
- Prefill de contextos largos: el informe de 19,842 tok/s de prefill con RAM-KV de 64.6K sugiere su uso en carga de documentos extensos en memoria host antes de la decodificación.
- Investigación sobre decodificación especulativa: el drafter de bloques enmascarados, el carry top-8 y la cabecera de prefetch de expertos son componentes acotados (79.0 MiB en L2 y 4.06 o 16.33 MiB de cabecera) reutilizables como base experimental para nuevas variantes.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a MLPerf-like de throughput y aceptación en Blackwell RTX PRO 6000 96 GB (sm_120a) con wv_runtime v1.6.4, no a benchmarks académicos de calidad.

| Metodo (3.01bpw-Weave, HTTP en vivo, 5 dominios) | Cuerpo activo en GPU | Media T=0.0 | tau empirico | Pico [TOOL_CALLS] | Paridad greedy |
|---|---:|---:|---:|---:|---|
| --no-spec (CUDA Graph de 40 capas) | 0 MiB | 191.35 tok/s | 1.000 | — | Referencia |
| IsoWreath-Parallel v1 (b_draft=4) | 79.0 MiB | 239.61 tok/s | 2.986 | 317.34 tok/s | 5/5 bit-exacto |
| IsoWreath-Parallel v2 (Carry-8 + Selector-128, b=4) | 79.0 MiB | 243.30 tok/s | 3.056 | 330.11 tok/s | 5/5 bit-exacto (0.0-ULP) |
| IsoWreath-Parallel v2 + litetree8_experimental (b=8) | 84.1 MiB | 208.31 tok/s | 3.513 | — | Arbol opcional |

| Configuracion consumer (25.3 GiB VRAM + 14.8 GiB DDR4, 3.01bpw-Weave) | Media de decodificacion | Aceleracion vs v1.6.3 | tau empirico | Delta KLD (PPL) |
|---|---:|---:|---:|---|
| v1.6.3 linea base sin perdida | 81.35 tok/s | 1.000x | 2.000 | +0.000000 (4.9430) |
| v1.6.4 sin perdida (--cold-fisher-drop 0.0) | 88.32 tok/s | 1.086x | 2.642 | +0.000000 (4.9430) |
| v1.6.4 + --turbo-offload (--cold-fisher-drop 0.14) | 123.27 tok/s | 1.515x | 3.046 | +0.088941 (4.8267; top1_agree=91.36%) |
| v1.6.4 con las tres opciones combinadas | 117.48 tok/s | 1.444x | 2.965 | +0.088941 (json_toolcall +0.310741) |

En 1.74bpw-Weave el autor reporta 262-326 tok/s en flujo único E2E y 19,842 tok/s de prefill con RAM-KV de 64.6K y 0.255 s de TTFT con caché de prefijo en el segundo turno. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM del drafter: 79.0 MiB activos en L2 para la variante v2 estándar; 84.1 MiB con LiteTree-8. Las cabeceras de prefetch ocupan 4.06 MiB (Mode-1) o 16.33 MiB (Mode-1.5). Adicionalmente, el repositorio pesa 1.0 GB en disco.
- VRAM del modelo base: no disponible de forma directa; los checkpoints 3.01bpw, 2.25bpw y 1.74bpw se sirven dentro de un envelope de 25.3 GiB de VRAM más 14.8 GiB de DDR4 en la configuración consumer reportada.
- GPU recomendada: RTX PRO 6000 de 96 GB (sm_120a, Blackwell) para el modo full-VRAM. Gauges adicionales: dual GPU con 14.1 GiB + 11.2 GiB de VRAM para el perfil consumer con offload.
- Cabe en GPU consumer únicamente con offload a DDR4 y bounce WDDM, segun la configuración de dos aceleradoras citada.
- Opciones de despliegue: wv-serve (wv_runtime >= 1.6.4) con descubrimiento automático; se menciona --no-spec y --turbo-offload como modificadores. No se acredita compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 243.30 tok/s medios y 330.11 tok/s en picos de tool calls en 3.01bpw-Weave con RTX PRO 6000; 262-326 tok/s en 1.74bpw-Weave; prefill de 19,842 tok/s; TTFT con caché de prefijo de 0.255 s. El coste de la cabecera de prefetch se cifra en menos de 25 us.

## Comparativa con modelos similares

| Aspecto | IsoWreath-Parallel (NemoChonk-Nano-95B-A7B) | Drafters especulativos habituales (EAGLE-3, Medusa, MTP) | Checkpoint 3.01bpw-Weave sin drafter |
|---|---|---|---|
| Tipo | Drafter paralelo de bloques + prefetch de expertos para MoE | Drafters de token o árbol; dependen de framework | Modelo cuantizado sin aceleración |
| Tamano activo | 79.0 MiB en L2 | Habitualmente decenas a cientos de MiB; variable | No disponible |
| tau / aceptación | 3.056 (2.986 en v1) | Variable; sin datos comparativos en la fuente | 1.000 (referencia) |
| Rendimiento medido | 243.30 tok/s (330.11 en tool calls) | Sin datos comparativos en la fuente | 191.35 tok/s |
| Licencia | mistral-5-ecosystem-open-weight-license | Segun cada proyecto | mistral-5-ecosystem-open-weight-license |
| Disponibilidad | 35 descargas, 0 likes; requiere wv_runtime y sm_120 | Depende de cada implementación | Publicado por el mismo autor |

No se dispone en la información proporcionada de resultados comparativos frente a drafters de código abierto ampliamente utilizados ni frente a otros modelos MoE cuantizados del mismo tamaño, por lo que no es posible establecer una comparativa numérica con ellos.

## Limitaciones y advertencias

- El paquete no es un modelo autónomo: requiere un checkpoint base de la familia Weave NemoChonk-Nano-95B-A7B y el runtime propietario wv_runtime >= 1.6.4.
- Dependencia de hardware Blackwell sm_120 para el modo full-VRAM; no se acredita funcionamiento en arquitecturas anteriores.
- Licencia mistral-5-ecosystem-open-weight-license con condiciones específicas del ecosistema; el uso comercial debe revisarse antes de producción.
- El modo --turbo-offload introduce una degradación no nula: delta KLD de +0.088941 sobre PPL 4.9430 y una tasa de coincidencia en top-1 del 91.36%, lo que puede alterar salidas en tareas sensibles pese a los 5/5 de paridad greedy en el modo sin pérdida.
- La reproducibilidad se limita a los escenarios reportados por el autor (5 dominios HTTP, 5 pruebas de paridad); no hay evaluación independiente ni benchmarks de calidad publicados.
- El idioma de soporte del modelo base no está declarado en la información disponible.
- Existe un riesgo relevante de que el archivo tenga influencia muy baja en la comunidad: 35 descargas, 0 likes y actualización el 2026-12-23 con creación el 2026-12-20.
- El paquete LiteTree-8 está etiquetado como experimental y es más lento en el escenario del autor (208.31 frente a 243.30 tok/s).
- Riesgo de alucinación del modelo base no cuantificado en la información disponible; el drafter no mitiga ni agrava ese riesgo más allá de la paridad greedy.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-IsoWreath-Parallel
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint 3.01bpw-Weave: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave
- Checkpoint 2.25bpw-Weave: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Checkpoint 1.74bpw-Weave: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
- Perfil del autor: https://huggingface.co/Grawnch
