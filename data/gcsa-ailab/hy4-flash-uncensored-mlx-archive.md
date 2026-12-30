# GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive

## Resumen

Hy4-Flash Uncensored MLX Archive es un archivo publico de conversiones a MLX del modelo Hy4 Flash Uncensored, una variante sin filtros de rechazo ("abliterated") del modelo Hy4 Flash de Tencent. El autor del repositorio es GCSA-AiLab, que parte de `tencent/Hy4-flash-FP8` y le aplica la LoRA "Trial 22 ARA" antes de convertir los pesos al formato MLX para su ejecucion en Apple Silicon.

El modelo original es un transformer de mezcla de expertos (MoE) de aproximadamente 220.000 millones de parametros totales (63.500 millones de ellos en el modulo Engram), con unos 12.000 millones de parametros activos por token, 42 capas y una ventana de contexto de hasta 1.048.576 tokens. Soporta entrada de texto e imagenes y salida de texto, y alterna atencion dispersa con ventanas deslizantes para conectar informacion distante manteniendo el detalle local.

El repositorio es relevante porque ofrece dos variantes cuantizadas (4 bits y 8 bits) del modelo completo en MLX, con runtime especifico incluido (`hy4_mlx`), para usuarios de Mac con Apple Silicon que quieran ejecutar localmente un MoE de gran tamano sin depender de CUDA. El archivo ocupa 325,6 GB y la ejecucion completa en Apple Silicon no esta verificada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y ventanas deslizantes, mas modulo Engram |
| Parametros totales | Aproximadamente 220B (incluye 63,5B en Engram) |
| Parametros activos | Aproximadamente 12B por token (16 de 512 expertos enrutados mas 1 experto compartido por capa MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (especificacion del modelo base, no verificada en las conversiones MLX) |
| Tipos de cuantizacion | 4 bits (afina, pesos lineales y de expertos seleccionados) y 8 bits (afina); Engram en FP8 E4M3 con escalado por fila |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other |
| Formato de pesos | MLX safetensors, con archivos `engram-*.bin` en FP8 y sidecars `dfly.safetensors`, `dfly_head.safetensors` y `vision.safetensors` |
| Capas | 42 |
| Entrada / salida | Texto e imagenes -> texto |
| Tamano del repositorio | 325,6 GB (4bit: 147,627 GiB, 81 archivos; 8bit: 219,562 GiB, 109 archivos) |
| Libreria | mlx-lm 0.32.2 y runtime `hy4_mlx` incluido |

## Arquitectura y entrenamiento

El modelo base Hy4 Flash de Tencent combina mezcla de expertos con 42 capas, donde cada capa MoE enruta cada token a 16 de 512 expertos y anade un experto compartido. La atencion alterna patrones dispersos con ventanas deslizantes para vincular pistas distantes sin perder detalle de corto alcance. El modulo Engram anade representaciones aprendidas de secuencias de tokens, y representa 63,5B de los aproximadamente 220B de parametros totales.

La variante Uncensored se obtiene aplicando la LoRA "Trial 22 ARA" sobre `tencent/Hy4-flash-FP8` y fusionandola antes de la conversion a MLX. El adaptador modifica las capas 8 a 39 (indice base cero) en `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO.

Las variantes MLX aplican cuantizacion afina 4-bit o 8-bit a pesos lineales y de expertos seleccionados, mientras los tensores Engram permanecen en FP8 E4M3 con escalado por fila y el resto de tensores en mayor precision. Cada variante requiere los cuatro archivos `engram-*.bin` (61,47 GiB en total) y el runtime `hy4_mlx`.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento opcional previo a la respuesta (modo "thinking", activable o desactivable con `--no-think`).
- Procesamiento de imagenes como entrada combinada con texto (segun el modelo original; no verificado en las conversiones MLX).
- Manejo de documentos extensos gracias a una ventana de contexto declarada de hasta 1.048.576 tokens.
- Soporte de decodificacion especulativa o prediccion multi-token mediante el parametro `--mtp-k` del runtime `hy4_mlx`.
- Capacidad de generar contenido que el modelo base rechazaria, debido a la ablacion/quitar rechazos mediante LoRA.
- Llamada a herramientas y razonamiento multi-paso: el modelo original puede usar herramientas, pero segun el autor estas capacidades no estan verificadas en las conversiones MLX.

## Casos de uso

- Analisis de contratos y documentacion legal extensa: la ventana de contexto de hasta 1M tokens permite cargar contratos completos con anexos y comparar clausulas entre versiones sin segmentacion. Adecuado por la atencion dispersa que conecta referencias distantes entre paginas y anexos.
- Revision de codigo sobre repositorios completos: con un contexto de hasta 1M tokens se puede analizar un proyecto entero o multiples archivos relacionados en una sola pasada, siempre que la memoria disponible lo permita.
- Ingesta de informes tecnicos con tablas e imagenes (multimodal): el modelo base acepta imagenes junto a texto, util para procesar diagramas, capturas de pantalla o figuras en documentacion. No verificado en las conversiones MLX segun el autor.
- Investigacion sobre seguridad y alineacion de modelos: la variante Uncensored permite estudiar el comportamiento de un MoE de gran tamano sin filtros de rechazo, comparando respuestas con la version original. Requiere entorno de investigacion controlado.
- Ejecucion local en Apple Silicon para prototipado: el runtime `hy4_mlx` y los formatos MLX permiten probar un MoE de 220B en Mac con suficiente memoria unificada, sin acceso a GPU CUDA. Adecuado para entornos de investigacion con hardware Apple.
- Generacion creativa sin restricciones de contenido en investigacion de NLP: el modelo puede producir texto que el modelo base rechaza, util en tareas de escritura creativa o analisis de casos limite. Debe usarse con supervision humana y cumplimiento normativo.
- Evaluacion de cuantizacion: las variantes 4bit y 8bit permiten comparar degradacion de calidad y requisitos de memoria en un modelo MoE de gran escala sobre MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor indica que la tarjeta del modelo LoRA (`GCSA-AiLab/Hy4-Flash-Uncensored-LoRA`) incluye resultados de StrongREJECT y SimpleSafetyTests para el base FP8 con el adaptador cargado antes de fusionar, pero advierte explicitamente que esas puntuaciones de juez automatico no son una evaluacion de ninguna variante MLX. El contexto largo, el modo thinking, el uso de herramientas y la operacion multimodal permanecen sin verificar en estas conversiones.

## Requisitos de hardware

- Memoria para inferencia: aproximadamente 148 GiB para la variante 4bit y 220 GiB para la 8bit, solo para los pesos; hay que sumar memoria para el runtime y la cache KV del contexto. Los archivos Engram suman 61,47 GiB adicionales compartidos entre variantes.
- Hardware objetivo: Apple Silicon (Mac con memoria unificada), ya que el formato es MLX y la libreria es mlx-lm 0.32.2. No es compatible con GPU CUDA o NVIDIA sin reconversion.
- Estrategia de despliegue: runtime `hy4_mlx` incluido en el repositorio; conversion con `hf download` seleccionando una sola variante (`--include '4bit/*'` o `--include '8bit/*'`) para no descargar todo el archivo de 325,6 GB.
- Estado de verificacion: el autor indica que la ejecucion completa del modelo en Apple Silicon no ha sido verificada.
- Latencia y throughput: no disponibles.
- Compatibilidad con GPU de consumo: no aplica a las variantes MLX, que requieren memoria unificada de Apple Silicon; las GPUs consumer NVIDIA (RTX 4090, etc.) con 24 GB no permiten cargar el modelo completo (220B de parametros) y requeririan alternativas no documentadas en esta informacion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash Uncensored MLX (esta ficha) | ~220B / ~12B (MoE) | Hasta 1.048.576 tokens | other | MLX safetensors en HF (GCSA-AiLab), variantes 4bit y 8bit |
| tencent/Hy4-flash-FP8 (base) | ~220B / ~12B (MoE) | Hasta 1.048.576 tokens | no disponible en la informacion | FP8 en HF (tencent) |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive (base del finetune) | ~220B / ~12B (MoE) | Hasta 1.048.576 tokens | other | HF (GCSA-AiLab) |
| GCSA-AiLab/Hy4-Flash-Uncensored-LoRA | Adaptador sobre base ~220B | No disponible | other | HF (GCSA-AiLab) |

No se dispone de informacion sobre comparativas con modelos de otros desarrolladores (por ejemplo, otros MoE de 200B o similares) en la documentacion proporcionada; cualquier comparacion fuera de la familia Hy4 Flash queda como no disponible.

## Limitaciones y advertencias

- Contenido sin filtros: la ablacion puede producir respuestas que el modelo base rechaza; debe evaluarse el riesgo legal y reputacional en cualquier uso en produccion.
- Benchmarks ausentes: no hay evaluaciones de calidad, seguridad ni rendimiento para las variantes MLX. Los unicos datos publicados (StrongREJECT, SimpleSafetyTests) corresponden al base FP8 con la LoRA sin fusionar y no son extrapolables a las conversiones.
- Funcionalidades no verificadas en MLX: contexto largo, modo thinking, uso de herramientas y operacion multimodal no estan confirmados en las conversiones realizadas por el autor.
- Ejecucion completa no verificada en Apple Silicon: el autor lo indica explicitamente en la model card.
- Requisitos de memoria muy elevados: 148 GiB (4bit) y 220 GiB (8bit) solo de pesos, mas runtime y cache KV; hace inviable el despliegue en hardware de consumo convencional.
- Licencia "other": las condiciones exactas no se detallan en la informacion disponible; es necesario revisar los terminos completos del repositorio y los del modelo base de Tencent antes de emplearlo comercialmente.
- Riesgo de alucinacion: no hay datos especificos sobre tasas de alucinacion para este modelo o sus variantes.
- Idiomas: soporte declarado solo para ingles y chino; no se garantiza calidad en castellano.
- Sesgos: no se documentan sesgos conocidos, pero un modelo sin filtros de rechazo suele amplificar respuestas dañinas, sesgadas o inexactas en temas sensibles.
- Tamanos de descarga: es facil descargar por error el archivo completo de 325,6 GB; conviene usar el parametro `--include` para seleccionar una unica variante.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive
- Revision de archivos seleccionada: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/tree/ba2390fc134e5c3d27f66c75af131675b20afafd
- Variante 4 bits: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit
- Variante 8 bits: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit
- Modelo Uncensored base (FP8): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Tarjeta de la LoRA modificada: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/README_zh.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/README_zh_Hant.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/docs/pt.md
