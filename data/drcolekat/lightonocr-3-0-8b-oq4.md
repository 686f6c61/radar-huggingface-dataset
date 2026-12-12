# drcolekat/LightOnOCR-3-0.8B-oQ4

## Resumen

LightOnOCR-3-0.8B-oQ4 es una cuantización mixta del modelo LightOnOCR-3-0.8B, un sistema de reconocimiento óptico de caracteres (OCR) multimodal de aproximadamente 853 millones de parámetros, publicado por el usuario drcolekat en Hugging Face. El modelo base pertenece a la familia LightOnOCR de LightOn y emplea una arquitectura híbrida visión-lenguaje sobre la base de Qwen3.5, combinando un codificador visual de unos 101 millones de parámetros con un modelo de lenguaje de unos 752 millones.

El checkpoint que nos ocupa no es un modelo entrenado desde cero, sino una re-cuantización realizada con la herramienta oQ (oMLX v0.8.6rc1) en precisión mixta, orientada a la inferencia en Apple Silicon mediante la librería MLX. El resultado es un artefacto de apenas 0,65 GB que mantiene una media efectiva de 6,131 bits por peso, con la mayor parte de las capas en 4 bits y el codificador visual preservado en BF16 para no degradar la calidad de extracción de características de imagen.

Su relevancia radica en la posibilidad de ejecutar OCR de alta calidad en hardware de consumo con memoria unificada de Apple, sin necesidad de GPU dedicada ni de servicios en la nube. No obstante, al tratarse de una publicación de un tercero sin model card completa, la información sobre licencia, idiomas y evaluación es muy limitada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal visión-lenguaje (base Qwen3.5) con codificador visual + modelo de lenguaje |
| Parametros totales | 852.985.920 (≈0,853B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta oQ: affine 4/5/6/8 bits con grupo 64 y BF16; media efectiva 6,131 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base sigue un diseño multimodal de dos torres: un codificador visual de aproximadamente 101 millones de parámetros (0,201 GB en BF16 dentro del checkpoint cuantizado) que procesa las imágenes, y un modelo de lenguaje de unos 752 millones de parámetros derivado de la familia Qwen3.5 que genera la salida textual. La tarea principal es OCR, es decir, la transcripción de texto contenido en imágenes, lo que condiciona tanto el preentrenamiento como los datos de ajuste fino, aunque la model card no detalla la composición del dataset ni el número de tokens empleados.

La innovación de esta publicación concreta es la estrategia de cuantización mixta de oQ: el 63,9% de los pesos lógicos se almacenan en 4 bits (grupo 64), el 21,6% en 5 bits, el 2,6% en 6 bits y solo el 0,004% en 8 bits, mientras que el 11,9% restante (principalmente el codificador visual) se conserva en BF16. Esta asignación por capas busca minimizar la pérdida de precisión en las partes más sensibles del modelo. No se dispone de información sobre RLHF, DPO ni sobre técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes: transcripción de texto impreso en documentos, capturas y fotografías.
- Comprensión multimodal imagen-texto heredada de la arquitectura visión-lenguaje del modelo base.
- Generación de texto condicionada a la imagen de entrada.
- Ejecución local en Apple Silicon mediante MLX.
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Digitalización de documentos escaneados en un Mac: el modelo puede transcribir facturas, contratos o formularios directamente en local gracias a su reducido tamaño de 0,65 GB, sin enviar datos a servicios externos.
- Extracción de texto de capturas de pantalla para pipelines de accesibilidad: integrado en una aplicación de escritorio, convierte imágenes en texto legible por lectores de pantalla.
- Procesamiento por lotes de archivos de imagen en un flujo de trabajo de investigación: al ejecutarse con MLX sobre memoria unificada, permite procesar grandes volúmenes de imágenes sin GPU dedicada.
- Indexación de contenido visual para motores de búsqueda internos: el OCR alimenta un índice de texto a partir de imágenes almacenadas en repositorios documentales.
- Preprocesado de datos para entrenamiento de otros modelos: transcripción automática de corpus de imágenes para generar pares imagen-texto.
- Prototipado rápido de aplicaciones de OCR en entornos con hardware Apple: su licencia y formato lo hacen adecuado para pruebas de concepto locales antes de escalar a soluciones en producción.
- Automatización de la extracción de datos de recibos en pequeños negocios: un script local basado en MLX puede leer tickets y volcar los importes a una hoja de cálculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,65 GB para los pesos cuantizados, más el overhead de activaciones y del runtime MLX; en la práctica, menos de 2 GB de memoria unificada para el modelo en sí.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el formato MLX no está pensado para GPU NVIDIA.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluso en configuraciones de 8 GB de memoria unificada.
- Opciones de despliegue: librería MLX y el ecosistema oMLX; no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el formato es específico de MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LightOnOCR-3-0.8B-oQ4 | ≈0,853B | no disponible | no disponible | safetensors MLX | Cuantización mixta para Apple Silicon |
| LightOnOCR-3-0.8B (base) | ≈0,853B | no disponible | no disponible | safetensors | Modelo original sin cuantizar |
| Otros modelos OCR de la familia LightOn | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros desarrolladores (por ejemplo, modelos OCR multimodales de tamaño similar) sin inventar datos.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; antes de cualquier uso comercial debe verificarse la licencia del modelo base LightOnOCR-3-0.8B en su repositorio original.
- Se trata de una cuantización de un tercero (drcolekat), no de una publicación oficial de LightOn; la calidad puede diferir del modelo original.
- La cuantización a 4 bits en la mayoría de capas puede degradar la precisión del OCR en textos pequeños, densos o con tipografías poco habituales.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede generar texto que no aparece en la imagen, especialmente en regiones borrosas o de bajo contraste.
- No hay información sobre sesgos, idiomas soportados ni evaluación de robustez.
- El formato MLX limita el despliegue a hardware Apple; no es portable a GPU NVIDIA ni a servidores x86 convencionales sin conversión.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- La model card indica una re-cuantización con oMLX v0.8.6rc1; versiones anteriores del checkpoint pueden contener pesos distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drcolekat/LightOnOCR-3-0.8B-oQ4
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base LightOnOCR-3-0.8B: no disponible en la información proporcionada
- Paper, blog o demo oficial: no disponible en la información proporcionada
