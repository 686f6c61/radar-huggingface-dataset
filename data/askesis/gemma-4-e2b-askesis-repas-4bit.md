# Askesis/gemma-4-e2b-askesis-repas-4bit

## Resumen

Askesis/gemma-4-e2b-askesis-repas-4bit es un ajuste fino (LoRA con Unsloth) del modelo multimodal google/gemma-4-E2B-it de Google, especializado en el análisis nutricional de fotografías de comidas. El modelo recibe una imagen de un plato y devuelve una lista de alimentos en francés junto con su peso estimado y sus valores nutricionales por cada 100 gramos. El autor es Askesis y el modelo se distribuye en formato MLX cuantizado a 4 bits con grupos de 64, pensado para ejecutarse en hardware Apple Silicon.

El ajuste se realizó sobre dos conjuntos de datos públicos: Nutrition5k (Google, CC BY 4.0) y SNAPMe (USDA ARS, CC BY-SA 4.0), con modificaciones que incluyen la traducción de nombres de ingredientes al francés, la eliminación de sal y especias de menos de 3 gramos y la normalización de valores a 100 gramos. El repositorio ocupa 3,6 GB y se publica bajo licencia CC BY-SA 4.0, lo que impone obligaciones de atribución y compartición bajo la misma licencia.

La relevancia de esta ficha radica en que documenta un caso de uso muy concreto (estimación nutricional a partir de imágenes) con métricas de evaluación publicadas sobre 160 platos no vistos, lo que permite valorar su viabilidad real en producción frente a alternativas genéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4 E2B, multimodal image-text-to-text) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, grupos de 64 (formato MLX) |
| Idiomas soportados | No disponibles (el ajuste se entrenó en francés) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (MLX), librería mlx-vlm |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo multimodal de Google que procesa imagen y texto (pipeline image-text-to-text). Sobre esa base se aplicó un ajuste fino con LoRA mediante Unsloth, orientado a una tarea concreta: listar los alimentos de una foto de comida con su peso y sus valores nutricionales por 100 gramos, en francés. Posteriormente se convirtió a MLX en cuantización de 4 bits con grupos de 64, siguiendo el mismo formato que mlx-community/gemma-4-e2b-it-4bit.

Los datos de entrenamiento provienen de Nutrition5k (Thames et al., CVPR 2021, Google, CC BY 4.0) y SNAPMe (Nutrients 15(23):4972, 2023, USDA ARS, CC BY-SA 4.0). Las modificaciones aplicadas incluyen: uso únicamente de fotos cenitales en Nutrition5k, fotos "antes" de alimentos no envasados reducidas a 1024 píxeles en SNAPMe, traducción de nombres de ingredientes al francés (en SNAPMe mediante Gemma), eliminación de agua, sal y especias, y normalización de valores a 100 gramos. No se documenta el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto a partir de imágenes (image-text-to-text) con salida estructurada de alimentos, pesos y valores nutricionales por 100 g.
- Reconocimiento de alimentos en fotografías de platos, con estimación de peso.
- Salida en francés para nombres de ingredientes y valores nutricionales.
- Procesamiento multimodal imagen + texto mediante mlx-vlm.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión adicional, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el ajuste está orientado al francés.

## Casos de uso

- Aplicaciones de seguimiento nutricional: el modelo analiza una foto del plato y devuelve alimentos con peso y valores por 100 g, lo que permite calcular la ingesta calórica y de macronutrientes sin introducción manual de datos.
- Asistentes dietéticos en francés: integrado en una app móvil o web, puede estimar el contenido nutricional de comidas fotografiadas y generar recomendaciones a partir de la lista de alimentos detectados.
- Investigación en nutrición poblacional: permite procesar lotes de fotografías de comidas para estimar ingesta de forma automatizada, con un error medio publicado de 142 kcal sobre 160 platos no vistos.
- Control de calidad en comedores y restauración colectiva: el modelo puede auditar menús fotografiados y comparar la composición estimada con las fichas técnicas declaradas.
- Educación alimentaria: genera descripciones detalladas de platos con valores por 100 g, útiles para materiales didácticos o talleres de nutrición.
- Prototipado en Apple Silicon: al estar en formato MLX 4 bits, permite ejecutar inferencia local en equipos con chip Apple para demos y validación sin depender de la nube.
- Integración en pipelines de visión por computador: como componente de un sistema mayor que combine detección de platos, segmentación y estimación nutricional.

## Benchmarks y rendimiento

El autor publica resultados sobre 160 platos nunca vistos, comparando el modelo antes y después del ajuste:

| Metrica | Antes | Despues |
|---|---|---|
| Respuestas legibles | 156/160 | 152/160 |
| Error medio (kcal) | 203 | 142 |
| Error mediano (kcal) | 123 | 77 |
| Error medio (%) | 105,7 | 52,3 |
| Error medio (g) | 147 | 103 |

Desglose por fuente de datos:

| Fuente | Respuestas legibles (antes) | Error medio (kcal) | Error medio (%) |
|---|---|---|---|
| Todas | 156/160 | 203 → 142 | 105,7 → 52,3 |
| Nutrition5k | 116/120 | 196 → 123 | 106,5 → 51,5 |
| SNAPMe | 40/40 | 225 → 199 | 103,3 → 54,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 3,6 GB en cuantización 4 bits, por lo que el peso en memoria es del orden de esa cifra, pero el recuento de parámetros no está verificado.
- GPU recomendadas: no disponibles; el formato MLX está orientado a Apple Silicon (chips M1/M2/M3/M4 y superiores).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se documenta compatibilidad con GPU NVIDIA en este repositorio.
- Opciones de despliegue: mlx-vlm (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Askesis/gemma-4-e2b-askesis-repas-4bit | No disponible (base Gemma 4 E2B) | No disponible | Error medio 142 kcal en 160 platos | CC BY-SA 4.0 | Hugging Face (MLX 4 bits) |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible | Apache 2.0 (según model card) | Hugging Face |
| mlx-community/gemma-4-e2b-it-4bit | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a licencia y formato.

## Limitaciones y advertencias

- El ajuste está orientado al francés; el rendimiento en castellano u otros idiomas no está documentado.
- El error medio porcentual tras el ajuste es del 52,3 %, lo que implica estimaciones nutricionales con alta variabilidad; no es adecuado para uso clínico o dietético sin supervisión humana.
- Se pierden 4 respuestas legibles tras el ajuste (de 156/160 a 152/160), lo que indica una ligera regresión en robustez de formato.
- La licencia CC BY-SA 4.0 impone atribución y compartición bajo la misma licencia; el uso comercial es posible pero con obligaciones de copyleft.
- Los datos de entrenamiento provienen de Nutrition5k (CC BY 4.0) y SNAPMe (CC BY-SA 4.0), con modificaciones documentadas; cualquier redistribución debe respetar ambas licencias.
- El modelo está cuantizado a 4 bits, lo que puede degradar la precisión frente a la versión completa.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Askesis/gemma-4-e2b-askesis-repas-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Nutrition5k (repositorio): https://github.com/google-research-datasets/Nutrition5k
- SNAPMe (DOI): https://doi.org/10.15482/USDA.ADC/1528346
