# farc077/Lisa_Gilroy_KREA2

## Resumen

Lisa_Gilroy_KREA2 es un adaptador LoRA de tipo text-to-image publicado por el usuario farc077 en Hugging Face. Se trata de un LoRA de identidad ("ONESHOTLORA") entrenado para reproducir el rostro y la apariencia de la comediante Lisa Gilroy sobre el modelo base krea/Krea-2-Raw. El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador, no un modelo completo.

El modelo resuelve un problema muy concreto: la generación consistente de un sujeto determinado en imágenes sintéticas sin necesidad de entrenar un modelo desde cero. Para ello emplea la técnica LoRA (Low-Rank Adaptation), que congela los pesos del modelo base e inyecta matrices de bajo rango entrenadas sobre un pequeño conjunto de imágenes del sujeto. La activación se realiza mediante la palabra disparadora `L1S4G`.

La relevancia es limitada y de nicho: se trata de un adaptador de personaje con cero descargas y cero likes en el momento de la consulta, orientado a ilustración, memes o contenido creativo personal. No aporta innovaciones arquitectónicas y su interés técnico reside en el flujo de entrenamiento (OneShotLoRA) y en la integración con Krea-2-Raw mediante ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de difusión text-to-image (Krea-2-Raw) |
| Parametros totales | no disponible (el repo pesa 0,2 GB, correspondiente a los pesos del adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt se procesa mediante el text encoder del modelo base) |
| Licencia | other (licencia personalizada del autor; consultar el repositorio) |
| Formato de pesos | no disponible (repo de 0,2 GB; presumiblemente safetensors del adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se basa en la técnica LoRA aplicada sobre Krea-2-Raw, un modelo de difusión para generación de imágenes a partir de texto. LoRA introduce matrices de descomposición de bajo rango en determinadas capas del modelo base, de modo que solo se entrenan esos parámetros adicionales mientras el resto permanece congelado. Esto reduce drásticamente el coste de entrenamiento y el tamaño del artefacto resultante, coherente con los 0,2 GB del repositorio.

El autor indica que el adaptador se generó mediante la plataforma OneShotLoRA, un servicio orientado a entrenar LoRAs de identidad a partir de un conjunto reducido de imágenes. No se especifican en la model card el número de imágenes de entrenamiento, el número de pasos, la tasa de aprendizaje, el rango del LoRA ni la composición del dataset. Tampoco se documenta el uso de RLHF, DPO ni ninguna innovación técnica adicional. La única información operativa es la palabra disparadora `L1S4G`, necesaria para activar la identidad aprendida.

## Capacidades

- Generación de imágenes fotorrealistas de la comediante Lisa Gilroy a partir de prompts en lenguaje natural.
- Control de vestuario, entorno y pose mediante la descripción textual (la model card incluye ejemplos con camisa formal, vestido de pastel y camiseta con vaqueros).
- Activación de la identidad mediante la palabra disparadora `L1S4G`.
- Composición de escenas: interior de oficina, campo de hierba, exterior con pared lisa, según los widgets de ejemplo.
- Integración con flujos de ComfyUI, a juzgar por los nombres de los archivos de salida de ejemplo (`ComfyUI_temp_*.png`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto; es exclusivamente un generador de imágenes.
- Capacidades multilingües: no documentadas; dependen del text encoder del modelo base.

## Casos de uso

- Ilustración editorial y humor gráfico: generar viñetas o imágenes satíricas con la figura de Lisa Gilroy para artículos de comedia, usando prompts descriptivos y la palabra `L1S4G` para mantener la identidad del personaje.
- Contenido para redes sociales: crear publicaciones temáticas con el personaje en distintos escenarios (oficina, exterior, eventos) sin necesidad de sesión fotográfica, aprovechando la consistencia de identidad que aporta el LoRA.
- Prototipado de personajes para guiones: visualizar escenas de un guion o sketch cómico con el personaje caracterizado de forma concreta antes de producción.
- Pruebas de vestuario y estilismo virtual: iterar combinaciones de ropa y entornos sobre el mismo rostro para explorar direcciones creativas.
- Integración en pipelines de ComfyUI: encadenar el LoRA con otros nodos (upscaling, controlnet, inpainting) para flujos de generación más elaborados en un estudio pequeño.
- Experimentación con OneShotLoRA: servir como ejemplo práctico de adaptador de identidad de bajo coste para quienes quieran replicar el flujo con otros sujetos.
- Creación de avatares o material promocional de fan: generar imágenes del personaje para proyectos de fans, siempre que se respete la licencia y los derechos de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base Krea-2-Raw. Como referencia orientativa, los modelos de difusión de imagen de gran tamaño suelen requerir entre 8 y 24 GB de VRAM según resolución y precisión, pero este dato no está confirmado para Krea-2-Raw.
- GPU recomendadas: no disponibles. Por categoría de modelo (difusión de imagen), serían habituales GPU con 16 GB o más (RTX 4080/4090, A100, H100), pero no hay confirmación.
- ¿Cabe en GPU de consumo? No confirmado; depende del modelo base, no del LoRA, que solo añade 0,2 GB.
- Opciones de despliegue: ComfyUI (evidenciado por los nombres de archivo de ejemplo); otras opciones como Automatic1111, Diffusers o InvokeAI no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lisa_Gilroy_KREA2 (farc077) | LoRA de identidad sobre Krea-2-Raw | no disponible (repo 0,2 GB) | no aplica | other | Hugging Face, 0 descargas |
| LoRAs de identidad en OneShotLoRA (otros sujetos) | LoRA de identidad sobre distintos bases | variable | no aplica | variable | Plataforma OneShotLoRA |
| Krea-2-Raw (modelo base) | Difusión text-to-image completo | no disponible | no aplica | no disponible | Hugging Face (krea/Krea-2-Raw) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un LoRA de identidad sobre un personaje real, puede reproducir sesgos del dataset de entrenamiento y del modelo base.
- Riesgo de alucinación: en modelos de difusión se traduce en artefactos visuales, deformaciones anatómicas o pérdida de parecido con el sujeto cuando el prompt se aleja de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: no hay información sobre idiomas soportados; el rendimiento dependerá del text encoder del modelo base.
- Restricciones de licencia: la licencia es "other" y el autor declara que los usuarios son los únicos responsables del cumplimiento legal. No se especifica si se permite uso comercial; debe consultarse el repositorio antes de cualquier uso en producción.
- Derechos de imagen: el modelo reproduce la apariencia de una persona real (Lisa Gilroy); su uso puede vulnerar derechos de imagen o publicidad según la jurisdicción, y el autor exige no emplearlo con fines ilícitos.
- Madurez del artefacto: cero descargas y cero likes en el momento de la consulta, sin validación comunitaria; no se han publicado métricas de calidad ni comparativas.
- Dependencia del modelo base: requiere descargar y ejecutar Krea-2-Raw, cuyo coste computacional y requisitos de hardware no se detallan en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/farc077/Lisa_Gilroy_KREA2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Plataforma de entrenamiento citada por el autor: https://oneshotlora.com
