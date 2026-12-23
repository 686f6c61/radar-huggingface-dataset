# endefur/Muse-Glimmer-1.5-30B-Unbound-NVFP4-capy-flash

## Resumen

Muse-Glimmer-1.5-30B-Unbound-NVFP4-capy-flash es una conversión de terceros del modelo de lenguaje Muse-Glimmer-1.5-30B-Unbound, publicada por el usuario endefur. El artefacto empaqueta los pesos originales en cuantización NVFP4 (formato de 4 bits para GPUs Blackwell) dentro del contenedor nativo NInfer v3 del runtime capy-flash, e incluye además el asistente DFlash2 para decodificación especulativa. No se ha realizado ninguna cuantización nueva, ajuste fino ni fusión de modelos: se preservan los valores y escalas cuantizados del release Basalt original.

El modelo base, Unbound, deriva de Muse-Glimmer-1.5-30B y está orientado a generación de texto, con un tamaño de 30.000 millones de parámetros. Esta conversión concreta está pensada para ejecutarse en el perfil `muse-glimmer` de capy-flash sobre dos GPUs Blackwell de 16 GB, lo que la convierte en una opción para desplegar un modelo de 30B en hardware de consumo de gama alta. Es relevante porque demuestra el empaquetado de pesos NVFP4 en un runtime específico con decodificación especulativa integrada, aunque el propio autor advierte que no ha validado la calidad de generación ni el rendimiento en ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; detalles en su model card) |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato para GPUs Blackwell) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v3 (contenedor propietario de capy-flash); no es GGUF ni safetensors de Transformers |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada; se remite a la model card de nokeepai/Muse-Glimmer-1.5-30B-Unbound. Lo que sí se detalla es el proceso de conversión: se parte de los pesos NVFP4 del release Basalt de Unbound, se aplica un adaptador local de diseño de origen para exponerlos a la receta `muse_glimmer_nvfp4` de capy-flash, y se repaquetizan en el contenedor NInfer v3 sin modificar la receta ni el runtime. El artefacto incluye el modelo de texto y el asistente DFlash2 (decodificación especulativa), pero no incluye visión ni vídeo, ya que la implementación de Glimmer en capy es solo de texto.

La validación realizada se limita a comprobaciones de integridad de la conversión: verificación de sumas de comprobación de archivos y secciones, y comparación de 709 parámetros lógicos frente a la fuente publicada con cero discrepancias. No se realizó ninguna evaluación de divergencia KL, perplejidad, benchmarks ni calidad de generación. El tokenizador, la plantilla de chat y la configuración de generación originales se incrustan sin cambios.

## Capacidades

- Generación de texto en el modelo base (capacidades específicas de razonamiento, código o matemáticas no detalladas en la información disponible).
- Decodificación especulativa mediante el asistente DFlash2 incluido en el artefacto.
- Inferencia cuantizada en NVFP4 para GPUs Blackwell.
- No incluye visión ni vídeo (implementación de texto únicamente).
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 30B en dos GPUs Blackwell de 16 GB: el formato NVFP4 reduce el peso a unos 17,57 GB, permitiendo ejecutar un modelo de gran tamaño en hardware de consumo de gama alta mediante el perfil `muse-glimmer` de capy-flash.
- Inferencia de texto con baja latencia mediante decodificación especulativa: el asistente DFlash2 incluido acelera la generación al proponer tokens que el modelo principal verifica, adecuado para aplicaciones interactivas donde la latencia importa.
- Integración en pipelines de generación de texto con runtime capy-flash: el artefacto se carga con el script `serve-muse-glimmer.sh` y la variable `NINFER_MODEL_ID`, lo que facilita su incorporación en servicios de texto existentes que ya usen este runtime.
- Evaluación comparativa de cuantización NVFP4 frente a BF16: al preservar los valores y escalas cuantizados del release Basalt, sirve como referencia para estudiar el impacto de la cuantización de 4 bits en un modelo de 30B.
- Reproducción de conversiones: los informes de conversión y verificación incluidos, junto con el SHA256, permiten auditar y reproducir el proceso de empaquetado en entornos de investigación.
- Prototipado de asistentes de texto en local: para desarrolladores que quieran probar un modelo de 30B sin depender de servicios en la nube, siempre que dispongan de dos GPUs Blackwell de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se realizó ninguna evaluación de divergencia KL, perplejidad, benchmarks, calidad de generación ni rendimiento para este artefacto, y que la inferencia de escritorio no se ha probado. Cualquier benchmark de la model card original pertenece a sus autores y no son resultados de esta conversión.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 17,57 GB (16,36 GiB) en disco; se necesita al menos esa cantidad de VRAM más overhead del runtime, por lo que se recomienda un total de 32 GB repartidos en dos GPUs.
- GPU recomendadas: dos GPUs Blackwell de 16 GB (perfil `muse-glimmer` de capy-flash), según el autor.
- ¿Cabe en consumer GPU? Sí, en dos GPUs Blackwell de 16 GB; no se indica compatibilidad con GPUs no Blackwell ni con una sola GPU.
- Opciones de despliegue: exclusivamente capy-flash con el script `serve-muse-glimmer.sh` y el perfil `muse-glimmer`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato NInfer v3 es propietario de capy-flash.
- Latencia y throughput: no disponible; no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-NVFP4-capy-flash | 30B | no disponible | NVFP4 (NInfer v3) | Apache-2.0 | Hugging Face (0 descargas) |
| Muse-Glimmer-1.5-30B-Unbound | 30B | no disponible | BF16 (presumible) | no disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-Unbound-Basalt | 30B | no disponible | NVFP4 (Basalt) | no disponible | Hugging Face |
| Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | no disponible | Hugging Face (meta-models) |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa; la diferencia principal entre las variantes es el formato de empaquetado y el runtime objetivo.

## Limitaciones y advertencias

- No se ha validado la calidad de generación, la equivalencia con BF16 ni el rendimiento en ejecución; las comprobaciones son solo de integridad de la conversión.
- La inferencia de escritorio no se ha probado según el autor.
- El formato NInfer v3 es propietario de capy-flash, lo que limita su uso a ese runtime y a hardware Blackwell.
- No incluye visión ni vídeo; es un modelo de texto únicamente.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; se remite a la model card original.
- Licencia Apache-2.0: se deben conservar los archivos LICENSE y NOTICE al redistribuir.
- Es un empaquetado independiente, no un release oficial de nokeep labs, Meta ni del proyecto capy-flash.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción nula y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/endefur/Muse-Glimmer-1.5-30B-Unbound-NVFP4-capy-flash
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Release Basalt (pesos NVFP4 de origen): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo Muse Glimmer 1.5 30B original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime capy-flash: https://github.com/ValerioDolci/capy-flash
