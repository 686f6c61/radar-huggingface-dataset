# Buattensorart2/krea2-raw-stripped1.3-qwen3vl-abliterated

## Resumen

`krea2-raw-stripped1.3-qwen3vl-abliterated` es un modelo de generación de imágenes texto-a-imagen (pipeline `text-to-image`) publicado por el usuario Buattensorart2 en Hugging Face, derivado del modelo Krea 2 Raw de Krea AI. El nombre indica que se trata de una variante "abliterated" (sin los mecanismos de rechazo o filtrado del modelo base) y "stripped 1.3", presumiblemente con componentes eliminados del repositorio original, y que incorpora un codificador de texto basado en Qwen3-VL. El repositorio ocupa 35,7 GB y se distribuye en formato safetensors para la librería `diffusers` mediante la clase `Krea2Pipeline`.

El modelo hereda la licencia Krea 2 Community License, con acceso restringido (gated) en el repositorio original de Krea. Es relevante para desarrolladores que quieran explorar variantes sin censura de modelos de difusión de alta calidad, pero su naturaleza derivada y no oficial implica riesgos importantes en cuanto a licencia, seguridad y soporte.

No se dispone de información detallada sobre arquitectura interna, número de parámetros, datos de entrenamiento ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión para texto-a-imagen, pipeline `Krea2Pipeline`; codificador de texto Qwen3-VL según el nombre) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | krea-2-community-license (licencia "other", acceso gated en el original) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 35,7 GB |
| Pipeline | text-to-image |
| Libreria | diffusers |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de parámetros, los datos de entrenamiento ni las técnicas de alineación (RLHF, DPO, etc.) en la información disponible. El modelo se presenta como un pipeline de difusión texto-a-imagen compatible con `diffusers` (`Krea2Pipeline`), derivado de Krea 2 Raw. El sufijo "qwen3vl" sugiere el uso de un codificador de texto multimodal Qwen3-VL, y "abliterated" indica que se han eliminado o neutralizado los mecanismos de rechazo del modelo base, lo que afecta a su comportamiento ante prompts sensibles.

El nombre "stripped1.3" sugiere una versión recortada del repositorio original, probablemente eliminando componentes no necesarios para la inferencia. No hay información sobre el proceso de destilación, fine-tuning o modificación respecto al modelo original.

## Capacidades

- Generación de imágenes a partir de descripciones textuales en inglés, con estilos muy variados (fotografía, ilustración, pixel art, pintura impresionista, etc.), según los ejemplos de la model card.
- Control estilístico mediante prompts descriptivos detallados (texturas, iluminación, composición, paleta de colores).
- Capacidad de renderizar texto y elementos gráficos simples en la imagen (según los ejemplos con iconos pixelados).
- Comportamiento "abliterated": ausencia de rechazo ante prompts que el modelo base podría filtrar.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generación de código.
- Soporte multilingüe: solo inglés según la etiqueta de idioma.

## Casos de uso

- Generación de ilustraciones conceptuales para prototipado de producto: el modelo puede producir imágenes de estilo pictórico o fotorrealista a partir de descripciones detalladas, útil para explorar direcciones visuales antes de encargar arte final.
- Creación de assets con estética retro o pixel art: los ejemplos de la model card muestran capacidad para renderizar escenas con estética de videojuego antiguo, útil para prototipos de juegos indie.
- Exploración artística sin restricciones de contenido: al ser una variante abliterated, permite generar imágenes que el modelo base rechazaría, lo que puede interesar a artistas e investigadores que estudian los límites de los filtros de seguridad.
- Investigación sobre alineación y seguridad en modelos de difusión: comparar las salidas de esta variante con las del modelo base permite estudiar el efecto de los mecanismos de rechazo en la generación.
- Generación de fondos y texturas para diseño gráfico: los prompts de ejemplo incluyen texturas (halftone, low-poly) que pueden usarse como materiales base.
- Prototipado rápido de escenas narrativas: la capacidad de describir composición, iluminación y cámara en el prompt permite generar storyboards o viñetas conceptuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (35,7 GB) sugiere que la carga completa en precisión nativa requiere al menos 36-40 GB de VRAM, aunque no se confirma el desglose por componentes.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es probable que requiera GPUs de gama alta (A100 40/80 GB, H100) para carga completa, aunque no hay datos oficiales.
- Compatibilidad con GPU de consumo: no confirmada; probablemente no cabe en GPUs de 24 GB sin cuantización o carga por componentes.
- Opciones de despliegue: `diffusers` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos de difusión de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-raw-stripped1.3-qwen3vl-abliterated | Difusión texto-a-imagen | no disponible | no disponible | krea-2-community-license | Hugging Face (repo derivado, 0 descargas) |
| Krea 2 Raw (original) | Difusión texto-a-imagen | no disponible | no disponible | krea-2-community-license (gated) | Hugging Face (acceso restringido) |
| Otros modelos de difusión abliterated | Difusión texto-a-imagen | no disponible | no disponible | variable | Hugging Face (comunidad) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo derivado no oficial: publicado por un usuario de la comunidad (Buattensorart2), no por Krea AI. No hay garantía de calidad, soporte ni mantenimiento.
- Licencia restrictiva: hereda la Krea 2 Community License, con términos específicos y política de uso aceptable. El uso comercial puede estar restringido o requerir condiciones adicionales; consultar el PDF de la licencia antes de cualquier uso en producción.
- Acceso gated en el original: el modelo base requiere aceptar la licencia y la política de uso; esta variante derivada no exime de esas obligaciones.
- Variante "abliterated": la eliminación de mecanismos de rechazo aumenta el riesgo de generar contenido inapropiado, dañino o ilegal. No es apta para despliegues públicos sin filtros adicionales.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar detalles incoherentes, anatomías incorrectas o texto ilegible.
- Solo inglés: los prompts en otros idiomas pueden degradar la calidad de la generación.
- Sin benchmarks ni documentación técnica: no hay datos verificables de rendimiento, lo que dificulta la evaluación objetiva.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- Tamaño de 35,7 GB: requiere infraestructura de GPU significativa y almacenamiento considerable.
- Fecha de creación futura (2026-12-20): dato anómalo que puede indicar errores de metadatos o del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Buattensorart2/krea2-raw-stripped1.3-qwen3vl-abliterated
- Licencia Krea 2 Community License: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Política de uso aceptable de Krea 2: https://www.krea.ai/krea-2-use-policy
- Repositorio de Krea 2 en GitHub: https://github.com/krea-ai/krea-2
