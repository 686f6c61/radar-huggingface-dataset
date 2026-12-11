# Mr-J-369/SDXL-MNN

## Resumen

SDXL-MNN es una conversión del modelo de difusión Stable Diffusion XL (SDXL) al formato MNN, el motor de inferencia ligero desarrollado por Alibaba para ejecución en dispositivos. Lo publica el usuario Mr-J-369 en Hugging Face bajo licencia Apache 2.0, con el objetivo declarado de habilitar generación de imágenes texto-a-imagen directamente en teléfonos móviles, sin depender de servidores ni de GPU de escritorio.

El modelo no introduce pesos nuevos ni un entrenamiento propio: se trata de un empaquetado del SDXL original orientado a inferencia on-device. La innovación práctica está en el soporte de *chunking* del codificador de texto, que amplía la ventana de condicionamiento de 75 a 231 tokens, y en el uso de aceleración por CPU y GPU OpenCL (sin soporte de Vulkan). El repositorio ocupa 20,6 GB, coherente con los pesos de SDXL en precisión completa.

Es relevante para desarrolladores interesados en llevar generación de imágenes a Android y otros entornos móviles con MNN, aunque el proyecto es de autoría individual, tiene cero descargas registradas y una documentación mínima, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (UNet + VAE + doble codificador de texto CLIP), empaquetada en formato MNN |
| Parametros totales | no disponible (SDXL base ronda los 2.600 M en la UNet, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 231 tokens de condicionamiento de texto (frente a 75 del SDXL estándar, gracias al chunking) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (repositorio de 20,6 GB) |

## Arquitectura y entrenamiento

La ficha no documenta ningún entrenamiento propio. SDXL-MNN es una conversión de SDXL, un modelo de difusión latente que combina una UNet para el proceso de denoising, un VAE para codificar y decodificar imágenes en el espacio latente y dos codificadores de texto CLIP (uno para el prompt principal y otro para el secundario). El autor no detalla el dataset de entrenamiento original ni si aplicó fine-tuning, RLHF o ajustes posteriores; se asume que los pesos son los de SDXL sin modificaciones sustanciales.

La particularidad técnica es el empaquetado en MNN y el soporte de *chunking* del texto: en lugar de truncar el prompt a 75 tokens, el modelo procesa hasta 231 tokens concatenando fragmentos de condicionamiento. Esto permite prompts más largos y descriptivos, aunque no se especifica cómo se combinan las representaciones resultantes ni el impacto en la fidelidad de la generación.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante difusión latente.
- Prompts largos de hasta 231 tokens gracias al chunking del codificador de texto.
- Inferencia en dispositivos móviles con CPU y GPU OpenCL.
- Ejecución local sin conexión a servidores externos.
- Integración con la aplicación Fancy-Ai del autor mediante importación de archivos .zip.
- No se documentan capacidades de edición de imagen, inpainting, controlnet, tool calling ni razonamiento multimodal.

## Casos de uso

- Generación de imágenes offline en móvil: la aplicación Fancy-Ai importa el archivo .zip del modelo y ejecuta la inferencia en el propio teléfono, útil en entornos sin conectividad o con requisitos de privacidad.
- Prototipado de apps de creación visual: desarrolladores que quieran integrar generación de imágenes en una app Android pueden usar MNN como runtime y este repositorio como pesos de partida.
- Prompts descriptivos largos: el soporte de 231 tokens permite escenas con múltiples sujetos, estilos y composición detallada sin truncar el texto.
- Demostraciones y pruebas de concepto: al ser Apache 2.0, se puede usar en pruebas internas y demos sin coste de licencia, siempre que se valide la calidad del empaquetado.
- Investigación sobre inferencia on-device: sirve como referencia para medir el rendimiento de SDXL en CPU/OpenCL móvil y comparar con otras conversiones (Core ML, NCNN, etc.).
- Generación de assets para juegos o UI en dispositivos de gama media: si el rendimiento lo permite, se pueden crear iconos, texturas o ilustraciones directamente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no disponible. El repositorio ocupa 20,6 GB, lo que sugiere pesos en precisión alta; en móvil requerirá almacenamiento abundante y posiblemente cuantización previa (no documentada).
- GPU recomendadas: no se especifican. El autor indica CPU y GPU OpenCL; **Vulkan no está soportado**.
- Compatibilidad con GPU de consumo: no confirmada. Está pensado para GPU integradas de móvil vía OpenCL, no para A100, H100 ni RTX 4090.
- Opciones de despliegue: runtime MNN y la app Fancy-Ai (importación de .zip en Aura → Models). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SDXL-MNN | SDXL convertido a MNN | 231 tokens (chunking) | Apache 2.0 | Hugging Face, app Fancy-Ai |
| SDXL original (Stability AI) | Difusión latente | 75 tokens | CreativeML Open RAIL++-M | Hugging Face, múltiples runtimes |
| SDXL-Turbo | Difusión latente destilada | 75 tokens | Stability AI Community License | Hugging Face |
| Conversiones Core ML / NCNN de SDXL | SDXL empaquetado | 75 tokens (habitual) | Según el conversor | Repositorios de la comunidad |

No se dispone de datos de rendimiento comparativo para SDXL-MNN; la comparación se limita a aspectos de formato, licencia y contexto de texto.

## Limitaciones y advertencias

- Proyecto de autor individual con cero descargas y documentación mínima; no hay garantías de mantenimiento ni de calidad del empaquetado.
- No se documentan sesgos del modelo; al derivar de SDXL, hereda los sesgos conocidos de sus datos de entrenamiento (representación demográfica, estereotipos visuales).
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes, anatomía incorrecta o texto ilegible.
- Soporte limitado de plataformas: solo CPU y GPU OpenCL; Vulkan no está soportado, lo que excluye muchos dispositivos Android modernos.
- No se especifican cuantizaciones ni requisitos de memoria, lo que dificulta planificar el despliegue.
- La licencia Apache 2.0 del repositorio no exime de revisar las condiciones de los pesos originales de SDXL si se redistribuye el modelo.
- Idiomas soportados no disponibles; el comportamiento multilingüe dependerá de los codificadores CLIP de SDXL.
- Fecha de creación futura (2026) en los metadatos, lo que puede indicar datos inconsistentes en la publicación.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-J-369/SDXL-MNN
- Repositorio de la app Fancy-Ai: https://github.com/Mr-J-369/Fancy-Ai
