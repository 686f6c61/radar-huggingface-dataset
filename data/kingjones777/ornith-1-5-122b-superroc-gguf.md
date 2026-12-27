# kingjones777/Ornith-1.5-122B-SuperRoc-GGUF

## Resumen

Ornith-1.5-122B-SuperRoc-GGUF es una cuantización de 4 bits en formato GGUF del modelo ornith-ai/Ornith-1.5-122B, publicada por el usuario kingjones777 el 23 de noviembre de 2026. El artefacto está producido y optimizado específicamente para Super Roc, un motor de inferencia local propio para Strix Halo (Ryzen AI Max+ 395, gfx1151), mediante el formato ROCmFP4, un esquema de cuantización de 4 bits diseñado para GPU AMD.

El modelo base es un modelo de 122.000 millones de parámetros (MoE, a tenor de la estructura de expertos, routers y capas recurrentes descrita en la model card), con soporte multimodal confirmado: se distribuye un proyector `mmproj` en BF16 y la card indica que la prueba de visión pasa. El repositorio ocupa 69,1 GB y emplea 4,38 bits por peso de media, y permite cargar una ventana de contexto de 131.072 tokens en memoria.

Es relevante porque demuestra que un modelo de 122B puede ejecutarse localmente en un único SoC de consumo con 128 GB de memoria unificada, logrando 38,41 tok/s de generación y 633,9 tok/s de procesamiento de prompt, con decodificación especulativa MTP activada. Está pensado para desarrolladores que trabajan con hardware AMD de gama alta y quieren inferencia privada sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle para el modelo base (estructura MoE implícita: expertos, routers, expertos compartidos y capas recurrentes, según la model card) |
| Parametros totales | 122.000 millones (según nombre del modelo y base_model) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (cargados y verificados en la medición) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits por peso), Q8_0 (8,5 bpw), Q6_K (6,56 bpw), FP32 para routers y capas recurrentes; media 4,38 bpw |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (2 particiones) + proyector mmproj BF16 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base, únicamente la composición de tensores de esta cuantización: los expertos, la atención, las capas recurrentes y los expertos compartidos se almacenan en ROCmFP4 (4,25 o 4,5 bpw), una parte adicional de expertos y atención en Q8_0 (8,5 bpw), la cabeza de salida y el embedding de entrada en Q6_K (6,56 bpw), y los routers y capas recurrentes en FP32 para preservar precisión en la selección de expertos. La presencia explícita de "routers", "expertos compartidos" y "capas recurrentes" indica una arquitectura híbrida de mezcla de expertos con componentes recurrentes, pero no se dispone de detalles oficiales sobre número de capas, dimensión oculta, número de expertos ni mecanismo de atención.

Tampoco hay datos públicos en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO u otro método de alineamiento. La cuantización se generó con una matriz de importancia (`imatrix` aparece en el nombre del fichero) y con la cabeza de salida en Q6_K, una decisión común para minimizar degradación en modelos grandes. El fichero se ejecuta con decodificación especulativa MTP (multi-token prediction) usando un drafter interno.

## Capacidades

- Generación de texto y razonamiento en modo thinking opcional (se activa por petición con `chat_template_kwargs.enable_thinking`; por defecto el motor lo arranca en off).
- Generación de código: la card reporta 47,3 tok/s de media en dos prompts de código, lo que indica un uso específico validado en programación.
- Capacidad de visión: la card indica "Vision: pass" usando el proyector `mmproj-Ornith-1.5-122B-BF16.gguf`.
- Tool calling / function calling: 7/8 en modo requerido y 7/8 en modo automático en las pruebas del autor.
- Uso en agentes: la decodificación especulativa con drafter MTP permite interacciones multi-turno con baja latencia; el autor no documenta más detalles sobre planificación multi-paso.
- Contexto largo: 131.072 tokens verificados con caché de prompt (6961 de 6986 tokens reutilizados en el segundo turno).
- Multilingüe: no disponible; la card no lista idiomas.
- Modo "thinking": sí, controlable por petición.

## Casos de uso

- Asistente de código local: el modelo mantiene 131.072 tokens de contexto y una velocidad de generación de código de 47,3 tok/s en Strix Halo, adecuado para autocompletado y refactorización de repositorios medianos sin salir del equipo del desarrollador.
- Atención al cliente con privacidad por diseño: al ejecutarse localmente con una ventana de 131K tokens, permite almacenar el historial completo de conversaciones multi-turno sin enviar datos a terceros, algo relevante para entornos regulados.
- Análisis de documentos con imágenes: la capacidad de visión verificada permite extraer información de capturas, diagramas o PDF renderizado de forma íntegramente local, útil en flujos de auditoría o extracción de datos.
- Agente con tool calling: la métrica 7/8 en tool calling indica que puede enlazar llamadas a funciones de forma fiable en integraciones con 7-8 herramientas; útil para orquestar consultas a APIs internas o bases de datos.
- Programación asistida en pipelines de CI: al soportar `--served-model-name` y exponerse por HTTP (`superroc serve`), puede integrarse como servicio interno que revise diffs o genere tests en entornos con política de no enviar código a proveedores externos.
- Inferencia privada en investigación: 122B parámetros en 4 bits caben en la memoria unificada de 128 GB de un Ryzen AI Max+ 395, lo que hace viable ejecutar experimentos con un modelo de gran tamaño sin GPU dedicada.
- Aplicaciones en tiempo real de baja latencia: con prompt processing alrededor de 600 tok/s en contextos de 8K, encaja en prototipos de chat o resumen continuo donde el usuario espera respuestas en menos de dos segundos.

## Benchmarks y rendimiento

La información disponible no incluye benchmarks académicos (MMLU, HumanEval, GSM8K ni similares). La model card solo reporta métricas de rendimiento del motor Super Roc 0.20.0 sobre Ryzen AI Max+ 395 con 128 GB:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 74 s |
| Prompt tok/s (p1k) | 633,9 |
| Prompt tok/s (p8k) | 593,5 |
| Generacion tok/s (p1k) | 38,41 |
| Generacion tok/s (p8k) | 29,94 |
| Generacion de codigo tok/s | 47,3 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 6961 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | mtp |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 68,19 GB de pesos cuantizados según la propia card, más 0,91 GB de proyector BF16, más overhead de runtime y caché KV para la ventana solicitada. Con 131.072 tokens cargados el consumo total puede superar los 70 GB, por lo que el sistema necesita al menos 80-96 GB de memoria unificada o VRAM.
- GPU objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, plataforma para la que está optimizado. Funciona en modo vista previa en RDNA 3 (gfx1100, 1101, 1102, 1103), RDNA 3.5 (gfx1150, 1152) y RDNA 4 (gfx1200, 1201), aunque sin velocidades publicadas.
- ¿Cabe en GPU de consumo? En ninguna GPU de consumo con 16-24 GB de VRAM, dado el tamaño. Solo es viable en el SoC Strix Halo de 128 GB (o sistemas equivalentes con memoria unificada grande). Si la GPU tiene menos memoria, el motor puede mantener capas en memoria del sistema, con menor velocidad.
- Opciones de despliegue: Super Roc 0.20.0 (nativo), integración con Lemonade (`lemonade pull Ornith-1.5-122B`), o mediante el binario de llama.cpp con soporte ROCmFP4; también se puede consumir el GGUF con llama.cpp si el runtime enlaza la extensión ROCmFP4.
- Latencia y throughput: con una sola petición simultánea, 38,41 tok/s de generación en 1K de contexto y 29,94 tok/s en 8K. Con prompt processing en 633,9 tok/s (1K) y 593,5 tok/s (8K). Los 74 segundos de carga inicial lo hacen apto para servicios persistentes, no para arranques efímeros.

## Comparativa con modelos similares

No se dispone de comparativas oficiales con otros GGUF de cuantización equivalente del mismo modelo base u otros de 122B; los datos disponibles son los del propio repositorio.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-SuperRoc-GGUF | 122B (MoE) | 131.072 | ROCmFP4 (4,38 bpw) | MIT | Hugging Face, motor Super Roc |
| Ornith-1.5-122B (base, BF16) | 122B (MoE) | No disponible | BF16 (fuente) | MIT | Hugging Face (repo `ornith-ai/Ornith-1.5-122B`) |
| Cuantizaciones GGUF estándar de 122B en 4-5 bits (terceros) | No disponible | No disponible | Q4_K_M / Q5_K (estimado) | MIT | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: la model card no los documenta; el modelo base no incluye información pública sobre sesgos o evaluación de seguridad.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de veracidad; al tratarse de una cuantización de 4 bits, la degradación frente al modelo base es posible aunque no se haya medido aquí.
- Limitaciones de contexto e idioma: el contexto máximo verificado es 131.072 tokens, pero no se especifica la ventana efectiva del modelo base; la card no enumera idiomas soportados.
- Restricciones de licencia: la cuantización se publica bajo MIT y el modelo base también es MIT según la card, lo que permite uso comercial siempre que se respete la atribución y los términos del proyecto base; conviene verificar la licencia del repositorio original `ornith-ai/Ornith-1.5-122B` antes de redistribuirlo.
- Advertencia de inferencia: las velocidades publicadas se midieron en Super Roc 0.20.0 sobre un Ryzen AI Max+ 395 concreto; en otras GPU AMD solo hay build de vista previa sin rendimiento validado. No está confirmado que funcione con llama.cpp estándar sin la extensión ROCmFP4.
- Confusión entre cuantizaciones: Hugging Face no reconoce las etiquetas ROCmFP4 y puede mostrar un número de bits por peso distinto al real; los datos fiables son los de la tabla de precisión de la card.
- Integración: la configuración de Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`) exige una instalación previa; sin ella, el GGUF no se carga de forma nativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-122B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Motor Super Roc (repositorio GitHub): https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes de hardware: https://github.com/kingjones30/superroc/issues/4
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
