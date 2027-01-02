# ExclusiveMovies/LongCat-Video-Avatar-1.5

## Resumen

LongCat-Video-Avatar-1.5 es un modelo de generación de vídeo de avatares humanos condicionado por audio, desarrollado originalmente por Meituan (equipo LongCat) y redistribuido en esta ficha por el usuario ExclusiveMovies. Resuelve el problema de la síntesis de vídeo de personas hablantes con sincronía labial precisa y consistencia de identidad a lo largo de secuencias largas, cubriendo tareas nativas como Audio-Text-to-Video (AT2V), Audio-Image-Text-to-Video (ATI2V) y continuación de vídeo (*video continuation*).

La versión 1.5 sustituye el codificador de audio Wav2Vec2 por Whisper-Large para obtener dinámicas labiales más suaves, incorpora destilación de pasos basada en DMD2 que reduce la inferencia a 8 NFE y mejora la estabilidad temporal de cuerpo completo y la generalización a dominios estilizados (anime, animales, interacciones multipersona). Se distribuye con pesos en safetensors y ONNX (repo de 74,9 GB), lo que facilita su integración en pipelines de *diffusers* y *transformers*, en inglés y chino.

Es relevante ahora porque combina una calidad orientada a producción con un coste de inferencia reducido (8 pasos) y porque esta redistribución añade una licencia propietaria específica (`proprietary-exclusive-movies-ltd`) que condiciona su uso comercial frente al modelo base de Meituan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo construido sobre el modelo base meituan-longcat/LongCat-Video; codificador de audio Whisper-Large; destilación por pasos DMD2 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el tag indica `base_model:quantized:meituan-longcat/LongCat-Video`, pero no se detallan formatos) |
| Idiomas soportados | en, zh |
| Licencia | proprietary-exclusive-movies-ltd (licencia `other`; el repo del modelo base declara MIT) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LongCat-Video y añade una rama de condicionamiento de audio que en la versión 1.5 utiliza Whisper-Large en lugar de Wav2Vec2. La generación se apoya en difusión con destilación de pasos DMD2, que permite pasar de un muestreo completo a 8 NFE, reduciendo el coste computacional por vídeo sin renunciar a la fidelidad visual. La model card también declara compatibilidad con entradas de audio de flujo único y flujo múltiple, lo que habilita conversaciones entre varias personas.

En cuanto a los datos de entrenamiento, la model card no publica el número de tokens ni la composición del dataset. Sí describe una evaluación humana propia con 508 pares imagen-audio repartidos en 6 escenarios (informativos, educación, vida cotidiana, entretenimiento, canto y promoción comercial), 2 idiomas (chino e inglés) y 2 estilos visuales (realista y animado), con 770 evaluadores y 13.240 valoraciones subjetivas (escala 1-5 de *human-likeness*) más una evaluación objetiva de 10 expertos en cuatro dimensiones: racionalidad física, armonía audio-visual, estabilidad temporal y consistencia de identidad. No se indica si hubo RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Generación de vídeo de avatares humanos condicionada por audio (audio-text-to-video).
- Generación condicionada simultáneamente por audio, imagen y texto (audio-image-text-to-video), permitiendo fijar la identidad visual desde una imagen.
- Continuación de vídeo (audio-driven video continuation), para extender secuencias existentes.
- Sincronía labial precisa con dinámicas más naturales gracias al codificador Whisper-Large.
- Estabilidad temporal de cuerpo completo e identidad consistente en vídeos largos.
- Generalización a dominios estilizados: anime, animales, interacciones multipersona y manipulación de objetos.
- Soporte de audio de flujo único y de flujo múltiple (varias voces).
- Inferencia acelerada en 8 pasos (8 NFE) mediante destilación DMD2.
- Idiomas: inglés y chino.
- No se documentan en la información disponible capacidades de *tool calling*, agentes, razonamiento multistep ni vision clásica en el sentido de VLM.

## Casos de uso

- Locución informativa automatizada: generar vídeos de presentadores con sincronía labial en inglés o chino a partir de un guion; el modelo está evaluado específicamente en el escenario de *News Broadcasting*.
- Marketing de producto: crear avatares comerciales que presenten un producto en vídeo con la voz como control, aprovechando la evaluación en el escenario de promoción comercial.
- Educación y formación: producir material didáctico con un avatar que enuncie una explicación, usando la imagen fija del formador como condicionamiento (ATI2V) para mantener la identidad.
- Entretenimiento y doblaje: adaptar escenas existentes a nuevo audio mediante continuación de vídeo, conservando la estética original.
- Avatar para e-commerce con atención al cliente: integrar el modelo en un backend que reciba texto (respuesta) y audio (TTS) y devuelva un vídeo del avatar respondiendo; los 8 NFE reducen el coste por interacción.
- Animación y contenidos estilizados: generar vídeos de personajes anime o animales con sincronía labial, un dominio para el que la model card declara generalización robusta.
- Conversaciones multipersona: usar el soporte de audio multisflow para simular diálogos entre dos o más avatares en una misma escena.
- Canto y performance musical: la evaluación cubre el escenario de *Singing*, por lo que el modelo es apto para avatares que interpretan canciones sincronizando labios y expresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card únicamente describe una evaluación humana (508 pares, 6 escenarios, 2 idiomas, 2 estilos, 770 evaluadores, 13.240 juicios subjetivos y evaluación de 10 expertos en 4 dimensiones), cuyos resultados se presentan en una figura (`assets/fig.png`) sin cifras reproducidas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 74,9 GB en safetensors y ONNX, lo que da una cota superior del espacio en disco para pesos sin cuantizar.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; sin datos de VRAM por componente no puede confirmarse.
- Opciones de despliegue: la model card cita compatibilidad con `diffusers` y `transformers`; la librería declarada es `longcat-video-avatar-1.5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: se indica que la inferencia se ejecuta en 8 NFE gracias a la destilación DMD2, pero no se publican tiempos absolutos ni fotogramas por segundo.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información disponible. La model card menciona una comparación subjetiva con "modelos comerciales líderes", pero sin nombrarlos ni aportar cifras.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongCat-Video-Avatar-1.5 (esta redistribución) | no disponible | no disponible | evaluación humana cualitativa; sin benchmarks numéricos | proprietary-exclusive-movies-ltd | Hugging Face (ExclusiveMovies) |
| meituan-longcat/LongCat-Video-Avatar-1.5 (oficial) | no disponible | no disponible | evaluación humana cualitativa | MIT (según badges del repo base) | Hugging Face (Meituan LongCat) |
| meituan-longcat/LongCat-Video (modelo base) | no disponible | no disponible | no disponible | MIT (según badges del repo base) | Hugging Face (Meituan LongCat) |

## Limitaciones y advertencias

- Licencia propietaria (`proprietary-exclusive-movies-ltd`): restringe el uso comercial y la redistribución; no debe asumirse que los términos del modelo base (MIT) se hereden en esta versión.
- Riesgo de alucinación visual: como modelo generativo de difusión, puede producir artefactos, deformaciones morfológicas o incoherencias temporales en escenas complejas (manos, objetos, interacciones multipersona).
- Sesgos conocidos: no documentados en la información disponible; al entrenarse presumiblemente con datos mayoritarios de chino e inglés, es esperable un sesgo cultural y étnico no cuantificado.
- Idiomas: solo inglés y chino declarados; no hay soporte oficial para castellano ni otras lenguas.
- Consistencia de identidad: aunque la model card la destaca como robusta, los vídeos largos siguen siendo un punto crítico en modelos de difusión y no hay métricas cuantitativas publicadas.
- Riesgo de uso indebido: la generación de avatares realistas a partir de imagen y audio plantea riesgos de *deepfake*; la licencia propietaria y las condiciones de uso deben verificarse antes de cualquier despliegue.
- Producción: sin datos de VRAM, latencia ni throughput, el dimensionamiento de infraestructura debe medirse empíricamente.
- El repo tiene 39 descargas y 0 *likes* en el momento de la consulta; no hay evidencia comunitaria de estabilidad en despliegue.

## Enlaces

- Modelo en Hugging Face (esta redistribución): https://huggingface.co/ExclusiveMovies/LongCat-Video-Avatar-1.5
- Modelo oficial: https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5
- Página del proyecto: https://meigen-ai.github.io/LongCat-Video-Avatar-1.5-Page/
- Informe técnico (PDF): https://github.com/meituan-longcat/LongCat-Video/blob/main/assets/LongCat-Video-Avatar-1.5-Tech-Report.pdf
- Repositorio en GitHub: https://github.com/meituan-longcat/LongCat-Video
- Repositorio en ModelScope: https://www.modelscope.cn/models/meituan-longcat/LongCat-Video-Avatar-1.5
- Cuenta de Twitter/X: https://x.com/Meituan_LongCat
- Modelo base: https://huggingface.co/meituan-longcat/LongCat-Video
