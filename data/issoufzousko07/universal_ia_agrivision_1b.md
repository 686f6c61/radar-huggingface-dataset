# issoufzousko07/Universal_IA_AgriVision_1B

## Resumen
Universal_IA_AgriVision_1B es un modelo vision-lenguaje compacto de 1,26 mil millones de parámetros desarrollado por el usuario issoufzousko07 dentro de la serie Universal IA. Combina un codificador visual DINOv2 especializado en fitopatología (22M de parámetros, 224x224 píxeles, parches de 14x14) con el backbone de texto de Llama-3.2 1B, e incorpora un proyector Pixel-Unshuffle 2x2 que comprime 256 parches en 65 tokens visuales, reduciendo la carga computacional en inferencia y entrenamiento.

El modelo resuelve un problema concreto: el diagnóstico de enfermedades en cultivos tropicales y de renta (cacao, yuca, arroz) y en 38 clases del conjunto PlantVillage (tomate, maíz, cítricos, patata, vid, etc.), generando fichas agronómicas en texto libre con tratamiento biológico, convencional y prevención. Su relevancia radica en que está pensado para despliegue en edge, móvil o GPU de consumo (~2,5 GB en bfloat16) y en que preserva capacidades en francés, inglés, dioula y baoulé.

Cuenta con 101 descargas y 1 like en Hugging Face en el momento de la consulta (creado el 28 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: DINOv2-Plant (encoder visual) + Pixel-Unshuffle 2x2 (proyector MLP) + LlamaForCausalLM (backbone de texto) |
| Parametros totales | 1.265.813.632 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona bfloat16 como formato de entrenamiento) |
| Idiomas soportados | Frances, ingles, dioula (dyu), baoule (bci), multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se estructura en tres bloques conectados: un codificador DINOv2-Plant de 22M de parámetros que procesa imágenes de 224x224 y produce 256 parches de 16x16 más un token [CLS] (dimensión 384); un proyector AgriVisionProjector de 7,9M de parámetros que aplica Pixel-Unshuffle 2x2 para comprimir los 256 parches en 64 tokens espaciales más el [CLS], resultando en 65 tokens visuales que pasan por una MLP 1536 → 2048 → 2048; y el backbone LlamaForCausalLM de 16 capas, hidden 2048 y vocabulario de 128.256 tokens. Los tokens visuales se inyectan en la posición del token especial reservado `reserved_special_token_0` (id 128002).

El entrenamiento se realizó en GPU AMD Instinct MI300X en bfloat16 en dos fases. La fase 1 consistió en el alineamiento del proyector con el encoder visual y el LLM completamente congelados, entrenando solo los 7,94M de parámetros del proyector sobre 14.752 imágenes equilibradas en 52 clases. La fase 2 realizó un ajuste fino conjunto del VLM con un 30 % de replay multilingüe, manteniendo congelados `embed_tokens` y `lm_head` para evitar el olvido catastrófico en francés, inglés, dioula y baoulé. No se detalla el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO, dato que no está disponible.

## Capacidades
- Generación de texto y diagnóstico agronómico en formato de ficha estructurada: cultivo detectado, enfermedad, agente patógeno, nivel de urgencia, síntomas visibles, causas probables, tratamiento biológico o cultural, tratamiento convencional razonado y prevención.
- Clasificación y diagnóstico de enfermedades de plantas sobre 52 clases: 38 clases de PlantVillage (tomate, maíz, cítricos/HLB, patata, pimiento, calabaza, soja, manzano, vid, fresa, etc.) y clases tropicales de cacao (podredumbre parda, perforador de mazorca), yuca (CMD, CBSD, CGM, CBB) y arroz (piricularia, mancha parda, añublo bacteriano, quema, podredumbre de vaina).
- Capacidad visión-lenguaje entrada imagen y salida texto libre (pipeline image-text-to-text).
- Capacidades multilingües en francés, inglés, dioula y baoulé.
- Generación de conversación (tipo conversacional, según los tags del repositorio).
- No se documentan capacidades de tool calling, function calling, agentes, visión general fuera del dominio agrícola, audio ni modo de razonamiento extendido ("thinking").

## Casos de uso
- Diagnóstico de enfermedades en campo desde el móvil: el modelo recibe una foto de la hoja o mazorca y devuelve la enfermedad probable y la ficha de tratamiento, gracias a los 65 tokens visuales compactos y a su huella de ~2,5 GB en bfloat16 que cabe en dispositivos edge.
- Asistente agrícola multilingüe para cooperativas: los técnicos de África Occidental pueden hacer consultas en dioula o baoulé y recibir recomendaciones en su idioma, aprovechando el entrenamiento con replay multilingüe del 30 %.
- Detección temprana de plagas en cacao: clasifica podredumbre parda y perforador de mazorca frente a mazorca sana, útil en inspecciones de campo con imágenes de baja resolución.
- Seguimiento fitosanitario en cultivos de yuca: identifica mosaico africano (CMD), raya parda (CBSD), ácaro verde (CGM) y bacteriosis vascular (CBB) y propone manejo integrado.
- Vigilancia de arroz en arrozales tropicales: discrimina piricularia, mancha parda, añublo bacteriano y podredumbre de vaina, permitiendo priorizar tratamientos según el nivel de urgencia.
- Digitalización de informes agronómicos: la salida estructurada en texto libre puede integrarse en un CMS o ERP agrícola para generar fichas de campo y trazabilidad por parcela.
- Integración en pipelines de visión agrícola: como modelo image-text-to-text en transformers, se puede servir mediante TGI o vLLM para procesar lotes de imágenes de inspección y devolver diagnósticos en formato JSON o texto.

## Benchmarks y rendimiento

Evaluación generativa extremo a extremo (sin cabeza de clasificación, el modelo genera el diagnóstico completo en texto libre) sobre imágenes no vistas del split de test oficial:

| Benchmark (test inédito) | Clases | Precisión diagnóstico exacto |
|---|---|---|
| PlantVillage (global y hortalizas) | 38 clases | 96,7 % (29/30) |
| Yuca / Cassava (campo África) | 5 clases | 86,7 % (26/30) |

## Requisitos de hardware
- VRAM estimada para inferencia: ~2,5 GB en bfloat16; tamaños menores en cuantizaciones de 8 o 4 bits no documentadas por el autor.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que es embarcable en edge, móvil o GPU gratuita, y que se entrenó en AMD Instinct MI300X.
- Cabe en GPU de consumo: sí, los 1,26B de parámetros en bfloat16 caben holgadamente en cualquier GPU con 3-4 GB o más de VRAM (por ejemplo, GTX 1660, RTX 3060, RTX 4060 y superiores).
- Opciones de despliegue: transformers (librería declarada en el repositorio); no se documentan alternativas como llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible. El autor afirma que la compresión a 65 tokens visuales hace el modelo aproximadamente 4 veces más rápido que un VLM convencional, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Universal_IA_AgriVision_1B | 1,26B | No disponible | VLM agrícola especializado (DINOv2-Plant + Llama-3.2 1B) | MIT |
| Llama-3.2 11B Vision | 11B | No disponible | VLM generalista | Llama 3.2 (restrictiva) |
| LLaVA-1.5 7B | 7B | No disponible | VLM generalista | Apache 2.0 / LLaMA |
| Qwen2-VL 2B | 2B | No disponible | VLM generalista ligero | Apache 2.0 |

No se han publicado comparativas directas de este modelo frente a VLM generalistas en la información disponible. La alternativa más ajustada en tamaño es Qwen2-VL 2B; en tarea (fitopatología), los modelos comparables son clasificadores especializados como los entrenados sobre PlantVillage, no VLM generativos. Los datos de contexto y rendimiento de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: el entrenamiento en fase 1 usó 14.752 imágenes equilibradas en 52 clases; el rendimiento real en condiciones de campo con imágenes ruidosas puede caer (de hecho, la precisión pasa del 96,7 % en PlantVillage al 86,7 % en yuca de campo).
- Riesgo de alucinación: al generar el diagnóstico en texto libre, el modelo puede inventar nombres de tratamientos o patógenos si la imagen es ambigua o está fuera de su dominio.
- Limitaciones de dominio: especializado en 52 clases concretas de cultivos; no está diseñado para imágenes médicas, satelitales, ni para cultivos fuera de esa lista.
- Limitaciones de idioma: el reparto multilingüe se construyó con replay del 30 %; el rendimiento en dioula y baoulé puede ser inferior al de francés e inglés.
- Licencia MIT: permite uso comercial y modificación, pero el autor no documenta garantías de exactitud clínica ni agronómica; en producción se recomienda validación agronómica humana de las salidas.
- El repositorio declara `custom_code`, por lo que la carga requiere confiar en código personalizado dentro del modelo.
- Contexto y cuantizaciones no documentados en la model card.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/issoufzousko07/Universal_IA_AgriVision_1B
- Modelo hermano Universal_IA_svg_Omni: https://huggingface.co/issoufzousko07/Universal_IA_svg_Omni
- Modelo hermano Universal_IA_svg: https://huggingface.co/issoufzousko07/Universal_IA_svg
- Logotipo y assets: https://huggingface.co/issoufzousko07/Universal_IA_svg/resolve/main/assets/logo-lockup-dark.jpg
- Vídeo de presentación: https://huggingface.co/issoufzousko07/Universal_IA_AgriVision_1B/resolve/main/assets/universal-ia-agrivision-1b-presentation.mp4
- Licencia MIT: https://opensource.org/licenses/MIT
