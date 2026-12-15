# CaiYuanhao/PNGAN

## Resumen

PNGAN (Pixel-level Noise-aware GAN) es un modelo de generación adversarial de ruido orientado a la síntesis realista de ruido de cámara y a la restauración de imágenes. Lo desarrolla Yuanhao Cai y colaboradores (NeurIPS 2021, arXiv:2204.02844) y se publica en Hugging Face bajo el identificador `CaiYuanhao/PNGAN`. Resuelve un problema clásico en restauración de imágenes: la falta de pares reales ruido-limpio etiquetados, permitiendo generar ruido realista sobre fotografías limpias para entrenar modelos de denoising.

El repositorio incluye un generador de ruido condicionado por cámara basado en una extensión de SMNet, junto con checkpoints de denoising de MIRNet (SIDD y PolyU), RIDNet (Nam) y un ajuste fino controlado de Restormer sobre SIDD más pares calibrados de PNGAN. El pipeline declarado es `image-to-image` y la librería es PyTorch. El tamaño del repositorio es de 0,9 GB.

Es relevante para equipos que entrenan pipelines de restauración fotográfica o de visión por computador, porque permite aumentar datasets reales con ruido sintético calibrado por perfil de cámara e ISO, y proporciona checkpoints listos para inferencia en tareas de eliminación de ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador adversarial con SMNet condicionado por cámara; checkpoints de denoising MIRNet, RIDNet y Restormer |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (se menciona inferencia FP32 en la evaluación de Restormer) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | model-specific (ver LICENSES.md en el repositorio) |
| Formato de pesos | PyTorch `.pt` y SafeTensors `.safetensors` |

## Arquitectura y entrenamiento

El generador de ruido es una extensión condicionada por cámara de SMNet, entrenada sobre SIDD Medium sRGB. Toma una imagen RGB y un campo de ruido aleatorio, y modela cómo el ruido varía según brillo, color y posición dentro del patrón Bayer 2 × 2. En modo automático utiliza metadatos de cámara e ISO cuando están disponibles y, en caso contrario, estima la intensidad de ruido a partir de la imagen. Se puede fijar un perfil de cámara (por ejemplo `S6-800`) o cambiar la semilla para obtener realizaciones distintas.

El resto de checkpoints corresponden a modelos de denoising conocidos (MIRNet, RIDNet y Restormer). El ajuste fino de Restormer se realizó con 8 GPUs, batch global de 16 y 1.000 pasos: los primeros 850 pasos usaron una probabilidad de muestreo del 37,5% de pares calibrados de PNGAN y los 150 finales pares reales. El archivo SafeTensors contiene los pesos EMA del checkpoint completo. Se reporta una mejora de 0,03081 dB en PSNR sobre SIDD frente al ajuste fino solo con datos reales, en dos semillas emparejadas.

## Capacidades

- Generación de ruido realista de cámara sobre imágenes limpias en sRGB, con control de intensidad mediante `--strength` y de realización mediante semilla.
- Condicionamiento por cámara e ISO a partir de metadatos, con estimación automática de intensidad cuando no hay metadatos.
- Eliminación de ruido (denoising) mediante checkpoints de MIRNet, RIDNet y Restormer.
- Aumento de datos para entrenar modelos de restauración con pares ruido-limpio sintéticos calibrados.
- Procesamiento de parches de imagen (se muestran ejemplos de 256 × 256 píxeles).
- No dispone de capacidades de texto, tool calling, agentes ni multilingües, al ser un modelo de imagen.

## Casos de uso

- Aumento de datasets de denoising: generar pares ruido-limpio realistas sobre fotografías limpias para entrenar o ajustar modelos de restauración cuando no se dispone de capturas reales emparejadas.
- Calibración de pipelines de cámara: simular el comportamiento de ruido de un perfil concreto (cámara e ISO) para evaluar algoritmos de procesado de imagen antes de disponer de hardware.
- Restauración de fotografías en producción: aplicar los checkpoints de MIRNet, RIDNet o Restormer para reducir ruido en imágenes de usuario en flujos de edición o archivo fotográfico.
- Validación de algoritmos de denoising: usar el generador para construir conjuntos de prueba controlados con niveles de ruido conocidos (por ejemplo, RMS de 7,6 a 22,9 en escala de 8 bits según `--strength`).
- Investigación en restauración de imágenes: reproducir experimentos de ajuste fino con mezclas de datos reales y sintéticos, como el ajuste de Restormer sobre SIDD más PNGAN.
- Demo interactiva y evaluación cualitativa: emplear el Space de Hugging Face para comparar visualmente muestras de ruido y resultados de denoising antes de integrar los checkpoints en un pipeline propio.
- Preprocesado en visión por computador: limpiar imágenes ruidosas de entrada antes de tareas posteriores de detección, segmentación o reconocimiento.

## Benchmarks y rendimiento

Resultados de denoising reportados en la model card (PSNR RGB sobre la imagen completa frente a la referencia limpia):

| Ejemplo | Entrada ruidosa | Restaurada |
|---|---:|---:|
| SIDD · `0010-0013.png` | 19,05 dB | 37,69 dB |
| PolyU · `NikonD800_5_125_6400_stair_11_real.png` | 35,58 dB | 36,58 dB |
| Nam · `1024_2560.png` | 33,76 dB | 40,58 dB |

Ajuste fino de Restormer sobre SIDD (validación, 1.280 bloques etiquetados, inferencia FP32):

| Pesos | PSNR SIDD | SSIM |
|---|---:|---:|
| Release oficial de denoising real | 40,01557 dB | 0,960295 |
| Mezcla PNGAN, semilla 2027, paso 1.000 (EMA) | 40,04449 dB | 0,960542 |

Mejora de la mezcla frente al ajuste fino solo con datos reales: 0,03081 dB en PSNR sobre SIDD en dos semillas emparejadas.

Nivel de ruido del generador en el ejemplo de la model card (escala de 8 bits): RMS de 7,6 a 1×, 22,9 a 3× y 24,4 en la captura real de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB y los checkpoints son de tamaño moderado, por lo que la inferencia cabe con holgura en GPUs de consumo.
- GPU recomendadas: no se especifican; el ajuste fino de Restormer se realizó con 8 GPUs, pero no se indica el modelo.
- GPU de consumo: no se detalla compatibilidad concreta; por el tamaño de los pesos es razonable esperar ejecución en GPUs de consumo, aunque no está confirmado en la información disponible.
- Opciones de despliegue: PyTorch (librería declarada), con checkpoints en `.pt` y `.safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | PSNR SIDD (validación) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Restormer (release oficial) | Denoising | SIDD real | 40,01557 dB | no disponible en esta ficha | Checkpoint incluido en el repo |
| Restormer + PNGAN (EMA) | Denoising | SIDD + PNGAN | 40,04449 dB | model-specific | Checkpoint incluido en el repo |
| MIRNet | Denoising | SIDD / PolyU | no disponible | model-specific | Checkpoint incluido en el repo |
| RIDNet | Denoising | Nam | no disponible | model-specific | Checkpoint incluido en el repo |

No se dispone de comparativas con otros generadores de ruido en la información proporcionada.

## Limitaciones y advertencias

- La licencia es `model-specific` y remite a `LICENSES.md`; es necesario revisar ese archivo antes de cualquier uso comercial, ya que las condiciones pueden variar por checkpoint.
- El generador está entrenado sobre SIDD Medium sRGB; su realismo fuera de dominios o cámaras no cubiertas puede degradarse.
- En el ejemplo de la model card, el ajuste por defecto (`--strength 1`) produce ruido más suave que la captura real (RMS 7,6 frente a 24,4), por lo que puede ser necesario calibrar la intensidad.
- La estimación automática de intensidad de ruido depende de metadatos de cámara e ISO; sin ellos, la estimación a partir de la imagen puede ser menos precisa.
- Los resultados de PSNR reportados corresponden a ejemplos concretos y a la validación de SIDD; no deben extrapolarse sin evaluación propia.
- No se han documentado sesgos ni riesgos de alucinación en el sentido de modelos de lenguaje, pero sí existe el riesgo de que el ruido sintético no represente fielmente condiciones de captura reales no vistas.
- No se especifican requisitos mínimos de hardware ni latencias, por lo que el dimensionamiento en producción debe medirse directamente.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/PNGAN
- Paper arXiv: https://arxiv.org/abs/2204.02844
- Paper NeurIPS 2021: https://proceedings.neurips.cc/paper/2021/hash/1a5b1e4daae265b790965a275b53ae50-Abstract.html
- Repositorio GitHub: https://github.com/caiyuanhao1998/PNGAN
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CaiYuanhao/PNGAN
- Dataset: https://huggingface.co/datasets/CaiYuanhao/PNGAN
- Licencias de checkpoints: https://huggingface.co/CaiYuanhao/PNGAN/blob/main/LICENSES.md
- Checkpoint generador: https://huggingface.co/CaiYuanhao/PNGAN/resolve/main/pngan-generator.pt
- Checkpoint MIRNet SIDD: https://huggingface.co/CaiYuanhao/PNGAN/resolve/main/mirnet-sidd.safetensors
- Checkpoint MIRNet PolyU: https://huggingface.co/CaiYuanhao/PNGAN/resolve/main/mirnet-polyu.safetensors
- Checkpoint RIDNet Nam: https://huggingface.co/CaiYuanhao/PNGAN/resolve/main/ridnet-nam.safetensors
- Checkpoint Restormer SIDD: https://huggingface.co/CaiYuanhao/PNGAN/resolve/main/restormer-sidd.safetensors
- Checkpoint de entrenamiento Restormer: https://huggingface.co/CaiYuanhao/PNGAN/resolve/main/restormer-sidd-training.pt
