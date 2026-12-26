# dgaglioni/Hy4-Flash-W8A16-EngramINT8

## Resumen

Hy4-Flash-W8A16-EngramINT8 es un checkpoint cuantizado de Tencent Hy4-flash, un modelo multimodal de arquitectura MoE (mixture of experts) con 220.000 millones de parametros totales, 11.300 millones activos en texto y 0,43.000 millones en vision, ventana de contexto nativa de 1 millon de tokens y un drafter especulativo DFly2 integrado. Lo publica el usuario dgaglioni en Hugging Face el 5 de diciembre de 2026 como cuantizacion de terceros del modelo base de Tencent.

La cuantizacion combina expertos MoE enrutados en W8A16 (INT8 simetrico por grupos de 128, empaquetado con compressed-tensors) con tablas de embedding Engram en INT8 simetrico por fila, dejando el resto del modelo (atencion, expertos compartidos, MLP denso de la capa 0, drafter DFly2, encoder de vision SigLIP2-So400m, embeddings y head) en BF16 sin cuantizar. El resultado reduce el peso en disco de 294,32 GB a 232,28 GB (216,32 GiB), un ahorro de 62,04 GB, manteniendo soporte completo de vision, decodificacion especulativa DFly2 sin perdida y contexto de 1M tokens.

Su relevancia practica es que permite ejecutar un MoE multimodal de 220B en configuraciones de 4 o mas GPUs de 24 GB (>=96 GB de VRAM), como 4x RTX 3090. La contrapartida es que las tablas Engram en INT8 requieren un loader especifico: ni vLLM, ni SGLang, ni Transformers las cargan de serie sin parche, por lo que el autor indica que hoy solo funciona con su port de QEngine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto) con atencion DSA/SWA MLA, tablas Engram y drafter especulativo DFly2; 41 capas MoE x 512 expertos |
| Parametros totales | 220B (texto: 11,3B activos; vision: 0,43B) |
| Parametros activos | 11,3B en texto (mas 0,43B de vision) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | W8A16 (INT8 simetrico grupo-128 empaquetado en I32 + escala BF16) en expertos enrutados; INT8 simetrico por fila + escala BF16 en tablas Engram; resto en BF16/F32 sin cuantizar |
| Idiomas soportados | No disponible (la model card no los lista) |
| Licencia | tencent-hy-license (licencia propia de Tencent, enlazada en el repo base) |
| Formato de pesos | safetensors (148 shards, 232,28 GB / 216,32 GiB) |

Reparto por componentes (segun la model card):

| Componente | Formato | Tamano |
|---|---|---:|
| Expertos MoE enrutados (41 capas x 512) | W8A16 compressed-tensors | 150,90 GB |
| Tablas Engram (capas 1, 11, 21, 31) | I8 por fila + escala BF16 | 64,68 GB |
| Atencion, expertos compartidos, MLP denso L0, iHC, normas | BF16/F32 sin cuantizar | 12,34 GB |
| Drafter DFly2 (5 capas, 0,85B) | BF16 | 1,69 GB |
| Embeddings y lm_head | BF16 | 1,48 GB |
| Encoder de vision SigLIP2-So400m (27 capas, 0,43B) | BF16 | 0,93 GB |
| Proyecciones Engram y metadatos | BF16/I32 | 0,19 GB |

## Arquitectura y entrenamiento

Hy4-flash usa una arquitectura MoE multimodal con 41 capas de expertos enrutados y 512 expertos por capa. La atencion combina 12 capas DSA (DeepSeek Sparse Attention), 30 capas SWA (sliding window attention) con MLA (multi-head latent attention) y un componente FlashCompressedIndexer. El modelo incorpora tablas de embedding Engram en cuatro capas (1, 11, 21 y 31), que en el checkpoint cuantizado representan 63.500 millones de parametros comprimidos a INT8. La rama de vision es un encoder SigLIP2-So400m de 27 capas y 0,43B parametros, y el modelo incluye de serie un drafter especulativo DFly2 de 5 capas y 0,85B para decodificacion especulativa.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible. La model card del checkpoint cuantizado no indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. En cuanto a la cuantizacion de los expertos MoE, se aplico INT8 simetrico con grupo de 128 columnas por factor de escala, optimizando las escalas mediante busqueda en rejilla con norma L2.4 sobre MSE (GRID=100, MAXSHRINK=0,20, PATIENCE=5) evaluada directamente en la rejilla BF16 representable, de modo que la escala almacenada coincide exactamente con la usada en inferencia sin re-cuantizacion en el loader. Los enteros con signo [-127, 127] se desplazan +128 (uint8 [1, 255]) y se empaquetan 4 valores por int32 little-endian, junto con weight_scale en BF16 y weight_shape.

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 1M tokens de contexto nativo.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante el encoder SigLIP2-So400m de 0,43B.
- Razonamiento y resolucion de tareas de codigo: la model card reporta 29/30 en LiveCodeBench v6 (30/30 con pass@3), 8/8 en Deep DevOps Engineering y 18/18 en Network Config.
- Dos modos de operacion, thinking y non-thinking (el checkpoint mantiene la fidelidad en ambos modos).
- Decodificacion especulativa integrada mediante el drafter DFly2 en BF16, sin perdida.
- Soporte de agentes y tareas de multiples pasos (la variante Full-W8A16 se recomienda explicitamente para cargas thinking/agentic).
- Capacidades de vision preservadas integras al no cuantizar el ViT.
- No se indica en la informacion disponible si soporta tool calling ni que idiomas cubre.

## Casos de uso

- Asistentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o revision de PRs; el checkpoint reporta 29/30 en LiveCodeBench v6 y 8/8 en Deep DevOps Engineering, lo que lo hace adecuado para tareas de programacion y operaciones.
- Orquestacion de agentes multi-paso: con 1M de contexto y 11,3B parametros activos, puede mantener el estado de una sesion larga de agente sin truncar el historial; el autor lo recomienda para cargas thinking/agentic en 4x RTX 3090 o configuraciones mayores.
- Analisis de documentos extensos con imagenes: el pipeline image-text-to-text y la ventana de 1M tokens permiten procesar informes, planos o capturas junto con texto largo en una sola pasada.
- Configuracion de red y automatizacion de infraestructura: el resultado de 18/18 en Network Config lo hace apto para generar configuraciones de routers y switches con validacion posterior.
- Atencion al cliente automatizada con contenido visual: conversaciones multi-turno que combinan capturas o fotos del usuario con contexto largo y razonamiento en modo non-thinking para reducir latencia.
- Evaluacion de calidad de modelos en entornos limitados de VRAM: con 4x RTX 3090 (96 GB) se puede servir el checkpoint y reproducir la suite local-llm-quality-pack (268/319, 84,0%, en modo thinking).
- Investigacion en cuantizacion de MoE: la combinacion W8A16 + Engram INT8 con escalas optimizadas en la rejilla BF16 sirve como caso de estudio para medicion de perdida de fidelidad frente al base de 294,32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales de terceros en la informacion disponible. La model card del autor reporta los siguientes resultados de su propia suite (local-llm-quality-pack y club-3090 8-Pack):

| Evaluacion | Resultado | Notas |
|---|---|---|
| club-3090 8-Pack, thinking ON | 128/150 | Fidelidad del checkpoint (trunk BF16) |
| club-3090 8-Pack, thinking OFF | 124/150 | Fidelidad del checkpoint (trunk BF16) |
| Suite thinking-ON combinada (319 tareas) | 268/319 (84,0%) | local-llm-quality-pack |
| LiveCodeBench v6 | 29/30 | 30/30 con pass@3 |
| Deep DevOps Engineering | 8/8 | Especifico de operaciones |
| Network Config | 18/18 | Configuracion de red |

No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint pesa 232,28 GB (216,32 GiB) en disco; el autor lo recomienda para 4 o mas GPUs de 24 GB (>=96 GB de VRAM) o usuarios que prioricen fidelidad maxima. No se especifica VRAM exacta de inferencia en la model card.
- GPUs recomendadas: configuraciones de 4+ x 24 GB, como 4x RTX 3090 (96 GB), y GPUs de mayor memoria como A100 o H100 para menor numero de tarjetas.
- Compatibilidad con GPU consumer: si, en 4x RTX 3090 o 4x RTX 4090 con comparicion de capas Go by tensor-parallel; no cabe en una sola GPU consumer.
- Alternativa de menor huella: el autor publica Hy4-Flash-FullW8A16-EngramINT8 (226,60 GB en disco), recomendado para 2-6x 24 GB (48-144 GB) en cargas thinking/agentic; en 4x RTX 3090 libera ~5,9 GB de VRAM total, permite 32 expertos MoE residentes mas por capa (252 -> 284 de 512) y reduce la RAM de host de expertos en 28,8 GiB (140,5 -> 111,7 GiB).
- Despliegue: unicamente via QEngine (rama hy4-flash, construida sobre QEngine v2.6.1). vLLM, SGLang y Transformers no cargan las tablas Engram I8 + BF16 scale sin parche de loader.
- Latencia y throughput: no disponibles; la model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad con engines |
|---|---|---|---|---|---|
| Hy4-Flash-W8A16-EngramINT8 (este) | 220B totales / 11,3B activos + 0,43B vision | 1M | W8A16 expertos + INT8 Engram + BF16 trunk, 232,28 GB | tencent-hy-license | Solo QEngine (port hy4-flash) |
| Hy4-Flash-FullW8A16-EngramINT8 | 220B totales / 11,3B activos + 0,43B vision | 1M | Full W8A16 trunk + INT8 Engram + expert_prior.bin, 226,60 GB | tencent-hy-license | Solo QEngine |
| tencent/Hy4-flash (base) | 220B totales / 11,3B activos + 0,43B vision | 1M | BF16, 294,32 GB con Engram BF16 | tencent-hy-license | Ecosistema estandar del modelo base |
| Otras alternativas de 200B+ MoE multimodal | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

Diferencia entre las dos variantes cuantizadas: este checkpoint conserva el trunk (434 capas lineales no enrutadas y el drafter DFly2) en BF16 y logra 128/150 en thinking ON y 124/150 en thinking OFF en club-3090 8-Pack; la variante Full-W8A16 cuantiza tambien esas 434 capas, ahorra 5,68 GB en disco, iene a 129/150 pass@1 y 134/150 pass@3 (86%) en thinking ON con mayor margen de VRAM disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: las tablas Engram en formato I8 + BF16 scale no cargan sin parche en vLLM, SGLang ni Transformers; hoy solo funciona con el port de QEngine en la rama hy4-flash (PR upstream #187).
- Licencia: tencent-hy-license, con restricciones comerciales no detalladas en la informacion disponible; es necesario revisar el texto completo enlazado en el repo base antes de un uso en produccion.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin verificacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier LM, existe y debe mitigarse con grounding y evaluacion en el dominio.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Rendimiento: la calidad reportada proviene de suites del propio autor (local-llm-quality-pack, club-3090 8-Pack) y no de benchmarks independientes publicados; debe validarse en el caso de uso concreto.
- Tamano de repositorio: 232,3 GB; requiere almacenamiento y ancho de banda de al menos 232,3 GB para descarga y carga.
- La cuantizacion W8A16 en expertos y INT8 en Engram introduce perdida de precision frente al base BF16; la model card no reporta la degradacion exacta por metrica mas alla de las suites citadas.
- No se dispone de estimaciones de latencia ni throughput publicadas; la planificacion de capacidad debe medirse en el hardware objetivo.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/dgaglioni/Hy4-Flash-W8A16-EngramINT8
- Variante Full-W8A16: https://huggingface.co/dgaglioni/Hy4-Flash-FullW8A16-EngramINT8
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Port de QEngine (rama hy4-flash): https://github.com/dgaglioni/QEngine/tree/hy4-flash
- QEngine upstream (PR #187): https://github.com/bpx03/QEngine/pull/187
- Suite de calidad local-llm-quality-pack: https://github.com/dgaglioni/local-llm-quality-pack
- club-3090 8-Pack: https://github.com/noonghunna/club-3090
