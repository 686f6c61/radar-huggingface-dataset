# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Heretic-i1-GGUF es una colección de cuantizaciones GGUF con imatrix del modelo OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic, publicada por mradermacher. Se trata de una variante "uncensored/heretic/abliterated" de un modelo multimodal de aproximadamente 27.854.794.240 parámetros (etiquetado comercialmente como 30B), que conserva un checkpoint base con licencia Apache 2.0 y lo redistribuye en formatos de bajo bit para inferencia local en CPU y GPU.

El problema que resuelve es doble: por un lado, ofrece el modelo en formatos GGUF (desde IQ1_S de 6,6 GB hasta Q6_K de 26,4 GB) para que pueda ejecutarse con llama.cpp, Ollama u otros runtimes compatibles sin necesidad de pesos en precisión completa; por otro, la variante "uncensored" busca eliminar las capas de rechazo del modelo original. La relevancia actual reside en que el checkpoint fue publicado en diciembre de 2026 con 13.665 descargas en apenas unas horas, lo que indica un interés activo de la comunidad en modelos locales de ~30B con capacidades multimodales y sin filtros de contenido.

La ficha cubre las cuantizaciones i1 (imatrix) y remite a la variante estática del mismo autor. No se dispone de detalles de arquitectura, datos de entrenamiento ni benchmarks en la información proporcionada; esos campos se marcan como no disponibles en lugar de inferirse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base etiquetado como muse-glimmer; sin detalles de arquitectura) |
| Parámetros totales | 27.854.794.240 (aprox. 27,85B; etiquetado como 30B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en los metadatos revisados. El modelo base se etiqueta con el slug "muse-glimmer" y la librería "transformers"; el repositorio cuantizado señala que se trata de un modelo con capacidades de visión (los ficheros mmproj, si existen, se ubican en el repositorio estático). No se indica si es un transformer denso, MoE, híbrido o SSM, ni se proporcionan datos de tokens de entrenamiento, composición del dataset o etapas de RLHF/DPO.

Por la parte de cuantización, mradermacher aplica cuantización ponderada con imatrix: el repositorio incluye el fichero imatrix (0,1 GB) para generar cuantizaciones propias y los pesos resultan de aplicar el fichero de importance matrix sobre los pesos convertidos desde el checkpoint HF. El archivo de metadatos indica "quantize_version: 2" y "output_tensor_quantised: 1". No se documenta ningún método de decodificación especulativa ni de atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline etiquetado como "conversational").
- Capacidad multimodal de visión según la nota del repositorio ("This is a vision model"), sujeta a la disponibilidad de ficheros mmproj en el repositorio estático.
- Idiomas: inglés y japonés.
- Variante "uncensored/decensored": el checkpoint base está modificado para reducir rechazos y reticencias (etiquetas "abliterated", "heretic").
- Soporte de cuantizaciones de bajo bit para inferencia en memoria reducida (desde ~6,6 GB en IQ1_S).
- Soporte de inferencia con runtimes compatibles con GGUF (llama.cpp, Ollama y similares).
- Soporte de tool calling, function calling, agentes y razonamiento multi-step: no disponible en la información proporcionada.

## Casos de uso

- **Inferencia local en GPU de consumo:** con las cuantizaciones Q4_K_S (16,2 GB) o Q4_K_M (17,0 GB) el modelo puede ejecutarse en una RTX 4090 de 24 GB o en una RTX 5080/5090, usando llama.cpp u Ollama, sin dependencias de la nube.
- **Inferencia en CPUs y equipos con poca memoria:** las variantes IQ1_S (6,6 GB) e IQ2_M (9,9 GB) permiten arrancar el modelo en equipos de 8-12 GB de RAM, a cambio de una calidad notablemente inferior.
- **Investigación sobre censura y alineamiento en modelos abiertos:** la variante "abliterated" permite comparar el comportamiento del modelo original frente al modificado en tareas sensibles, útil para estudios de filtrado de contenido y sesgos.
- **Aplicaciones multilingües inglés-japonés:** con solo esos dos idiomas documentados encaja en pipelines de atención al cliente o traducción EN-JA, aunque no en entornos que dependan del español u otros idiomas.
- **Pipelines de visión-a-texto offline:** si se dispone del fichero mmproj del repositorio estático, el modelo puede procesar imágenes localmente para descripción, clasificación o extracción de texto en entornos sin conexión.
- **Generación de texto conversacional con despliegue propio:** su licencia Apache 2.0 permite integrarlo en servicios autohospedados sin obligaciones de pago, con la advertencia de que el checkpoint base ha sido modificado.
- **Creación de cuantizaciones propio con imatrix:** el fichero imatrix.gguf de 0,1 GB permite generar cuantizaciones ajustadas a un caso de uso concreto con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~7 GB en IQ1_S hasta ~27-30 GB en Q6_K, pasando por 10,1 GB (Q2_K_S), 12,6 GB (IQ3_S), 16,2 GB (Q4_K_S) y 19,4 GB (Q5_K_S).
- GPU recomendadas: para Q4_K_M (17,0 GB) se recomienda una RTX 4090 de 24 GB o superior; para Q5_K_S y Q6_K se necesita H100 de 80 GB, A100 de 80 GB o una configuración multi-GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantizaciones hasta Q5_K_S, y en GPU de gama media (12-16 GB) con IQ3_S, IQ4_XS o Q4_K_S. Con IQ1_S y IQ2_M puede ejecutarse en GPU de 8-12 GB, con la pérdida de calidad correspondiente.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) puede cargarse con transformers. El repositorio indica "endpoints_compatible", lo que sugiere compatibilidad con endpoints de la Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre alternativas comparables dentro del material proporcionado (no se han facilitado datos de otros modelos del mismo tamaño o categoría). No disponible.

## Limitaciones y advertencias

- Los pesos están cuantizados: las variantes de bajo bit (IQ1_S, IQ2_XXS) pierden calidad de forma notable. El propio repositorio etiqueta IQ1_S como "for the desperate" y Q2_K_S como "very low quality".
- El checkpoint base ha sido modificado con técnicas de "abliterated/uncensored": su comportamiento en contenido sensible puede ser imprevisible y sus salidas pueden resultar inadecuadas en producción, además de invalidar comparaciones con el modelo original.
- Los idiomas soportados son únicamente inglés y japonés: las tareas en castellano no están garantizadas.
- No hay número de contexto documentado, por lo que no puede asumirse ventana larga para aplicaciones de contexto extenso.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones.
- Licencia Apache 2.0 en el repositorio cuantizado, pero no se han documentado restricciones adicionales del modelo base. Se recomienda verificar las condiciones del checkpoint original por si los términos de la variante "uncensored" difieren.
- El repositorio ocupa 303,4 GB con más de 20 cuantizaciones; descargar únicamente los ficheros necesarios.
- No se ha verificado que los ficheros mmproj estén efectivamente disponibles para la visión: la model card solo indica que "si existen" se ubican en el repositorio estático.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-Heretic-i1-GGUF
- README de ejemplo de TheBloke sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
