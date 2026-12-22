# kingjones777/UI-Mate-27B-ROCmFP4-STRIX-GGUF

## Resumen

UI-Mate-27B-ROCmFP4-STRIX-GGUF es una cuantización en formato GGUF del modelo tencent/UI-Mate-27B, un agente GUI desarrollado por Tencent que recibe una captura de pantalla como entrada y emite la siguiente acción como llamada a herramienta. El repositorio, publicado por el usuario kingjones777, está específicamente optimizado para hardware AMD Strix Halo (Ryzen AI Max+ 395 con GPU Radeon 8060S, arquitectura gfx1151) mediante el formato de cuantización ROCmFP4 y el runtime Super ROC, una bifurcación de llama.cpp orientada a ROCm.

El paquete incluye tres ficheros: el modelo cuantizado (14,09 GiB), un proyector de visión en BF16 (0,87 GiB) y un modelo borrador DFlash2 para decodificación especulativa (1,06 GiB). La relevancia de esta build radica en que demuestra que un agente GUI de 27B puede ejecutarse a velocidades utilizables (30,3 tok/s en el arnés de agente GUI con el borrador activo) sobre una APU con memoria unificada de 128 GB, un escenario que hasta ahora quedaba fuera del alcance de GPUs de consumo convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyector de visión; detalles internos no disponibles |
| Parametros totales | 27B (según nombre del modelo); metadatos del Hub reportan 1.924.404.480 pesos en el fichero GGUF cuantizado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 65.536 tokens en la configuración de ejemplo (`--context 65536`) |
| Tipos de cuantizacion | ROCmFP4 (receta STRIX), con cabeza de salida y embeddings en Q6_K; borrador en Q4_K_M; proyector en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Super ROC) |

## Arquitectura y entrenamiento

El modelo base es tencent/UI-Mate-27B, un agente GUI multimodal que procesa capturas de pantalla y genera llamadas a herramientas para controlar interfaces. La arquitectura interna del modelo base (número de capas, atención, datos de entrenamiento, uso de RLHF o DPO) no se detalla en la información disponible. El repositorio tampoco documenta el proceso de entrenamiento del modelo original.

La contribución técnica de esta build es la cuantización ROCmFP4 con receta STRIX, aplicada con imatrix y con la cabeza de salida y los embeddings en Q6_K para preservar precisión en las capas más sensibles. El paquete incorpora además un modelo borrador Qwen3.6-27B-DFlash2 (adaptación no oficial de JetBrains del DFlash 2 de Inco AI) en Q4_K_M para decodificación especulativa, ya que UI-Mate no incluye cabeza de predicción multi-token propia. Con el borrador se acepta el 42 % de los tokens propuestos y se logra un factor de aceleración de 2,18× en el arnés de agente GUI (de 13,9 a 30,3 tok/s). El runtime Super ROC añade caché de prefijo de prompt activada (`--prompt-lookup`) para no reprocesar la conversación completa en cada turno del bucle del agente.

## Capacidades

- Generación de llamadas a herramientas a partir de capturas de pantalla: el modelo lee la pantalla y emite la siguiente acción como tool call estructurada.
- Razonamiento con modo thinking activado (`--think on`).
- Capacidades de visión: procesamiento de imágenes mediante el proyector BF16 incluido.
- Soporte de tool calling en modo requerido: 7 de 7 casos correctos en las pruebas del autor.
- Razonamiento multi-paso orientado a agentes: el bucle de agente GUI con caché de prefijo mantiene el contexto entre turnos.
- Generación de código: evaluado con seis prompts de programación (media de 27,3 tok/s).
- Capacidades multilingües: no disponible.
- Decodificación especulativa con modelo borrador externo DFlash2.

## Casos de uso

- Automatización de escritorio con agentes GUI: el modelo recibe capturas de pantalla y emite clics, escritura o navegación como llamadas a herramientas; los 17 casos oficiales de Tencent produjeron llamadas válidas, lo que lo hace adecuado para pilotos de automatización de tareas repetitivas en escritorio.
- Agentes de navegador web: con contexto de hasta 65.536 tokens y caché de prefijo, puede mantener el historial de una sesión de navegación multi-paso sin reprocesar la conversación en cada acción.
- Asistentes de pruebas de interfaz (QA): generación de secuencias de acciones sobre una aplicación a partir de capturas, integrable en pipelines de pruebas end-to-end.
- Automatización de formularios y extracción de datos de pantalla: el modelo combina visión y tool calling para rellenar campos o leer valores visibles y devolverlos como salida estructurada.
- Despliegue local en estaciones de trabajo AMD: con 14,09 GiB de modelo y memoria unificada de 128 GB en Ryzen AI Max+ 395, permite ejecutar un agente GUI en hardware de sobremesa sin GPU dedicada de gran VRAM.
- Generación de código asistida en entornos con GPU AMD: la media de 27,3 tok/s en prompts de programación lo hace viable para autocompletado y generación de scripts en local.
- Investigación en decodificación especulativa: el paquete incluye el borrador DFlash2 y métricas de aceptación, útil para reproducir y comparar técnicas de especulación sobre ROCm.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB de memoria unificada, ROCm 7.2.4, una petición a la vez y caché de prompt en frío:

| Metrica | Resultado |
|---|---|
| Tamano del modelo | 14,09 GiB (15.127.582.592 bytes) |
| Decodificacion en arnes GUI-agent (con borrador) | 30,3 tok/s |
| Decodificacion en arnes GUI-agent (sin borrador) | 13,9 tok/s |
| Tokens de borrador aceptados | 42 % |
| Decodificacion a 1.564 / 13.382 / 26.819 tokens de prompt | 37,9 / 24,4 / 24,4 tok/s |
| Prefill a 1.564 / 13.382 / 26.819 tokens de prompt | 586,1 / 570,1 / 547,3 tok/s |
| Generacion de codigo (6 prompts, 256 tokens) | 27,3 tok/s de media (rango 25,8-29,9) |
| Tool calls en arnes GUI-agent | 17 de 17 validos |
| Tool calls en modo requerido | 7 de 7 correctos |
| Perplejidad (held out, n_ctx 4096, 5 chunks) | 5,9876 (Q4_K_M de bartowski: 6,0938) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 14,09 GiB para el modelo, 0,87 GiB para el proyector de visión y 1,06 GiB para el borrador DFlash2; en total unos 16 GiB, más el espacio de caché KV para el contexto configurado (hasta 65.536 tokens).
- Hardware probado: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada y GPU Radeon 8060S (gfx1151).
- Otras GPUs AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- GPU de consumo: no hay datos de ejecución en GPUs NVIDIA o en tarjetas AMD de consumo con menos de 16 GB de VRAM.
- Despliegue: runtime Super ROC (bifurcación de llama.cpp para ROCm) mediante `superroc serve`; el formato GGUF es compatible con llama.cpp, aunque las métricas publicadas corresponden a Super ROC build fd85671.
- Latencia y throughput: prefill de 547-586 tok/s y decodificación de 24,4-37,9 tok/s según longitud de prompt; 30,3 tok/s en el arnés de agente GUI con el borrador activo.
- Nota de configuración: `--max-request-bytes 67108864` eleva el límite de petición a 64 MiB para que quepa el payload de una captura de pantalla; `--prompt-lookup` mantiene la caché de prefijo entre turnos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UI-Mate-27B-ROCmFP4-STRIX-GGUF | 27B (14,09 GiB cuantizado) | Hasta 65.536 tokens | 30,3 tok/s en agente GUI (Strix Halo); perplejidad 5,9876 | Apache 2.0 | GGUF para Super ROC/ROCm |
| tencent/UI-Mate-27B (base) | 27B | No disponible | No disponible en esta ficha | Apache 2.0 según este repo | Pesos originales en Hugging Face |
| Cuantización Q4_K_M de bartowski | 27B | No disponible | Perplejidad 6,0938 (peor que ROCmFP4) | Apache 2.0 (heredada) | GGUF para llama.cpp |
| Qwen3.6-27B-DFlash2 (borrador) | 27B | No disponible | No es un modelo de propósito general; se usa como borrador especulativo | Apache 2.0 | GGUF Q4_K_M |

No se dispone de datos de benchmarks comparativos con otros agentes GUI de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base no documenta sesgos en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; en tareas de agente GUI, una llamada a herramienta mal formada o una acción incorrecta sobre la pantalla puede tener consecuencias reales, por lo que conviene validar las acciones antes de ejecutarlas.
- Limitaciones de contexto e idioma: el contexto máximo documentado es de 65.536 tokens; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el borrador DFlash2 tienen sus propias condiciones que deben verificarse; el borrador es una adaptación no oficial de JetBrains.
- Dependencia de hardware: las métricas publicadas son exclusivas de Strix Halo (gfx1151) con ROCm 7.2.4 y Super ROC; en otras GPUs AMD el soporte es de vista previa y sin velocidades medidas, y si la memoria es insuficiente las capas en memoria del sistema degradan el rendimiento.
- Dependencia del borrador: la aceleración de 2,18× depende del modelo DFlash2 incluido; sin él, la decodificación cae a 13,9 tok/s en el arnés de agente GUI.
- El límite de tamaño de petición por defecto es insuficiente para capturas de pantalla; es obligatorio subirlo a 64 MiB para el caso de uso previsto.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar la calidad del modelo frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/UI-Mate-27B-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/tencent/UI-Mate-27B
- Runtime Super ROC (repositorio): https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super ROC (reportes de compatibilidad): https://github.com/kingjones30/superroc/issues/4
