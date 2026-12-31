# BobClawblaw/GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg

## Resumen

GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg es una cuantizacion de terceros del modelo zai-org/GLM-5.4-BF16, publicada por el usuario BobClawblaw. Se trata de un checkpoint EXL3 con codebook `mcg` que combina expertos enrutados de MoE a 2.0 bits por peso (bpw) con el backbone denso a 3.0 bpw, y que conserva en BF16 verbatim la torre de vision (ViT de 24 capas), las normas, los embeddings y varias proyecciones de atencion. El modelo base declara 754B parametros totales, 78 capas fisicas y 106 efectivas con arquitectura de capas en bucle, atencion DSA sparse MLA mas Cycle-1 SWA, MoE de 256 expertos y torre de vision; los metadatos del Hub reportan 98.873.777.886 parametros de pesos completos almacenados.

El checkpoint ocupa 184,46 GiB en 80 shards safetensors (197,8 GB en el repositorio) y esta disenado para ejecutarse en una sola Apple M5 Ultra de 512 GB de memoria unificada con Metal 4 NAX, usando decodificacion especulativa mediante Inferact/GLM-5.4-DFlash2 y el motor TensorFold (rama `feat/glm54-fitq2-dflash2-fast`). Es relevante porque demuestra que un modelo de 754B parametros puede servirse en hardware de sobremesa de gama alta con quantizacion agresiva y un codebook optimizado para saturar el ancho de banda de memoria, reportando 51,2 tok/s con decodificacion especulativa y 131.072 tokens de contexto.

La cuantizacion se describe con metricas de fidelidad (SNR de Hessian) por bloque y no con evaluaciones de terceros independientes; los unicos resultados publicados proceden del arnes de recetas del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (glm_loop): DSA sparse MLA + Cycle-1 SWA, 256 expertos enrutados, torre de vision ViT de 24 capas |
| Parametros totales | 754B en el modelo base; 98.873.777.886 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens declarados en la receta de 1x Apple M5 Ultra; 65.536 en la receta oficial MXFP8 de 2x M5 Ultra |
| Tipos de cuantizacion | EXL3: 2.0 bpw uniforme en expertos enrutados MoE (`h4_mcg`), 3.0 bpw en backbone denso (`h6_mcg`), 6.0 bpw en LM head (`h12_mcg`), 2.0 bpw en capa MTP 78; BF16 verbatim en torre de vision, `kv_a`, indexer, router gates, normas y embeddings; `kv_b` repackado a OCP MXFP8 (1,11 GiB) en carga |
| Idiomas soportados | no disponible |
| Licencia | `other`, nombre de licencia `glm-5.4` (heredada del modelo base) |
| Formato de pesos | safetensors (80 shards, 236.468 tensores, 184,46 GiB) |

## Arquitectura y entrenamiento

El modelo base es GLM-5.4-BF16 de zai-org (revision `a546af7b525aac32187222e5fcff6a67ed960a08`), con 754B parametros totales, 78 capas fisicas y 106 efectivas mediante bucle de capas, atencion DSA sparse MLA combinada con sliding window attention de ciclo 1, un MoE de 256 expertos y una torre de vision ViT de 24 capas. La cuantizacion se hizo sobre la revision de pesos fijada `cc16377f5af5fc192c9af1a205ae33254554b3e7`.

El trabajo de cuantizacion de BobClawblaw aplica el codebook `mcg` de cuatro operaciones en lugar del `mul1` de ocho operaciones, con el objetivo de que la decodificacion en Metal 4 NAX sature el ancho de banda de memoria unificada (~929 GB/s en `gate_up` enrutado y ~868 GB/s en `down` enrutado sobre el commit `e5f1109a4b`) en lugar de topar con el limite de ALU INT32. Los 38.912 matrices de expertos enrutados de las capas 3 a 77 (mas la capa MTP 78) se cuantizan de forma uniforme a 2.0 bpw, lo que permite un despacho MoE de clase unica K-contiguo (171,89 GiB fijados). El backbone denso (MLP de capas 0..2, expertos compartidos y `q_a`/`q_b`/`o_proj` de capas 0..77) se cuantiza a 3.0 bpw (5,98 GiB).

La fidelidad declarada se mide por SNR de Hessian: mediana de 15,29 dB en `gate_up` (media 15,97 dB) y 14,69 dB en `down` (media 15,10 dB) para las capas 3..77; 24,02 dB de mediana en el backbone denso (rango 21,80..34,61 dB); 42,82 dB en el LM head; y SNR de Frobenius de 15,82 dB denso y 11,02 dB MoE en la capa MTP 78. No se aportan detalles sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO; la ficha solo documenta el proceso de cuantizacion.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento visible durante la inferencia (etiquetas think gestionadas por el arnes de recetas).
- Razonamiento matematico: el arnes reporta 49/50 (98,0%) en GSM8K-50 con el modo de pensamiento desactivado.
- Conocimiento general: 50/57 (87,7%) en MMLU-57 en modo sin pensamiento.
- Vision integrada mediante torre ViT de 24 capas en BF16; tarea de pipeline `image-text-to-text`; 6/6 (100%) en la prueba de vision del arnes.
- Capacidades agenticas multiturno: la prueba Hermes Multi-Turn Agentic pasa con 4/4 modulos y 0 repeticiones, con 21.455 tokens de pico.
- Tool calling y salida estructurada: 18/18 en la categoria de estructuracion/paridad (12/12 de paridad) y 5/5 en herramientas.
- Decodificacion especulativa compatible con Inferact/GLM-5.4-DFlash2 en cuantizacion Q8, con 4/4 coincidencias exactas, 3,46 tokens por ronda y 64% de aceptacion.
- Modo de inferencia con y sin pensamiento, con resultados de puerta logica de 10/10 con pensamiento activado y 9/10 desactivado.
- Idiomas soportados no documentados en la informacion disponible.

## Casos de uso

- Servicio de chat multimodal en local: la torre ViT en BF16 y el pipeline `image-text-to-text` permiten atender consultas con imagenes y texto en un unico equipo Apple M5 Ultra de 512 GB, con 131.072 tokens de contexto para conversaciones largas y 51,2 tok/s con decodificacion especulativa.
- Razonamiento largo con ventana de 131K: analisis de documentos extensos, revision de contratos o sintesis de informes tecnicos aprovechando el contexto de 131.072 tokens y el modo de pensamiento (10/10 en la puerta logica).
- Agentes multiturno con herramientas: la prueba Hermes pasa con 4/4 modulos y 0 repeticiones, y tool calling obtiene 5/5, por lo que es adecuado para agentes que encadenan llamadas a funciones con multiples pasos y estado persistente.
- Automatizacion estructurada: extraccion de datos a JSON, tablas o formatos fijos (18/18 en estructuracion) con salida verificable en pipelines que no pueden permitirse fallos de formato.
- Asistente de codigo en estacion de trabajo: la decodificacion especulativa reporta 50,4 tok/s en tareas de codigo y 53,1 tok/s en estructura, suficiente para autocompletado interactivo y generacion de pruebas en un solo equipo sin GPU dedicada.
- Razonamiento matematico y verificacion: 98% en GSM8K-50 en modo sin pensamiento permite usarlo como solucionador de problemas aritmeticos en lotes, con verificacion posterior por reglas.
- Investigacion sobre cuantizacion extrema: el checkpoint y el arnes de recetas publicados sirven como referencia reproducible para evaluar EXL3 frente a MXFP8 en un mismo modelo y comparar latencia, SNR de Hessian y precision en tareas.
- Despliegue con decodificacion especulativa: combinado con GLM-5.4-DFlash2 Q8 consigue 2,14x de mejora frente a decodificacion simple (51,2 frente a 23,9 tok/s), util en APIs internas con latencia interactiva.

## Benchmarks y rendimiento

Los datos proceden del arnes de recetas del propio autor (`20261231-001707-logic`, commit de motor `e5f1109a4b`) y de la receta oficial MXFP8 + DFlash2 en 2x M5 Ultra (`20261230-041400-logic`). No son evaluaciones independientes.

| Metrica | 1x M5 Ultra 512 GB (EXL3 2.0/3.0 bpw + DFlash2) | MXFP8 oficial + DFlash2 (2x M5 Ultra, RDMA) |
|---|---|---|
| Memoria y contexto | 188,0 GiB fijados (58% RAM libre), carga en 7,4 s, 131.072 tokens | 2x 512 GB con TB5 RDMA, 65.536 tokens |
| Decodificacion especulativa | 51,2 tok/s (2,14x frente a 23,9 en simple); 61,5 list, 53,1 struct, 50,4 code, 39,7 prosa | 16,7 tok/s (2,35x frente a 7,1 en simple) |
| Prefill en frio 4,4K / 17,5K / 35K | 379,9 / 329,2 / 284,0 tok/s (11,56 s / 53,28 s / 123,17 s) | 43,6 / 41,8 / 40,7 tok/s (100,75 s / 418,71 s / 859,42 s) |
| Puerta logica (off / on) | 9/10 (51,7 tok/s, pico 63,1) / 10/10 (58,2 tok/s, pico 67,5, 0 fugas) | 10/10 (15,0 tok/s) / 10/10 (16,6 tok/s) |
| MMLU-57 (off) | 50/57 (87,7%) a 35,2 tok/s | 50/57 (87,7%) a 10,4 tok/s |
| GSM8K-50 (off) | 49/50 (98,0%) a 53,1 tok/s | 50/50 (100,0%) a 16,0 tok/s |
| Vision 24L ViT | 6/6 (100%) a 14,3 tok/s | 6/6 (100%) a 3,3 tok/s |
| Hermes multi-turn agentic | PASS (320,9 s), 4/4 modulos, 0 repeticiones | PASS (2.513,3 s), 4/4 modulos |
| Estructurado / herramientas | 18/18 (12/12 paridad) / 5/5 | 18/18 (12/12 paridad) / 5/5 |

Progresion del mismo checkpoint `cc16377f5af5` en commits del motor Metal 4 NAX: `4884aaf9b6` reportaba 42,2 frente a 17,3 tok/s en especulativo (40,4 tok/s en pensamiento logico, 39,5 tok/s sin el); `4714e97d04` introduce el split NAX de 16.

## Requisitos de hardware

- VRAM o memoria cuantizada: el checkpoint ocupa 184,46 GiB en disco; en ejecucion 188,0 GiB fijados con 131K de contexto, dejando un 58% de RAM libre sobre 512 GB.
- GPU recomendadas: 1x Apple M5 Ultra de 512 GB de memoria unificada con Metal 4 NAX es el objetivo declarado. La receta oficial MXFP8 necesita 2x M5 Ultra de 512 GB conectados por TB5 RDMA.
- Consumer GPU: no cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en configuraciones de 192 GB; el requisito minimo practico es un equipo con al menos ~190 GiB de memoria unificada o agregada.
- Opciones de despliegue: motor TensorFold, rama `feat/glm54-fitq2-dflash2-fast`; codebook EXL3 `mcg` orientado a Metal 4 NAX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible, ni existe formato GGUF.
- Latencia y throughput: carga en caliente de 7,4 s; 51,2 tok/s en decodificacion especulativa (pico 67,5 tok/s); 379,9 tok/s de prefill a 4,4K de contexto bajando a 284,0 tok/s a 35K; 10,8 s para la prueba de vision; 320,9 s para la suite Hermes completa.
- Requiere ademas el borrador especulativo Inferact/GLM-5.4-DFlash2 (revision `395bae955efe3bb37d8ad810dc7c2faf61abc1bb`), que aporta el 2,14x de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg (esta ficha) | 754B totales en el base | 131.072 | EXL3 2.0 bpw MoE + 3.0 bpw denso, 184,46 GiB | `other` (`glm-5.4`) | Hugging Face, 0 descargas, 1 like |
| zai-org/GLM-5.4-BF16 (modelo base, MXFP8 oficial) | 754B | 65.536 en la receta de 2 nodos | MXFP8 sin perdida | `glm-5.4` | Oficial, requiere 2x M5 Ultra 512 GB |
| Inferact/GLM-5.4-DFlash2 | borrador especulativo | no disponible | Q8 | no disponible | Hugging Face |

No se dispone de otras alternativas comparables con datos de rendimiento en la informacion proporcionada; la unica comparacion cuantitativa disponible es la del propio checkpoint frente a la receta oficial MXFP8 del mismo modelo base.

## Limitaciones y advertencias

- Los resultados de precision (MMLU-57, GSM8K-50, vision, Hermes) proceden del arnes del autor, con 50-57 preguntas por prueba; no son evaluaciones independientes ni representan el rendimiento del modelo base a precision completa.
- La cuantizacion a 2.0 bpw en los expertos degrada la fidelidad: SNR de Hessian mediano de 14,69 dB en `down`, frente a 42,82 dB del LM head o 24 dB del backbone denso; perdidas y repeticiones son posibles en tareas fuera de dominio.
- Riesgo de alucinacion tipico de un modelo de 754B cuantizado agresivamente; el modo de pensamiento ayuda (9/10 frente a 10/10 en la puerta logica) pero no elimina el riesgo.
- La licencia `other` con nombre `glm-5.4` no se aclara en la ficha: hay que consultar el archivo LICENSE del modelo base antes de cualquier uso comercial. No se garantiza compatibilidad con el uso corporativo.
- El checkpoint esta atado a Metal 4 NAX y a la rama de TensorFold indicada: no hay pesos GGUF ni integracion documentada con vLLM, llama.cpp o TGI, y moverlo a otro hardware requiere reconvertir.
- El codebook `mcg` y el repack de `kv_b` a MXFP8 en carga implican codigo de carga especifico; sin ese motor no se puede abrir el checkpoint.
- Idiomas soportados sin documentar, lo que impide asumir calidad multilingue fuera del ingles.
- Estado del repositorio: 0 descargas y 1 like en el momento de la consulta, creado el 30 de diciembre de 2026 y actualizado el 31; el soporte de la comunidad y la longevidad del motor son inciertos.
- El requisito de 512 GB de memoria unificada excluye los equipos de consumo habituales; el coste de hardware es elevado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BobClawblaw/GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Borrador especulativo: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Dossier de ejecucion 1x M5 Ultra: https://recipes.c21r.com/target/glm54-exl3-2p0bpw-dense3bpw-dflash2-m5-ultra/20261231-001707-logic/
- Puerta logica de 10 preguntas: https://recipes.c21r.com/logic/glm54-exl3-2p0bpw-dense3bpw-dflash2-m5-ultra/
- Receta en GitHub: https://github.com/cantkow/glm54-exl3-2p0bpw-m5-ultra
- Motor TensorFold (rama): https://github.com/cantkow/TensorFold/tree/feat/glm54-fitq2-dflash2-fast
- Informe oficial MXFP8: https://recipes.c21r.com/target/glm54-mxfp8-2x-m5-ultra-rdma/
- Informe oficial MXFP8 + DFlash2: https://recipes.c21r.com/target/glm54-mxfp8-dflash2-2x-m5-ultra-rdma/
- Historico de ejecuciones: https://recipes.c21r.com/target/glm54-exl3-2p0bpw-dense3bpw-dflash2-m5-ultra/
