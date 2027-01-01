# arraypress/stems-fission

## Resumen

Stems Fission es un conjunto de modelos de separación de fuentes musicales (music source separation) desarrollado originalmente por Meta (facebook/stem-fission) y convertido por arraypress para Apple silicon en dos formatos: Core AI (`.aimodel`, macOS 27) y pesos MLX (`.safetensors`). El modelo toma una mezcla musical y la descompone en cuatro stems —vocales, batería, bajo y "other"—, y en su variante dereverb separa vocales aisladas de su reverberación. Se distribuye en dos tamaños (Small y Large) más la variante de dereverberación.

La relevancia de esta conversión radica en que permite ejecutar la separación de fuentes de forma nativa en macOS sobre Apple silicon, sin Python ni PyTorch, mediante el paquete Swift `swift-stem-fission`, y también a través de MLX. El repositorio ocupa 14,5 GB e incluye los pesos en float16 y float32 para Core AI y en float16 para MLX.

El modelo original está publicado bajo licencia MIT, con los encoders de audio derivados de PupuM2D (también MIT), lo que facilita su integración en productos comerciales. La conversión no reentrena ni poda los modelos: solo transforma los checkpoints de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo opera sobre espectrogramas y máscaras (los encoders de audio derivan de PupuM2D). El model card indica que cada modelo "guarda todo lo que hay entre los espectrogramas de un fragmento y sus máscaras" |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (procesa audio por fragmentos; se mencionan fragmentos de 8 segundos y clips de 14 segundos a 48 kHz en las pruebas) |
| Tipos de cuantizacion | float16 (Core AI y MLX); float32 (Core AI, con pesos almacenados en 16 bits y cálculo en 32) |
| Idiomas soportados | No disponible (tarea de audio, no de texto) |
| Licencia | MIT (los encoders derivan de PupuM2D, también MIT) |
| Formato de pesos | `.safetensors` (MLX) y `.aimodel` (Core AI, macOS 27); los originales de Meta eran `.pt` de PyTorch |

Variantes y tamaños:

| Carpeta | Nombre en Meta | Produce | Tamano |
|---|---|---|---|
| `stems-fission-small-float16` / `-float32` | `v1-Small` | vocales, batería, bajo, other | 892 MB cada una |
| `stems-fission-large-float16` / `-float32` | `v1-Large` | vocales, batería, bajo, other | 2,2 GB cada una |
| `stems-fission-dereverb-float16` / `-float32` | `dereverb-v1-Large` | vocales y reverb, a partir de una vocal aislada | 1,9 GB cada una |
| `stems-fission-small` (MLX) | `v1-Small` | vocales, batería, bajo, other | 887 MB |
| `stems-fission-large` (MLX) | `v1-Large` | vocales, batería, bajo, other | 2,1 GB |
| `stems-fission-dereverb` (MLX) | `dereverb-v1-Large` | vocales y reverb, a partir de una vocal aislada | 1,8 GB |

## Arquitectura y entrenamiento

El model card no describe en detalle la arquitectura interna del modelo. Indica que la conversión a Core AI generada por `Tools/export_coreai.py` de `swift-stem-fission` contiene "todo lo que hay entre los espectrogramas de un fragmento y sus máscaras", mientras que las transformadas de Fourier, el espectrograma mel, las pasadas y las uniones se implementan en el paquete Swift. Esto sugiere un modelo basado en máscaras sobre representaciones espectrales, alimentado por encoders de audio derivados de PupuM2D (MIT). El paper citado, "Stem Fission: Source Separation Using Pre-learned Embeddings" (arXiv:2612.27694), describe el enfoque de separación mediante embeddings preaprendidos, pero no se dispone de los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

La conversión de arraypress no reentrena ni poda: transforma los checkpoints de Meta de PyTorch `.pt` a `.safetensors` (MLX) reduciendo float32 a float16 y ordenando los kernels de convolución en el formato channels-last de MLX, o bien los exporta a `.aimodel` para Core AI. Cada archivo de MLX conserva los nombres de tensor originales de Meta y metadatos con el checkpoint de origen y su sha256.

## Capacidades

- Separación de una mezcla musical en cuatro stems: vocales, batería, bajo y "other".
- Dereverberación: la variante `dereverb` separa vocales aisladas de su reverberación, produciendo vocals y reverb.
- Procesamiento por fragmentos (se mencionan fragmentos de 8 segundos y clips de 14 segundos a 48 kHz en las pruebas de fidelidad).
- Ejecución nativa en Apple silicon mediante Core AI (macOS 27) o mediante MLX, sin Python.
- Integración desde Swift a través del paquete `swift-stem-fission` (MIT), con productos `StemFission` (Core AI) y `StemFissionMLX` (MLX).
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- Edición musical y karaoke: separar vocales y pista instrumental de una canción para producir versiones karaoke o pistas de acompañamiento, usando la variante small o large según la calidad requerida.
- Remezcla y producción en estudios: extraer stems individuales (batería, bajo, vocales, other) para remezclar o reequilibrar una mezcla, ejecutando el modelo localmente en un Mac con Core AI o MLX sin subir el audio a la nube.
- Limpieza de grabaciones vocales: aplicar la variante dereverb para eliminar la reverberación de una vocal aislada antes de masterizar o de aplicarle efectos.
- Herramientas de audio para macOS: integrar la separación en una app nativa (Swift) mediante `swift-stem-fission`, aprovechando la exportación `.aimodel` de Core AI para inferencia en Apple silicon.
- Procesamiento por lotes en pipelines de audio: ejecutar las variantes MLX desde un entorno local con Apple silicon para separar grandes catálogos de canciones sin dependencia de PyTorch.
- Investigación en MIR (Music Information Retrieval): usar los stems separados como entrada para tareas de transcripción, análisis tonal o detección de estructura musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de separación (SDR, SIR, SAR) en la información disponible. El model card sí publica mediciones de fidelidad de la conversión frente al modelo PyTorch de Meta en float32, en decibelios por debajo del stem (mayor es mejor):

| Prueba | Core AI, float16 | Core AI, float32 | MLX |
|---|---|---|---|
| small, fragmento de 8 s: drums, bass, other, vocals | 65,5 / 61,2 / 63,1 / 65,2 dB | 70,7 / 65,6 / 67,2 / 68,9 dB | 63,3 / 56,0 / 58,9 / 60,1 dB |
| large, un fragmento, vocals, una pasada | 59,8 dB | 68,3 dB | 58,8 dB |
| large, el mismo tras tres pasadas | 62,2 dB | 67,8 dB | 61,1 dB |
| dereverb, un fragmento | 75,5 dB | 79,4 dB | 72,1 dB |
| small, vocals, clip de 14 s a 48 kHz | 67,7 dB | 70,9 dB | 63,3 dB |
| dereverb, el mismo clip | 74,3 dB | 79,4 dB | 72,7 dB |

Según el autor, en ocho canciones de prueba las variantes float16 y float32 obtuvieron la misma puntuación, por lo que recomienda empezar por float16. Las pruebas de fidelidad se ejecutaron con `swift-stem-fission` en un M3 Max.

## Requisitos de hardware

- Memoria pico en Core AI (16 bits / 32 bits): small 3,3 / 5,9 GB; large 7,0 / 13,2 GB; dereverb 5,0 / 9,0 GB.
- Memoria pico con pesos MLX: small 3,8 GB; large 7,4 GB; dereverb 6,8 GB.
- Tamaño en disco de cada carpeta: entre 887 MB (small MLX) y 2,2 GB (large Core AI float16/float32); el repositorio completo ocupa 14,5 GB.
- Hardware objetivo: Apple silicon (Core AI requiere macOS 27; MLX funciona en Apple silicon). Las referencias de rendimiento del model card se midieron en un M3 Max.
- Despliegue: Core AI vía `StemFission` en Swift; MLX vía `StemFissionMLX`; descarga con `hf download` (ver enlaces). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta tarea de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos de separación de fuentes musicales ni con variantes alternativas de ejecución en Apple silicon. El único punto de comparación documentado es frente al propio `facebook/stem-fission` original en PyTorch, respecto al cual la conversión presenta las diferencias de fidelidad mostradas en la tabla de benchmarks.

## Limitaciones y advertencias

- Los detalles de arquitectura, número de parámetros y datos de entrenamiento no están disponibles en la información proporcionada.
- La calidad de separación (SDR/SIR/SAR) sobre material real no está documentada; las cifras publicadas miden fidelidad frente al modelo original, no calidad absoluta.
- La variante dereverb asume una vocal aislada como entrada; no está pensada para mezclas completas.
- El procesamiento es por fragmentos (se citan fragmentos de 8 segundos y clips de 14 segundos a 48 kHz), lo que puede introducir efectos de borde si no se gestionan las uniones; las uniones se implementan en el paquete Swift.
- Core AI requiere macOS 27 y Apple silicon; MLX también está limitado a Apple silicon.
- Los tamaños large y dereverb (hasta 7,4 GB de pico con MLX y 13,2 GB con Core AI float32) pueden no caber cómodamente en equipos con poca memoria unificada.
- No se documentan sesgos específicos ni riesgos de alucinación con evidencia, pero al ser una conversión cuantizada a float16 la precisión puede variar según el material.
- La licencia MIT de Meta y de PupuM2D permite uso comercial; no obstante, el model card no detalla restricciones adicionales sobre los datos de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arraypress/stems-fission
- Modelo original de Meta: https://huggingface.co/facebook/stem-fission
- Paper (arXiv:2612.27694): https://arxiv.org/abs/2612.27694
- Código de Meta: https://github.com/facebookresearch/stem-fission
- Paquete Swift de arraypress: https://github.com/arraypress/swift-stem-fission
- Proyecto PupuM2D (encoders de audio): https://github.com/sizigi/PupuM2D
