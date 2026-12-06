# archgod94/tellcue-models

## Resumen

Tellcue models es un repositorio agregado publicado por el usuario archgod94 que reúne un conjunto heterogéneo de modelos ONNX y GGUF empleados por el editor de vídeo Tellcue para ejecutar funciones de posprocesado en el propio dispositivo. No se trata de un único modelo entrenado por el autor, sino de una colección de pesos de terceros (RIFE, DeepFilterNet3, MI-GAN, Real-ESRGAN, MDX-Net y Kokoro) convertidos a ONNX y empaquetados con scripts de exportación propios, acompañados de sus ficheros auxiliares (léxicos, voces, grafemas a fonemas).

El problema que resuelve es la distribución unificada de modelos de inferencia local para tareas multimedia: interpolación de fotogramas, reducción de ruido de voz, eliminación de objetos por inpainting, superresolución x4, separación de voces e instrumentales, y síntesis de voz en inglés. Al estar en formato ONNX con opset 17 y fp32, pueden ejecutarse con ONNX Runtime sin depender de PyTorch, lo que facilita el despliegue en escritorio.

La relevancia actual es la del modelo pequeño y on-device: los pesos suman 596.049.920 parámetros en total (según los safetensors del repo) y el repositorio ocupa 1,8 GB, con licencia MIT agregada. La model card no documenta una arquitectura de lenguaje generativa propia pese a la etiqueta `text-generation`; el pipeline declarado es text-generation, pero el contenido real son modelos de visión y audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: RIFE v4.17 lite (interpolación), DeepFilterNet3 (reducción de ruido), MI-GAN (inpainting), SRVGGNetCompact (superresolución), MDX-Net (separación de fuentes), Kokoro-82M (TTS) y BART de una capa (G2P) |
| Parámetros totales | 596.049.920 (dato de safetensors del repo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (Kokoro TTS); fp32 en el resto de grafos ONNX; etiqueta gguf e imatrix presentes en el repo |
| Idiomas soportados | inglés americano y británico (TTS y G2P); el resto de modelos son independientes del idioma |
| Licencia | MIT (agregada); componentes individuales con licencias propias (MIT, Apache-2.0, BSD-3-Clause) |
| Formato de pesos | ONNX (opset 17), GGUF, binarios de voces y léxicos JSON.GZ |

## Arquitectura y entrenamiento

El repositorio no entrena nada: agrega pesos ya entrenados por terceros y los reexporta. RIFE v4.17 lite es una red de flujo óptico para interpolación de fotogramas, convertida a ONNX con el grid de flujo construido dentro del grafo, la escala de flujo como entrada y las warps de los bloques 1 a 3 ejecutadas al tamaño de bloque en lugar del tamaño completo, lo que según el autor duplica la velocidad con una diferencia inferior a 0,07 dB en fotogramas reales. DeepFilterNet3 une los tres grafos originales (enc, erb_dec, df_dec) en uno solo sin modificar los números, operando a 48 kHz con features libDF y dos fotogramas de look-ahead.

MI-GAN se copia sin cambios desde el pipeline ONNX publicado por Picsart AI Research. Real-ESRGAN usa SRVGGNetCompact con 64 features y 32 convoluciones, exportado a opset 17 fp32 con salida que coincide con PyTorch dentro de 6e-6. MDX-Net Kim_Vocal_2 se distribuye tal cual desde Ultimate Vocal Remover, con STFT de n_fft 7680, hop 1024, dim_f 3072, dim_t 256 y compensate 1.009. Kokoro-82M v1.0 se toma del grafo int8 de onnx-community con un único cambio: los tokens entran como float32 y se convierten a int64 dentro del grafo, produciendo muestras idénticas al original. Los modelos G2P son el lector neuronal de misaki, un BART de una capa exportado con decodificación greedy equivalente a `generate` de transformers. No hay información sobre datasets de entrenamiento, número de tokens ni procesos de RLHF o DPO, ya que no se entrenó ningún modelo en este repositorio.

## Capacidades

- Interpolación de fotogramas para cámara lenta fluida (RIFE v4.17 lite), con control de timestep y escala (1, 0,5 o 0,25).
- Reducción de ruido de voz a 48 kHz (DeepFilterNet3) con salida de ganancias ERB, taps de filtro profundo y SNR local.
- Eliminación de objetos en fotos mediante inpainting con máscara (MI-GAN), a cualquier resolución.
- Superresolución x4 con denoising ligero (Real-ESRGAN) para fotos.
- Separación de voces e instrumentales en estéreo a 44,1 kHz (MDX-Net Kim_Vocal_2).
- Síntesis de voz en inglés americano y británico a 24 kHz (Kokoro-82M int8) con 15 voces predefinidas.
- Conversión de grafemas a fonemas para palabras desconocidas (G2P basado en BART de una capa).
- Ejecución on-device mediante ONNX Runtime, sin dependencia de PyTorch.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés en TTS y G2P.

## Casos de uso

- Edición de vídeo con cámara lenta: RIFE interpola fotogramas entre dos imágenes consecutivas para generar slow motion fluido sin artefactos, ajustando el timestep entre 0 y 1 según el punto intermedio deseado.
- Limpieza de audio de entrevistas: DeepFilterNet3 reduce ruido de fondo en grabaciones a 48 kHz antes de la mezcla final, usando los coeficientes de filtro profundo para reconstruir la señal.
- Retoque fotográfico con eliminación de objetos: MI-GAN recibe la imagen y una máscara binaria (0 elimina, 255 conserva) y rellena solo la zona marcada, útil para quitar personas o elementos no deseados en fotos de producto.
- Reescalado de imágenes para impresión o archivo: Real-ESRGAN multiplica por cuatro la resolución con denoising ligero, adecuado para material de baja resolución que se va a mostrar en pantallas grandes.
- Karaoke y remezclas: MDX-Net Kim_Vocal_2 separa la pista vocal del acompañamiento en estéreo a 44,1 kHz, permitiendo generar versiones instrumentales o a cappella.
- Locución automatizada en inglés: Kokoro-82M genera voz a 24 kHz con 15 voces y control de velocidad, y el G2P resuelve la pronunciación de nombres propios o términos técnicos no presentes en el léxico.
- Preprocesado en pipelines de edición por lotes: al ser ONNX con opset 17 y tamaños dinámicos, los modelos se pueden encadenar en scripts de procesamiento por lotes sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de equivalencia numérica con los originales: diferencia máxima de 0,07 dB en RIFE respecto a la implementación de referencia, coincidencia dentro de 6e-6 en Real-ESRGAN frente a PyTorch, y muestras idénticas (diferencia máxima 0) en Kokoro respecto al grafo original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser modelos pequeños y en su mayoría fp32, cada uno cabe holgadamente en GPUs de consumo, aunque el conjunto completo no está pensado para cargarse simultáneamente.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, dado el tamaño individual de cada modelo; no se detalla el mínimo exacto.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); la etiqueta gguf sugiere compatibilidad con llama.cpp u Ollama para los artefactos GGUF, aunque la model card no lo detalla.
- Latencia y throughput: no disponibles; solo se indica que la reexportación de RIFE es aproximadamente el doble de rápida que la original.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tellcue models (este repo) | Colección multimedia ONNX | 596.049.920 en total | no disponible | MIT agregada | Hugging Face, 83 descargas |
| andraniksargsyan/migan | Inpainting ONNX | no disponible | no disponible | MIT | Hugging Face |
| onnx-community/Kokoro-82M-v1.0-ONNX | TTS ONNX | 82M | no disponible | Apache-2.0 | Hugging Face |
| hexgrad/Kokoro-82M | TTS | 82M | no disponible | Apache-2.0 | Hugging Face |

La comparativa directa con un único modelo no es posible porque Tellcue models agrega varios modelos de tareas distintas; las alternativas de la tabla son los upstream de algunos de sus componentes.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo pese a la etiqueta `text-generation` y al pipeline declarado; no debe evaluarse como tal.
- La licencia MIT agregada no sustituye a las licencias individuales: MDX-Net Kim_Vocal_2 no lleva licencia propia y UVR declara MIT, lo que conviene verificar antes de uso comercial.
- El TTS y el G2P solo cubren inglés americano y británico; no hay soporte multilingüe documentado.
- Los modelos de visión y audio no reportan sesgos conocidos, pero tampoco se documentan evaluaciones de sesgo o robustez.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí de artefactos visuales o de audio en inpainting, interpolación y separación de fuentes en casos límite.
- No se especifican límites de resolución de entrada más allá de que RIFE requiere H y W múltiplos de 32 dividido por la escala.
- El repositorio tiene 0 likes y 83 descargas, por lo que la validación comunitaria es escasa.
- La fecha de creación (2026-10-22) y actualización (2026-11-06) figuran en el futuro respecto a la información habitual, lo que conviene contrastar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/archgod94/tellcue-models
- Practical-RIFE (hzwer): https://github.com/hzwer/Practical-RIFE
- vs-rife (HolyWu): https://github.com/HolyWu/vs-rife
- DeepFilterNet (Rikorose): https://github.com/Rikorose/DeepFilterNet
- MI-GAN (Picsart AI Research): https://github.com/Picsart-AI-Research/MI-GAN
- MI-GAN ONNX (andraniksargsyan): https://huggingface.co/andraniksargsyan/migan
- Real-ESRGAN (xinntao): https://github.com/xinntao/Real-ESRGAN
- Ultimate Vocal Remover: https://github.com/Anjok07/ultimatevocalremovergui
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Kokoro-82M ONNX (onnx-community): https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- misaki (hexgrad): https://github.com/hexgrad/misaki
- Graphemes to phonemes en_us (PeterReid): https://huggingface.co/PeterReid/graphemes_to_phonemes_en_us
- Graphemes to phonemes en_gb (PeterReid): https://huggingface.co/PeterReid/graphemes_to_phonemes_en_gb
