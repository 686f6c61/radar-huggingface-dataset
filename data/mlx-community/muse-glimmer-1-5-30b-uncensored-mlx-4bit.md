# mlx-community/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit

## Resumen

Muse Glimmer 1.5 30B Uncensored en formato MLX 4-bit es una conversión cuantizada del modelo multimodal denso de 30.000 millones de parámetros publicado por OpenUncensored, preparada por mlx-community para su ejecución en Apple Silicon. El modelo combina un backbone de texto de 30B con una torre de visión en BF16 y una ventana de contexto nativa de 1M tokens, lo que le permite procesar entradas de imagen, vídeo y PDF además de texto.

La variante "Uncensored" incorpora una abliteración integrada en el checkpoint base (104 tensores modificados en las capas 0-51, con precompensación), orientada a reducir los rechazos del modelo. La cuantización aplicada es affine 4-bit con group size 64 y redondeo RTN, que deja los pesos de texto en 5,243 bits por peso mientras la torre de visión permanece en BF16.

Su relevancia actual radica en que ofrece contexto de 1M tokens y capacidad multimodal completa en un formato que cabe en un Mac de gama alta (64 GB de memoria unificada), con decodificación especulativa mediante un draft DFlash2 y soporte de tool calling, lo que lo hace utilizable en flujos de agente locales sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de texto + torre de visión BF16); el modelo base se describe como denso de 30B |
| Parametros totales | 30B (etiqueta del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | Affine 4-bit, group size 64, RTN (pesos de texto a 5,243 bpw); torre de visión en BF16 |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 19,5 GB de tamaño de repositorio |
| Libreria | mlx (mlx-vlm 0.8.5, MLX 0.33.0) |
| Pipeline | image-text-to-text |
| Modelo base | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (commit c3dfca9ffb812d77a89ea5976565de8da79242dc) |

## Arquitectura y entrenamiento

La ficha del modelo describe un transformer denso de 30B parámetros con una torre de visión separada que se mantiene en BF16 tras la cuantización (809 tensores de visión frente a los pesos de texto cuantizados). El checkpoint base en BF16 consta de 12 shards y 1.436 tensores. La abliteración está integrada en el propio checkpoint base: afecta a 104 tensores en las capas `o_proj` y `down_proj` de las capas 0 a 51, con precompensación aplicada; el archivo `abliteration_edit.safetensors` separado queda excluido por el cargador basado en índice.

La conversión se realizó con mlx-vlm 0.8.5 sobre MLX 0.33.0. El modelo soporta decodificación especulativa mediante un draft de la familia DFlash2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`), que el backend de referencia Splash 1.9.0 resuelve automáticamente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto de hasta 1M tokens.
- Entrada multimodal: imagen, vídeo y PDF (pipeline image-text-to-text).
- Razonamiento con niveles de esfuerzo configurables (el chat template usa por defecto esfuerzo "xhigh"; la validación menciona pruebas en esfuerzo bajo y xhigh).
- Tool calling / function calling: la validación confirma que una llamada forzada devuelve argumentos JSON válidos.
- Capacidades de agente y razonamiento multi-paso, con margen de hasta 4.000 tokens de generación recomendado para respuestas completas.
- Multilingüe limitado a inglés y portugués; la validación reporta portugués de Brasil natural y correcto.
- Modo "uncensored" por abliteración: la sonda de rechazo se mantiene en esfuerzo bajo y xhigh tras la cuantización 4-bit RTN.
- Recuperación de aguja en contexto: coincidencia exacta verificada a 16K tokens.
- Visión: lectura correcta de texto en esquinas de imágenes no cuadradas, en orientación horizontal y vertical.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, manteniendo el contexto de interacciones previas sin truncar.
- Análisis de documentos PDF en local: al aceptar PDF como entrada multimodal, permite extraer y razonar sobre contratos, informes o facturas sin enviar datos a servicios en la nube, ejecutándose en un Mac con Apple Silicon.
- Generación de código en producción: soporta tool calling con argumentos JSON válidos, lo que permite integrarlo en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas.
- Procesamiento de vídeo para descripción y resumen: la entrada de vídeo habilita tareas de etiquetado, resumen de contenido o control de calidad sobre material audiovisual.
- Agentes autónomos de múltiples pasos: el razonamiento configurable (esfuerzo bajo a xhigh) y el soporte de herramientas permiten orquestar tareas que requieren planificación y ejecución encadenada.
- Investigación y evaluación de modelos sin censura: la abliteración integrada y la licencia Apache-2.0 lo hacen adecuado para estudios sobre comportamiento de rechazo y seguridad en modelos abiertos.
- Asistencia en portugués de Brasil: la validación confirma calidad natural en pt-BR, útil para aplicaciones dirigidas a mercados lusófonos.
- Extracción de información de imágenes con texto en bordes: la verificación de texto en esquinas de imágenes no cuadradas lo hace apto para digitalización de formularios o capturas de pantalla.

## Benchmarks y rendimiento

Rendimiento reportado en un M5 Pro de 64 GB con Splash 1.9.0, draft DFlash2, KV en INT8 y `--activations auto` (temperatura 1.0, top_p 0.95, top_k 64):

| Carga de trabajo | Resultado |
|---|---|
| Decodificación, prosa | 57,0 tok/s |
| Decodificación, código (~4K de prompt) | 54,6 tok/s |
| Prefill | ~640 tok/s |
| TTFT, 1K en caliente | 0,15-0,34 s |

La model card compara con un MoE 35B-A3B en la misma máquina, que decodifica más rápido (90,2 tok/s en prosa, 88,1 tok/s en código) y hace prefill unas 4,5 veces más alto, pero no acepta imagen, PDF ni vídeo ni tiene el contexto de 1M.

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 19,5 GB; con KV en INT8 y activaciones automáticas, la inferencia requiere memoria unificada de Apple Silicon. El rendimiento de referencia se midió en un M5 Pro con 64 GB.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; la model card no reporta cifras para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: el formato MLX está diseñado para Apple Silicon; no se indica compatibilidad con GPU de consumo NVIDIA en esta ficha.
- Opciones de despliegue: Splash 1.9.0 (backend de referencia, resuelve el draft DFlash2 automáticamente) y omlx 0.8.7 (con `external_engine: "splash"` e `integrations.splash_path` apuntando al binario). Existen alternativas GGUF de AtomicChat con escalera Q8_0 a IQ2_XXS y datos de llama-bench en H100 en `results.json`.
- Latencia y throughput: TTFT de 0,15-0,34 s en caliente con 1K de prompt; decodificación de 54,6-57,0 tok/s; prefill de ~640 tok/s (cifras del M5 Pro 64 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Uncensored (MLX 4-bit) | 30B denso | 1M tokens | Texto, imagen, vídeo, PDF | Apache-2.0 | Hugging Face (mlx-community) |
| MoE 35B-A3B citado en la model card | 35B totales, 3B activos | No disponible | Texto | No disponible | No disponible |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base BF16) | 30B denso | 1M tokens | Texto, imagen, vídeo, PDF | Apache-2.0 | Hugging Face |
| Otras cuantizaciones MLX del mismo base (vanch007 oQ4e, jongstra QAD-Q4, pastashrimps oQ8e, melkorvp NVFP4) | 30B denso | 1M tokens | Texto, imagen, vídeo, PDF | Apache-2.0 (heredada) | Hugging Face |

El MoE 35B-A3B es más rápido en decodificación y prefill en la misma máquina, pero carece de entrada multimodal y de contexto de 1M según la model card. Las demás cuantizaciones del mismo base comparten arquitectura y capacidades, difiriendo solo en el esquema de cuantización.

## Limitaciones y advertencias

- La abliteración reduce los rechazos, lo que implica que el modelo puede generar contenido sensible o inapropiado; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, requiere verificación en tareas factuales.
- Idiomas limitados a inglés y portugués; no hay soporte declarado para castellano ni otras lenguas.
- El recuento de parámetros (30B) está sin verificar según la metadata de Hugging Face.
- La cuantización 4-bit RTN introduce pérdida de calidad frente al BF16; la model card solo verifica la sonda de rechazo, la recuperación a 16K y la lectura de texto en esquinas, no benchmarks generales.
- Existe un bug conocido de doble BOS en mlx-vlm (PR #3026) si se usa mlx-vlm en crudo; con Splash el tokenizador aplica un único BOS con `add_special_tokens=False`.
- El chat template usa por defecto esfuerzo de razonamiento "xhigh", lo que consume muchos tokens; se recomienda `--max-tokens 4000` o más para respuestas completas.
- El formato MLX restringe el despliegue a Apple Silicon; para GPU NVIDIA hay que recurrir a las alternativas GGUF.
- Licencia Apache-2.0: permite uso comercial, pero la naturaleza "uncensored" traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Espejo citado en la model card: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Draft para decodificación especulativa: `meta-models/Muse-Glimmer-1.5-30B-assistant` (referenciado en la model card)
- Documentos internos del repositorio: CONVERSION.md, BENCHMARKS.md, VALIDATION.md y results.json (alternativas GGUF de AtomicChat)
