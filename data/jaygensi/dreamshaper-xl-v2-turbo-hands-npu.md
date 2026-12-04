# jaygensi/dreamshaper-xl-v2-turbo-hands-npu

## Resumen

DreamShaper XL v2 Turbo "nice hands" NPU es una conversión del modelo de difusión de texto a imagen DreamShaper XL v2 Turbo (un fine-tune de Stable Diffusion XL base 1.0 creado por Lykon) a binarios de contexto QNN para la NPU Hexagon de los chips Snapdragon recientes. Lo publica el usuario jaygensi y está pensado para la opción de imagen "NPU XL" de la aplicación Android LATAS, que carga los seis binarios con su propio motor. Cualquier programa capaz de ejecutar binarios de contexto QNN y respetar el contrato de entrada/salida descrito puede utilizarlos igual.

Se trata de la variante con un LoRA fusionado: el UNet incorpora el slider LoRA "nice hands" de ntc-ai (licencia MIT) fusionado a fuerza 2.0 antes de la conversión, por lo que no puede desactivarse. Según el autor, en pruebas sobre el modelo fp32 con las mismas semillas el efecto fue inconsistente: redujo brazos enredados y manos extra en 2 de 4 semillas en imágenes de abrazos (y en una de ellas el rostro empeoró), sin diferencias claras en otras indicaciones. Las manos siguen siendo el punto débil de SDXL a 768 px.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje sino un artefacto de despliegue para inferencia de difusión en NPU móvil. El repositorio ocupa 14,9 GB y contiene un zip por generación de chip (SM8550, SM8650, SM8750 y SM8850), cada uno con los seis binarios, las licencias y la model card. El autor advierte que ninguno se ha ejecutado todavía en un teléfono: las comprobaciones se hicieron en el simulador HTP x86 de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet + dos text encoders + VAE), convertida a binarios de contexto QNN para NPU Hexagon |
| Parametros totales | UNet: 2,6 B (el resto de componentes no se cuantifica en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de texto de 77 tokens por encoder |
| Tipos de cuantizacion | w8a16 (pesos de 8 bits, activaciones de 16 bits en punto fijo uint16 con escala y offset) |
| Idiomas soportados | No disponible (los prompts dependen del tokenizador CLIP; el autor no declara lista de idiomas) |
| Licencia | openrail++ |
| Formato de pesos | Binarios de contexto QNN (`.bin`) empaquetados en zip por chip; no hay safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es DreamShaper XL v2 Turbo, un fine-tune de Stable Diffusion XL base 1.0. La arquitectura es la de SDXL: un UNet de 2,6 B parámetros con atención cruzada hacia dos text encoders (CLIP ViT-L/14 y OpenCLIP ViT-bigG/14) y un VAE que decodifica el latente de `[1, 96, 96, 4]` a una imagen de 768x768 píxeles. Sobre esa base se fusionó el LoRA `ntc-ai/SDXL-LoRA-slider.nice-hands` a fuerza 2.0 en los pesos del UNet antes de la conversión.

La conversión a QNN corta el UNet en tres grafos en fronteras de bloques, de modo que cada uno tenga el tamaño de un UNet de SD 1.5. Los tensores que cruzan un corte tienen nombres fijos y se pasan de un grafo al siguiente por nombre (todos los tensores 4-D en NHWC); la escala y el offset de cada entrada y salida se guardan en los binarios, y las codificaciones de los tensores de corte difieren entre grafos, por lo que el runtime debe desquantizar y requantizar. Todas las entradas y salidas son punto fijo de 16 bits (uint16 con escala y offset), salvo los ids de token. Los modelos cuantizados no dependen del chip: solo se repite el paso final, la compilación HTP, por cada generación de Hexagon (los ficheros difieren en tamaño hasta un 9 %, sobre todo el VAE). No se documentan en la información disponible detalles sobre el dataset de entrenamiento original ni sobre el proceso de RLHF o DPO.

## Capacidades

- Generación de imágenes de texto a imagen a 768x768 píxeles mediante difusión con muestreo DPM++ 2M SDE.
- Razonamiento visual limitado al prompt: no hay control de imagen (ControlNet), inpainting ni img2img documentados en esta conversión.
- Ejecución en NPU Hexagon de Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5 mediante binarios de contexto QNN compilados por chip.
- Contrato de inferencia explícito: tokenización con BOS 49406 y EOS 49407, relleno distinto por encoder (49407 en el primero, 0 en el segundo), concatenación de embeddings a `[1, 77, 2048]` y `time_ids` fijos `[768, 768, 0, 0, 768, 768]`.
- Programación de pasos recomendada de 4 a 8 (la app usa 6), CFG 2 y tabla de sigmas SD con el calendario Align Your Steps (AYS) de NVIDIA; se desaconseja Karras.
- Efecto del LoRA fusionado sobre las manos, aunque el propio autor lo describe como inconsistente y no garantiza corrección.
- No soporta tool calling, agentes ni modo thinking: es un modelo de difusión, no un modelo de lenguaje.

## Casos de uso

- Generación de imágenes en dispositivos Android con Snapdragon: la aplicación LATAS carga los seis binarios con su motor y ofrece la opción "NPU XL"; el modelo es adecuado porque está compilado específicamente para la NPU Hexagon y evita depender de la GPU o de la nube.
- Prototipado de pipelines de difusión en NPU móvil: un equipo que desarrolle su propio runtime QNN puede usar estos binarios como referencia del contrato de entrada/salida y de la división del UNet en tres grafos.
- Aplicaciones de edición creativa offline: al ejecutarse localmente en el teléfono, permite generar ilustraciones sin conexión y sin enviar prompts a servidores externos, lo que reduce latencia y exposición de datos.
- Evaluación de cuantización w8a16 en difusión: sirve para medir la pérdida de calidad frente al modelo fp32 en un entorno de punto fijo de 16 bits con escalas por tensor.
- Generación de avatares o ilustraciones de personajes en apps de mensajería: con 4 a 8 pasos y CFG 2 el coste por imagen es bajo para un dispositivo móvil, aunque la calidad de manos sigue siendo limitada.
- Investigación sobre LoRA fusionados: permite comparar el modelo con LoRA "nice hands" frente a la variante sin LoRA (`jaygensi/dreamshaper-xl-v2-turbo-npu`), que comparte text encoders y VAE, para estudiar el efecto del slider en la generación de manos.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia openrail++ del modelo base y la MIT del LoRA permiten su uso comercial con las condiciones de openrail++, lo que facilita integrarlo en productos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta comprobaciones cualitativas del efecto del LoRA sobre el modelo fp32 (2 de 4 semillas con mejora en imágenes de abrazos, sin diferencias consistentes en otras indicaciones) y verificaciones de encadenamiento de grafos en el simulador HTP x86 para SM8550, sin generar una imagen completa con esa compilación. No hay datos de FID, CLIP score, latencia ni throughput.

## Requisitos de hardware

- NPU Hexagon de Snapdragon 8 Gen 2 (SM8550, Hexagon v73, QNN soc id 43), 8 Gen 3 (SM8650, v75, id 57), 8 Elite (SM8750, v79, id 69) o 8 Elite Gen 5 (SM8850, v81, id 87). Un binario de contexto solo carga en la generación de NPU para la que se compiló.
- Tamaño de cada zip: aproximadamente 3,7 GB (3 729 368 930 bytes en SM8550, 3 729 622 760 en SM8650, 3 719 165 672 en SM8750 y 3 727 402 728 en SM8850), incluyendo los seis binarios, las licencias y la model card.
- No es ejecutable en GPU de escritorio ni en CPU convencional con los formatos habituales: no hay pesos safetensors ni GGUF en este repositorio, solo binarios QNN.
- Opciones de despliegue: motor propio de la app LATAS (`npu_engine.cpp`, `sd_version = 3`) o cualquier runtime que ejecute binarios de contexto QNN y respete el contrato de entrada/salida. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- VRAM estimada: no disponible; el modelo se ejecuta en la NPU y la memoria compartida del SoC, no en VRAM de GPU.
- Latencia y throughput: no disponibles; el autor no ha ejecutado los binarios en un teléfono y las pruebas se limitaron al simulador HTP x86.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaygensi/dreamshaper-xl-v2-turbo-hands-npu (este) | UNet 2,6 B | 77 tokens de texto, 768x768 px | Binarios QNN por chip | openrail++ | Hugging Face, 0 descargas |
| jaygensi/dreamshaper-xl-v2-turbo-npu | UNet 2,6 B | 77 tokens de texto, 768x768 px | Binarios QNN por chip | openrail++ | Hugging Face; misma conversión sin el LoRA fusionado |
| Lykon/dreamshaper-xl-v2-turbo | UNet 2,6 B | 77 tokens de texto, hasta 1024x1024 px | Safetensors (difusión) | openrail++ | Hugging Face; modelo base en fp16/fp32 para GPU |
| stabilityai/stable-diffusion-xl-base-1.0 | UNet 2,6 B | 77 tokens de texto, hasta 1024x1024 px | Safetensors | openrail++ | Hugging Face; modelo original de SDXL |

## Limitaciones y advertencias

- Ninguno de los binarios se ha ejecutado en un teléfono: las comprobaciones se hicieron en el simulador HTP x86 de Qualcomm, y para SM8650, SM8750 y SM8850 ni siquiera se simuló.
- Un binario de contexto solo carga en la generación de NPU para la que se compiló; no hay compatibilidad cruzada entre chips.
- El LoRA "nice hands" está fusionado a fuerza 2.0 y no puede desactivarse; su efecto es inconsistente y no corrige las manos de forma fiable a 768 px.
- Riesgo de artefactos anatómicos (manos, brazos, rostros) inherente a SDXL a 768 px, agravado por la cuantización w8a16.
- El contrato de tokenización es estricto: el relleno difiere entre encoders (49407 frente a 0) y el UNet atiende las 77 posiciones, por lo que un error de tokenización degrada la imagen.
- No se documentan sesgos específicos del modelo, pero hereda los del dataset de entrenamiento de SDXL y de DreamShaper, no auditados en esta ficha.
- Licencia openrail++: permite uso comercial con condiciones (atribución, restricciones de uso y obligaciones de compartir mejoras según los términos); conviene revisar el texto completo antes de producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay validación comunitaria ni soporte documentado más allá de la model card.
- No hay soporte de img2img, inpainting ni ControlNet en esta conversión, y el tamaño de imagen está fijado a 768x768.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaygensi/dreamshaper-xl-v2-turbo-hands-npu
- Variante sin LoRA: https://huggingface.co/jaygensi/dreamshaper-xl-v2-turbo-npu
- Modelo base DreamShaper XL v2 Turbo: https://huggingface.co/Lykon/dreamshaper-xl-v2-turbo
- Stable Diffusion XL base 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- LoRA "nice hands": https://huggingface.co/ntc-ai/SDXL-LoRA-slider.nice-hands
