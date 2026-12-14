# mertcobanov/Underground-2-Bayview-Nights-City32-Short

## Resumen

Underground 2 — Bayview Nights (City32 Short v1.0) es un adaptador LoRA de tipo *style adapter* para el modelo de generación de imagen Qwen Image 2.1, desarrollado por el usuario mertcobanov. Su propósito es reproducir la estética nocturna de la ciudad ficticia de Bayview del videojuego *Need for Speed: Underground 2* (2004): paisajes urbanos costeros con autopistas elevadas, neones ámbar, rascacielos y reflejos en asfalto mojado.

Se trata de un adaptador de bajo rango (0,2 GB en el repositorio) que se aplica sobre los pesos del modelo base Qwen/Qwen-Image-2.1 y se invoca mediante la palabra clave de activación `bvtnght`. Está pensado para flujos de trabajo en ComfyUI y para generación de arte de entorno con temática retro-racing de principios de los 2000.

Su relevancia es acotada: es un LoRA de nicho, con cero descargas y cero valoraciones en el momento de la consulta, orientado a un caso de uso muy específico (arte conceptual y fondos inspirados en un videojuego concreto) y distribuido bajo licencia de investigación de Qwen, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen/Qwen-Image-2.1; el modelo base es un modelo de difusión texto-a-imagen |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB y contiene el adaptador, no el modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el prompt de texto es la entrada) |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA se aplican en el formato de precisión del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | qwen-research (etiquetada como "other" en los metadatos de Hugging Face) |
| Formato de pesos | safetensors (City32-Short-v1.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre Qwen Image 2.1, un modelo de difusión texto-a-imagen. La model card indica que fue entrenado con renders de Bayview y que el adaptador actúa como *style adapter*: no introduce nuevos objetos por sí mismo, sino que sesga la distribución visual del modelo base hacia la paleta y la composición de la ciudad nocturna del juego (luces ámbar, cielo índigo, arquitectura densa, reflejos en pavimento mojado).

No se especifican en la información disponible el número de pasos de entrenamiento, el tamaño del dataset, la resolución de entrenamiento ni si se emplearon técnicas de regularización o *captioning* automático. La model card documenta el uso práctico: palabra de activación `bvtnght`, fuerza recomendada de 0,90 y resolución de 1536 × 864. Se incluyen además un flujo de trabajo de ComfyUI y un fichero de prompts y semillas.

## Capacidades

- Generación de imágenes texto-a-imagen con estética de ciudad nocturna costera de principios de los 2000.
- Reproducción de motivos visuales concretos: autopistas elevadas, rótulos de neón, marquesinas de cine, muelles, ferris wheels, campanarios, plazas con fuentes y redes de rampas.
- Control de composición mediante prompts descriptivos largos y detallados (la model card incluye prompts de varias líneas con indicaciones de cámara, iluminación y profundidad).
- Aplicación mediante palabra de activación `bvtnght` con fuerza ajustable (0,90 recomendada).
- Integración en ComfyUI mediante el flujo de trabajo incluido.
- Reproducibilidad mediante semillas documentadas (42518, 72713, 15846, 84521, 39017, 36124).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo.

## Casos de uso

- Fondos y arte conceptual para proyectos de videojuego de carreras retro: el adaptador genera panorámicas de ciudad nocturna con la paleta y los motivos de Bayview, útil para *moodboards* y *key art* de proyectos inspirados en la era de *Need for Speed: Underground 2*.
- Diseño de niveles y *environment art*: las vistas elevadas y a pie de calle generadas sirven como referencia de composición para modeladores y artistas de entorno que necesitan variaciones rápidas de una misma ciudad.
- Creación de *thumbnails* y portadas para contenido de YouTube o streaming sobre juegos de carreras: la resolución 1536 × 864 y el formato panorámico encajan con miniaturas y cabeceras.
- Ilustraciones para mods y *fan art*: el LoRA permite generar escenas coherentes con la estética del juego original sin necesidad de entrenar un modelo desde cero.
- Prototipado rápido de *skylines* y composiciones urbanas: la fuerza ajustable del adaptador permite mezclar el estilo Bayview con otros estilos del modelo base para explorar variantes.
- Producción de fondos para presentaciones, webs o material promocional de temática racing retro, siempre que el uso previsto sea compatible con la licencia de investigación.
- Generación de variaciones controladas mediante semillas fijas, útil para equipos que necesitan reproducir una misma escena con cambios menores de encuadre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en disco; el requisito real de VRAM viene determinado por el modelo base Qwen/Qwen-Image-2.1, cuyas especificaciones no se detallan en la información proporcionada.
- No se dispone de datos sobre VRAM mínima, GPU recomendadas ni si el modelo base cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Opciones de despliegue documentadas: ComfyUI (se incluye flujo de trabajo City32-Short-ComfyUI.json). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un adaptador de difusión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRA o modelos de la misma categoría (adaptadores de estilo para Qwen Image 2.1 o modelos de difusión con estética de videojuego) que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia qwen-research: el uso comercial está restringido; es necesario revisar el fichero LICENSE del repositorio antes de cualquier despliegue productivo.
- Modelo de nicho con cero descargas y cero valoraciones: no hay evidencia comunitaria de calidad ni de estabilidad de resultados.
- Solo soporta inglés en los prompts; no se documenta comportamiento con otros idiomas.
- El adaptador depende por completo del modelo base Qwen/Qwen-Image-2.1; sin él no es funcional.
- Riesgo de sobreajuste al estilo: con fuerza 0,90 los resultados pueden perder diversidad y repetir composiciones similares a las de los ejemplos.
- No se documentan sesgos conocidos ni métricas de fidelidad; la evaluación es cualitativa a partir de las imágenes de ejemplo.
- La model card se presenta como "Unofficial research LoRA", sin afiliación con Electronic Arts ni con la franquicia *Need for Speed*; el uso de marcas o diseños reconocibles puede tener implicaciones legales adicionales.
- No hay información sobre el dataset de entrenamiento, por lo que no se puede evaluar el riesgo de reproducción de material protegido.

## Enlaces

- Hugging Face: https://huggingface.co/mertcobanov/Underground-2-Bayview-Nights-City32-Short
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Pesos del LoRA: City32-Short-v1.safetensors (en el repositorio)
- Flujo de trabajo ComfyUI: City32-Short-ComfyUI.json (en el repositorio)
- Prompts y semillas: PROMPTS.md (en el repositorio)
- Licencia: LICENSE (en el repositorio)
