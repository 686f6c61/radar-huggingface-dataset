# KarthikKB1998/CARD-Qwen3-4B-Clotho

## Resumen
CARD-Qwen3-4B-Clotho es un modelo de subtitulado automático de audio (*automated audio captioning*) desarrollado por KarthikKB1998 en el marco del artículo "CARD: Cross-component Audio Representation Distillation for Encoder-Free Audio Captioning", aceptado en IEEE SLT 2026. Su particularidad es que elimina por completo el codificador de audio en inferencia: un proyector convolucional de 13,2 M de parámetros transforma el espectrograma log-Mel en unos 250 tokens de audio que un modelo de lenguaje Qwen3-4B lee para generar una frase descriptiva en inglés.

El modelo parte de Qwen3-4B, al que se le han fusionado adaptadores LoRA de dos fases (una primera fase compartida y una segunda específica sobre Clotho). Durante el entrenamiento se destila un profesor CLAP-HTSAT congelado por componentes: las etapas tempranas y perceptivas van al proyector y las etapas tardías y semánticas al LLM. En inferencia solo quedan el proyector y el LLM fusionado, lo que reduce el coste computacional y la complejidad del pipeline frente a aproximaciones encoder-decoder convencionales.

Es relevante ahora porque demuestra que es posible obtener resultados competitivos en subtitulado de audio prescindiendo del codificador en producción, con un consumo de memoria de pico de 8,4 GB a lote 1 y haz 4. El repositorio tiene 8,4 GB y licencia Apache 2.0, lo que facilita su evaluación y reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLM decoder-only (Qwen3-4B) + proyector convolucional de audio; sin codificador de audio en inferencia |
| Parámetros totales | no disponible (LLM Qwen3-4B más proyector de 13,2 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el front end procesa clips de 10 s, unos 250 tokens de audio) |
| Tipos de cuantización | no disponible (pesos publicados en bf16 y proyector en fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LLM en bf16, proyector en fp32, adaptadores LoRA en formato PEFT) |

## Arquitectura y entrenamiento
La arquitectura combina un front end de audio con un LLM. El audio de entrada se remuestrea a 16 kHz, se recorta o rellena con ceros a 10 s y se remuestrea a 48 kHz para calcular el espectrograma log-Mel de CLAP. Un proyector convolucional de 13,2 M de parámetros (Conv1d 64→512 con stride 2, Conv1d 512→2560 con stride 2, LayerNorm, Linear 2560→2560 y posiciones aprendidas) convierte ese espectrograma en aproximadamente 250 tokens de audio. Estos tokens se introducen en Qwen3-4B, cuyos adaptadores LoRA (r=16, alpha=16, sobre las 7 proyecciones lineales de los 36 bloques) se han fusionado en los pesos finales.

El entrenamiento se organiza en dos fases. En la fase 1 se destila un profesor CLAP-HTSAT congelado por componentes: las etapas tempranas y perceptivas se destilan en el proyector y las etapas tardías y semánticas en los adaptadores LoRA del LLM. En la fase 2 se ajusta el modelo sobre el conjunto de entrenamiento de Clotho. Los datos empleados incluyen Clotho, AudioCaps, WavCaps, Auto-ACD e Infinity-Instruct. En inferencia se eliminan el profesor y todas las cabezas de destilación. La decodificación usa búsqueda por haz con 4 haces y 40 tokens nuevos, sin muestreo, con el prompt "Describe this audio." y `enable_thinking=False` en la plantilla de chat de Qwen3.

## Capacidades
- Generación de subtítulos descriptivos de audio en inglés a partir de una señal de audio de cualquier duración (se recorta a 10 s).
- Procesamiento de audio mono a cualquier frecuencia de muestreo (el estéreo se promedia); el front end remuestrea internamente.
- Descripción de escenas acústicas y eventos sonoros en una sola frase.
- Funcionamiento sin codificador de audio en inferencia, lo que simplifica el despliegue.
- Soporte de reconstrucción de los pesos fusionados a partir de Qwen3-4B y los adaptadores LoRA de las dos fases.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso según la información disponible.
- No dispone de modo de razonamiento explícito (las etiquetas think se desactivan en la plantilla de chat).
- No soporta visión, vídeo ni otros idiomas distintos del inglés.

## Casos de uso
- Subtitulado automático de archivos de sonido ambiental: el modelo recibe un clip y devuelve una frase descriptiva, útil para etiquetar grabaciones de campo o archivos de efectos de sonido.
- Accesibilidad de contenido audiovisual: generación de descripciones breves de audio para personas con discapacidad auditiva, con la ventaja de no requerir un codificador separado en el pipeline.
- Indexación y búsqueda de bibliotecas de audio: generar descripciones textuales que permitan búsqueda semántica sobre catálogos de sonidos, aprovechando la salida en lenguaje natural del LLM.
- Anotación asistida de datasets de audio: producir subtítulos candidatos sobre Clotho, AudioCaps u otros corpus para revisión humana, reduciendo el coste de anotación manual.
- Monitorización de entornos acústicos: descripción de eventos sonoros en sistemas de vigilancia o domótica que necesiten un resumen textual de lo captado por micrófonos.
- Investigación en destilación multimodal: servir como referencia reproducible para estudiar la destilación por componentes de un profesor CLAP en un LLM, con adaptadores de cada fase disponibles por separado.
- Prototipado en GPUs de consumo: al requerir 8,4 GB de pico en bf16 con haz 4, puede ejecutarse en una RTX 4090 o RTX 5090 para pruebas y demos.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre 1.045 clips del split de validación oficial de Clotho v2.1 (4.680 referencias), con haz 4, tras ajuste en el conjunto de entrenamiento de Clotho (no zero-shot). Valores en porcentaje.

| Métrica | Valor |
|---|---|
| CIDEr-D | 27,5 |
| SPIDEr | 18,8 |
| SPICE | 10,1 |
| METEOR | 14,2 |

La model card indica que SLAM-AAC mantiene el codificador CLAP congelado en inferencia, mientras que las variantes CARD lo eliminan y difieren solo en dónde se destila el profesor. Los resultados completos de la tabla comparativa del artículo no están disponibles en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: 8,4 GB de pico en GPU con lote 1 y haz 4 (sección IV-B del artículo).
- GPU recomendadas: RTX 5090 (probada por el autor, con CUDA 12.8 y PyTorch 2.7.1), RTX 4090 y GPUs de centro de datos como A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8,4 GB de memoria libre, como RTX 4090 o RTX 5090.
- Despliegue: paquete propio `card` instalable desde GitHub (`pip install git+https://github.com/KarthikKolluriKB/CARD`), con dependencias `torch==2.7.1`, `transformers==4.53.1`, `peft==0.18.1` (solo para `mode="adapters"`), `torchaudio` y `soundfile`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Codificador en inferencia | CIDEr-D (Clotho val) | SPIDEr | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CARD-Qwen3-4B-Clotho | No | 27,5 | 18,8 | Apache 2.0 | Hugging Face |
| SLAM-AAC | Sí (CLAP congelado) | no disponible | no disponible | no disponible | no disponible |
| CARD-Qwen3-4B-AudioCaps | No | no disponible (evaluado en AudioCaps) | no disponible | Apache 2.0 | Hugging Face |
| CARD-Qwen3-4B-Phase1 | No | no disponible (checkpoint previo al ajuste) | no disponible | Apache 2.0 | Hugging Face |

Los datos de SLAM-AAC no se detallan en la información proporcionada; la model card solo indica que mantiene el codificador CLAP en inferencia.

## Limitaciones y advertencias
- Solo admite inglés; no hay soporte multilingüe documentado.
- El audio se recorta a 10 s: los clips de Clotho de 15-30 s solo se describen en su primera parte, lo que puede perder eventos del final.
- El estéreo se promedia a mono, con posible pérdida de información espacial.
- Riesgo de alucinación: al ser un LLM generativo, puede producir descripciones plausibles pero no presentes en el audio.
- Sesgos: no se documentan sesgos específicos, pero el modelo hereda los del corpus de entrenamiento (Clotho, AudioCaps, WavCaps, Auto-ACD, Infinity-Instruct) y los de Qwen3-4B.
- Los resultados de benchmarks no están verificados (`verified: false`) y corresponden a un ajuste supervisado sobre Clotho, no a evaluación zero-shot.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los datasets y del modelo base Qwen3-4B.
- Requiere versiones concretas de PyTorch y Transformers; en GPUs Blackwell es necesario instalar la build de CUDA 12.8.
- No se documentan soporte de tool calling ni modo de razonamiento; el pipeline está especializado en subtitulado de audio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/KarthikKB1998/CARD-Qwen3-4B-Clotho
- Modelo AudioCaps: https://huggingface.co/KarthikKB1998/CARD-Qwen3-4B-AudioCaps
- Checkpoint de fase 1: https://huggingface.co/KarthikKB1998/CARD-Qwen3-4B-Phase1
- Repositorio de código: https://github.com/KarthikKolluriKB/CARD
- Página del proyecto: https://karthikbharadhwajkb.github.io/CARD/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/KarthikKB1998/CARD-Audio-Captioning
- Cuaderno de Colab: https://colab.research.google.com/github/KarthikKolluriKB/CARD/blob/main/notebooks/CARD_demo.ipynb
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
