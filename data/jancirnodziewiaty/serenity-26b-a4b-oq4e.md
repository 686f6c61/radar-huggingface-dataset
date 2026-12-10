# jancirnodziewiaty/Serenity-26B-A4B-oQ4e

## Resumen

Serenity-26B-A4B-oQ4e es una cuantización mixta de precisión del modelo Serenity-26B-A4B, publicada por el usuario jancirnodziewiaty mediante la herramienta oQ (oMLX v0.7.1rc1) de Jundot. El modelo base, desarrollado por ReadyArt, es un transformer de tipo mezcla de expertos (MoE) con 25.806 millones de parámetros totales, de los cuales aproximadamente 4.000 millones se activan por token (según la convención de nomenclatura A4B). Incluye un componente de visión de 0.570B de parámetros, lo que lo convierte en un modelo multimodal.

El interés de esta ficha reside en su formato de publicación: es un checkpoint cuantizado en MLX, diseñado específicamente para ejecutarse en hardware Apple Silicon (M1/M2/M3/M4), con un tamaño de repositorio de 15,8 GB y una media efectiva de 4,899 bits por peso. La cuantización mixta asigna 4 bits a la mayoría de los pesos (93,4%), pero preserva en 8 bits (3,15%) y BF16 (2,25%) las capas más sensibles, lo que busca minimizar la degradación de calidad respecto al modelo original.

La relevancia actual es doble: por un lado, permite ejecutar un modelo MoE de 26B con capacidades de visión en equipos de consumo con memoria unificada (a partir de 16 GB en el límite, recomendable 32 GB); por otro, es un ejemplo práctico de cuantización selectiva por capas, una técnica que está sustituyendo a las cuantizaciones uniformes en el ecosistema local. La licencia no está declarada en el repositorio, lo que limita su uso comercial sin verificación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión; familia gemma4 según tags |
| Parametros totales | 25.805.936.206 (25,806B) |
| Parametros activos | ~4B (según nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit (grupo 64), 5-bit, 6-bit, 8-bit y BF16; media efectiva 4,899 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantización oQ |
| Tamano del repositorio | 15,8 GB (14,718 GiB de pesos) |
| Componentes | Lenguaje: 25,236B (13,657 GiB); visión: 0,570B (1,061 GiB) |
| Modelo base | ReadyArt/Serenity-26B-A4B |
| Herramienta de cuantización | oQ / oMLX v0.7.1rc1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), etiquetado en los tags como perteneciente a la familia gemma4, con 25,806B de parámetros totales y una activación estimada de 4B por token. Incorpora una torre de visión de 0,570B de parámetros, lo que habilita entrada de imágenes además de texto. No se dispone de información sobre el número de expertos, la estrategia de enrutamiento ni la dimensión oculta en la información proporcionada.

Respecto al entrenamiento, la model card del checkpoint cuantizado no documenta datos de preentrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovación técnica del modelo base. La única información técnica disponible corresponde al proceso de cuantización: oQ aplica precisión mixta por tensor, manteniendo en BF16 el 2,25% de los pesos (0,581B) y en 8 bits el 3,15% (0,814B), presumiblemente capas de atención, embeddings o normalizaciones sensibles, mientras que el 93,4% restante (24,103B) se almacena en 4 bits con grupo de 64. Esta distribución busca preservar la calidad en los componentes críticos a costa de un ligero aumento del tamaño frente a una cuantización uniforme de 4 bits.

## Capacidades

- Generación de texto y razonamiento general en español e inglés (idiomas no confirmados en la model card).
- Procesamiento de imágenes: la torre de visión de 0,570B permite tareas de descripción de imágenes, VQA y extracción de información visual.
- Generación de código y matemáticas: capacidad esperable por el tamaño del modelo base, aunque no verificada con benchmarks.
- Soporte de tool calling y function calling: no disponible en la información.
- Razonamiento multi-paso y uso como agente: no disponible en la información.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información.
- Ejecución local en Apple Silicon mediante MLX, con soporte nativo de memoria unificada.

## Casos de uso

- Asistente local multimodal en macOS: el modelo puede procesar capturas de pantalla, PDFs escaneados o fotos junto a instrucciones de texto, aprovechando la torre de visión y la inferencia MLX en un Mac con 32 GB de memoria unificada.
- Análisis de documentos con imágenes: extracción de datos de facturas, gráficos o tablas en imágenes para pipelines internos, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generación de código en el editor: integración con extensiones locales tipo Continue o similar para autocompletado y refactorización, con latencia aceptable gracias a la activación de solo ~4B de parámetros por token.
- Prototipado de agentes con herramientas: si el modelo base soporta function calling (no confirmado), podría orquestar llamadas a APIs en flujos de automatización; conviene validarlo antes de producción.
- Investigación en cuantización: el checkpoint sirve como caso de estudio de oQ y precisión mixta, permitiendo comparar la perplejidad y la calidad de salida frente al modelo base ReadyArt/Serenity-26B-A4B.
- Chat de atención al cliente en local: despliegue en una estación de trabajo Apple para conversaciones multi-turno con contexto moderado, útil en demos y entornos de desarrollo sin infraestructura GPU.
- Educación y experimentación: ejecución de un MoE de 26B en hardware de consumo para prácticas de ajuste fino ligero (LoRA) o evaluación de capacidades multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta la distribución de bits y el tamaño de almacenamiento, sin métricas de calidad (MMLU, HumanEval, GSM8K, MMMU u otras) ni comparación con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 14,718 GiB de pesos; se recomienda un mínimo de 18-20 GB libres para inferencia con caché KV moderada. Con contexto largo, prever 24-32 GB.
- Hardware objetivo: Apple Silicon exclusivamente (MLX). Un Mac con 32 GB de memoria unificada (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) es el entorno recomendado; 16 GB es ajustado y puede requerir contextos cortos.
- GPU NVIDIA/AMD: no soportadas directamente por este checkpoint al estar en formato MLX; sería necesario reconvertir o usar el modelo base en otro formato.
- Despliegue: MLX (mlx-lm), oMLX y herramientas compatibles con MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles. La activación de ~4B parámetros por token debería ofrecer un throughput notablemente superior a un modelo denso de 26B en el mismo hardware, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Serenity-26B-A4B-oQ4e | 25,8B | ~4B | no disponible | MLX safetensors 4,9 bits | no disponible | Hugging Face (16 descargas) |
| ReadyArt/Serenity-26B-A4B | 25,8B | ~4B | no disponible | safetensors BF16 | no disponible | Hugging Face (modelo base) |
| Gemma 3 27B (referencia de familia) | 27B | denso | 128K (según documentación pública de Google) | safetensors, GGUF | Gemma Terms | Amplia |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | safetensors, GGUF | Apache 2.0 | Amplia |

La comparación con Gemma 3 27B y Mixtral 8x7B es orientativa por categoría y familia; no se dispone de métricas de rendimiento del modelo Serenity que permitan una comparación cuantitativa. El modelo base sin cuantizar es la referencia directa para evaluar la pérdida de calidad introducida por oQ.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar el modelo base antes de desplegarlo en producción.
- Idiomas no documentados: no hay confirmación oficial de soporte de español ni de otros idiomas; el rendimiento multilingüe es incierto.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificarlo empíricamente.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización a 4 bits puede incrementar ligeramente los errores en tareas de razonamiento y matemáticas.
- Degradación por cuantización: aunque la precisión mixta mitiga el impacto, no hay evaluación publicada de la pérdida de calidad frente al BF16.
- Compatibilidad restringida: formato MLX limita su uso a Apple Silicon; no es desplegable en infraestructura NVIDIA sin conversión.
- Repositorio de bajo uso (16 descargas, 1 like): poca validación comunitaria y riesgo de errores no detectados; la model card indica una recuantización reciente (2026-10-20), por lo que conviene descargar la versión actual.
- Sin pipeline declarado: la integración automática en Hugging Face puede requerir configuración manual de la tarea.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Serenity-26B-A4B-oQ4e
- Modelo base: https://huggingface.co/ReadyArt/Serenity-26B-A4B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
