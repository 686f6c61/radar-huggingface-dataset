# KarthikKB1998/CARD-Qwen3-4B-AudioCaps

## Resumen

CARD-Qwen3-4B-AudioCaps es un modelo de subtitulado automático de audio (automated audio captioning) desarrollado por KarthikKB1998 en el marco del artículo "CARD: Cross-component Audio Representation Distillation for Encoder-Free Audio Captioning", presentado en IEEE SLT 2026. El modelo genera una única frase en inglés que describe el contenido de un clip de audio, partiendo de su espectrograma log-Mel. Su principal peculiaridad es que elimina el codificador de audio en inferencia: un proyector convolucional de 13,2 M de parámetros transforma el espectrograma en unas 250 fichas (tokens) de audio que un Qwen3-4B, con adaptadores LoRA fusionados, consume directamente para escribir la descripción.

La innovación central es la destilación de conocimiento por componentes: durante el entrenamiento se destila un profesor CLAP-HTSAT congelado, de forma que sus etapas tempranas y perceptivas se transfieren al proyector y sus etapas tardías y semánticas al LLM mediante LoRA. En inferencia, el profesor y todas las cabezas de destilación desaparecen, lo que reduce el coste computacional y la complejidad del despliegue frente a arquitecturas que mantienen un codificador de audio congelado como SLAM-AAC.

Este repositorio concreto es la variante CARD\* (fase 2) ajustada sobre AudioCaps, la fila principal de la Tabla II del artículo. El modelo base de la fase 1 es KarthikKB1998/CARD-Qwen3-4B-Phase1 y existe una variante hermana ajustada sobre Clotho. El repositorio ocupa 8,4 GB y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con proyector convolucional de audio sin codificador en inferencia |
| Parametros totales | 4B (LLM) + 13,2 M (proyector de audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio fija de 10 s, truncada si es mayor) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; proyector en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LLM en bf16, proyector en fp32, adaptadores LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El modelo combina dos piezas. Por un lado, un proyector de audio de 13,2 M de parámetros formado por Conv1d 64→512 con stride 2, Conv1d 512→2560 con stride 2, LayerNorm, una capa Linear 2560→2560 y posiciones aprendidas; convierte el espectrograma log-Mel de CLAP en aproximadamente 250 tokens de audio. Por otro, un Qwen3-4B con los adaptadores LoRA de las fases 1 y 2 fusionados en los pesos, que lee esos tokens y genera la descripción. El front end remuestrea a 16 kHz, recorta o rellena con ceros a 10 s y vuelve a remuestrear a 48 kHz para el espectrograma log-Mel, exactamente igual que en entrenamiento.

El entrenamiento se organiza en dos fases. En la fase 1 se destila un profesor CLAP-HTSAT congelado por componentes: las etapas tempranas y perceptivas van al proyector y las tardías y semánticas a los adaptadores LoRA del LLM. La fase 2 ajusta el modelo resultante sobre AudioCaps. Los adaptadores LoRA tienen rango 16, alpha 16 y cubren las 7 proyecciones lineales de los 36 bloques. Los datos de entrenamiento incluyen OpenSound/AudioCaps, confit/clotho, cvssp/WavCaps, Loie/Auto-ACD y BAAI/Infinity-Instruct. La decodificación usa búsqueda por haz con 4 haces y 40 tokens nuevos, sin muestreo, con el prompt "Describe this audio." y las etiquetas think desactivadas en la plantilla de chat de Qwen3.

## Capacidades

- Subtitulado automático de audio en inglés: genera una frase descriptiva a partir de cualquier clip de audio.
- Entrada flexible: acepta cualquier frecuencia de muestreo, audio mono (promedia estéreo) y cualquier duración, con truncado a 10 s.
- Arquitectura sin codificador en inferencia: no requiere CLAP ni ningún otro codificador de audio en producción.
- Destilación por componentes: separa la información perceptiva (proyector) de la semántica (LLM).
- Ajuste fino eficiente mediante LoRA con adaptadores publicados por fase.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes; su tarea está acotada al subtitulado.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio de salida.

## Casos de uso

- Accesibilidad y descripción de contenido sonoro: generar descripciones textuales de clips para personas con discapacidad auditiva o para indexar archivos de audio en plataformas de vídeo.
- Etiquetado y catalogación de archivos de audio: procesar lotes de grabaciones ambientales o de efectos de sonido y producir descripciones en inglés que alimenten motores de búsqueda internos.
- Moderación y análisis de contenido en plataformas de audio: detectar y describir eventos sonoros relevantes en clips subidos por usuarios antes de su publicación.
- Investigación en audio y lingüística computacional: usar el checkpoint como línea base reproducible para estudiar destilación de conocimiento y arquitecturas sin codificador.
- Generación de metadatos para conjuntos de datos de audio: anotar automáticamente corpus de sonido ambiental o urbano para entrenar otros modelos.
- Prototipado rápido en entornos con recursos limitados: con 8,4 GB de memoria GPU en batch 1 y beam 4, cabe en GPUs de consumo y permite desplegar un servicio de subtitulado sin infraestructura de codificadores externos.
- Educación y demostraciones interactivas: el notebook de Colab y el espacio de demostración permiten probar el modelo sin instalación local.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (AudioCaps test, beam 4, valores en %). No están verificados de forma independiente.

| Modelo | Codificador en inferencia | CIDEr-D | SPIDEr | SPICE | METEOR |
|---|---|---|---|---|---|
| SLAM-AAC (CLAP + LoRA), referencia con codificador | sí | 66,4 | 41,9 | 17,3 | 23,3 |
| CARD\* (este repositorio) | no | 55,4 | 35,2 | 15,1 | 21,2 |
| Proj Early (destilación solo al proyector) | no | 52,5 | 33,3 | 14,1 | 20,1 |
| LLM Distill (destilación solo al LLM) | no | 43,5 | 27,8 | 12,2 | 18,4 |
| No Distill | no | 43,2 | 27,9 | 12,6 | 18,0 |

## Requisitos de hardware

- VRAM estimada: 8,4 GB de pico en GPU con batch 1 y beam 4 (dato del artículo, sección IV-B).
- GPU recomendadas: RTX 5090 probada por el autor con PyTorch CUDA 12.8; cualquier GPU con al menos 8,4 GB de memoria, como RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 10 GB o más de VRAM; en 8 GB estrictos el margen es muy ajustado.
- Opciones de despliegue: paquete propio `card` instalable desde GitHub (`pip install git+https://github.com/KarthikKolluriKB/CARD`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Requiere torch 2.7.1, transformers 4.53.1, peft 0.18.1 (solo para el modo adapters), torchaudio y soundfile.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Codificador en inferencia | CIDEr-D (AudioCaps) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CARD-Qwen3-4B-AudioCaps | 4B + 13,2 M | no | 55,4 | Apache 2.0 | Hugging Face |
| SLAM-AAC (CLAP + LoRA) | no disponible | sí | 66,4 | no disponible | no disponible |
| CARD-Qwen3-4B-Clotho | 4B + 13,2 M | no | no disponible (ajustado sobre Clotho) | Apache 2.0 | Hugging Face |
| CARD-Qwen3-4B-Phase1 | 4B + 13,2 M | no | no disponible (checkpoint previo a fase 2) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo genera descripciones en inglés; no hay soporte multilingüe.
- Trunca los clips de más de 10 s, por lo que pierde información en audios largos.
- La salida es una única frase, insuficiente para descripciones detalladas o resúmenes extensos.
- Riesgo de alucinación: al ser un LLM generativo, puede describir sonidos no presentes o inventar detalles plausibles.
- Sesgos potenciales heredados de los conjuntos de entrenamiento (AudioCaps, Clotho, WavCaps, Auto-ACD), que no cubren de forma uniforme todos los dominios acústicos.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento subyacentes.
- El rendimiento depende de la instalación exacta de PyTorch y transformers; en GPUs Blackwell es necesario el build CUDA 12.8.
- No es un modelo de propósito general: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KarthikKB1998/CARD-Qwen3-4B-AudioCaps
- Checkpoint de fase 1: https://huggingface.co/KarthikKB1998/CARD-Qwen3-4B-Phase1
- Variante ajustada sobre Clotho: https://huggingface.co/KarthikKB1998/CARD-Qwen3-4B-Clotho
- Código: https://github.com/KarthikKolluriKB/CARD
- Página del proyecto: https://karthikbharadhwajkb.github.io/CARD/
- Demo: https://huggingface.co/spaces/KarthikKB1998/CARD-Audio-Captioning
- Notebook de Colab: https://colab.research.google.com/github/KarthikKolluriKB/CARD/blob/main/notebooks/CARD_demo.ipynb
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
