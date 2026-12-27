# dfernando01/zxfrn-v3

## Resumen

zxfrn-v3 es un LoRA (Low-Rank Adaptation) de Stable Diffusion XL entrenado específicamente sobre el modelo base Pony Diffusion V6 XL (LyliaEngine/Pony_Diffusion_V6_XL). Lo publica el usuario dfernando01 en Hugging Face y su propósito es inyectar en el modelo base la estética y el vocabulario visual de un conjunto de datos concreto, activado mediante la palabra disparadora `zxfrn`.

El artefacto no es un modelo completo sino un adaptador de 0,2 GB de tamaño en el repositorio, entrenado durante 4.342 pasos a resolución 1024, con rango (dim) 32 y alpha 16, y subtítulos de hasta 225 tokens. Se distribuye en formato safetensors y se consume mediante la librería diffusers. Su relevancia es acotada: se trata de una publicación con 87 descargas y 0 likes, sin licencia declarada ni idiomas especificados, orientada a la generación de imágenes de tipo anime/ilustración con contenido explícito.

Conviene advertir de entrada que los ejemplos de la model card incluyen prompts de contenido sexual explícito y que el repositorio no declara licencia, lo que impide determinar las condiciones de uso comercial o de redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (base Pony Diffusion V6 XL); red U-Net de difusión latente con adaptadores de bajo rango |
| Parámetros totales | No disponible (adaptador LoRA con dim 32 y alpha 16; el recuento exacto no se indica) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana de texto limitada a 225 tokens en los subtítulos de entrenamiento |
| Tipos de cuantización | No disponible; el adaptador se publica en safetensors |
| Idiomas soportados | No disponibles (los prompts de ejemplo están en inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`zxfrn_v3.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA aplicado sobre una U-Net de difusión latente SDXL, cuyo modelo base es Pony Diffusion V6 XL. El LoRA se entrenó con rango 32 y alpha 16, lo que implica un factor de escala efectivo de 0,5 sobre las matrices de bajo rango, y durante 4.342 pasos a resolución 1024, con subtítulos de hasta 225 tokens, coherentes con la ventana del codificador de texto de SDXL.

La palabra disparadora es `zxfrn` y el autor recomienda una fuerza (strength) entre 0,6 y 1,0. Las muestras publicadas emplean 35 o 55 pasos, CFG 7, semilla 1 y resolución 1024x1024. No se documentan detalles sobre la composición del dataset de entrenamiento, el uso de regularización, el optimizador ni la tasa de aprendizaje. El modelo base subyacente (Pony Diffusion V6 XL) utiliza la estética de etiquetas tipo Danbooru (`rating_safe`, `score_4`, etc.) en los prompts.

## Capacidades

- Generación de imágenes de tipo ilustración/anime a partir de prompts de texto en inglés, condicionada por la estética de Pony Diffusion V6 XL.
- Activación del concepto entrenado mediante la palabra disparadora `zxfrn`, con control de intensidad mediante el parámetro de fuerza del LoRA (0,6 a 1,0).
- Control mediante prompt negativo para mitigar artefactos anatómicos y marcas de agua (los ejemplos usan etiquetas como `bad anatomy`, `watermark` o `score_4`).
- Soporte de prompts compuestos con múltiples etiquetas descriptivas (vestimenta, encuadre, atributos físicos, pose).
- No dispone de capacidades de texto, razonamiento, código, tool calling, agentes ni visión: es exclusivamente un adaptador text-to-image.
- Capacidades multilingües no documentadas; los ejemplos de la model card están en inglés.

## Casos de uso

- Generación de ilustración estilizada: aplicar el LoRA sobre SDXL/Pony con fuerza entre 0,6 y 1,0 para producir imágenes con el estilo de entrenamiento, manteniendo el resto del pipeline de difusión estándar.
- Producción de arte de personajes dentro de un flujo de trabajo con ControlNet o IPAdapter: el adaptador se acopla como capa adicional a la U-Net sin necesidad de reentrenar el modelo base.
- Exploración creativa con prompt negativo: el uso de etiquetas negativas como `bad anatomy`, `extra fingers` o `watermark` reduce artefactos típicos en manos y anatomía, según los ejemplos publicados.
- Integración mediante diffusers en pipelines de Python: el repositorio se carga con la librería diffusers y `base_model` LyliaEngine/Pony_Diffusion_V6_XL, permitiendo scripting y generación por lotes.
- Experimentación académica sobre LoRA: el caso sirve como ejemplo de adaptación de bajo rango (dim 32, alpha 16) a un SDXL comunitario con 4.342 pasos de entrenamiento.
- Evaluación comparativa de adaptadores: útil para medir cómo varía la fidelidad al concepto con distintos valores de fuerza (0,6 frente a 1,0) y pasos de muestreo (35 frente a 55).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa aproximadamente 0,2 GB (tamaño del repositorio), por lo que requiere el modelo base SDXL/Pony en VRAM adicional.
- VRAM estimada para inferencia: en torno a 10-12 GB en FP16 para SDXL a 1024x1024; no se dispone de cifras oficiales del autor.
- GPU recomendadas: tarjetas con al menos 12-16 GB de VRAM (RTX 3090, RTX 4090, A100, H100). El LoRA no impone requisitos propios adicionales significativos.
- GPU de consumo: cabe en tarjetas de 12 GB o superior; en tarjetas de 8 GB sería necesario usar precisiones reducidas u opciones de ahorro de memoria de SDXL (no documentadas por el autor).
- Opciones de despliegue: diffusers (librería declarada por el autor) con el modelo base Pony Diffusion V6 XL. El autor no documenta compatibilidad con vLLM (no aplica a difusión), llama.cpp ni Ollama; en la práctica el LoRA cargaría con herramientas compatibles con SDXL como ComfyUI o Automatic1111, aunque ello no se declara en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos LoRA equivalentes sobre Pony Diffusion V6 XL para comparar parámetros, contexto (inexistente en difusión), rendimiento, licencia o disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: imposible determinar si se permite uso comercial, redistribución o modificación.
- El autor advierte de que, si el prompt se aleja demasiado de los datos de entrenamiento, el modelo «devuelve imágenes de Pony Diffusion base», es decir, el condicionamiento del LoRA se pierde.
- El concepto «pierced nipples» produce resultados pobres, presuntamente por imperdibles etiquetados erróneamente como piercings en el dataset; algunas figuras presentan piercings con letras inglesas colgando.
- Las escenas complejas con muchos sujetos no se renderizan bien, según el propio autor.
- Los ejemplos publicados contienen contenido sexual explícito y BDSM; el uso del modelo debe ajustarse a las políticas de la plataforma y a la legislación aplicable sobre contenido adulto.
- Riesgo de artefactos anatómicos (manos, extremidades extra, marcas de agua) mitigado parcialmente con prompt negativo, como muestran los ejemplos.
- Idiomas no declarados: los prompts de la model card están en inglés; no hay evidencia de soporte de etiquetas en castellano.
- Poca tracción comunitaria (87 descargas, 0 likes) y fecha de creación muy reciente (23 de diciembre de 2026), por lo que no existe validación externa publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dfernando01/zxfrn-v3
- Modelo base: https://huggingface.co/LyliaEngine/Pony_Diffusion_V6_XL
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
