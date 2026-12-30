# babybino/stem-fission-coreml

## Resumen

Stem fission coreml es una conversión no oficial a Core ML de Stem Fission, el modelo de separación de fuentes musicales desarrollado por Meta. El repositorio, publicado por el usuario babybino, empaqueta los pesos originales en formato `.mlmodelc` de precisión de 16 bits para su ejecución directa en la GPU de Apple Silicon sin depender de Python. El modelo divide una canción en cuatro pistas o stems: voces, batería, bajo y resto.

La relevancia es práctica: la inferencia de separación de fuentes normalmente requiere entornos Python con PyTorch y una GPU dedicada, mientras que esta conversión permite integrar el modelo en aplicaciones nativas de macOS (15 o superior) mediante `MLModel(contentsOf:)`. El autor lo creó para Vacant, un instrumento de sampler y loops para macOS. El repositorio ofrece dos variantes: `small/` (0,9 GB, una única red que genera los cuatro stems a la vez) y `large/` (2,1 GB, un encoder más una red por stem).

Conviene señalar que el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y que las pruebas de equivalencia se limitaron a dos canciones de 16 segundos, por lo que no constituyen un benchmark formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de separación de fuentes por enmascaramiento espectral (basada en facebook/stem-fission); en `small/` una red única, en `large/` un encoder más redes por stem |
| Parametros totales | No disponible (tamaño en disco: 0,9 GB para `small/`, 2,1 GB para `large/`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de audio de 8 s estéreo a 44,1 kHz (352.800 muestras por canal) |
| Tipos de cuantizacion | Pesos en float de 16 bits (FP16), compilados a `.mlmodelc` |
| Idiomas soportados | No disponible (el modelo opera sobre audio musical, no sobre texto) |
| Licencia | MIT (con `LICENSE` de Meta y `LICENSE_PupuM2D` para el encoder) |
| Formato de pesos | `.mlmodelc` (Core ML compilado) |

## Arquitectura y entrenamiento

El modelo base, facebook/stem-fission, es un sistema de separación de fuentes musicales que produce máscaras complejas en el dominio de la frecuencia para aislar voces, batería, bajo y "resto". Esta conversión no ha sido entrenada de nuevo: es un fine-tune/convert de los pesos publicados por Meta, tomando las variantes `v1-Small` y `v1-Large`. El encoder de la variante grande procede, según la model card, de PupuM2D (spellbrush/PupuM2D), con su propia licencia.

El repo contiene únicamente las redes; el preprocesado y postprocesado de audio queda a cargo del integrador. Las especificaciones de señal que documenta el autor son concretas: espectro con FFT de 2048 puntos, hop de 441, ventana Hann periódica y reflejo de los extremos del fragmento; mel calculado como media de los dos canales a 24 kHz, FFT de 1024 puntos, hop de 240, 128 bandas, logaritmo natural, resta de -4,089995 y división por 2,0242276. La variante `large/` incluye además un fichero `passes.f32` (floats de 32 bits little-endian, 3 stems x 3 pases x 512 valores) que codifica los pases del proceso iterativo; el autor ejecutó un solo pase y no evaluó los pases adicionales.

No hay información disponible sobre el número de tokens, la composición del dataset de entrenamiento ni el uso de RLHF/DPO del modelo original en la documentación proporcionada.

## Capacidades

- Separación de fuentes musicales en cuatro stems: voces, batería, bajo y resto.
- En la variante `large/`, los stems voces, batería y bajo se generan con redes dedicadas; el "resto" se obtiene como la mezcla menos los tres stems.
- Procesamiento en estéreo a 44,1 kHz con fragmentos de 8 segundos.
- Salida de máscaras complejas (parte real e imaginaria, por stem y por canal) que el usuario aplica al espectro para reconstruir las señales.
- Ejecución en GPU (o CPU) de Apple Silicon mediante Core ML, sin Python.
- No soporta tool calling, razonamiento agéntico, generación de texto ni capacidades multilingües: es exclusivamente un modelo de audio a audio.

## Casos de uso

- Instrumentos de loops y samplers en macOS: la variante `small/` genera los cuatro stems en una sola pasada, lo que permite dividir un loop en pistas editables dentro de una app nativa (así lo usa Vacant, el proyecto del autor).
- Eliminación de voz o extracción de instrumental: aplicar la máscara del stem de voces o restarla de la mezcla permite obtener karaokes o bases para práctica musical sin salir de la app.
- Producción musical y remezcla: separar bajo y batería facilita procesar cada elemento por separado (compresión, ecualización, sustitución) con un flujo offline en una estación Apple Silicon.
- Transcripción asistida: aislar la pista vocal mejora la entrada a sistemas de reconocimiento de voz o de transcripción de letras y alineamiento temporal.
- Análisis de audio para DJ y bibliotecas musicales: extraer percusión y bajo permite calcular características rítmicas, BPM o detección de secciones sobre componentes más limpias.
- Prototipado de aplicaciones nativas: un desarrollador puede integrar `.mlmodelc` en un proyecto Swift sin levantar un servidor Python, con latencia o video/memoria gestionada por Core ML en el dispositivo.
- Investigación sobre separación de fuentes en hardware de consumo: el repo sirve para reproducir la inferencia de Stem Fission en un Mac sin GPU dedicada, aunque el autor advierte que sus pruebas no sustituyen al paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta únicamente una comprobación de conversión sobre dos canciones de 16 segundos, comparando su código con la implementación de Meta en calidad `medium`:

| Medida | Resultado | Alcance |
|---|---|---|
| Diferencia de SDR por stem | Dentro de 0,1 dB respecto a la implementación de Meta | 2 canciones, 16 s cada una |
| Concordancia de salida | Coincidencia de 44 dB o mejor | 2 canciones, 16 s cada una |
| Latencia (M1 Pro, 32 GB) | 15-19 s para 16 s de audio con `small/` | 1 máquina, CPU y GPU |
| Latencia (M1 Pro, 32 GB) | Aproximadamente 2 minutos para 16 s de audio con `large/`, 1 pase | 1 máquina, CPU y GPU |

El propio autor recuerda que dos canciones son una comprobación de la conversión y no un benchmark; para evaluaciones reales remite al paper (arXiv:2612.27694).

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el tamaño de los modelos es de 0,9 GB (`small/`) y 2,1 GB (`large/`), más el overhead de las activaciones de las máscaras de forma 1x16x801x1025.
- GPU recomendadas: el modelo está empaquetado para Apple Silicon con macOS 15 o superior. No está probado en GPU NVIDIA ni CUDA.
- Cabe en hardware de consumo Apple: el único sistema probado es un Mac con M1 Pro de 32 GB, tanto en CPU como en GPU. No hay pruebas documentadas en Macs con menos memoria.
- Opciones de despliegue: Core ML mediante `MLModel(contentsOf:)` en apps Swift de macOS; no hay soporte de llama.cpp, Ollama, vLLM ni TGI (no aplica a este formato).
- Latencia y throughput: 15-19 s para 16 s de audio con `small/` y alrededor de 2 min con `large/` en un M1 Pro, es decir, entre 0,85 y 1,2 veces el tiempo real en `small/` y unas 7,5 veces el tiempo real en `large/` con un pase. No hay cifras de más dispositivos.
- Requisito de integración: el repo no incluye el pipeline de STFT, mel, máscaras ni solapamiento de fragmentos; el usuario debe implementarlo (el código de Meta en github.com/facebookresearch/stem-fission documenta cada paso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| facebook/stem-fission (original) | No disponible | Fragmentos de audio; inferencia en PyTorch | Pesos originales (framework Python) | MIT | Implementación de referencia; requiere entorno Python |
| babybino/stem-fission-coreml (`small/`) | No disponible (0,9 GB) | 8 s estéreo a 44,1 kHz | `.mlmodelc` FP16 | MIT | Conversión para Apple Silicon; 4 stems en una red |
| babybino/stem-fission-coreml (`large/`) | No disponible (2,1 GB) | 8 s estéreo a 44,1 kHz | `.mlmodelc` FP16 | MIT | Conversión para Apple Silicon; encoder + 3 redes de stem y proceso multipase |
| spellbrush/PupuM2D | No disponible | No disponible | No disponible | Licencia propia (`LICENSE_PupuM2D`) | Origen del encoder de la variante grande |

No hay información proporcionada sobre otros modelos de separación de fuentes comparables (por ejemplo, Demucs u Open-Unmix), por lo que la comparativa se limita a las variantes del propio repositorio y su base.

## Limitaciones y advertencias

- Conversión no oficial: no existe relación con Meta, y el autor solo ha verificado la equivalencia en dos canciones de 16 segundos.
- Validación mínima: los CSV/SDR del repo no sustituyen a los benchmarks del paper; el rendimiento real en catálogos amplios no está demostrado en la documentación.
- Un solo equipo probado (M1 Pro de 32 GB); el comportamiento en otros chips, cuantizaciones o GPUs no se conoce.
- Ventana fija de 8 segundos estéreo a 44,1 kHz: el solapamiento y la unión de fragmentos son responsabilidad del usuario, y errores en esa lógica degradan la calidad de la separación.
- Solo se ejecutó un pase de la variante `large/`; los pases adicionales "deberían funcionar" según el autor, pero no se han puntuado.
- El modelo de eliminación de reverberación (dereverb) no está incluido.
- No incluye el preprocesado ni el postprocesado de señal; una implementación incorrecta de STFT, mel o máscaras invalida los resultados.
- La variante `large/` tarda aproximadamente 2 minutos en procesar 16 s de audio, lo que la hace poco adecuada para aplicaciones interactivas en tiempo real.
- Restricciones de licencia: MIT para los pesos convertidos, pero deben conservarse tanto `LICENSE` (Meta) como `LICENSE_PupuM2D` (encoder); es necesario revisar que ambas permiten el uso comercial pretendido.
- Riesgo de alucinación en el sentido literal del término no aplica a un modelo de separación; sí existen riesgos de artefactos de separación y contaminación entre stems no cuantificados en la documentación.
- Idiomas y sesgos: no hay información disponible sobre el dominio musical de entrenamiento ni sesgos hacia géneros concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/babybino/stem-fission-coreml
- Modelo base: https://huggingface.co/facebook/stem-fission
- Código de Meta: https://github.com/facebookresearch/stem-fission
- Paper (arXiv): https://arxiv.org/abs/2612.27694
- Encoder PupuM2D: https://huggingface.co/spellbrush/PupuM2D
- Aplicación del autor (Vacant): https://vacant.bino.works
