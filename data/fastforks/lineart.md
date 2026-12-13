# fastforks/lineart

## Resumen

Lineart (fastforks) es un preprocesador de detección de bordes y líneas para ControlNet, empaquetado dentro del ecosistema fastforks. No es un modelo generativo autónomo: implementa el detector `LineartDetector` del paquete `controlnet_aux` (el mismo que usa ComfyUI bajo el nombre "Realistic Lineart"), basado en el generador *informative-drawings* de Chan, Durand e Isola (CVPR 2022). Convierte una fotografía RGB en un mapa de líneas binario que sirve como condicionamiento para pipelines de difusión con ControlNet.

El repositorio es únicamente una model card: no aloja pesos. fastforks descarga los checkpoints originales de `lllyasviel/Annotators` (`sk_model.pth` para la variante `lineart` y `sk_model2.pth` para `lineart-coarse`) y verifica su integridad mediante SHA-256. La arquitectura es una red convolucional pequeña con 3 bloques residuales y normalización de instancia, no un transformer, por lo que el coste computacional es mínimo comparado con los modelos de difusión a los que alimenta.

Su relevancia práctica está en que ofrece una implementación optimizada (backends `portable` y `kernels`) del preprocesador clásico, con métricas de latencia y memoria medidas en una RTX 5060 Ti de 16 GB, y con soporte para `torch.compile` y TensorRT. Está marcado como tier experimental y su licencia de pesos no permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN con 3 bloques residuales y normalización de instancia (informative-drawings) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de cualquier H x W >= 32, múltiplo de 32) |
| Tipos de cuantización | fp16 y fp32 (soporte de TensorRT fp16); no se documentan GGUF ni INT8 |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | código MIT; pesos con LicenseRef-none (sin licencia declarada, uso comercial no permitido) |
| Formato de pesos | `.pth` (PyTorch) descargados desde `lllyasviel/Annotators`; no se alojan en este repo |

## Arquitectura y entrenamiento

El modelo es el generador de *informative-drawings* presentado por Chan, Durand e Isola en CVPR 2022. Se trata de una red convolucional ligera compuesta por 3 bloques residuales con normalización de instancia, diseñada específicamente para transformar fotografías en dibujos de línea. Existen dos variantes: `lineart` (modelo realista, `sk_model.pth`) y `lineart-coarse` (modelo de trazo grueso, `sk_model2.pth`), ambas con los mismos hiperparámetros de red.

El entrenamiento original de informative-drawings emplea pares no emparejados de fotografías y dibujos de línea. La model card de fastforks indica que los datos de entrenamiento de estos checkpoints concretos no están declarados por el autor (lllyasviel/Annotators, ControlNet 1.1). No se documenta RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de extracción de bordes. La innovación de esta distribución no está en el modelo en sí, sino en la implementación: backends `portable` y `kernels` con kernels CUDA propios, verificación de hashes SHA-256 de los pesos y soporte medido de `torch.compile` y TensorRT.

## Capacidades

- Detección de líneas y bordes sobre una imagen RGB de entrada, con salida de un mapa `[H, W]` en el rango [0, 1] donde 1 indica línea.
- Dos variantes de estilo de trazo: `lineart` (realista) y `lineart-coarse` (grueso).
- Preprocesamiento para ControlNet 1.1, junto con otros detectores del ecosistema (line art, HED, PiDiNet, TEED/Anyline; M-LSD además devuelve segmentos de línea recta).
- Entrada de tamaño arbitrario con H x W >= 32, rellenada a múltiplo de 32; probado hasta 1080x1920.
- Backends de ejecución `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y exportación a ONNX + TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un extractor de características visuales.

## Casos de uso

- Preprocesamiento para ControlNet en generación de imágenes: se pasa la foto por `lineart` para obtener el mapa de líneas que condiciona el modelo de difusión y se controla la composición y el trazo del resultado.
- Coloreado de bocetos y cómics: a partir de un dibujo a lápiz se extrae el lineart y se usa como condicionamiento para pipelines de difusión que colorean manteniendo el trazo original.
- Rotoanimación y storyboards: extracción de líneas de fotogramas para generar secuencias de animación o viñetas con estructura controlada.
- Diseño de producto y arquitectura: conversión de fotos de referencia en dibujos de línea para iterar sobre propuestas visuales con modelos generativos.
- Integración en ComfyUI: el modelo corresponde al nodo "Realistic Lineart", por lo que se puede usar directamente en flujos de trabajo de ComfyUI sin código adicional.
- Pipelines de edición de imagen con control estructural: combinado con otros preprocesadores (HED, PiDiNet, TEED) para seleccionar el tipo de borde más adecuado a cada tarea.
- Prototipado rápido en investigación: al ser una CNN pequeña (18,3 ms a 1080x1920 en portable fp16), permite experimentar con condicionamiento por bordes sin coste de GPU significativo.

## Benchmarks y rendimiento

Precisión en el conjunto de test de BSDS500 (200 imágenes, correspondencia de bordes oficial con tolerancia 0,0075 de la diagonal, 99 umbrales, predicciones de 8 bits sin adelgazamiento):

| Variante | Dataset | Original fp32 (ODS / OIS / AP %) | Portable fp32 | Kernels |
|---|---|---|---|---|
| `lineart` | BSDS500 test (200 imágenes) | 50,19 / 52,90 / 38,26 | 50,19 / 52,85 / 38,26 | no disponible |
| `lineart` | BSDS500 test (primeras 75 imágenes) | 49,18 / 52,31 / 36,92 | 49,18 / 52,27 / 36,92 | 49,18 / 52,24 / 36,92 |

Latencia y memoria (sintético, 1080x1920, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Memoria pico portable (MiB alloc / reserved) |
|---|---|---|---|---|---|
| `lineart` | 29,8 | 18,3 | 15,5 | 1,2x | 222 / 284 |
| `lineart-coarse` | 30,4 | 18,3 | 15,4 | 1,2x | 222 / 284 |

Con `torch.compile` y TensorRT a 1024x1024, `lineart` baja a 6,49 ms y 4,80 ms respectivamente (portable: 9,93 ms). El coste de compilación es de aproximadamente 10 s (cold first call de `torch.compile`) y 10,3 s para la construcción de ONNX + engine de TensorRT.

## Requisitos de hardware

- VRAM estimada: unos 0,2 GiB de memoria pico asignada a 1080x1920 (222 MiB allocated, 284 MiB reserved), según medición en RTX 5060 Ti 16 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; probado en RTX 5060 Ti (sm_120). Funciona también en GPUs de gama baja por su reducido tamaño.
- Cabe holgadamente en cualquier GPU de consumo, incluidas las de 4-8 GB de VRAM, e incluso podría ejecutarse en CPU con mayor latencia (no medida en la información disponible).
- Opciones de despliegue: PyTorch nativo (backend `portable`), kernels CUDA propios (backend `kernels`), `torch.compile`, ONNX Runtime y TensorRT. No se documenta soporte de vLLM, llama.cpp ni Ollama, lógicos por otra parte al no ser un modelo de lenguaje.
- Latencia: 18,3 ms a 1080x1920 en portable fp16; 15,5 ms con kernels; 9,35 ms con TensorRT. A 1024x1024, 9,93 ms en portable y 4,80 ms en TensorRT.
- Carga del modelo: 0,16 s en backend portable; primera llamada de 0,02 s.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|
| `lineart` (fastforks) | CNN informative-drawings, realista | Imagen RGB, salida mapa de líneas | Pesos LicenseRef-none; código MIT | No | Hugging Face (solo card), pesos en lllyasviel/Annotators |
| `lineart-coarse` (fastforks) | CNN informative-drawings, trazo grueso | Imagen RGB, salida mapa de líneas | Pesos LicenseRef-none; código MIT | No | Hugging Face (solo card), pesos en lllyasviel/Annotators |
| HED (controlnet_aux) | Detector de bordes holístico | Imagen RGB, salida mapa de bordes | Según controlnet_aux | A verificar | Hugging Face / GitHub |
| PiDiNet (controlnet_aux) | Detector de bordes eficiente | Imagen RGB, salida mapa de bordes | Según controlnet_aux | A verificar | Hugging Face / GitHub |

La comparativa con HED y PiDiNet se limita a la categoría funcional (preprocesadores de ControlNet); no se dispone de métricas comparativas cruzadas en la información proporcionada.

## Limitaciones y advertencias

- Licencia de pesos sin declarar (LicenseRef-none): la model card indica explícitamente que el uso comercial no está permitido. Verificar antes de cualquier despliegue en producción.
- El repositorio no contiene pesos: es solo una model card. Cualquier uso requiere descargar los checkpoints de `lllyasviel/Annotators` y verificar el SHA-256.
- Tier experimental según la propia model card.
- No es un modelo generativo ni de lenguaje: no soporta tool calling, agentes, razonamiento ni conversación. Su única salida es un mapa de líneas.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir falsos positivos o negativos en la detección de bordes en imágenes con texturas complejas o bajo contraste.
- Datos de entrenamiento no declarados para estos checkpoints concretos; el sesgo del modelo depende del dataset original de informative-drawings (fotografías y dibujos no emparejados), no caracterizado en la información disponible.
- Tamaño mínimo de entrada de 32 px y relleno a múltiplo de 32; imágenes muy pequeñas o con relaciones de aspecto extremas pueden degradar la calidad del mapa.
- Sin soporte documentado de cuantización más allá de fp16/fp32; no hay versiones GGUF ni INT8 publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/lineart
- Pesos originales (lllyasviel/Annotators): https://huggingface.co/lllyasviel/Annotators
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original controlnet_aux: https://github.com/huggingface/controlnet_aux
- Fichero de licencia de controlnet_aux (lineart): https://github.com/huggingface/controlnet_aux/blob/b1aac318b15c4e65a21bc516dc236ad4bf593d46/src/controlnet_aux/lineart/LICENSE
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Paper informative-drawings (Chan, Durand, Isola, CVPR 2022): no disponible en la información proporcionada.
