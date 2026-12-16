# jaygensi/dreamshaper-xl-v2-turbo-1024-hands-npu

## Resumen

`jaygensi/dreamshaper-xl-v2-turbo-1024-hands-npu` es una conversión a binarios de contexto QNN del modelo de difusión DreamShaper XL v2 Turbo (fine-tune de Stable Diffusion XL base 1.0 creado por Lykon), preparada por el usuario jaygensi para ejecutarse en la NPU Hexagon de los chips Snapdragon recientes. Incluye un LoRA de la familia SDXL slider (`ntc-ai/SDXL-LoRA-slider.nice-hands`, licencia MIT) fusionado en los pesos del UNet a fuerza 2.0 antes de la conversión, por lo que no puede desactivarse.

El interés de esta variante concreta es que compila los grafos para una latente de 128x128, es decir, imágenes de 1024x1024 píxeles, frente a las builds de 768 píxeles del mismo autor. Se distribuye como un zip por generación de chip (Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5), cada uno con seis ficheros `.bin` cuantizados en w8a16 (entradas y salidas en punto fijo de 16 bits). Está pensada para la opción de imagen "NPU XL" de la aplicación Android LATAS, aunque cualquier runtime que cargue binarios de contexto QNN y respete el contrato de entrada/salida descrito puede ejecutarla.

El modelo es experimental y con muy poca validación: solo se ha ejecutado una imagen en un Galaxy Z Fold 5 (Snapdragon 8 Gen 2), sin simulación a esta resolución y sin mediciones de memoria. El repositorio ocupa 15,2 GB y tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de SDXL (difusión latente) partido en tres grafos, más dos codificadores de texto CLIP y un VAE; compilado a binarios de contexto QNN para NPU Hexagon |
| Parametros totales | UNet de 2,6 B parámetros; total del pipeline no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de texto limitada a 77 tokens por codificador |
| Tipos de cuantizacion | w8a16 (pesos de 8 bits, activaciones en punto fijo de 16 bits con escala y offset) |
| Idiomas soportados | no disponible (el prompt de CLIP es principalmente inglés) |
| Licencia | openrail++ (el LoRA fusionado es MIT) |
| Formato de pesos | binarios de contexto QNN (`.bin`) empaquetados en zip por chip; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El pipeline es el de Stable Diffusion XL: dos codificadores de texto (CLIP ViT-L/14 y OpenCLIP ViT-bigG/14) que producen embeddings de 77x768 y 77x1280, un UNet de 2,6 B parámetros que opera sobre latentes de 128x128x4 y un VAE que decodifica a 1024x1024x3. Para encajar en la NPU, el UNet se corta en tres grafos (`unet_1.bin`, `unet_2.bin`, `unet_3.bin`) en fronteras de bloque, de modo que cada uno tenga el tamaño de un UNet de SD 1.5. Los tensores que cruzan un corte se pasan por nombre (todos los tensores 4D en formato NHWC) y sus codificaciones difieren entre grafos, por lo que el runtime debe des-cuantizar y re-cuantizar.

El modelo base es DreamShaper XL v2 Turbo de Lykon, un fine-tune de SDXL base 1.0 destilado para pocos pasos (CFG 2, 6 pasos en la prueba reportada). Sobre ese UNet se fusionó el LoRA `nice-hands` a fuerza 2.0 antes de la conversión. El autor indica que, en el modelo fp32 con las mismas semillas, el LoRA redujo brazos enredados y manos extra en 2 de 4 semillas de prompts de abrazos (y en una de ellas empeoró la cara), sin diferencias consistentes en otros prompts (tango, apretón de manos, tenis, fútbol, selfie, madre con bebé). No hay información sobre el dataset de entrenamiento original ni sobre el proceso de destilación más allá de lo que figura en la model card del modelo base.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024x1024 píxeles a partir de prompts en inglés.
- Generación en pocos pasos (6 pasos con CFG 2 en la prueba reportada), gracias a la variante Turbo del modelo base.
- Ejecución en NPU Hexagon de Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5 mediante binarios QNN específicos por generación.
- Contrato de entrada/salida documentado: tokens int32 de 77 posiciones (BOS 49406, EOS 49407, relleno distinto en cada codificador), latente 1x128x128x4, timestep, `text_emb` 1x77x2048, `text_embeds` 1x1280 y `time_ids` 1x6.
- No soporta tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking: es un modelo de difusión puro.
- Capacidades multilingües no documentadas; los codificadores CLIP de SDXL están entrenados principalmente en inglés.

## Casos de uso

- Generación de imágenes en dispositivos Android de gama alta: la build está pensada para ejecutarse en la NPU de teléfonos con Snapdragon 8 Gen 2 o superior, con un consumo energético y una latencia (unos 21 s por imagen de 1024 px en el Z Fold 5) adecuados para aplicaciones móviles interactivas.
- Integración en la aplicación LATAS: el autor indica que la opción "NPU XL" de esa app carga los seis binarios con su propio motor (`npu_engine.cpp`, `sd_version = 3`), por lo que este repositorio es un artefacto listo para usar en ese flujo.
- Prototipado de runtimes QNN propios: el contrato de ficheros, nombres de tensores, formas y codificaciones documentado en la model card sirve como referencia para implementar un motor que cargue binarios de contexto QNN y reproduzca el pipeline SDXL.
- Generación de ilustraciones y avatares en local sin conexión: al ejecutarse en la NPU del teléfono, no requiere servidor ni GPU externa, lo que resulta útil para apps de edición creativa con requisitos de privacidad.
- Evaluación de cuantización w8a16 en NPU: el repositorio permite medir la pérdida de calidad frente al modelo fp32 original y comparar el rendimiento entre generaciones de Hexagon (v73, v75, v79, v81).
- Investigación sobre fusión de LoRA en modelos destilados: la variante con `nice-hands` fusionado a fuerza 2.0 permite estudiar el efecto de LoRAs de corrección anatómica en SDXL Turbo, aunque el propio autor advierte de que los resultados son inconsistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son cualitativos y de una sola ejecución: en un Galaxy Z Fold 5 (Snapdragon 8 Gen 2, Hexagon v73), carga del modelo en 3 s, 6 pasos en 15 s (2,4 s por paso con CFG 2) y decodificación VAE en 3 s, para un total de unos 21 s por imagen de 1024x1024. El autor señala que no se midió el uso de memoria y que la atención tiene aproximadamente tres veces más trabajo por paso que a 768 px.

## Requisitos de hardware

- NPU Hexagon de Snapdragon 8 Gen 2 (SM8550, v73), 8 Gen 3 (SM8650, v75), 8 Elite (SM8750, v79) u 8 Elite Gen 5 (SM8850, v81); cada zip solo carga en la generación para la que fue compilado.
- No se ejecuta en GPU de escritorio ni en CPU: son binarios de contexto QNN, no safetensors ni GGUF.
- Tamaño de cada zip: entre 3,79 GB y 3,81 GB según el chip (seis ficheros `.bin`, licencias y model card).
- Memoria RAM/NPU necesaria: no medida por el autor; el repo completo ocupa 15,2 GB.
- Opciones de despliegue: motor de la app LATAS (`npu_engine.cpp`) o cualquier runtime que cargue binarios QNN y respete el contrato de tensores; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia reportada: unos 21 s por imagen de 1024x1024 en Snapdragon 8 Gen 2 (3 s de carga, 15 s de muestreo en 6 pasos, 3 s de decodificación VAE). No hay datos de throughput ni de otras generaciones de chip.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jaygensi/dreamshaper-xl-v2-turbo-1024-hands-npu` | SDXL Turbo + LoRA hands, QNN NPU | 1024x1024 | binarios QNN (w8a16) | openrail++ | Hugging Face, 0 descargas |
| `jaygensi/dreamshaper-xl-v2-turbo-hands-npu` | SDXL Turbo + LoRA hands, QNN NPU | 768x768 | binarios QNN | openrail++ | Hugging Face |
| `jaygensi/dreamshaper-xl-v2-turbo-npu` | SDXL Turbo sin LoRA, QNN NPU | 768x768 | binarios QNN | openrail++ | Hugging Face |
| `Lykon/dreamshaper-xl-v2-turbo` | SDXL Turbo original | 1024x1024 | safetensors | openrail++ | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar la calidad de estas variantes entre sí ni frente a otros modelos de difusión.

## Limitaciones y advertencias

- Modelo experimental: solo se ha ejecutado una imagen en un teléfono (Snapdragon 8 Gen 2); no se ha simulado a 1024 px ni se ha medido el uso de memoria.
- Las builds para Hexagon v75, v79 y v81 solo han pasado la compilación; no se han ejecutado ni simulado.
- El LoRA `nice-hands` está fusionado a fuerza 2.0 y no puede desactivarse; el autor advierte de que las manos siguen siendo el punto débil de SDXL a 768 px y no deben esperarse manos corregidas de forma fiable.
- Cada zip es específico de una generación de chip: cargarlo en otra NPU fallará.
- El contrato de tokens es estricto (BOS 49406, EOS 49407, relleno 49407 en el primer codificador y 0 en el segundo); cualquier desviación altera el resultado.
- Los tensores que cruzan cortes entre grafos requieren des-cuantización y re-cuantización por parte del runtime, lo que añade complejidad y posible pérdida de precisión.
- Licencia openrail++ con las restricciones habituales de uso comercial y de contenido de ese acuerdo; el LoRA fusionado es MIT, pero la licencia efectiva del conjunto es openrail++.
- Sin datos de sesgos, alucinación (no aplica en sentido estricto a un modelo de difusión) ni cobertura de idiomas más allá de lo indicado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jaygensi/dreamshaper-xl-v2-turbo-1024-hands-npu
- Build de 768 px sin LoRA: https://huggingface.co/jaygensi/dreamshaper-xl-v2-turbo-npu
- Build de 768 px con LoRA: https://huggingface.co/jaygensi/dreamshaper-xl-v2-turbo-hands-npu
- Modelo base: https://huggingface.co/Lykon/dreamshaper-xl-v2-turbo
- SDXL base 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- LoRA `nice-hands`: https://huggingface.co/ntc-ai/SDXL-LoRA-slider.nice-hands
