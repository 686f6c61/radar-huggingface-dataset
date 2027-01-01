# iBinh/MOSS-Image-SFT-GGUF

## Resumen
MOSS-Image-SFT-GGUF es una reedición cuantizada del modelo OpenMOSS-Team/MOSS-Image-SFT, un modelo de generación de imágenes a partir de texto (pipeline text-to-image) publicado bajo licencia Apache-2.0. La ficha proviene del usuario iBinh y se distribuye en formato GGUF, pensada para su uso con el bot FEIT. El autor declara explícitamente que ni entrena ni comprime el modelo original: los ficheros proceden de repositorios públicos de Hugging Face.

El modelo base cuenta con 5.082.308.624 parámetros según los metadatos del Hub y el repositorio ocupado 3,2 GB. Los idiomas declarados son inglés (en) y chino (zh). La información disponible no detalla arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha refleja únicamente los datos verificables del Hub y la model card.

Es relevante principalmente como ejemplo de distribución comunitaria de pesos cuantizados en GGUF para modelos de difusión/visión, lo que facilita la inferencia en hardware con recursos limitados frente a los pesos completos del modelo original.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 5.082.308.624 (según metadatos del Hub) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato GGUF; no se detallan niveles Q) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura del modelo base MOSS-Image-SFT en los datos disponibles: no consta si emplea difusión latente, transformers multimodales o una combinación híbrida. Tampoco se especifican el número de tokens/imágenes de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO.

La única información técnica relevante es que los pesos han sido convertidos a GGUF y cuantizados, reduciendo el tamaño del repositorio a 3,2 GB para los 5.082 millones de parámetros declarados. El autor aclara que no ha entrenado ni comprimido el modelo él mismo, sino que redistribuye ficheros de repositorios públicos.

## Capacidades
- Generación de imágenes a partir de texto (pipeline text-to-image).
- Soporte de prompts en inglés y chino.
- Cuantización GGUF orientada a inferencia con menor consumo de memoria.
- Uso integrado con el bot FEIT según la model card.
- No disponible: tool calling, function calling, modo agentes, razonamiento multi-paso, capacidades de audio o vídeo.

## Casos de uso
- Prototipado rápido de generación de imágenes en local: al distribuirse en GGUF, puede cargarse en runtimes de cuantización para explorar prompts sin necesidad de GPU de gran VRAM.
- Integración en bots conversacionales (como el FEIT mencionado en la model card): permite responder a usuarios con imágenes generadas a partir de texto en inglés o chino.
- Generación de ilustraciones y assets para prototipos web o de diseño con prompts en inglés/chino.
- Investigación educativa sobre cuantización de modelos generativos de imagen: el repositorio permite comparar tamaño y calidad frente al modelo base en safetensors.
- Demos locales en estaciones de trabajo con GPU de gama media, aprovechando el formato GGUF para reducir requisitos de memoria.
- Generación bilingüe inglés/chino para contenidos multilingües de bajo coste computacional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible con precisión; con 5.082 millones de parámetros en GGUF y un repositorio de 3,2 GB, una cuantización típica de 4-8 bits requeriría aproximadamente entre 3 y 6 GB de memoria, aunque la model card no lo especifica.
- GPU recomendadas: no indicadas por el autor.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (por ejemplo, RTX 3060/4060 en adelante), pero no está confirmado.
- Opciones de despliegue: runtimes compatibles con GGUF (llama.cpp y derivados como Ollama o LM Studio) para la parte textual; para el pipeline text-to-image completo no se especifica compatibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| iBinh/MOSS-Image-SFT-GGUF | 5.082 M (Hub) | no disponible | Apache-2.0 | GGUF | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | 5.082 M (base) | no disponible | Apache-2.0 | safetensors | Hugging Face |
| Otros modelos text-to-image GGUF | no disponible | no disponible | no disponible | GGUF | — |

La comparación principal es con el modelo base del que deriva; no se dispone de datos de rendimiento ni de otros modelos comparables dentro de la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación visual: no documentado; los modelos text-to-image pueden producir imágenes inconsistentes con el prompt.
- Idiomas: solo se declaran inglés y chino; el entrenamiento y calidad en otros idiomas (incluido el español) no está garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, con atribución y conservación del aviso de licencia.
- El autor no ha validado ni comprimido el modelo; la calidad de la cuantización y su fidelidad respecto al base no está verificada.
- El modelo cuenta con 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de su funcionamiento.
- En la model card se menciona un uso específico (FEIT Bot); su generalidad para otros pipelines no está documentada.
- No se especifica compatibilidad con los pipelines estándar de text-to-image (como diffusers), al tratarse de GGUF para el que no se indican runtimes de imagen.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/iBinh/MOSS-Image-SFT-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
