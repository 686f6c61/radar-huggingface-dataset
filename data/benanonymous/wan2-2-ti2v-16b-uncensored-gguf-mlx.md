# benANONYMOUS/WAN2.2-TI2V-16B-Uncensored-GGUF.MLX

## Resumen

Wan 2.2 TI2V 17B Uncensored (V10) es una cuantización en formato GGUF.MLX, publicada por el usuario benANONYMOUS, del modelo Phr00t/WAN2.2-14B-Rapid-AllInOne, una variante "uncensored" de la familia WAN 2.2 de Wan-AI. No es un modelo de lenguaje, sino un modelo generativo de vídeo que soporta dos tareas: texto a vídeo (T2V) e imagen a vídeo (I2V). El repositorio ocupa 221,1 GB e incluye pesos en safetensors y GGUF, con 16.394.878.784 parámetros según los metadatos del Hub (el autor lo etiqueta como 17B).

Su relevancia radica en que ofrece una alternativa sin censura de contenido para pipelines de generación de vídeo en ComfyUI, con pesos cuantizados orientados a ejecución local y a Apple Silicon mediante MLX. El modelo base es un "all-in-one" de Phr00t que combina las etapas de generación de la familia WAN 2.2, y esta versión concreta está pensada para flujos de trabajo de ComfyUI con cargadores compatibles con GGUF.MLX.

La información disponible es limitada: la model card no documenta arquitectura interna, datos de entrenamiento, benchmarks ni requisitos de hardware detallados, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para video de la familia WAN 2.2; detalles internos no documentados) |
| Parametros totales | 16.394.878.784 (etiquetado como 17B por el autor) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF y MLX (etiqueta de formato "GGUF.MLX"); niveles concretos no disponibles |
| Idiomas soportados | en (ingles, segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por la familia a la que pertenece (WAN 2.2) y por las tareas declaradas, se trata de un modelo generativo de vídeo por difusión que opera en dos modalidades: texto a vídeo e imagen a vídeo. El autor indica que esta build es una variante "TI2V 17B Uncensored V10" derivada de Phr00t/WAN2.2-14B-Rapid-AllInOne, un proyecto "Rapid All-in-One" que integra en un único conjunto de pesos las etapas necesarias para la generación de vídeo.

No hay información disponible sobre el número de tokens o frames de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF, DPO o fine-tuning específico para eliminar restricciones de contenido. La model card menciona únicamente que el modelo está pensado para ejecutarse en ComfyUI con cargadores compatibles con GGUF.MLX, y ofrece ajustes de muestreo de referencia (sampler `euler_a`, scheduler `beta`, CFG 1.0 y 4 pasos), lo que sugiere un esquema de destilación o aceleración tipo "rapid" heredado del proyecto upstream. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video): produce clips a partir de una descripción escrita de sujeto, entorno, acción y movimiento de cámara.
- Generación de vídeo a partir de una imagen (image-to-video): toma una imagen de entrada y genera movimiento o cambios descritos en el prompt.
- Integración con ComfyUI mediante flujos de trabajo publicados para esta build.
- Compatibilidad declarada (como guía a probar, no garantizada) con LoRAs de WAN 2.1 y LoRAs de bajo ruido de WAN 2.2; el autor desaconseja LoRAs de alto ruido de WAN 2.2 para esta fusión.
- Variante "uncensored": el autor indica que se han eliminado restricciones de contenido, aunque no detalla el método.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Generación de clips publicitarios cortos: a partir de un prompt detallado se pueden producir planos de producto o escenas de marca en local, ajustando resolución, número de frames y pasos de muestreo en ComfyUI.
- Animación de imágenes fijas para redes sociales: la ruta image-to-video permite dar movimiento a fotografías o ilustraciones existentes describiendo la acción deseada, útil para contenido editorial y promocional.
- Previsualización de storyboards: convertir descripciones de escenas en vídeos de baja resolución para validar encuadres y movimientos de cámara antes de una producción real.
- Creación de contenido sin restricciones temáticas: la naturaleza "uncensored" del modelo lo orienta a proyectos creativos o de investigación que requieren generar escenas que los modelos filtrados rechazan, siempre que el uso cumpla la legislación aplicable.
- Prototipado de efectos visuales en pipelines de postproducción: integrado en ComfyUI, el modelo puede encadenarse con nodos de upscaling, interpolación de frames o corrección de color para generar planos de relleno.
- Investigación sobre modelos de difusión de vídeo: al estar cuantizado en GGUF y MLX, sirve para experimentar con cuantización y ejecución local en Apple Silicon o GPUs de consumo, comparando calidad frente a los pesos completos.
- Automatización de contenido para vídeo vertical: con prompts y ajustes adecuados se pueden generar clips cortos para formatos de redes sociales, aunque la calidad final depende del prompt y de la configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 16,4 mil millones de parámetros, los pesos completos en FP16 rondarían los 32 GB, pero el repositorio incluye cuantizaciones GGUF y MLX cuyo tamaño exacto por archivo no se detalla en la información proporcionada.
- GPU recomendadas: no disponibles. El formato GGUF.MLX sugiere soporte para Apple Silicon (MLX) y para GPUs compatibles con GGUF mediante cargadores de ComfyUI.
- GPU de consumo: no se confirma qué tarjetas consumer pueden ejecutarlo; el tamaño del repositorio (221,1 GB) indica que se requiere espacio en disco considerable y probablemente GPUs con bastante VRAM o descarga por etapas.
- Opciones de despliegue: ComfyUI con cargadores compatibles con GGUF.MLX; el autor advierte de que un cargador de checkpoints estándar de ComfyUI puede no soportar todos los archivos GGUF.MLX.
- Latencia y throughput: no disponibles. Los ajustes de referencia (4 pasos, CFG 1.0) apuntan a generación acelerada, pero no se publican cifras de tiempo por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan 2.2 TI2V 17B Uncensored (esta ficha) | 16,4B | no disponible | no disponible | apache-2.0 | Hugging Face, GGUF/MLX |
| Phr00t/WAN2.2-14B-Rapid-AllInOne (modelo base) | ~14B (segun nombre) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| WAN 2.2 (familia original de Wan-AI) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face / Wan-AI |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser una variante "uncensored" es esperable que genere contenido sensible o inapropiado sin filtros; el uso en producción exige moderación propia y cumplimiento legal.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir artefactos, incoherencias temporales y detalles irreales; los resultados dependen del prompt, la imagen de entrada, la resolución, el número de frames y los ajustes de generación.
- La compatibilidad con LoRAs no está garantizada entre variantes de WAN; el autor recomienda probar antes de usar en producción.
- El modelo está etiquetado como "not-for-all-audiences", lo que implica contenido potencialmente no apto para todo público.
- La licencia declarada es apache-2.0, pero el modelo deriva de un proyecto upstream cuyas condiciones no se detallan en la información disponible; conviene verificar la licencia del modelo base antes de un uso comercial.
- El soporte de GGUF.MLX depende del cargador y del runtime; un cargador estándar de ComfyUI puede no funcionar con todos los archivos.
- El idioma declarado es únicamente inglés; no hay información sobre calidad con prompts en castellano.
- No hay datos de benchmarks, por lo que no se puede evaluar objetivamente la calidad frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/benANONYMOUS/WAN2.2-TI2V-16B-Uncensored-GGUF.MLX
- Modelo base (Phr00t/WAN2.2-14B-Rapid-AllInOne): https://huggingface.co/Phr00t/WAN2.2-14B-Rapid-AllInOne
- Archivos del modelo base: https://huggingface.co/Phr00t/WAN2.2-14B-Rapid-AllInOne/tree/main
- ComfyUI (GitHub): https://github.com/comfyanonymous/ComfyUI
- Documentación de ComfyUI: https://docs.comfy.org/
- Discord de la comunidad (enlace de la model card): https://discord.gg/nW6XkHmd3W
- YouTube del autor (enlace de la model card): https://www.youtube.com/@frozennorthproductions
