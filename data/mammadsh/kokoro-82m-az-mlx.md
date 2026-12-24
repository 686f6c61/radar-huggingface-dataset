# mammadsh/kokoro-82m-az-mlx

## Resumen

Kokoro-82M Azerbaijani MLX (`mammadsh/kokoro-82m-az-mlx`) es una conversión nativa para Apple Silicon del modelo de síntesis de voz multihablante en azerbaiyano `mammadsh/kokoro-82m-az`, un ajuste fino sobre la familia Kokoro-82M de 82 millones de parámetros. El modelo genera audio a 24 kHz con siete voces precargadas (cuatro femeninas y tres masculinas) y está empaquetado en formato MLX para ejecutarse con la librería `mlx-audio` directamente sobre chips de la serie M de Apple.

El problema que resuelve es doble: por un lado, cubre la síntesis de voz en azerbaiyano, un idioma con pocos recursos en el ecosistema TTS; por otro, ofrece una ruta de inferencia totalmente local en hardware Apple sin depender de CUDA ni de servicios en la nube. La relevancia práctica está en su eficiencia: el autor reporta una velocidad media de 18,8× tiempo real (RTF = 0,0532, hasta 41,3× en régimen estable) y una paridad exacta de duración (0 muestras de deriva) respecto a la versión PyTorch.

El repositorio ocupa 0,3 GB, se publica bajo licencia Apache 2.0 y carga sin errores 548 tensores en formato safetensors estándar de Kokoro v1.0. Incluye además un módulo de conversión grafema-a-fonema específico para azerbaiyano (`az_g2p.py`), necesario para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (arquitectura TTS de Kokoro v1.0), implementación MLX para Apple Silicon |
| Parametros totales | 82 millones (82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; el texto se trocea en fragmentos de hasta 400 tokens IPA mediante `chunk_az_text`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | azerbaiyano (az) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (548 tensores, formato compatible con `mlx-audio` Kokoro v1.0) |
| Frecuencia de muestreo | 24.000 Hz |
| Voces disponibles | 7 (af_nigar, af_sara, af_leyla, af_aynur, am_elchin, am_tural, am_rashad) |
| Librería | mlx-audio |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de la familia Kokoro-82M (`hexgrad/Kokoro-82M`) adaptado al azerbaiyano, convertido posteriormente a MLX conservando los 548 tensores del formato original Kokoro v1.0. La inferencia se realiza en formato fonémico: el texto se transforma primero a IPA mediante `az_g2p.py` (con troceado en fragmentos de hasta 400 tokens) y después se condiciona con un vector de voz (`ref_s`) tomado de un voicepack safetensors, donde el índice se selecciona con `min(len(ipa) - 1, 509)`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, la metodología de ajuste ni el uso de RLHF o DPO; la model card remite al repositorio base `mammadsh/kokoro-82m-az` para el pipeline de entrenamiento y limpieza. La innovación técnica destacable de este repositorio concreto es la conversión MLX con paridad verificada frente a PyTorch: idéntico WER y CER en transcripción de ida y vuelta, cero valores NaN y 0 muestras de deriva en duración.

## Capacidades

- Síntesis de voz (text-to-speech) en azerbaiyano a 24 kHz.
- Siete voces diferenciadas por género: femeninas (af_nigar, af_sara, af_leyla, af_aynur) y masculinas (am_elchin, am_tural, am_rashad); por defecto se indica `af_nigar` como voz femenina y `am_elchin` como masculina.
- Control de velocidad mediante el parámetro `speed` en la llamada al modelo.
- Conversión grafema-a-fonema específica para azerbaiyano incluida en el repositorio (`az_g2p.py`), con función `chunk_az_text` para textos largos.
- Inferencia local en Apple Silicon mediante `mlx-audio`, sin CUDA.
- Troceado automático de textos largos en fragmentos fonémicos (`max_tokens=400`), con concatenación de audio resultante.
- No se indica soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo exclusivamente de generación de voz.

## Casos de uso

- Narración de artículos y noticias en azerbaiyano: troceando el texto con `chunk_az_text` y concatenando los fragmentos WAV, el modelo permite generar versiones en audio de contenidos escritos a velocidad muy superior al tiempo real en un Mac.
- Interfaces de voz locales para aplicaciones en Mac: al ejecutarse con `mlx-audio` sobre Apple Silicon, se puede integrar en apps de escritorio que lean avisos o respuestas sin enviar texto a servicios externos.
- Audiolibros y podcasts sintéticos: las siete voces y el control de velocidad permiten asignar una voz distinta por personaje o por sección, manteniendo coherencia de hablante en un texto largo.
- Accesibilidad: lectura en voz alta de documentos y pantallas para usuarios con discapacidad visual en entornos donde se necesite privacidad de datos y funcionamiento sin conexión.
- Prototipado y evaluación de TTS en azerbaiyano: el repositorio permite comparar voz por voz (UTMOS, WER, CER, similitud de hablante) antes de pasar a la versión PyTorch u ONNX, sin reentrenar.
- Generación de avisos y locuciones para sistemas de megafonía o transporte: con el control de velocidad y la granularidad de fonemas, se pueden producir clips cortos y repetibles con una latencia muy baja en hardware Apple.
- Doblaje asistido y previsualización de guiones: generar borradores de voz para revisar textos adaptados al azerbaiyano antes de grabaciones profesionales.

## Benchmarks y rendimiento

El repositorio publica evaluaciones sobre un conjunto de 150 frases no vistas en azerbaiyano, con las siete voces. No se ha publicado comparación directa con otros modelos TTS en la información disponible.

| Voicepack | Género | UTMOS ↑ | ASR-1 WER ↓ | ASR-1 CER ↓ | ASR-2 WER ↓ | ASR-2 CER ↓ | Similitud de hablante ↑ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| af_nigar (femenina por defecto) | F | 4.165 | 0.78% | 0.15% | 0.96% | 0.19% | 0.9634 |
| am_rashad | M | 4.147 | 0.72% | 0.17% | 1.19% | 0.32% | 0.8778 |
| am_elchin (masculina por defecto) | M | 4.109 | 0.84% | 0.18% | 1.19% | 0.27% | 0.9307 |
| af_aynur | F | 4.108 | 1.01% | 0.26% | 1.01% | 0.26% | 0.9513 |
| am_tural | M | 4.087 | 0.96% | 0.18% | 1.13% | 0.28% | 0.8288 |
| af_sara | F | 3.994 | 4.78% | 2.69% | 1.37% | 0.31% | 0.9743 |
| af_leyla | F | 3.776 | 2.15% | 0.34% | 1.19% | 0.19% | 0.9654 |

Datos adicionales de verificación reportados en la model card:

| Métrica | Valor |
|---|---|
| Carga estricta (`strict=True`) | 548 tensores cargados sin errores |
| Paridad con PyTorch | 0 muestras de deriva máxima en duración; idéntico WER y CER; 0 NaN |
| Velocidad en Apple Silicon | 18,8× tiempo real de media (RTF = 0,0532), hasta 41,3× en régimen estable |
| UTMOS de frases de ejemplo (af_nigar) | 4.165 |
| UTMOS de frases de ejemplo (am_elchin) | 4.109 |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (M-series Macs). No se indica soporte para GPU NVIDIA ni para CPU x86 en este repositorio.
- VRAM o memoria unificada estimada: no disponible de forma explícita; el repositorio ocupa 0,3 GB en disco y el modelo tiene 82M parámetros, por lo que cabe en equipos Apple Silicon con mucha holgura.
- Se ejecuta en GPUs de consumo en el sentido de que cualquier Mac con chip M-series sirve como plataforma de inferencia local; no hay datos sobre RTX 4090, A100 o H100 en la información disponible.
- Opciones de despliegue: `mlx-audio` con `load_model(REPO_ID, strict=True)` y `hf_hub_download` para pesos, voicepacks y `az_g2p.py`. El autor ofrece alternativas de la misma familia: PyTorch (CPU/CUDA) en `mammadsh/kokoro-82m-az` y ONNX offline para navegador en `mammadsh/kokoro-82m-az-ONNX` (WebGPU y WASM).
- Latencia y throughput estimados: 18,8× tiempo real de media (RTF = 0,0532) y hasta 41,3× tiempo real en régimen estable, según el autor. No se detalla el chip concreto con el que se midió.

## Comparativa con modelos similares

No hay datos de benchmarks comparativos frente a otros modelos TTS en la información disponible. La siguiente tabla compara únicamente los artefactos de la misma familia del autor, que son los únicos documentados.

| Modelo | Entorno de ejecución | Parámetros | Contexto / soporte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mammadsh/kokoro-82m-az-mlx | Apple Silicon (MLX) | 82M | TTS en azerbaiyano, 7 voces, 24 kHz | Apache 2.0 | Repositorio Hugging Face |
| mammadsh/kokoro-82m-az | PyTorch (CPU/CUDA) | 82M | TTS en azerbaiyano, punto de partida del ajuste | Apache 2.0 | Repositorio Hugging Face |
| mammadsh/kokoro-82m-az-ONNX | Navegador offline (WebGPU/WASM) | 82M | TTS en azerbaiyano para el navegador | Apache 2.0 | Repositorio Hugging Face |
| hexgrad/Kokoro-82M | Original multilingüe | 82M | TTS multilingüe general | Apache 2.0 | Repositorio Hugging Face |

## Limitaciones y advertencias

- El modelo solo está entrenado y documentado para azerbaiyano; el campo de idiomas de los metadatos figura como no disponible y la model card escribe `language: az`. No debe asumirse soporte de otros idiomas con la misma calidad.
- La inferencia requiere el módulo `az_g2p.py` y el voicepack correspondiente; usarlo sin el voicepack adecuado o sin el truncado a 509 índices produce una salida incorrecta.
- La calidad es desigual entre voces: `af_sara` muestra un WER de 4,78% en ASR-1 y un CER de 2,69%, frente a menos del 1% de las voces principales; `af_leyla` obtiene el UTMOS más bajo (3.776). En producción conviene fijar una de las voces con mejores métricas (`af_nigar`, `am_rashad` o `am_elchin`).
- No hay información sobre sesgos de género, origen o pronunciación de nombres propios y préstamos lingüísticos; conviene evaluar con datos propios antes de desplegar.
- El modelo es exclusivamente de texto a voz: no admite audio de entrada, ni razonamiento, ni tool calling, por lo que no sirve como componente de agentes.
- Los datos de velocidad (18,8× en tiempo real) proceden del autor y no especifican el modelo de Mac utilizado; los tiempos variarán según el chip y la longitud del texto.
- Licencia Apache 2.0: el uso comercial está permitido, pero debe conservarse el aviso de licencia y atribución.
- El modelo base Kokoro-82M y este ajuste pueden producir errores de pronunciación en texto no normalizado; el repositorio no describe un pipeline de normalización más allá del conversor G2P incluido.

## Enlaces

- [Hugging Face: mammadsh/kokoro-82m-az-mlx](https://huggingface.co/mammadsh/kokoro-82m-az-mlx)
- [Modelo base: mammadsh/kokoro-82m-az (PyTorch)](https://huggingface.co/mammadsh/kokoro-82m-az)
- [Variante ONNX para navegador: mammadsh/kokoro-82m-az-ONNX](https://huggingface.co/mammadsh/kokoro-82m-az-ONNX)
- [Modelo original: hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
- [Muestras de audio: af_nigar](https://huggingface.co/mammadsh/kokoro-82m-az-mlx/resolve/main/samples/af_nigar_sample.wav)
- [Muestras de audio: am_elchin](https://huggingface.co/mammadsh/kokoro-82m-az-mlx/resolve/main/samples/am_elchin_sample.wav)
