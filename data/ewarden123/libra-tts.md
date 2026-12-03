# ewarden123/Libra-TTS

## Resumen

Libra-TTS es un modelo de síntesis de voz (text-to-speech) multilingüe publicado por el usuario ewarden123 en Hugging Face, destilado a partir de Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice. Con 307 millones de parámetros (aproximadamente 0,3B), cubre 16 idiomas y ofrece 8 voces predefinidas, además de 12 estilos de habla configurables. Su propuesta principal es ofrecer una calidad competitiva con un coste computacional muy reducido: según la model card, supera en tasa de error de palabras a los modelos Qwen3-TTS de 1,7B y 0,6B en sus diez idiomas comunes, con un sexto y un tercio de su tamaño respectivamente.

El modelo está pensado para ejecutarse en hardware de consumo: Apple Silicon mediante MLX, GPUs NVIDIA (RTX 20-series o superior) mediante PyTorch con CUDA graphs, y cualquier CPU vía ONNX Runtime. La model card reporta velocidades de 7,7x tiempo real en un MacBook Pro y 8,7x en una RTX 3090 para una frase, y hasta 44x y 72x respectivamente para texto largo. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial.

Su relevancia actual radica en la combinación de tamaño reducido, cobertura lingüística amplia (incluye árabe, hindi, panyabí, bengalí, urdu e indonesio, ausentes en Qwen3-TTS) y despliegue en dispositivos sin GPU dedicada. El repositorio ocupa 2,7 GB e incluye pesos en safetensors, así como formatos MLX y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de TTS destilado de Qwen3-TTS-12Hz-1.7B-CustomVoice) |
| Parámetros totales | 307.149.568 (≈0,3B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen pesos safetensors, MLX y ONNX) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, it, pt, ru, ar, hi, pa, bn, ur, id (16) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, MLX, ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su origen: se trata de un modelo destilado de Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, lo que implica que hereda la estructura del modelo docente y se ha reducido a 307 millones de parámetros mediante destilación. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card menciona que el modelo lee texto en bruto sin preprocesamiento: números, fechas, horas y divisas se interpretan directamente. También incorpora 12 estilos de habla (desde cálido hasta susurrante) y control de velocidad de lectura. El despliegue está optimizado para tres backends: MLX en Apple Silicon, PyTorch con CUDA graphs en GPUs NVIDIA (Windows y Linux) y ONNX Runtime en CPU. En Linux, la implementación PyTorch compila sus capas al cargar (con caché), lo que aporta aproximadamente un 15% de mejora en la generación frase a frase.

## Capacidades

- Síntesis de voz multilingüe en 16 idiomas: inglés, chino, japonés, coreano, alemán, francés, español, italiano, portugués, ruso, árabe, hindi, panyabí, bengalí, urdu e indonesio.
- Ocho voces predefinidas (Nina, Bob, Sofia, Aliya, Maya, Sam, Jon, Omar) utilizables en todos los idiomas soportados.
- Doce estilos de habla configurables, desde tono cálido hasta susurrante, con control de velocidad.
- Lectura de texto en bruto: interpreta números, fechas, horas y divisas sin preprocesamiento.
- Generación por frases o por texto largo, con modos optimizados para cada caso.
- Ejecución en Apple Silicon (MLX), GPUs NVIDIA (PyTorch con CUDA graphs) y CPU (ONNX Runtime).
- No se documentan capacidades de clonación de voz, tool calling ni razonamiento multi-paso; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Audiolibros y narración automatizada: el modelo procesa texto largo a 44x tiempo real en un MacBook Pro y 72x en una RTX 3090, lo que permite convertir capítulos completos en audio en minutos y sin preprocesar números ni fechas.
- Asistentes de voz en aplicaciones móviles o de escritorio: con 0,3B de parámetros y ejecución en CPU vía ONNX a 2,4x tiempo real, puede integrarse en dispositivos sin GPU dedicada para leer respuestas de un asistente.
- Localización de contenidos audiovisuales: la cobertura de 16 idiomas, incluidos árabe, hindi, urdu y bengalí, permite doblar o generar pistas de voz para mercados que los modelos comparables no cubren.
- Sistemas de accesibilidad: lectura de pantalla para personas con discapacidad visual, con 12 estilos y control de velocidad para adaptarse a preferencias individuales, ejecutándose localmente sin depender de servicios en la nube.
- Generación de avisos y notificaciones dinámicas: lectura de texto con números, horas y divisas sin preprocesamiento, adecuada para sistemas de megafonía, transporte público o alertas que combinan datos variables.
- Prototipado rápido de interfaces de voz: la disponibilidad de pesos MLX y ONNX, junto con una demo en vivo, permite integrar TTS en prototipos de aplicaciones en macOS, Windows y Linux con una instalación vía pip.
- Contenido educativo multilingüe: generación de material de audio en varios idiomas con una sola infraestructura, útil para plataformas de aprendizaje de idiomas o cursos con versiones en múltiples lenguas.

## Benchmarks y rendimiento

La model card reporta tasas de error de palabras (WER) comparativas:

| Modelo | Parámetros | WER medio (10 idiomas de Qwen3-TTS) | WER inglés |
|---|---|---|---|
| Libra-TTS | 0,3B | 1,77% | 1,64% |
| Qwen3-TTS 1.7B | 1,7B | 2,75% | 2,74% |
| Qwen3-TTS 0.6B | 0,6B | 2,62% | 3,21% |
| Magpie-357M | 0,357B | no disponible | superior a 1,64% (según la card) |
| Kokoro-82M | 0,082B | no disponible | superior a 1,64% (según la card) |
| Modelo docente (1,9B) | 1,9B | 1,91% | no disponible |

Datos de velocidad reportados en la model card:

| Plataforma | Frase a frase | Texto largo |
|---|---|---|
| MacBook Pro (MLX) | 7,7x tiempo real | 44x tiempo real |
| RTX 3090 (PyTorch + CUDA graphs) | 8,7x tiempo real | 72x tiempo real |
| CPU (ONNX Runtime) | 2,4x tiempo real | no disponible |

No se han publicado resultados de benchmarks adicionales (por ejemplo, métricas de naturalidad MOS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 307 millones de parámetros, los pesos en precisión completa ocupan aproximadamente 1,2 GB, y en formatos cuantizados o MLX/ONNX sustancialmente menos.
- GPUs recomendadas: NVIDIA GeForce RTX 20-series o superior en Windows y Linux (la model card cita una RTX 3090 con 8,7x tiempo real frase a frase y 72x en texto largo).
- Apple Silicon: ejecución nativa con MLX en el GPU del chip (la card cita un MacBook Pro con 7,7x y 44x tiempo real).
- CPU: cualquier CPU mediante ONNX Runtime, a 2,4x tiempo real frase a frase.
- Cabe en GPUs de consumo: sí, dado su tamaño de 0,3B y el requisito declarado de RTX 20-series o superior.
- Opciones de despliegue: paquete `libra-tts` instalable vía pip con extras `[cuda,ja]` o `[ja]`; backends MLX, PyTorch con CUDA graphs y ONNX Runtime; demo en vivo alojada en Hugging Face Spaces.
- Latencia y throughput: según la model card, 7,7x–8,7x tiempo real frase a frase y 44x–72x en texto largo en GPU; 2,4x en CPU con ONNX.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER medio (10 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Libra-TTS | 0,3B | 16 | 1,77% | Apache 2.0 | Hugging Face, MLX/ONNX/PyTorch |
| Qwen3-TTS 1.7B | 1,7B | 10 | 2,75% | no disponible en la información | Hugging Face |
| Qwen3-TTS 0.6B | 0,6B | 10 | 2,62% | no disponible en la información | Hugging Face |
| Magpie-357M | 0,357B | no disponible | no disponible | no disponible | citado en la model card |
| Kokoro-82M | 0,082B | no disponible | no disponible | no disponible | citado en la model card |

Libra-TTS ofrece el menor WER reportado entre los modelos comparados en la información disponible, con un tamaño intermedio entre Kokoro-82M y Magpie-357M, y una cobertura lingüística superior a la de Qwen3-TTS.

## Limitaciones y advertencias

- Solo se dispone de ocho voces predefinidas; no se documenta clonación de voz ni voces personalizadas.
- No se especifican en la información disponible los sesgos lingüísticos o demográficos del modelo; al derivar de Qwen3-TTS, podría heredar sesgos del modelo docente y de sus datos de entrenamiento.
- Riesgo de alucinación en la lectura: aunque la card indica que lee texto en bruto, no se detallan tasas de error para números, fechas o divisas en todos los idiomas.
- El WER reportado se limita a los diez idiomas de Qwen3-TTS; no hay métricas publicadas para árabe, hindi, panyabí, bengalí, urdu o indonesio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-TTS del que deriva.
- El repositorio tiene pocas descargas (45) y ningún «like» en el momento de la consulta, lo que sugiere una validación comunitaria todavía limitada.
- No se documentan limitaciones de longitud de contexto ni de calidad en textos muy largos más allá de las cifras de velocidad.
- En Windows es necesario instalar PyTorch con soporte GPU por separado, ya que la instalación por defecto no lo incluye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ewarden123/Libra-TTS
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Demo en vivo: https://huggingface.co/spaces/Ekam/Libra-TTS
- Código en GitHub: https://github.com/ekambrar100/Libra-TTS
