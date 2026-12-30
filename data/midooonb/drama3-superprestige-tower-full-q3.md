# midooonb/drama3-superprestige-tower-full-q3

## Resumen

Drama3 SuperPrestige Tower Full Q3 es un modelo de texto a voz (text-to-speech) en formato GGUF, derivado de Fish Audio Drama 3 y publicado por el usuario midooonb en Hugging Face. Sobre la base de Drama 3 se ha fusionado (merged) un LoRA denominado Audio Tower, entrenado con 2.816 clips (aproximadamente 5,21 horas) de interpretación narrativa de SupeR PrestigE, en modo teacher-forced y con el backbone congelado durante el entrenamiento de la torre.

El resultado es un checkpoint cuantizado en Q3, orientado exclusivamente al árabe (ar), empaquetado en un único fichero GGUF de 20.325.204.480 bytes (unos 20,3 GB). El repositorio no incluye el Semantic Head LoRA, que existe por separado fuera de este fichero, por lo que el artefacto no es autocontenido respecto al entrenamiento completo.

Su relevancia es acotada: se trata de un repositorio de almacenamiento personal con 0 descargas y 0 likes en el momento de la consulta, publicado el 30 de diciembre de 2026, sin datos de benchmarks ni de arquitectura detallada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Fish Audio Drama 3; incluye un módulo Audio Tower con LoRA fusionado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3 (única variante publicada en este repositorio) |
| Idiomas soportados | árabe (ar) |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Fish Audio Drama 3, más allá de identificar el pipeline como text-to-speech y señalar la existencia de un componente llamado Audio Tower. Sobre ese componente se ha aplicado un LoRA de rango 8 con fuerza 1.0, entrenado con 2.816 clips que suman aproximadamente 5,21 horas de audio de narración con el estilo de SupeR PrestigE. El entrenamiento se realizó en modo teacher-forced y con el backbone congelado, es decir, únicamente se adaptaron los pesos de la torre de audio.

El LoRA de la torre está fusionado dentro del fichero GGUF publicado. No así el Semantic Head LoRA, que el autor indica que existe fuera de este fichero y no se incluye. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Síntesis de voz (text-to-speech) en árabe.
- Interpretación narrativa con el estilo aprendido del corpus SupeR PrestigE (2.816 clips, ~5,21 horas).
- Adaptación específica de la torre de audio mediante LoRA de rango 8 fusionado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al árabe según la etiqueta de idioma del repositorio.
- Capacidades de visión o audio de entrada: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Narración de audiolibros en árabe: el modelo está ajustado con clips de narración interpretativa, por lo que resulta adecuado para locución de capítulos con entonación expresiva, siempre que se valide la calidad del LoRA fusionado.
- Doblaje de contenido de ficción o drama: el corpus de entrenamiento proviene de interpretación narrativa, lo que encaja con diálogos y narración de escenas.
- Locución de piezas cortas de audio para producción: el repositorio se declara como copia de almacenamiento para descargar el modelo cuando sea necesario en sesiones de producción.
- Prototipado de interfaces de voz en árabe: al estar en GGUF se puede cargar en runtimes compatibles para pruebas de integración de TTS sin depender de servicios externos.
- Generación de material de accesibilidad en árabe: conversión de texto a voz para contenidos educativos o informativos destinados a personas con discapacidad visual.
- Experimentación en investigación sobre adaptación LoRA de torres de audio: el checkpoint permite estudiar el efecto de un LoRA de rango 8 fusionado sobre un modelo TTS base, aunque sin el Semantic Head LoRA incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del fichero GGUF: 20.325.204.480 bytes (unos 20,3 GB), por lo que se requiere al menos esa cantidad de memoria o VRAM para cargarlo en memoria.
- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del fichero, la carga completa exige~20 GB o más.
- GPU recomendadas: no disponible. Por tamaño, encaja en GPU de 24 GB o superiores (por ejemplo RTX 4090, A100, H100) si la carga completa es necesaria; en consumer GPU de 8-16 GB no cabría sin opciones adicionales.
- Opciones de despliegue: al ser GGUF, es compatible con runtimes de inferencia que soporten dicho formato (por ejemplo llama.cpp), aunque no se documenta compatibilidad específica con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Drama3 SuperPrestige Tower Full Q3 (este) | TTS GGUF Q3, ~20,3 GB | Árabe | no disponible | sin benchmarks | other | Hugging Face, 0 descargas |
| Fish Audio Drama 3 (base) | TTS | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Alternativas TTS en árabe | no disponible | árabe | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes y fecha de creación muy reciente (30 de diciembre de 2026): no existe validación de la comunidad ni evidencia de calidad más allá de la model card.
- El Semantic Head LoRA no está incluido en este fichero, por lo que el modelo puede no reproducir el comportamiento completo del entrenamiento declarado.
- Idiomas soportados limitados al árabe; no se documenta soporte multilingüe.
- Licencia "other": no se especifican términos de uso comercial ni restricciones concretas, por lo que es necesario consultar al autor antes de usarlo en producción.
- Cuantización Q3: puede degradar la calidad de síntesis respecto a precisión completa; no hay métricas que cuantifiquen la pérdida.
- No hay datos de arquitectura, contexto ni número de parámetros, lo que dificulta estimar costes de despliegue y límites de longitud de texto.
- No se documentan sesgos, riesgos de alucinación ni comportamiento en dominios fuera del estilo narrativo entrenado.
- Riesgo de sobreajuste al corpus de 2.816 clips (~5,21 horas) con un único estilo narrativo.

## Enlaces

- Hugging Face: https://huggingface.co/midooonb/drama3-superprestige-tower-full-q3
- Fichero GGUF: `drama3_superprestige_tower_full_q3.gguf` (20.325.204.480 bytes; MD5 `eaba5378e778fd7bbd88b0a3b6e6c4c1`; SHA-256 `e0de0a307c63a1a1b324e7520c297293c4f2f74ca77c8c42fb75a339aad40806`)
- Fish Audio Drama 3: no disponible (sin enlace en la información proporcionada)
- Paper, blog, repositorio y demo: no disponible
