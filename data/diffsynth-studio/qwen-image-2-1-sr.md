# DiffSynth-Studio/Qwen-Image-2.1-SR

## Resumen

Qwen-Image-2.1-SR (también denominado DetailScale-SR) es un modelo de superresolución de imágenes del mundo real, construido sobre el modelo base Qwen-Image 2.1 por DiffSynth-Studio (perfil vinculado a ModelScope). Su propósito es convertir una imagen borrosa, con ruido o comprimida en una imagen de alta resolución y limpia, resolviendo el problema habitual de los modelos de superresolución generativa: que la cantidad de detalle añadido sea una decisión fija del modelo y no un parámetro controlable.

Su rasgo distintivo es un control escalar continuo de detalle, `s ∈ [0, 1]`, que permite interpolar entre una salida conservadora (más cercana a la entrada) y una salida con textura rica, manteniendo estables escena, composición, color e identidad. Incluye además entrenamiento específico con escenas con texto —incluido chino denso— y aprovecha la aceptación nativa de entradas RGBA de Qwen-Image 2.1 para superresolver PNG transparentes.

El repositorio publica pesos en formato safetensors con un tamaño aproximado de 1,6 GB y licencia "other". No se dispone de datos públicos de descargas, likes, pipeline ni idiomas declarados en la información disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Qwen-Image 2.1 (modelo de difusión; detalle interno no disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No disponibles (se menciona indica explícitamente entrenamiento con texto en chino) |
| Licencia | Other |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Qwen-Image-2.1-SR se construye sobre Qwen-Image 2.1, un modelo base de generación de imágenes que actúa como columna vertebral de la superresolución. La innovación arquitectónica descrita es un módulo de control de detalle que acepta un escalar continuo `s ∈ [0, 1]`, el cual modula la cantidad de estructura fina generada de forma suave y controlable; el módulo puede emplearse de forma independiente en generación texto-a-imagen. El modelo hereda del base la capacidad de aceptar entradas de 4 canales (RGBA), lo que habilita su aplicación directa sobre PNG con transparencia sin una etapa separada de aumento de máscara.

En cuanto al entrenamiento, la model card indica que se usaron imágenes con texto, incluyendo texto chino denso, para reducir el fallo típico de los modelos de SR generativos de garabatear o sustituir glifos. También se describe una "conciencia de ruido": el modelo percibe el ruido de la imagen y modifica ligeramente el contenido para eliminarlo. Existe un modo de mejora opcional que empuja la textura más allá del máximo por defecto a aproximadamente el doble de coste de inferencia. No se especifican número de tokens, composición del dataset, ni fases de RLHF/DPO en la información disponible.

## Capacidades

- Superresolución de imágenes del mundo real: elimina ruido y artefactos de compresión y produce una versión de alta resolución más limpia.
- Control continuo de detalle mediante `s ∈ [0, 1]`; valores sugeridos por el autor: 0 (conservador), 0,4–0,6 (equilibrado para fotos reales) y 1 (máximo detalle por defecto).
- Preservación de contenido e identidad a lo largo de todo el rango de `s`, lo que permite renderizar la misma imagen a varios niveles de detalle y compararlos lado a lado.
- Reconstrucción de escenas con texto a partir de un prompt; reduce glifos corruptos o sustituidos, útil en carteles, rótulos y packaging.
- Soporte de entradas RGBA (PNG transparente) gracias al modelo base: pegatinas, recortes de producto y recursos de juego o UI.
- Modo de mejora opcional para degradaciones severas o sobre-enfoque deliberado, con coste de inferencia aproximadamente duplicado.
- Uso del módulo de control de detalle en generación texto-a-imagen independiente.
- Flujo multietapa (por ejemplo, escalado a baja resolución con `s` bajo para limpiar ruido y, después, escalado a alta resolución con `s` alto).
- No se documentan capacidad de tool calling, agentes, vídeo ni audio.

## Casos de uso

- Restauración de fotografía comercial: digitalizar catálogos o archivos fotográficos comprimidos en JPEG usando `s` entre 0,4 y 0,6 para conservar fidelidad sin añadir textura artificial.
- Recuperación de carteles y rótulos: reconstruir texto borroso en carteles, señalética o packaging guiando la salida con un prompt descriptivo, aprovechando el entrenamiento con escenas de texto denso.
- Limpieza de imágenes con artefactos de compresión ("digital patina"): aplicar el flujo de dos pasos —escalado a baja resolución con `s` bajo y luego a alta resolución con `s` alto— para rehabilitar memes e imágenes reenviadas muchas veces.
- Recursos con transparencia en videojuegos y UI: superresolver stickers, recortes de producto y sprites PNG RGBA sin etapa separada de aumento de máscara, aprovechando la entrada de 4 canales.
- Ilustración y anime: usar supresión de detalle (`s` cercano a 0,1) para obtener líneas más limpias, en lugar de la textura agresiva por defecto.
- Preservación de patrimonio documental: mejorar escaneos degradados de baja resolución con control granular del nivel de invención de detalle, ajustando `s` por lote según el tipo de documento.
- Procesamiento por lotes con preferencias de usuario: exponer `s` como parámetro configurable por imagen, lote o perfil de usuario en un servicio de mejora de imágenes, ya que el modelo interpola suavemente entre extremos.
- Generación texto-a-imagen con control de nitidez: emplear el módulo de control de detalle de forma independiente para generar imágenes con un nivel de detalle elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,6 GB en safetensors; no se detalla precisión de los pesos, por lo que no puede estimarse con fiabilidad la VRAM exacta.
- Al tratarse de un modelo basado en Qwen-Image 2.1 con salidas de alta resolución (los ejemplos usan resolución 1024), la VRAM de inferencia dependerá del tamaño del tower de difusión del base, no disponible en la información.
- El modo de mejora duplica aproximadamente el coste de inferencia respecto al modo estándar.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del base y las resoluciones de salida, cabe esperar requisitos de gama alta, pero no hay dato confirmado.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: el código de inferencia se distribuye a través de DiffSynth-Studio (GitHub y ModelScope); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de difusión de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-SR | No disponible | No disponible | No se han publicado benchmarks | Other | Hugging Face y ModelScope |
| Alternativas de SR generativa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría (superresolución generativa con control de detalle), ya que la información proporcionada no incluye benchmarks ni detalles de parámetros.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos concretos; es necesario revisar el texto de licencia completo antes de un uso comercial.
- La model card advierte de que el modelo puede modificar ligeramente el contenido de la imagen al eliminar ruido; no es una superresolución estrictamente fiel a nivel de píxel.
- Los valores altos de `s` añaden textura; en retratos, ilustraciones y fotografía de producto limpia un valor excesivo puede resultar artificial, según indica el propio autor.
- La reconstrucción de texto depende de un prompt descriptivo; sin él, o con prompts incorrectos, la exactitud del texto reconstruido no está garantizada.
- El modo de mejora duplica el coste de inferencia, lo que afecta a presupuestos de latencia en producción.
- No hay datos publicados de sesgos, idiomas soportados ni evaluación de alucinación; el entrenamiento descrito está orientado a escenas con texto, con énfasis en chino.
- No se han publicado benchmarks ni descargas/likes: la adopción y el rendimiento comparado no pueden verificarse todavía.
- No se proporciona información sobre requisitos de hardware ni sobre cómo integrarlo en pipelines de producción al margen de DiffSynth-Studio.

## Enlaces

- Hugging Face: https://huggingface.co/DiffSynth-Studio/Qwen-Image-2.1-SR
- ModelScope: https://modelscope.cn/models/DiffSynth-Studio/Qwen-Image-2.1-SR
- GitHub de DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Informe técnico (arXiv): https://arxiv.org/abs/2611.24212
