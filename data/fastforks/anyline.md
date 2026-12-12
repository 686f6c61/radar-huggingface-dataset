# fastforks/anyline

## Resumen

AnyLine es un preprocesador de detección de bordes y line-art pensado para alimentar ControlNets condicionados por líneas dentro de pipelines de generación de imágenes. Desarrollado originalmente por TheMisto.ai como parte de MistoLine, el modelo combina la red de bordes MTEED (arquitectura TEED) con una capa de line-art obtenida por diferencia de gaussianas, eliminando motas pequeñas para producir mapas de línea nítidos. Esta ficha corresponde al empaquetado `fastforks/anyline`, un repositorio que no aloja pesos: descarga los pesos del autor y los verifica mediante SHA-256.

El modelo resuelve la extracción de mapas de borde `[H, W]` en el rango [0, 1] a partir de una única imagen RGB de entrada, con resolución arbitraria siempre que sea múltiplo de 32 y mayor o igual a 32 píxeles. Está orientado a tareas de image-to-image donde la estructura de la imagen de referencia debe preservarse, como el control de composición en modelos de difusión. Su relevancia actual radica en el rendimiento: el backend `kernels` procesa 1080x1920 en 35,0 ms con 648 MiB de memoria pico asignada en una RTX 5060 Ti de 16 GB, frente a los 585 ms del código original.

La información disponible no incluye número de parámetros, longitud de contexto ni idiomas soportados, ya que se trata de un modelo de visión y no de un modelo de lenguaje. La licencia de los pesos es OpenRAIL++-M, que permite uso comercial con restricciones que deben propagarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TEED (MTEED) combinada con line-art por diferencia de gaussianas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp16 (por defecto en GPU), fp32; no se documentan cuantizaciones enteras |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | OpenRAIL++-M (pesos); código del empaquetado MIT |
| Formato de pesos | `.pth` (PyTorch); empaquetado `fastforks` |
| Entrada | una imagen RGB, H x W >= 32, relleno a múltiplo de 32 |
| Salida | mapa de línea/borde `[H, W]` en [0, 1] |
| Backends | `portable`, `kernels` |
| Tarea | edges / edge-detection / line-art / controlnet-preprocessor |

## Arquitectura y entrenamiento

El modelo se apoya en MTEED, una red de detección de bordes basada en la arquitectura TEED cuyos pesos pertenecen a TheMisto.ai. Sobre esa salida se aplica una capa de line-art calculada por diferencia de gaussianas, con eliminación de motas pequeñas, y ambas capas se mezclan en coma flotante siguiendo el procedimiento de TheMistoAI/ComfyUI-Anyline. El resultado es un mapa de líneas nítido adecuado como preprocesador de ControlNets condicionados por línea.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo de visión de este tipo. La model card indica explícitamente que los datos de entrenamiento de MTEED no están declarados. El empaquetado `fastforks` añade una capa de verificación de integridad: descarga los pesos del repositorio del autor y los contrasta contra el SHA-256 registrado en `card.toml`.

## Capacidades

- Detección de bordes y extracción de line-art a partir de una imagen RGB.
- Generación de mapas de línea `[H, W]` en [0, 1] a resolución de entrada, con relleno a múltiplo de 32.
- Preprocesamiento para ControlNets condicionados por línea (line art, HED, PiDiNet, TEED/Anyline).
- Soporte de resolución arbitraria: probado hasta 1080x1920 en fp16.
- Backend `portable` (PyTorch) y backend `kernels` optimizado, con aceleración de 1,3x frente a portable.
- Compatibilidad con `torch.compile` y TensorRT (fp16) para reducir latencia.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes ni capacidades multilingües: es un modelo de visión puro.

## Casos de uso

- Control de composición en generación de imágenes: el mapa de líneas de AnyLine se usa como entrada a un ControlNet de line-art para preservar la estructura de una imagen de referencia en un pipeline de difusión, gracias a su salida nítida y a la eliminación de motas.
- Preprocesado en producción con requisitos de latencia: con 35,0 ms por imagen a 1080x1920 en el backend `kernels`, es adecuado para servicios que procesan lotes de imágenes en tiempo casi real sobre GPU de gama media.
- Edición de imagen guiada por boceto: el modelo convierte una foto o render en un mapa de líneas que sirve de guía estructural para tareas de restilización o recoloreado.
- Integración en ComfyUI: al ser compatible con ComfyUI-Anyline y con `controlnet_aux`, puede insertarse como nodo de preprocesamiento en flujos de trabajo existentes de difusión.
- Extracción de line-art para ilustración y cómic: la combinación de TEED y diferencia de gaussianas produce líneas limpias útiles como base para entintado o vectorización.
- Despliegue en hardware de consumo: con 648 MiB de memoria pico asignada a 1080x1920, cabe en GPUs consumer de 16 GB como la RTX 5060 Ti, lo que permite ejecutarlo en estaciones de trabajo locales.
- Comparación y validación de preprocesadores: al ofrecer paridad verificada con el código original (max |diff| <= 0,002 en CPU fp32), sirve para auditar pipelines que dependen de `controlnet_aux`.

## Benchmarks y rendimiento

Rendimiento en inferencia (RTX 5060 Ti 16 GB, sm_120, fp16 salvo indicación):

| Modelo | Entrada | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Memoria pico asignada/reservada (MiB), portable |
|---|---|---|---|---|---|---|
| anyline | 1080x1920 | 585 | 45,2 | 35,0 | 1,3x | 648 / 702 |
| anyline | 1024x1024 | no disponible | 21,0 | 18,8 | no disponible | 362 / 384 |

Preparación y compilación:

| Modelo | Entrada | Portable (ms) | torch.compile (ms) | TensorRT fp16 (ms) | Compilación en frío (s) | Construcción ONNX + engine (s) |
|---|---|---|---|---|---|---|
| anyline | 1024x1024 | 21,0 | 11,6 | 12,9 | 40,0 | 29,6 |
| anyline | 1080x1920 | 45,2 | 24,6 | 23,7 | 33,3 | 29,3 |

Precisión en BSDS500 (correspondencia de fronteras oficial, tolerancia 0,0075 de la diagonal, 99 umbrales sobre predicciones de 8 bits sin adelgazamiento):

| Variante | Dataset | Original fp32 (ODS/OIS/AP %) | Portable fp32 (ODS/OIS/AP %) | Kernels (ODS/OIS/AP %) |
|---|---|---|---|---|
| anyline | BSDS500 test, 200 imágenes | 48,45 / 52,32 / 36,15 | 49,14 / 52,52 / 36,51 | no disponible |
| anyline | BSDS500 test, primeras 75 imágenes | 45,91 / 50,11 / 33,87 | 46,57 / 49,97 / 34,80 | 46,56 / 49,99 / 34,80 |

Paridad con el código original: en CPU fp32, max |diff| <= 0,002; en GPU fp16, media |diff| <= 0,02 y p99 <= 0,25 sobre la salida `edges`.

## Requisitos de hardware

- VRAM estimada: 648 MiB asignados y 702 MiB reservados a 1080x1920 en fp16; 362/384 MiB a 1024x1024.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), cualquier GPU consumer con al menos 2 GB libres; A100/H100 no son necesarias pero son compatibles.
- Cabe en GPU consumer: sí, con amplio margen en tarjetas de 8 GB o superiores.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels`, `torch.compile`, TensorRT fp16, integración con ComfyUI-Anyline y `controlnet_aux`.
- Latencia: 35,0 ms a 1080x1920 (kernels), 45,2 ms (portable), 23,7 ms (TensorRT fp16); 18,8 ms a 1024x1024 (kernels).
- Arranque: carga de pesos en 0,15-0,17 s; primera llamada en 0,05 s (portable) a 0,52 s (kernels).
- Coste de compilación: 40,0 s en frío con `torch.compile`; 29,6 s para construir ONNX y engine de TensorRT.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anyline (este) | TEED + line-art | RGB, HxW >= 32 | mapa de líneas [0,1] | OpenRAIL++-M | fastforks + TheMistoAI |
| HED | detección de bordes | RGB | mapa de bordes | no disponible en la información | controlnet_aux |
| PiDiNet | detección de bordes | RGB | mapa de bordes | no disponible en la información | controlnet_aux |
| TEED (original) | detección de bordes | RGB | mapa de bordes | no disponible en la información | controlnet_aux |

No se dispone de datos de parámetros ni de benchmarks comparativos de HED, PiDiNet o TEED en la información proporcionada, por lo que la comparación cuantitativa queda limitada a la tabla de rendimiento anterior.

## Limitaciones y advertencias

- El repositorio `fastforks/anyline` no contiene pesos: solo la model card y la lógica de descarga y verificación; sin acceso a los enlaces del autor no es utilizable.
- Los pesos MTEED usan OpenRAIL++-M: el uso comercial está permitido pero con restricciones de uso que deben propagarse; los términos de los datos de entrenamiento no están verificados.
- Los datos de entrenamiento de MTEED no están declarados, lo que impide evaluar sesgos de dominio o de composición del dataset.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un extractor de bordes determinista, el riesgo se limita a artefactos en texturas de bajo contraste o ruido.
- La precisión depende de la resolución: el relleno a múltiplo de 32 puede introducir bordes artificiales en los márgenes si no se recorta la salida.
- El backend `kernels` requiere compilación previa (hasta 40 s en frío con `torch.compile`), lo que penaliza despliegues con arranques frecuentes.
- La paridad con el código original está garantizada en CPU fp32 (max |diff| <= 0,002), pero en GPU fp16 la tolerancia es mayor (p99 <= 0,25).
- No soporta texto, audio ni razonamiento multi-paso: cualquier uso fuera de preprocesamiento de imágenes queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/anyline
- Pesos del autor (MistoLine): https://huggingface.co/TheMistoAI/MistoLine
- Repositorio del empaquetado: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original: https://github.com/huggingface/controlnet_aux (commit `b1aac318b15c`)
- ComfyUI-Anyline: https://github.com/TheMistoAI/ComfyUI-Anyline
- Licencia de los pesos: https://github.com/TheMistoAI/ComfyUI-Anyline/blob/40d7b290fe829d50e4e12e7f34498c2d30913b53/LICENSE
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de verificación `card.toml`: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/edges/models/anyline/card.toml
