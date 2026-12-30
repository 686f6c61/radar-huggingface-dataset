# alxbdn/ezvoice

## Resumen

EzVoice es un ajuste fino del modelo de traducción `tencent/Hy-MT3-1.8B` (Apache-2.0) publicado por alxbdn, orientado a traducción multilingüe local y sin conexión para la aplicación EzVoice. Parte de los pesos base de 1.791.080.448 parámetros (aproximadamente 1,8B) y los redistribuye en formato GGUF cuantizado a 4 bits (`Q4_K_M`, alrededor de 1,13 GB), pensado para inferencia en CPU.

El ajuste cubre siete idiomas (francés, inglés, alemán, español, italiano, portugués y neerlandés) e incide en registro conversacional: pares paralelos de Tatoeba, modismos franceses con sus traducciones y pasajes literarios y de Wikipedia. El modelo está pensado como motor de traducción offline dentro de EzVoice, un proyecto del mismo autor.

Su relevancia práctica es acotada pero clara: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, es una publicación muy reciente (creada y actualizada el 30 de diciembre de 2026) y su interés principal reside en que demuestra un pipeline reproducible de ajuste LoRA más cuantización Q4_K_M con matriz de importancia sobre un modelo base de traducción de 1,8B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base transformer de traducción `tencent/Hy-MT3-1.8B`) |
| Parámetros totales | 1.791.080.448 (aproximadamente 1,8B) |
| Parámetros activos | No disponible (no es un modelo MoE según los metadatos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF `Q4_K_M` con matriz de importancia (imatrix); dimensiones unitarias finales recortadas para compatibilidad con `xn` |
| Idiomas soportados | Francés, inglés, alemán, español, italiano, portugués, neerlandés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización a 4 bits); tamaño del repositorio 1,1 GB |
| Tarea (pipeline) | `translation` |
| Modelo base | `tencent/Hy-MT3-1.8B` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de rango 64 sobre el modelo de traducción `tencent/Hy-MT3-1.8B`, con los adaptadores fusionados directamente en los pesos base. La arquitectura subyacente no se detalla en la información disponible más allá de que se trata del modelo base de traducción de Tencent, aquí presentado únicamente como pesos GGUF cuantizados.

El entrenamiento combina tres fuentes: pares paralelos conversacionales de Tatoeba (CC-BY 2.0 FR); 2.950 modismos y expresiones cotidianas del francés con traducciones hacia los seis idiomas objetivo (y pares inversos), además de ejemplos de género gramatical y numerales, generados a partir de entradas del Wiktionary francés (CC BY-SA 4.0) con `Gemma 4 26B-A4B` (Apache-2.0); y pasajes literarios multirronda del francés (Project Gutenberg, dominio público) y de Wikipedia (CC BY-SA 4.0) traducidos con `tencent/Hy-MT3-7B` (Apache-2.0). La cuantización a `Q4_K_M` reutiliza la matriz de importancia de `mradermacher/Hy-MT3-1.8B-i1-GGUF`.

## Capacidades

- Traducción entre francés, inglés, alemán, español, italiano, portugués y neerlandés.
- Traducción orientada a registro conversacional, gracias a los pares de Tatoeba.
- Traducción de expresiones idiomáticas y modismos franceses, con 2.950 entradas específicas en el conjunto de entrenamiento.
- Manejo reforzado de género gramatical, números y fechas.
- Traducción de pasajes narrativos y enciclopédicos más largos (literatura y Wikipedia).
- Resistencia a intentos de inyección de prompt verificada en las pruebas del autor (88/90 en los checks agregados).
- Etiquetado como `endpoints_compatible` en el Hub, lo que indica compatibilidad con endpoints de inferencia.
- No se documentan tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción offline integrada en EzVoice: el propósito declarado del repositorio es servir como peso local de traducción para EzVoice, de modo que la aplicación funcione sin conexión con un GGUF de 1,13 GB en CPU.
- Traducción de interfaces de usuario y textos de producto en siete idiomas europeos: al estar cuantizado a 4 bits, puede incrustarse en escritorio o móvil; su entrenamiento orientado a Tatoeba favorece cadenas cortas y diálogo.
- Subtitulado y localización de conversaciones: el modelo traduce entre siete idiomas con un pipeline `translation`, adecuado para traducir diálogos breves en aplicaciones de voz o chat.
- Normalización de género gramatical y números en localización: los ejemplos específicos añadidos al entrenamiento lo hacen útil para formateo de nombres, cifras y fechas al traducir hacia idiomas con género gramatical marcado.
- Preprocesado multilingüe en investigación: como modelo de 1,8B cuantizado, sirve para traducir corpus de evaluación o datasets de forma local y reproducible sin depender de API.
- Traducción de modismos y lenguaje coloquial francés: el ajuste mejora explícitamente el `wmt22-comet-da` de 80,1 a 83,5 en 40 modismos franceses no vistos y de 73,6 a 80,6 en 30 trampas coloquiales frente a DeepL, por lo que encaja en tareas de traducción de contenido informal.

## Benchmarks y rendimiento

Métricas del autor con COMET `wmt22-comet-da` y comprobaciones adicionales:

| Benchmark | Base `Hy-MT3-1.8B` Q4_K_M | Este modelo |
|---|---:|---:|
| FLORES-200 (8 pares de idiomas) | 86,5 | 86,2 |
| 40 modismos franceses no vistos (`en`/`de`/`es`) | 80,1 | 83,5 (+3,4) |
| 30 trampas de francés hablado y modismos frente a DeepL (`en`/`de`/`es`) | 73,6 | 80,6 (+7,0) |
| Comprobaciones de género, números, fechas e inyección de prompt | 86/90 | 88/90 |

No se han publicado otros resultados (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son benchmarks aplicables a un modelo de traducción.

## Requisitos de hardware

- VRAM o memoria para inferencia: aproximadamente 1,13 GB de pesos en `Q4_K_M`; en CPU la huella sería del orden de 1,5-2 GB contando el runtime y el contexto (estimación a partir del tamaño del archivo, no publicada por el autor).
- GPU recomendadas: no disponible; el autor lo publica explícitamente "for CPU inference".
- Cabida en GPU de consumo: sí, cualquier GPU con una fracción de su VRAM libre (una RTX 4090 o incluso una integrada cumplirían esa parte), aunque el diseño apunta a CPU.
- Opciones de despliegue: llama.cpp y entornos basados en GGUF (Ollama, Llamafile, servidores compatibles con `endpoints_compatible`). No se documenta soporte específico de vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| EzVoice (`alxbdn/ezvoice`) | 1,8B | No disponible | Apache-2.0 | GGUF Q4_K_M | Hub, 0 descargas |
| `tencent/Hy-MT3-1.8B` (base) | 1,8B | No disponible | Apache-2.0 | No disponible en la información | Hub |
| `mradermacher/Hy-MT3-1.8B-i1-GGUF` | 1,8B | No disponible | Apache-2.0 | GGUF (imatrix) | Hub |
| `tencent/Hy-MT3-7B` | 7B | No disponible | Apache-2.0 | No disponible en la información | Hub |

Las cuatro entradas comparten linaje o licencia. EzVoice se diferencia del base por el ajuste LoRA orientado a conversación y modismos y por su empaquetado específico para EzVoice; a cambio, empeora ligeramente en FLORES-200 (86,2 frente a 86,5).

## Limitaciones y advertencias

- Es un modelo de traducción, no un modelo de propósito general: no debe esperarse razonamiento, generación de código ni seguimiento de instrucciones complejas.
- Riesgo de alucinación y de deriva en textos largos: el ajuste se apoya en pares cortos y pasajes breves; la longitud de contexto no está documentada y no se garantiza coherencia en documentos extensos.
- Cobertura limitada a siete idiomas; no consta el comportamiento con idiomas fuera de esa lista, ni el par español-catalán o variedades regionales.
- La mitad del entrenamiento se genera de forma sintética con `Hy-MT3-7B` y `Gemma 4 26B-A4B`, por lo que pueden heredarse sus sesgos y errores de traducción.
- La evaluación se limita a COMET y a 40 y 30 ejemplos puestos de modismos y trampas: son conjuntos pequeños y definidos por el propio autor, con posible sesgo de diseño. No hay evaluación humana publicada.
- Licencia Apache-2.0 en los pesos, pero las fuentes de datos incluyen CC-BY 2.0 FR, CC BY-SA 4.0 (Wiktionary, Wikipedia) y libros de Project Gutenberg; conviene revisar las obligaciones de atribución del material derivado si se redistribuye el modelo.
- Publicación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de soporte activo.
- El recorte de dimensiones unitarias finales para compatibilidad con `xn` puede provocar diferencias frente a otros runtimes GGUF no verificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alxbdn/ezvoice
- Proyecto EzVoice: https://github.com/alxbdn/EzVoice
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Cuantización con imatrix de referencia: https://huggingface.co/mradermacher/Hy-MT3-1.8B-i1-GGUF
