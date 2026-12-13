# Comfy-Org/PAN2

## Resumen

PAN2 es un modelo de generación de vídeo a partir de texto (text-to-video) desarrollado originalmente por IFM y redistribuido por Comfy-Org en formato de archivo único para su uso directo en ComfyUI. El repositorio `Comfy-Org/PAN2` no contiene los pesos originales en su formato nativo, sino una reorganización de los ficheros del modelo base `IFM/PAN2` y su variante acelerada `IFM/FastPAN2`, empaquetados como safetensors listos para colocarse en las carpetas de modelos de ComfyUI.

El modelo se distribuye junto con dos componentes auxiliares: un text encoder basado en Qwen 3.5 de 9B parámetros (en precisión bf16 o int8 con rotación de convolución) y el VAE de Wan 2.2, lo que sitúa a PAN2 en la estirpe de los modelos de difusión para vídeo que combinan un encoder de lenguaje grande con un autoencoder temporal. El repositorio ocupa 152 GB, lo que refleja la inclusión de múltiples variantes de pesos (bf16 e int8) para el modelo de difusión y el text encoder.

Su relevancia actual reside en la accesibilidad: al publicarse bajo licencia Apache 2.0 y con formatos empaquetados para ComfyUI, permite a desarrolladores e investigadores ejecutar generación de vídeo de alta calidad en flujos de trabajo locales sin depender de APIs propietarias. La existencia de una variante FastPAN2 y de un workflow denominado "World Model" sugiere un enfoque orientado a la generación de vídeo coherente con dinámicas de escena, aunque la información pública disponible sobre su arquitectura interna es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (text-to-video); detalles internos no disponibles |
| Parámetros totales | No disponible (el text encoder Qwen 3.5 tiene 9B; el modelo de difusión no especifica) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 e int8 con rotación de convolución (convrot) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único para ComfyUI) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo de difusión. Por los componentes que lo acompañan se puede inferir que sigue el patrón habitual de los modelos de vídeo contemporáneos: un text encoder de gran tamaño (Qwen 3.5 de 9B parámetros) que codifica las instrucciones textuales, un modelo de difusión que genera los latentes de vídeo y un VAE (el de Wan 2.2) que decodifica esos latentes en fotogramas. La presencia de una variante int8 con "convrot" indica una técnica de cuantización con rotación aplicada a capas convolucionales para reducir el error de cuantización.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La existencia de FastPAN2 apunta a una optimización de velocidad de inferencia, pero se desconoce el método concreto empleado para lograrla.

## Capacidades

- Generación de vídeo a partir de descripciones textuales (pipeline text-to-video).
- Generación de vídeo con coherencia temporal, orientada a escenas con dinámicas de mundo (workflow "World Model").
- Variante acelerada (FastPAN2) para reducir tiempos de inferencia.
- Integración nativa con ComfyUI mediante archivos de difusión, text encoder y VAE separados.
- Soporte de cuantización int8 para reducir requisitos de memoria.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito, al tratarse de un modelo generativo de vídeo.

## Casos de uso

- Prototipado de vídeo generativo en local: un desarrollador puede descargar los safetensors y colocarlos en las carpetas de ComfyUI para generar clips a partir de prompts sin depender de servicios en la nube, gracias a la licencia Apache 2.0 y al empaquetado listo para usar.
- Creación de contenido para redes sociales: el modelo permite generar clips cortos a partir de descripciones textuales, y la variante FastPAN2 reduce el tiempo de iteración cuando se necesitan múltiples versiones de un mismo concepto.
- Previsualización de storyboards: estudios y creadores pueden generar borradores animados de escenas antes de producir el metraje final, usando el workflow de ComfyUI para encadenar prompts y ajustar parámetros.
- Investigación en generación de vídeo: al ser un modelo abierto con pesos en safetensors, sirve como base para experimentos de fine-tuning, análisis de latentes o comparación de técnicas de cuantización (bf16 frente a int8 convrot).
- Simulación de entornos para robótica o videojuegos: el workflow "World Model" sugiere su uso para generar secuencias visuales coherentes que sirvan como datos sintéticos o entornos de prueba.
- Educación y divulgación: generación de material audiovisual explicativo a partir de texto, con la ventaja de poder ejecutarse en infraestructura propia y sin restricciones de uso comercial derivadas de la licencia.
- Integración en pipelines de postproducción: los archivos pueden cargarse en ComfyUI y combinarse con nodos de upscaling, interpolación o edición para insertar clips generados en flujos de trabajo profesionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 152 GB, pero en inferencia solo se carga una variante del modelo de difusión (bf16 o int8) junto con el text encoder y el VAE.
- La variante int8 con convrot reduce el uso de VRAM frente a bf16, aunque no se especifican cifras exactas de memoria.
- El text encoder Qwen 3.5 de 9B en bf16 requiere aproximadamente 18 GB de VRAM por sí solo; en int8 se reduce a alrededor de 9 GB, estimación orientativa no confirmada por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los componentes, se requiere una GPU con al menos 24 GB de VRAM para las variantes int8, y 40 GB o más para bf16.
- No se confirma que quepa en GPU de consumo como la RTX 4090 (24 GB) en configuración bf16; la variante int8 podría ser viable con optimizaciones de offloading.
- Opciones de despliegue: ComfyUI es el entorno principal documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de vídeo de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAN2 (Comfy-Org) | Difusión text-to-video | No disponible | No disponible | Apache 2.0 | Hugging Face, ComfyUI |
| Wan 2.2 | Difusión text-to-video | No disponible | No disponible | No disponible | Hugging Face (VAE usado por PAN2) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables que permitan una comparación cuantitativa rigurosa. El único vínculo documentado es el uso del VAE de Wan 2.2 como componente de decodificación.

## Limitaciones y advertencias

- La información pública sobre arquitectura, entrenamiento y rendimiento es muy escasa; no se pueden evaluar sesgos ni calidad de forma fundamentada.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir artefactos, incoherencias temporales o contenido no solicitado.
- No se documentan los idiomas soportados por el text encoder en el contexto de este modelo; el rendimiento multilingüe es desconocido.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificarse también respecto al modelo base original (IFM/PAN2) y a los componentes de terceros (Qwen 3.5 y Wan 2.2 VAE), cuyas licencias no se detallan en la información disponible.
- El repositorio es una redistribución para ComfyUI, no los pesos originales; actualizaciones o correcciones deben buscarse en los repositorios de IFM.
- El tamaño del repo (152 GB) implica requisitos de almacenamiento considerables y descargas largas.
- No hay garantías de soporte ni mantenimiento por parte de Comfy-Org más allá del empaquetado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Comfy-Org/PAN2
- Modelo original: https://huggingface.co/IFM/PAN2
- Variante acelerada: https://huggingface.co/IFM/FastPAN2
- Workflow FastPAN2 World Model: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_fastpan2.json
- Repositorio de ComfyUI: https://github.com/Comfy-Org/ComfyUI
