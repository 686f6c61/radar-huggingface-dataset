# andreaskrein/flux-2-klein-4B_I2I_1024px

## Resumen

`andreaskrein/flux-2-klein-4B_I2I_1024px` es una implementación experimental del modelo de difusión FLUX.2 klein 4B de Black Forest Labs, empaquetada como TorchScript trazado para su uso dentro de Nuke, el software de composición digital de Foundry ampliamente utilizado en postproducción audiovisual. El autor, andreaskrein, publica el resultado como un fichero `.cat` (Cattery) que permite ejecutar inferencia de imagen a imagen a resolución de 1024 px directamente en el nodo de Nuke Inference, sin necesidad de salir del entorno de composición.

El modelo subyacente, FLUX.2 klein 4B, es una variante destilada de la familia FLUX.2 con aproximadamente 4000 millones de parámetros, orientada a generación y edición de imágenes. Esta ficha cubre específicamente el artefacto TorchScript publicado en Hugging Face, no el modelo original de Black Forest Labs: el repositorio ocupa 15,9 GB y contiene los pesos trazados, no un checkpoint entrenable en formato safetensors convencional.

La relevancia de esta publicación es fundamentalmente práctica: demuestra un flujo de trabajo para llevar modelos de difusión de gran tamaño a herramientas de VFX con aceleración por GPU, algo poco habitual en el ecosistema de código abierto. No obstante, se trata de un artefacto experimental con 56 descargas y sin métricas de calidad publicadas, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (familia FLUX.2), exportado como TorchScript trazado para Nuke |
| Parámetros totales | 4B (según el nombre del modelo base; no confirmado en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con advertencias sobre licencias del modelo base) |
| Formato de pesos | TorchScript (`.cat` para Nuke); tamaño del repo 15,9 GB |

## Arquitectura y entrenamiento

El artefacto es un trazado TorchScript del modelo FLUX.2 klein 4B destilado. FLUX.2 pertenece a la familia de modelos de difusión con transformer (DiT) de Black Forest Labs, sucesora de FLUX.1, y la variante "klein" corresponde a la versión compacta de 4B parámetros. El proceso de destilación reduce el número de pasos de muestreo necesarios, lo que resulta crítico para la latencia en entornos interactivos como Nuke.

El autor no documenta en la model card el proceso de trazado, las técnicas de optimización aplicadas (por ejemplo, fusión de operadores o precisión reducida) ni los datos de entrenamiento originales. Tampoco se especifica si el artefacto incluye los text encoders y el VAE necesarios para la inferencia completa, o solo el UNet/transformer de difusión. La información sobre el entrenamiento del modelo base debe consultarse en el repositorio original de Black Forest Labs.

## Capacidades

- Generación de imagen a imagen (image-to-image) a resolución de 1024 px.
- Edición y transformación de imágenes de entrada guiada por prompt (la model card no detalla el mecanismo exacto de condicionamiento).
- Ejecución dentro de Nuke mediante el nodo de Nuke Inference, integrada en un pipeline de composición digital.
- Inferencia acelerada por GPU a través del runtime de Nuke (no se especifican requisitos exactos).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o vídeo.
- Capacidades multilingües: no disponibles (el condicionamiento textual depende del text encoder del modelo base, no documentado aquí).

## Casos de uso

- Composición digital en postproducción: el modelo se carga como nodo en Nuke y permite aplicar transformaciones guiadas por prompt sobre placas de rodaje, integrándose en el flujo de trabajo habitual del compositor sin cambiar de aplicación.
- Limpieza y retoque de imágenes (clean-up): útil para eliminar elementos no deseados de un plano o reconstruir zonas dañadas, aprovechando la resolución de 1024 px para trabajar sobre regiones de encuadre.
- Previsualización rápida de conceptos: los artistas pueden generar variaciones de una imagen de referencia durante la fase de diseño sin salir del entorno de Nuke.
- Prototipado de pipelines de IA en VFX: sirve como referencia técnica para equipos que quieran integrar modelos de difusión en herramientas DCC mediante TorchScript.
- Investigación sobre destilación y exportación de modelos: el artefacto es un caso de estudio de cómo trazar un modelo de difusión de 4B parámetros para un runtime propietario.
- Docencia y experimentación: al estar bajo Apache 2.0 y ser de tamaño moderado, permite explorar inferencia de imagen a imagen en entornos controlados con hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (FID, CLIP score, etc.), comparativas con el modelo base ni mediciones de latencia o throughput en Nuke.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Con 4B parámetros en el modelo de difusión y pesos TorchScript de 15,9 GB, se requiere previsiblemente una GPU con al menos 16-24 GB de VRAM para inferencia a 1024 px, aunque esta cifra es una estimación y no un dato oficial.
- GPU recomendadas: no especificadas. Por tamaño del artefacto, se espera que funcione en GPUs profesionales (A100, H100, RTX A6000) y posiblemente en RTX 4090 (24 GB).
- Compatibilidad con GPU de consumo: no confirmada; probablemente limitada a modelos con 24 GB o más.
- Opciones de despliegue: exclusivamente el runtime de Nuke Inference mediante el fichero `.cat`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni Diffusers, dado que el formato es TorchScript trazado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| flux-2-klein-4B_I2I_1024px (este) | 4B (base) | TorchScript (.cat) | Apache 2.0 (con caveats) | Hugging Face, 56 descargas |
| black-forest-labs/FLUX.2-klein-4B | 4B | safetensors (presumiblemente) | según repositorio original | Hugging Face (modelo base) |
| FLUX.1-dev | 12B | safetensors, GGUF | no comercial | Hugging Face, ampliamente adoptado |
| Stable Diffusion 3.5 Large | 8B | safetensors | Stability Community License | Hugging Face |

La comparación directa con alternativas es limitada porque este artefacto no es un modelo entrenable sino una exportación para un runtime concreto. El modelo base FLUX.2 klein 4B es el término de comparación natural; las alternativas de la tabla son orientativas y sus cifras de rendimiento no son comparables sin benchmarks publicados.

## Limitaciones y advertencias

- Artefacto experimental: el autor lo describe explícitamente como "experimental" y no asume responsabilidad legal sobre los resultados generados.
- Licencia del modelo base: aunque el código del `.cat` es Apache 2.0, los pesos preentrenados, los datos de entrenamiento y las dependencias de FLUX.2 pueden estar sujetos a licencias distintas, posiblemente no comerciales. Es imprescindible revisar el repositorio original de Black Forest Labs antes de cualquier uso comercial.
- Sin métricas de calidad: no hay benchmarks ni evaluaciones publicadas, por lo que se desconoce la fidelidad de la exportación TorchScript respecto al modelo original.
- Dependencia de Nuke: el artefacto solo es utilizable en el runtime de Nuke Inference; no es portable a otros frameworks sin trabajo adicional.
- Sin documentación de sesgos: no se documentan sesgos conocidos, riesgos de alucinación visual ni limitaciones idiomáticas.
- Adopción muy baja: 56 descargas y 0 likes indican escasa validación por parte de la comunidad.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar detalles inexistentes o incoherentes en la imagen de salida, especialmente en regiones ambiguas.
- Sin soporte documentado: no hay issues, discusiones ni guías de solución de problemas más allá del repositorio GitHub del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andreaskrein/flux-2-klein-4B_I2I_1024px
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio GitHub del autor: https://github.com/andreaskrein/flux-2-klein-4B-for-Nuke
- Referencia de Cattery/TorchScript en Nuke: https://learn.foundry.com/nuke/developers/14.0/catfilecreationreferenceguide/introduction.html
- Imagen de ejemplo: https://raw.githubusercontent.com/andreaskrein/andreaskrein.github.io/master/assets/flux-2-klein-4B-for-Nuke-I2I.png
