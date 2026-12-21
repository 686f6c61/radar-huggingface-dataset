# Lukhausen/colour-restoration-v27-2000

## Resumen

`Lukhausen/colour-restoration-v27-2000` es un adaptador LoRA de rango 128 para restauración fotográfica, publicado por el usuario Lukhausen sobre el modelo base `black-forest-labs/FLUX.2-klein-base-9B`. El adaptador resuelve dos tareas con un único juego de pesos: reparación de color en fotografías que han perdido saturación o presentan dominantes y manchas, y coloreado de fotografías en blanco y negro. La tarea se selecciona en tiempo de inferencia mediante el tensor de embeddings de prompt correspondiente, sin necesidad de recargar el adaptador.

El checkpoint se entrenó durante 2.000 actualizaciones sobre FLUX.2 Klein Base 9B, con un único optimizador que recibió 1.400 actualizaciones de reparación de color e identidad y 600 de monocromo. El repositorio ocupa 0,4 GB y contiene un único fichero `v27/shared.safetensors` con el adaptador compartido. Es relevante para pipelines de digitalización de archivo fotográfico, restauración de colecciones históricas y flujos de image-to-image que requieran un adaptador ligero sobre un modelo de difusión de 9B parámetros.

La información pública disponible es escasa: no consta licencia explícita del adaptador, no hay datos de benchmarks ni métricas cuantitativas de calidad, y el autor remite a las condiciones de acceso y licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre modelo de difusión FLUX.2 Klein Base 9B |
| Parametros totales | No disponible (adaptador de 0,4 GB; el modelo base es de 9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor remite a las condiciones del modelo base) |
| Formato de pesos | safetensors (`v27/shared.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 entrenado sobre FLUX.2 Klein Base 9B en la revisión `32773329fbe7e81a90ef971740e8ba4b0364ecf3`. Un único optimizador acumuló 2.000 actualizaciones: 1.400 correspondientes a reparación de color e identidad y 600 a monocromo. El resultado es un adaptador compartido que cubre ambas tareas, seleccionables mediante el prompt embedding. Las embeddings de prompt congeladas son idénticas a las de la versión V25 del autor.

La inferencia se realiza cargando FLUX.2 Klein 9B en la revisión `92196c8e11f7b6cf2b7493e037d8c5345c559216` junto con la fotografía de referencia, con 4 pasos de inferencia, guidance 1.0 y escala de LoRA 1.0. En lugar del codificador de texto se suministra el tensor `prompt_embeds` del fichero elegido. El autor indica que la etapa opcional de transferencia local de color empleada en sus evaluaciones es independiente de este adaptador.

Los dos prompts documentados son: uno de reparación de color, que corrige dominantes, decoloración, manchas y tono desigual preservando iluminación, composición, personas, objetos, texturas y formas; y otro de coloreado, que convierte una fotografía en blanco y negro en color realista con tonos de piel, vegetación, cielo, ropa y materiales verosímiles, manteniendo los blancos neutros y la composición exacta.

## Capacidades

- Reparación de color en fotografías con dominantes, decoloración, manchas o tono desigual.
- Coloreado de fotografías en blanco y negro con colores naturales y variados.
- Preservación de composición, formas, texturas, iluminación y detalles finos en ambos modos.
- Selección de tarea mediante prompt embedding sin recargar el adaptador.
- Flujo image-to-image con 4 pasos de inferencia y guidance 1.0.
- Compatibilidad con la librería `diffusers`.
- No dispone de soporte de texto, tool calling, agentes ni capacidades multilingües: es un adaptador de imagen.

## Casos de uso

- Digitalización de archivo fotográfico histórico: aplicar el modo de coloreado a negativos y copias en blanco y negro escaneadas para obtener versiones a color de referencia, manteniendo la composición y los detalles originales.
- Restauración de colecciones con decoloración: usar el modo de reparación para corregir dominantes y pérdida de saturación en copias en color envejecidas, preservando las zonas cuyo color ya era correcto.
- Pipelines de image-to-image en producción: integrar el adaptador en un flujo `diffusers` con 4 pasos de inferencia para procesar lotes de fotografías con un coste computacional bajo respecto al modelo base.
- Preservación de patrimonio documental: generar versiones restauradas de fotografías de archivo municipal o familiar para su publicación, manteniendo siempre el original como referencia.
- Edición fotográfica profesional: corregir manchas y tonos desiguales en copias escaneadas antes de su impresión o retoque final.
- Investigación en restauración de imagen: servir como línea base reproducible (adaptador de rango 128, 2.000 actualizaciones, prompts congelados) para comparar estrategias de coloreado y reparación.
- Flujos de aumento de datos: producir variantes coloreadas de fotografías monocromas para entrenar o evaluar otros modelos de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que el checkpoint se seleccionó tras comparar dos duraciones de entrenamiento sobre un panel de evaluación separado, pero no se aportan métricas cuantitativas.

## Requisitos de hardware

- El adaptador ocupa 0,4 GB en disco; el requisito real lo determina el modelo base FLUX.2 Klein 9B.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la precisión y del modelo base de 9B parámetros.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; debe evaluarse según el modelo base.
- Opciones de despliegue: `diffusers` (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusión.
- Latencia y throughput: no disponible; la inferencia se especifica con 4 pasos y guidance 1.0.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de restauración fotográfica o coloreado en la información disponible.

## Limitaciones y advertencias

- En entradas en blanco y negro existen muchas coloraciones plausibles; los colores generados son estimaciones y pueden diferir de la escena histórica real.
- Las dominantes extremas, las manchas y la pérdida de detalle pueden persistir tras la restauración.
- Algunas fotografías en blanco y negro pueden quedar con un aspecto apagado.
- El adaptador se seleccionó tras comparar dos duraciones de entrenamiento sobre un panel de evaluación separado; no se publican métricas.
- La licencia del adaptador no está disponible; el autor remite a las condiciones de acceso y licencia del modelo base, que deben verificarse antes de un uso comercial.
- No se documentan sesgos, idiomas ni longitud de contexto; el adaptador no procesa texto libre más allá de los prompt embeddings suministrados.
- Se recomienda contrastar el resultado con la fotografía original y conservar siempre el original.
- SHA-256 del adaptador compartido: `b513cbdee0e4e021ec4b9566825530fab89c86f79eec7b1c92423b655d1e7d7d`.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Lukhausen/colour-restoration-v27-2000
- Modelo base FLUX.2 Klein Base 9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- Modelo base FLUX.2 Klein 9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Versión V25 del autor: https://huggingface.co/Lukhausen/colour-restoration-v25-1200
- Prompt embedding de reparación de color: https://huggingface.co/Lukhausen/colour-restoration-v25-1200/resolve/8aa8edf9d7c2e1a801453698294e81684462946b/v25/colour-prompt.safetensors
- Prompt embedding de coloreado: https://huggingface.co/Lukhausen/colour-restoration-v25-1200/resolve/8aa8edf9d7c2e1a801453698294e81684462946b/v25/mono-prompt.safetensors
