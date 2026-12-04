# moonbox-dev/TRELLIS-text-xlarge-TensorRT

## Resumen

TRELLIS-text-xlarge-TensorRT es una compilación a TensorRT del modelo TRELLIS text-conditioned en su variante xlarge, desarrollado originalmente por Microsoft y empaquetado por moonbox-dev para GPUs NVIDIA RTX. El modelo resuelve la tarea de text-to-3D: a partir de un prompt de texto genera una malla 3D con colores por vértice. La relevancia de esta versión concreta radica en que sustituye el pipeline PyTorch original por motores TensorRT precompilados, lo que reduce el tiempo de inferencia por malla y elimina la dependencia de PyTorch en tiempo de ejecución.

La arquitectura subyacente de TRELLIS combina flow matching sobre representaciones latentes estructuradas (SLAT, structured latents) y voxels dispersos, con decodificadores separados para la estructura y la apariencia y una extracción de malla mediante FlexiCubes. El repositorio empaqueta los motores en precisión fp16 junto con un runner basado en numpy, TensorRT y Polygraphy, y scripts de pipeline que completan el resto del proceso.

Esta ficha describe la compilación TensorRT; los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, alineamiento) no están disponibles en la información proporcionada y se remiten al modelo original de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre latentes estructurados (SLAT) y voxels dispersos, con decodificadores de estructura y apariencia y extracción de malla FlexiCubes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-3D; entrada de texto vía tokenizador CLIP) |
| Tipos de cuantizacion | fp16 (única precisión publicada en este repo) |
| Idiomas soportados | no disponible (condicionamiento de texto mediante CLIP) |
| Licencia | MIT |
| Formato de pesos | Motores TensorRT (`.engine`) más scripts Python, tablas FlexiCubes (`.npz`) y tokenizador (`.json`); no se distribuyen safetensors ni GGUF |
| Modelo base | microsoft/TRELLIS-text-xlarge |
| Libreria | tensorrt |
| Tamano del repo | 5.7 GB |
| Compatibilidad de hardware | Ampere y posteriores (RTX 30, 40 y 50 series), motores hardware-compatible |
| Compatibilidad de version | TensorRT 10.x desde 10.13 (runtime lean) |
| Dependencias de ejecucion | tensorrt-cu12 >=10.13,<11, tensorrt-lean-cu12 >=10.13,<11, polygraphy, numpy |

## Arquitectura y entrenamiento

El modelo base TRELLIS emplea flow matching para generar representaciones 3D latentes. El pipeline se descompone en varias etapas: un codificador de texto CLIP (`clip.engine`), flujos de difusión/flow matching para la estructura dispersa (`ss_flow_0` a `ss_flow_2`) y para los latentes estructurados (`slat_flow_0` a `slat_flow_3`), un decodificador de estructura (`ss_dec.engine`) y un decodificador de malla (`mesh_dec.engine`) que emplea FlexiCubes para extraer la superficie final con colores por vértice. Los flujos están divididos en varios motores según los ficheros `ss_flow_split.json` y `slat_flow_split.json`.

Esta compilación concreta no aporta cambios de arquitectura ni de entrenamiento: es una conversión de los grafos ONNX fp16 del modelo original a motores TensorRT. Los motores se construyen como hardware-compatible (Ampere y posteriores) y version-compatible (cualquier TensorRT 10.x desde 10.13), lo que implica una ligera pérdida de velocidad frente a un motor compilado para una GPU concreta, pero evita recompilaciones. El runner `trt_runner.py` ejecuta los motores sin PyTorch, usando únicamente TensorRT, Polygraphy y numpy. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni procesos de RLHF/DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de mallas 3D con colores por vértice a partir de un prompt de texto (pipeline text-to-3D).
- Condicionamiento de texto mediante codificador CLIP empaquetado como motor TensorRT.
- Generación de estructura 3D mediante voxels dispersos y latentes estructurados (SLAT).
- Extracción de superficie con FlexiCubes a partir del decodificador de malla.
- Ejecución sin PyTorch en inferencia (solo TensorRT, Polygraphy y numpy).
- Compatibilidad con GPUs Ampere y posteriores (RTX 30, 40 y 50 series) sin recompilar motores.
- No se documentan capacidades de tool calling, agentes, visión 2D, audio ni modo de razonamiento; el modelo es específicamente text-to-3D.

## Casos de uso

- Prototipado rápido de assets 3D: generar mallas con color a partir de descripciones textuales para previsualizar conceptos en estudios de videojuegos o animación, aprovechando los tiempos de inferencia de 33-42 s por malla medidos en fp16.
- Integración en pipelines de producción sin PyTorch: al ejecutarse solo con TensorRT y Polygraphy, encaja en entornos donde instalar PyTorch es problemático (contenedores ligeros, servicios con dependencias restringidas).
- Despliegue en estaciones de trabajo con RTX: los motores hardware-compatible permiten distribuir un único build a equipos con RTX 30, 40 y 50 series sin recompilar por GPU.
- Generación por lotes de variaciones de un objeto: el pipeline acepta prompts de texto y produce mallas independientes, útil para aumentar datasets 3D sintéticos o generar variaciones de un mismo concepto.
- Previsualización en herramientas de diseño: dado el coste de inferencia (decenas de segundos), sirve para generar borradores 3D que luego se refinan manualmente en software de modelado.
- Evaluación comparativa de precisión: los benchmarks incluidos (IoU de voxels, F-score de malla, SNR de latentes) permiten validar que la compilación TensorRT mantiene la calidad respecto a ONNX fp16 antes de adoptarla en producción.

## Benchmarks y rendimiento

Datos publicados en la model card para el build fp16 (tres valores por métrica, presumiblemente por etapa o configuración; la model card no detalla el desglose). Se comparan con la referencia ONNX fp16 cuando está disponible.

| Metrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| Voxel IoU (teacher forced) | 0.9994 / 0.9992 / 0.987 | 0.9997 / 1.000 / 0.989 |
| Latent SNR (dB) | 56.1 / 57.3 / 55.1 | 60.6 / 59.4 / 58.8 |
| Latent SNR, suelo (dB) | 58.5 / 56.2 / 52.9 | no disponible |
| Mesh F-score @0.005 | 0.9998 / 0.9995 / 0.977 | 0.9998 / 0.9995 / 0.977 (mismos valores) |
| End-to-end | 0.979 / 0.996 / 0.929 | no disponible |
| Tiempo de inferencia por malla | 36 / 33 / 42 s | 49 / 43 / 53 s |

La compilación TensorRT reduce el tiempo de inferencia entre un 13 y un 27 % respecto a ONNX fp16, con una ligera pérdida de SNR en latentes (del orden de 3-4 dB en dos de los tres valores) y valores de IoU y F-score prácticamente idénticos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 5.7 GB y los motores suman aproximadamente 5.4 GB en disco, por lo que se recomienda al menos 8 GB de VRAM para cargar todos los motores en fp16 (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: NVIDIA Ampere o posterior; RTX 30, 40 y 50 series según la model card. No se mencionan A100 ni H100, aunque al ser Ampere-compatible deberían funcionar.
- Cabe en GPU de consumo: sí, en RTX 30/40/50 series según la compatibilidad declarada.
- Opciones de despliegue: TensorRT 10.x (desde 10.13) con runtime lean, Polygraphy y numpy; no se soportan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 36 / 33 / 42 s de inferencia por malla en el build fp16 (frente a 49 / 43 / 53 s en ONNX fp16). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| TRELLIS-text-xlarge-TensorRT (este) | Text-to-3D, compilado TensorRT | no disponible | no disponible | MIT | Motores TensorRT | 33-42 s por malla; sin PyTorch en inferencia |
| microsoft/TRELLIS-text-xlarge | Text-to-3D original | no disponible | no disponible | MIT (según repo base) | PyTorch / ONNX | Referencia de calidad; 43-53 s por malla en ONNX fp16 |
| Otros modelos text-to-3D | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La compilación es específica de NVIDIA: no funciona en GPUs AMD, Intel ni en CPU.
- Requiere TensorRT 10.x desde 10.13; versiones anteriores no son compatibles con los motores.
- Los motores hardware-compatible pierden algo de velocidad frente a builds específicos por GPU, según advierte el propio autor.
- La pérdida de SNR en latentes respecto a ONNX fp16 (hasta ~3-4 dB en dos valores) puede afectar a la fidelidad en casos exigentes; conviene validar con los benchmarks incluidos antes de producción.
- No se distribuyen pesos en safetensors ni GGUF, lo que impide reutilizar el modelo fuera del ecosistema TensorRT o recompilarlo con otras herramientas sin partir del modelo base de Microsoft.
- No hay información sobre sesgos, composición del dataset ni riesgos de alucinación del modelo base en la documentación proporcionada.
- La licencia MIT del empaquetado no exime de revisar las licencias de los componentes incluidos (CLIP, FlexiCubes, TRELLIS), cuyos textos se distribuyen en el repo (`LICENSE-CLIP.txt`, `LICENSE-FlexiCubes.txt`, `LICENSE-TRELLIS.txt`).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.
- La fecha de creación del repo (2026-12-02) es posterior a la fecha habitual de referencia; verificar la vigencia de los enlaces antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/TRELLIS-text-xlarge-TensorRT
- Modelo base: https://huggingface.co/microsoft/TRELLIS-text-xlarge
- Paper referenciado (arXiv:2412.01506): https://arxiv.org/abs/2412.01506
- Ficheros de licencia incluidos: `fp16/LICENSE-CLIP.txt`, `fp16/LICENSE-FlexiCubes.txt`, `fp16/LICENSE-TRELLIS.txt` (en el repositorio)
