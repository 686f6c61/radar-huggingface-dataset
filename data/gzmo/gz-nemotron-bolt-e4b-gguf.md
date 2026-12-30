# gzmo/GZ-Nemotron-Bolt-E4B-GGUF

## Resumen

GZ-Nemotron-Bolt-E4B-GGUF es una publicacion de cuantizacion y post-entrenamiento en formato GGUF derivada del modelo NVIDIA Nemotron-3.5-Bolt-E4B en BF16. La firma el autor independiente gzmo y esta orientada a inferencia en el borde («edge AI») con llama.cpp, es decir, ejecucion en GPU de baja VRAM (4-8 GiB) con alta eficiencia energetica.

El paquete incluye cuatro artefactos: un checkpoint principal cuantizado de forma mixta (4,8 GB), un «drafter» especulativo DFlash en Q8_0 (381 MB), un checkpoint de fase 2 con ajuste OPD adicional (6,88 GB) y un hermano de alta fidelidad (6,5 GB). El modelo base declara 7.463.013.674 parametros de pesos y un contexto nativo ampliado mediante tecnicas de atencion y embeddings por capa de estilo Gemma-4.

Su relevancia actual es doble: por un lado demuestra que un modelo de unos 7,5 mil millones de parametros puede servir en una GPU de 4 GiB fuera de linea mediante descarga selectiva de embeddings por capa a RAM del host; por otro, reporta ganancias medidas de throughput y consumo energetico con decodificacion especulativa, un aspecto cada vez mas relevante para despliegues soberanos y en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Nemotron-3.5-Bolt-E4B, con embeddings por capa de estilo Gemma-4 (per_layer_token_embd) y soporte de drafter especulativo DFlash |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 y 16.384 tokens en las mediciones del autor; se mencionan despliegues de 16K-32K con --cache-ram 0 y -np 2 -c 36864 (18.432 tokens por slot) |
| Tipos de cuantizacion | Mezcla: Q8_0 en atencion, proyecciones PLE y token_embd; Q5_K o Q6_K en ffn_down; Q4_K o Q5_K en ffn_gate/up y PLE; cuantizacion Q8_0 del drafter DFlash; uso de --imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como «other» en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura base corresponde a NVIDIA Nemotron-3.5-Bolt-E4B, un transformer del que esta publicacion hereda pesos en BF16 (revision 45cdd367821cb229f1484dfa665954f738f710dc) y al que anade una estrategia de cuantizacion mixta guiada por matriz de importancia (imatrix). El detalle tecnico distintivo es el manejo de los embeddings por capa (per_layer_token_embd), que funcionan como una busqueda pura por ID de token: el autor los descarga a la RAM del host con -ot "per_layer_token_embd=CPU", lo que reduce la VRAM necesaria a 3.807 MiB (3,72 GiB) con 8.192 tokens de contexto y a 3.915 MiB con 16.384, manteniendo un cache KV cuantizado en q8_0.

El post-entrenamiento se realizo con LoRA en BF16 sobre dos GPU (r=16, alpha=32) aplicando GRPO en dos oleadas con regularizacion KL de Schulman k3 no negativa (kl_beta=0,04, 103 pasos de optimizador, KL medio entre 0,022 y 0,032). Los datos de entrenamiento son tareas publicas de programacion, instrucciones verificables y uso de herramientas multiturno, estrictamente descontaminadas; el autor declara que no se incluye dato de entrenamiento en el repositorio. La fase 2 anade un ajuste OPD («Tier-2 OPD») con el que reporta +7,0 puntos porcentuales en RULER/NoLiMa 16K (31,0% a 38,0%) y +0,87 puntos en LiveCodeBench v5/v6 (2,05% a 2,92%) sobre una compuerta dificil de n=912.

La innovacion operativa principal es el drafter DFlash en Q8_0 (381 MB), usado con --spec-type draft-dflash --spec-draft-n-max 7. En una GPU de 8 GB (RTX A2000 Laptop) el autor mide 1,98x en «passes/kJ» verificados y 2,14x menos tiempo de reloj (24,96 s frente a 53,55 s; p95 3,20 s frente a 6,59 s) sin diferencia estadisticamente significativa de precision (McNemar 0/1, p=1,0). En escritorio, con RTX 5070 Ti, el microbenchmark de decodificacion de un solo flujo pasa de 147,66 a 466,12 tok/s (3,157x) y reduce la energia de GPU de 6.388,4 J a 1.800,8 J (-71,8%).

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, con 88,17% estricto y 89,09% laxo en IFEval (n=541) en la variante de borde.
- Generacion de codigo en Python: 81,71% en HumanEval (n=164) y 73,54% en MBPP (n=257) en la variante de borde.
- Uso de herramientas y llamadas a funcion: 90,25% en BFCL v3 Simple (n=400).
- Razonamiento agente multiturno en entornos contenedorizados (pruebas Docker de 20x4 y conjunto retenido de 4x4).
- Modo de razonamiento controlable mediante la senalizacion de razonamiento desactivada (--reasoning off --reasoning-budget 0) empleada en las evaluaciones; el autor no documenta etiquetas think en esta ficha.
- Decodificacion especulativa nativa mediante el drafter DFlash incluido, con aceleracion de 2,37x a 3,157x segun escenario.
- Contexto extendido hasta 16K-32K mediante gestion de cache en RAM (--cache-ram 0) y dos slots por proceso.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo en estaciones de trabajo con GPU de 4-8 GiB: el checkpoint de borde (4,8 GB) cabe en 3,72 GiB de VRAM descargando los embeddings por capa a RAM, con lo que un portatil con RTX A2000 puede ofrecer autocompletado y generacion de funciones con HumanEval al 81,71%.
- Agente de automatizacion de tareas de desarrollo: con 90,25% en BFCL v3 Simple, el modelo puede emitir llamadas a herramientas para consultar APIs internas, ejecutar comandos o abrir issues, integrándose en pipelines de CI/CD donde el coste por compilacion importa.
- Servicio soberano en el borde con restricciones energeticas: el drafter DFlash reduce el consumo hasta un 71,8% en el microbenchmark de decodificacion, lo que permite desplegar en dispositivos con presupuesto termico limitado o alimentados por bateria o panel solar.
- Analisis de documentos largos en ingles de hasta 16K tokens: la variante de fase 2 OPD mejora RULER/NoLiMa 16K en 7,0 puntos porcentuales, adecuada para resumen y extraccion en informes tecnicos o expedientes.
- Atencion al cliente tecnica automatizada en ingles: el modelo gestiona conversaciones multiturno, y el rendimiento de instrucciones (88,17% estricto) permite fijar formato y restricciones de respuesta sin reentrenamiento.
- Agentes multiturno en Docker: los resultados de 0,6625 (53/80) en la suite Docker de 20x4 y 0,5 (8/16) en el conjunto retenido lo habilitan para pruebas automatizadas de agentes que navegan entornos virtuales.
- Inferencia en local sin conexion: la distribucion GGUF y la compatibilidad con llama.cpp permiten ejecutar el modelo en equipos sin acceso a la nube, algo coherente con la etiqueta «sovereign edge».

## Benchmarks y rendimiento

| Benchmark | AttnPLEQ8-FFNQ5K (6,5 GB) | Borde grpo-wave-v4 con CPU-PLE (4,8 GB, 3,72 GiB VRAM) | Diferencia |
|---|---|---|---|
| google/IFEval Strict (n=541) | 471/541 (87,06%) | 477/541 (88,17%) | +1,11 pp (p=0,263) |
| google/IFEval Loose (n=541) | 477/541 (88,17%) | 482/541 (89,09%) | +0,92 pp (p=0,359) |
| BFCL v3 Simple (n=400) | 359/400 (89,75%) | 361/400 (90,25%) | +0,50 pp (p=0,754) |
| HumanEval (n=164) | 134/164 (81,71%) | 134/164 (81,71%) | 0,00 pp (p=1,000) |
| MBPP (n=257) | 191/257 (74,32%) | 189/257 (73,54%) | -0,78 pp (p=0,824) |
| Combinado 3 ejes (n=821) | 684/821 (83,31%) | 684/821 (83,31%) | 0,00 pp (p=1,000) |
| Agente Docker multiturno (20x4) | 0,6500 (52/80) | 0,6625 (53/80) | +0,0125 |
| Agente multiturno retenido (4x4) | 0,4375 (7/16) | 0,5000 (8/16) | +0,0625 |

Rendimiento del drafter DFlash Q8_0 (--spec-draft-n-max 7):

| Escenario | Sin DFlash | Con DFlash | Mejora |
|---|---|---|---|
| AIME 24/25 extremo a extremo NVML (block_size=8) | 241,7 tok/s; 653,5 J | 573,1 tok/s; 214,1 J | 2,37x tok/s; -67,2% energia; 3,05x corr/kJ |
| Decodificacion de un flujo, 5.120 tok, RTX 5070 Ti | 147,66 tok/s; 6.388,4 J | 466,12 tok/s; 1.800,8 J | 3,157x tok/s; -71,8% energia; 3,549x tokens/J |
| Borde, RTX A2000 Laptop (80 completions) | 2,92 passes/kJ; 53,55 s | 5,78 passes/kJ; 24,96 s | 1,98x passes/kJ; 2,14x menos tiempo |

Compuerta dificil n=912 en RTX 5070 Ti: el autor reporta que la fase 2 Tier-2 OPD suma +7,0 pp en RULER/NoLiMa 16K y +0,87 pp en LiveCodeBench v5/v6, aunque la tabla completa aparece truncada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3,72 GiB con el checkpoint de borde a 8.192 tokens de contexto descargando per_layer_token_embd a CPU y cache KV en q8_0; 3,915 MiB a 16.384 tokens; 5,21 GiB si se mantiene el drafter DFlash Q8_0 (381 MB) en GPU.
- VRAM del checkpoint de alta fidelidad: 6,55 GiB en la configuracion de referencia del autor; 6,41 GiB para la variante de fase 2 Tier-2 OPD.
- GPU recomendadas: RTX 5070 Ti para los datos de escritorio; RTX A2000 Laptop de 8 GB para los datos de borde; cualquier GPU de 4 GB o mas con soporte de llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB y, con la configuracion CPU-PLE, incluso en una de 4 GB.
- Despliegue: llama.cpp (referencia principal; el autor cita el binario llama-qwen4), con sintaxis --spec-type draft-dflash --spec-draft-n-max 7, -ot "per_layer_token_embd=CPU", --cache-ram 0 y -np 2 -c 36864 para contexto largo. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: p95 de 3,20 s frente a 6,59 s sin drafter en borde; 466,12 tok/s en decodificacion de un flujo en RTX 5070 Ti.
- Nota de CLI: --draft-max fue eliminado y debe usarse --spec-draft-n-max 7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gzmo/GZ-Nemotron-Bolt-E4B-GGUF (este) | 7.463.013.674 | 8K-16K medidos; 16K-32K por configuracion | IFEval Strict 88,17%; HumanEval 81,71%; MBPP 73,54%; BFCL v3 Simple 90,25% | openmdw-1.1 | GGUF en Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (base) | no disponible en la informacion | no disponible | no disponible | no disponible | BF16 en Hugging Face |
| Alternativas GGUF de ~7B en llama.cpp | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de benchmarks de terceros en la informacion proporcionada, por lo que la comparativa cuantitativa se limita al modelo base y a las dos variantes internas de esta publicacion.

## Limitaciones y advertencias

- Solo ingles declarado: no hay evaluacion ni soporte documentado en castellano u otros idiomas.
- Los benchmarks son autoinformados por el autor con conjuntos «sellados» y protocolos propios (ABBA, NVML, RAPL); no hay verificacion independiente en la informacion disponible.
- Riesgo de alucinacion propio de un modelo de ~7,5B con ajuste por RL sobre tareas de codigo; no se reportan tasas de alucinacion ni evaluaciones de factualidad.
- LiveCodeBench v5/v6 se situa en 2,92%, muy bajo en terminos absolutos: la mejora de +0,87 pp no convierte al modelo en una solucion para tareas de programacion competitiva.
- Contexto largo debil: RULER/NoLiMa 16K alcanza el 38,0% tras la fase 2, insuficiente para tareas de recuperacion precisa en ventanas largas.
- Dependencia de configuracion de llama.cpp poco estandar: la ganancia de VRAM y de energia exige banderas especificas (-ot, --cache-ram 0, --spec-draft-n-max 7) y una version de llama.cpp con soporte DFlash.
- La licencia es openmdw-1.1, etiquetada como «other» en el Hub; deben revisarse sus condiciones antes de uso comercial en produccion.
- El repositorio ocupa 19,2 GB y distribuye cuatro artefactos; elegir mal el checkpoint puede triplicar la VRAM necesaria.
- El autor declara no incluir datos de entrenamiento, por lo que no es auditable la composicion exacta del conjunto usado en GRPO y OPD.
- No hay datos de exactitud numerica por cuantizacion (perplejidad, degradacion por capa) mas alla de las diferencias de benchmark entre variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/gzmo/GZ-Nemotron-Bolt-E4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Pagina del autor: https://www.gzmo.at
- Demostracion interactiva: https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Conjunto de datos citado: https://huggingface.co/datasets/gzmo/sovereign-edge-nvml-telemetry
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Apoyo al computo: https://ko-fi.com/gzmo_ai
- Imagen de portada: https://huggingface.co/gzmo/GZ-Nemotron-Bolt-E4B-GGUF/resolve/main/og-bolt.png
