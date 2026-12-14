# DXTO/KomaTrans-Models

## Resumen

KomaTrans-Models es un repositorio de modelos de visión diseñados para ejecutarse en el dispositivo (on-device) dentro de KomaTrans, una aplicación de traducción de manga offline que funciona sobre la NPU Snapdragon de Qualcomm. El repositorio lo publica el usuario DXTO bajo licencia Apache 2.0 y contiene, en el momento de su publicación, un único artefacto: `lama.dlc`, una versión del modelo LaMa (Large Mask Inpainting) empaquetada en formato DLC (Deep Learning Container) de Qualcomm QNN.

El modelo resuelve una tarea muy concreta dentro del pipeline de traducción de manga: el inpainting o borrado del texto original de los bocadillos (speech bubbles) antes de superponer la traducción. LaMa es una arquitectura de inpainting basada en convoluciones rápidas con transformada de Fourier (FFC/FFT) que rellena las regiones enmascaradas con contenido coherente con el contexto visual, en este caso a una resolución de trabajo de 320×320 píxeles.

La relevancia de este repositorio es fundamentalmente de despliegue: no se distribuye un modelo entrenado desde cero ni pesos en formato estándar (safetensors, GGUF), sino un binario DLC compilado para el backend Hexagon HTP de Qualcomm (arquitecturas V79, V81 y V85), pensado para generar en el propio dispositivo una caché de contexto mediante `qnn-context-binary-generator`. Esto lo hace útil para desarrolladores que quieran integrar inpainting de manga en aplicaciones Android sin conexión y con aceleración NPU, pero no para entrenamiento, fine-tuning ni investigación sobre la arquitectura LaMa en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LaMa (inpainting con convoluciones FFC/FFT), empaquetada en DLC de Qualcomm QNN |
| Parametros totales | no disponible (el artefacto pesa 104.997.288 bytes, ~105 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 320×320) |
| Tipos de cuantizacion | no disponible (se distribuye un DLC compilado; la cuantización depende del backend QNN/HTP) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | DLC (Qualcomm QNN), compilable a caché de contexto Hexagon HTP (V79/V81/V85) |

## Arquitectura y entrenamiento

El artefacto distribuido es LaMa, un modelo de inpainting de imágenes presentado originalmente por Samsung AI Center en el trabajo "Resolution-robust Large Mask Inpainting with Fourier Convolutions". La arquitectura combina una red generadora con convoluciones rápidas de Fourier (FFC) que permiten un campo receptivo global, lo que resulta adecuado para rellenar regiones grandes (como un bocadillo de texto completo) usando el contexto visual de la página. En este repositorio el modelo se ha fijado a una resolución de entrada de 320×320 píxeles, coherente con el uso en pantallas de manga en dispositivos móviles.

No se proporciona información sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si hubo ajuste fino específico para manga. El modelo se distribuye ya entrenado y convertido a DLC mediante el toolchain de Qualcomm; el README indica que el DLC es "architecture-independent" y que la compilación a caché de contexto para el Hexagon HTP se realiza en el propio dispositivo con `qnn-context-binary-generator`. No se documentan innovaciones de decodificación, atención lineal ni técnicas de optimización más allá de la compilación para NPU.

## Capacidades

- Inpainting de imágenes: rellena regiones enmascaradas de una página de manga con contenido visual coherente, orientado al borrado de texto en bocadillos.
- Procesamiento de imagen a 320×320 píxeles por pasada.
- Ejecución on-device en NPU Qualcomm Hexagon (V79, V81, V85) mediante QNN.
- Funcionamiento offline: no requiere conexión de red ni servicios en la nube.
- Generación de caché de contexto en el dispositivo con `qnn-context-binary-generator`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá del inpainting de imagen.

## Casos de uso

- Traducción de manga offline en Android: el modelo se integra en KomaTrans para borrar el texto original de los bocadillos antes de superponer la traducción, funcionando sin conexión y con aceleración NPU.
- Limpieza de páginas escaneadas: eliminar texto incrustado en imágenes de cómic o manga para su reutilización en edición o reedición.
- Preprocesado en pipelines de OCR y traducción: el inpainting del texto original facilita el trabajo posterior de reconocimiento y sustitución de texto en aplicaciones de lectura.
- Aplicaciones de accesibilidad: adaptar manga a lectores que necesitan texto sustituido o ampliado, borrando el original y recolocando el nuevo.
- Prototipado en dispositivos Snapdragon: sirve como referencia para desarrolladores que quieran compilar y ejecutar modelos de inpainting en la NPU Hexagon con QNN.
- Edición de imágenes de cómic en movilidad: eliminar rótulos o marcas de agua en ilustraciones de forma local, sin subir imágenes a servidores externos.
- Investigación de despliegue en NPU: permite medir el rendimiento de LaMa compilado para HTP en distintos chips Snapdragon (V79/V81/V85) y comparar latencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no disponible; el artefacto DLC ocupa ~105 MB y la caché de contexto generada en el dispositivo puede añadir espacio adicional no especificado.
- NPU: Qualcomm Hexagon HTP en arquitecturas V79, V81 y V85 (Snapdragon de gama alta reciente).
- GPU: no aplica; el modelo está compilado para el backend HTP de Qualcomm, no para CUDA ni ROCm.
- Consumer GPU: no procede; está pensado para ejecución en móvil con NPU Snapdragon.
- Opciones de despliegue: QNN (Qualcomm AI Engine Direct), `qnn-context-binary-generator` para generar la caché de contexto en el dispositivo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomaTrans-Models (LaMa DLC) | Inpainting LaMa | 320×320 | DLC QNN | Apache 2.0 | Hugging Face (DXTO/KomaTrans-Models) |
| LaMa original (Samsung AI Center) | Inpainting LaMa | Resolución variable | PyTorch | Apache 2.0 (según repo original) | GitHub / pesos públicos |
| Modelos de inpainting genéricos (p. ej. Stable Diffusion inpainting) | Difusión | 512×512 o superior | safetensors / ckpt | Varía según modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de visión; no procesa texto ni lenguaje, por lo que no debe evaluarse como modelo de lenguaje.
- El inpainting está fijado a 320×320 píxeles; páginas de manga de alta resolución requerirán redimensionado o parcheado, con posible pérdida de detalle.
- No se documenta el dataset de entrenamiento ni posibles sesgos; al ser un modelo de imagen, los sesgos se manifestarían en el contenido generado al rellenar regiones.
- Riesgo de artefactos o alucinación visual: el modelo puede inventar trazos o tramas al rellenar zonas grandes, especialmente en bocadillos extensos.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto está compilado para QNN/Hexagon; su uso fuera de Snapdragon no está soportado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un único archivo; no hay garantía de mantenimiento ni de soporte.
- No se especifican idiomas ni regiones compatibles más allá de la etiqueta "region:us" del repositorio.
- Para producción conviene validar la calidad del inpainting en el estilo concreto de manga objetivo y verificar la compatibilidad del DLC con la versión de QNN del dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/DXTO/KomaTrans-Models
- Paper de LaMa (Samsung AI Center): https://arxiv.org/abs/2109.07161
- Repositorio original de LaMa: https://github.com/advimman/lama
- Documentación de Qualcomm QNN: https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct
