# abbuibuibui/ElzeSilhoueska-Lora

## Resumen
ElzeSilhoueska-Lora es un LoRA de personaje no oficial para el personaje Elze Silhoueska de la serie *In Another World With My Smartphone*, entrenado por el usuario abbuibuibui sobre la línea AutismMix Pony (derivada de SDXL). Resuelve un caso muy concreto de generación de imágenes: reproducir de forma consistente el aspecto verificado del personaje (pelo plateado largo, ojos verdes y adornos morados para el pelo) mediante un único token de activación y un conjunto de etiquetas de calidad propias de Pony.

El repositorio contiene actualmente solo los pesos de la línea AutismMix Pony, en la carpeta `autism_pony/`, y el autor advierte explícitamente de que no deben cargarse sobre Illustrious ni MOSS. No es una versión oficial ni cuenta con respaldo del titular de los derechos del personaje; es un derivado hecho por un aficionado. Para desarrolladores y creadores que trabajen con SDXL/Pony, es relevante como ejemplo de adaptación de bajo rango (rank 64, alpha 32) con receta de inferencia y semilla de evaluación reproducibles.

La ficha refleja únicamente los datos publicados en el repositorio: no hay información sobre arquitectura interna más allá de lo típico de un LoRA SDXL, ni benchmarks, ni datos de descargas o likes (ambos en cero en el momento de la extracción).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL, línea AutismMix Pony (adaptador de bajo rango sobre el modelo base) |
| Parametros totales | No disponible de forma explícita; el fichero recomendado E6 pesa 456.495.932 bytes, coherente con un LoRA de rango 64 sobre SDXL |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión para imágenes) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | en, zh (los prompts de la model card están en inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (estructura de LoRA, librería diffusers) |

## Arquitectura y entrenamiento
Se trata de un LoRA de personaje de rango 64 con alpha 32, pensado para inyectarse en modelos SDXL de la familia Pony, en concreto AutismMix Pony. El autor indica que los pesos de esa línea están en `autism_pony/`, que los ficheros de WAI/Illustrious se añadirán más adelante en la raíz y que los de MOSS-Image irán en `moss/`. Los ficheros `elze_silhoueska-000001` a `elze_silhoueska-000006` corresponden a las épocas E1 a E6, mientras que el fichero sin numerar `elze_silhoueska.safetensors` es la época E7 y no es el recomendado. Se recomienda E6 con peso 1.0, con SHA-256 `c1490da4d3887990ed72bdd2158e6d8c9e60549cf5106f53e87284658bd9c8a2`.

El entrenamiento usó 65 imágenes fijas, con repeticiones 2, 7 épocas y 350 pasos de optimizador. Las leyendas de entrenamiento son prosa en lenguaje natural y la ropa se describe en el prompt, sin token de activación separado para cada atuendo. La receta de inferencia documentada es 832×1216, muestreador Euler a, 24 pasos, CFG 6 y CLIP skip 2; los prompts negativos incluyen exclusiones específicas como `source_pony`, `source_furry`, `short silver hair`, `purple headband` o `heterochromia`. No se indica en la información disponible qué modelo base exacto, dataset complementario o método de captura se empleó más allá de estos parámetros.

## Capacidades
- Generación de imágenes de personaje con apariencia consistente (pelo plateado largo, ojos verdes, adornos morados para el pelo) mediante el token de activación `elze_silhoueska`.
- Control de atuendo y pose a través de descripción en lenguaje natural en el prompt (por ejemplo, vestido rojo, guanteletes o sentado en exterior).
- Compatible con el ecosistema Pony de etiquetas de calidad (`score_9, score_8_up, score_7_up, source_anime`).
- Generación de retratos y figuras de cuerpo completo en resolución SDXL (832×1216 en los ejemplos).
- Exclusión de atributos no deseados mediante prompt negativo específico (evita peinados o accesorios alternativos del personaje).
- Capacidad multilingüe limitada a los idiomas declarados (inglés y chino) en la documentación; el autor incluye un README en chino.
- No dispone de tool calling, capacidades de agente, visión ni audio: es un adaptador de difusión puramente visual.

## Casos de uso
- Ilustración de fan art consistente: usar el token `elze_silhoueska` junto a las etiquetas de calidad Pony para obtener retratos del personaje con rasgos estables entre generaciones, reduciendo la deriva de peinado y color de ojos.
- Prototipado de portadas o paneles para proyectos derivados del anime: generar múltiples poses y atuendos en 832×1216 con una receta fija (Euler a, 24 pasos, CFG 6, CLIP skip 2) para composición previa.
- Generación por lotes de variantes de vestuario: describir la ropa en el prompt sin cambiar el token de personaje, útil para catálogos de fan art o stickers.
- Integración en pipelines de diffusers en Python: cargar el LoRA sobre un modelo Pony compatible con `diffusers` y automatizar la generación condicional por lista de prompts.
- Filtrado y depuración de prompts negativos: emplear el conjunto negativo documentado para excluir rasgos ajenos al personaje (pelo corto, heterocromía, lazo rojo) en procesos de curación de imágenes.
- Evaluación comparativa de LoRAs de personaje: el SHA-256 de E6 y la receta documentada permiten reproducir resultados y comparar frente a otros adaptadores en estudios internos de calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta tres imágenes de muestra seleccionadas (E6 con peso 1.0) como referencia visual de calidad, sin métricas cuantitativas (CLIP score, FID, similitud facial, etc.).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la ficha; como referencia cualitativa, los LoRA sobre SDXL suelen requerir el modelo base completo en memoria (del orden de varios gigabytes en fp16), pero la información proporcionada no incluye cifras medidas.
- GPU recomendadas: no disponibles; el autor no especifica A100, H100, RTX 4090 ni otros modelos.
- Compatibilidad con GPU de consumo: no especificada por el autor. La resolución usada en los ejemplos (832×1216) es propia de tarjetas con capacidad SDXL, pero no se confirma.
- Opciones de despliegue: la librería declarada es `diffusers`; no se mencionan vLLM, llama.cpp ni Ollama (no aplico a un LoRA de difusión). El autor advierte que los ficheros no deben cargarse sobre Illustrious ni MOSS, solo sobre la línea AutismMix Pony.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible en la información proporcionada: el repositorio no referencia otros LoRAs de personaje ni modelos comparables.

## Limitaciones y advertencias
- Licencia `creativeml-openrail-m`: permite uso comercial y generación derivada con condiciones; conviene revisar sus cláusulas antes de integrarlo en productos.
- Es un derivado hecho por un aficionado; los derechos del personaje y de la obra original pertenecen a sus titulares.
- El repositorio solo contiene pesos de la línea AutismMix Pony; la carga sobre Illustrious o MOSS está explícitamente desaconsejada por el autor.
- La versión recomendada es E6 (peso 1.0); el fichero sin numerar (`elze_silhoueska.safetensors`) es E7 y no se recomienda.
- Los rasgos del personaje fuera de lo verificado (atuendos alternativos, peinados cortos, accesorios distintos) requieren prompts negativos específicos; sin ellos el modelo puede derivar hacia rasgos no deseados.
- El entrenamiento se hizo con solo 65 imágenes y 350 pasos: puede haber sobreajuste y menor variabilidad de poses o expresiones.
- Sesgos no documentados; no se han publicado evaluaciones de sesgo ni métricas de fidelidad.
- El uso del modelo puede generar contenido inadecuado si no se controla el prompt; no hay filtros documentados.
- Los resultados dependen fuertemente del modelo base exacto (AutismMix Confetti para las muestras) y de la receta de muestreo.
- Datos de popularidad en cero (0 descargas, 0 likes) en el momento de la extracción; no hay avales de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/abbuibuibui/ElzeSilhoueska-Lora
- README en inglés: incrustado en la URL de Hugging Face
- README en chino: ./README_zh.md (relativo al repositorio; no se proporciona enlace absoluto)
- Carpeta de pesos recomendados: ./autism_pony/elze_silhoueska-000006.safetensors (relativo al repositorio; no se proporciona enlace absoluto)
- Recursos adicionales (paper, blog, demo): no disponibles en la información proporcionada.
