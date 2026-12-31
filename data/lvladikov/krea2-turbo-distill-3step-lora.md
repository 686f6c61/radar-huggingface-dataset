# lvladikov/Krea2-Turbo-Distill-3step-LoRA

## Resumen

Krea2-Turbo-Distill-3step-LoRA es un adaptador LoRA de destilación por pasos (step distillation) desarrollado por el usuario lvladikov para el modelo generador de imágenes Krea 2 Turbo (krea/Krea-2-Turbo). Reduce el número de pasos de denoising necesarios para generar una imagen de 8 a 3, manteniendo la configuración de guiado del modelo base (CFG 1, escrito como `guidance_scale=0.0` en diffusers). Supone una mejora sobre el LoRA de 4 pasos del mismo autor, con énfasis en el detalle fino (piel, pelo, plumas, tejidos).

El LoRA se entrenó con 76.000 muestras en GPUs NVIDIA H100, H200 y B300, empleando destilación por coincidencia de distribuciones (distribution matching) en lugar de imitación directa de la trayectoria del profesor. El resultado son tres pasos de denoising sobre las sigmas nativas del modelo base, lo que acelera el proceso 2,6 veces (de 65,4 s a 24,9 s a 1024×1024 en float16, excluyendo codificación de texto y decodificación VAE).

El adaptador es un LoRA estándar compatible con diffusers, ComfyUI y MLX, sin nodos personalizados ni samplers propios. Se publica bajo la licencia comunitaria de Krea 2 y cuenta con 5.596 descargas y 22 me gusta en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusión Krea 2 Turbo |
| Parametros totales | no disponible (repo de 7,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de texto no tiene idiomas declarados) |
| Licencia | krea-2-community-license (licencia comunitaria de Krea 2) |
| Formato de pesos | no disponible (librería diffusers; formato de LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Krea 2 Turbo como un LoRA de bajo rango, sin modificar la arquitectura del modelo base. El entrenamiento emplea destilación por pasos con coincidencia de distribuciones: en lugar de forzar al estudiante a seguir la trayectoria exacta del profesor, se le enseña a aproximar la distribución de las imágenes que el profesor podría producir plausiblemente, lo que evita el desenfoque y los bordes duplicados típicos de la imitación directa.

El proceso utilizó 76.000 muestras de entrenamiento y ocho críticos (cabezas pequeñas sobre las características intermedias de la base congelada) que evalúan artefactos, fidelidad fotográfica, disposición de la primera llamada, contenido, coherencia con el prompt, rotulación, rostros grandes y el despliegue completo de tres llamadas. Se entrenaron 11 resoluciones, desde 512×768 hasta 1440×1440, incluyendo 1824×1024. El último paso se entrena apuntando a imágenes refinadas por un upscaler, aunque el upscaler no es necesario en inferencia. No se dispone de información sobre la composición del dataset ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en 3 pasos de denoising.
- Reducción de pasos de 8 a 3 respecto al modelo base, con sigmas nativas `[1.0, 0.8633, 0.6123]`; para mayor detalle fino puede usarse `[1.0, 0.8633, 0.5]`.
- Mejora de textura fina: 1,70× la textura fina del profesor en 22 prompts de prueba a 1824×1024.
- Mejora de bordes: 1,01× el nivel del profesor (frente a 1,14× de la versión anterior), con color sin cambios.
- Generación de retratos, vida salvaje, fotografía de alimentos, ilustración de cuento, anime y estilos 3D.
- Compatible con prompts ricos en detalle descriptivo (luz, profundidad de campo, estilo, acción).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio (es un modelo de generación de imagen).

## Casos de uso

- **Generación de retratos fotográficos**: el modelo produce retratos con detalle fino en piel y pelo (por ejemplo, pecas, luz de ventana, profundidad de campo), adecuado para bancos de imágenes o avatares profesionales.
- **Fotografía de naturaleza y vida salvaje**: genera imágenes de fauna (leopardos de las nieves, martines pescadores, flamencos) con detalle de plumas y gotas de agua congeladas, útil para ilustración editorial o material educativo.
- **Fotografía de alimentos**: permite generar imágenes de producto con detalle en texturas (queso derretido, masa chamuscada), útil en menús, catálogos o redes sociales.
- **Ilustración infantil**: genera escenas de cuento con textura de acuarela y bordes suaves, apropiadas para libros infantiles o material escolar.
- **Ilustración anime y key visual**: produce poses dinámicas con linework nítido y colores vivos, útil para concept art o campañas visuales.
- **Prototipado rápido de ideas visuales**: gracias a la reducción de 8 a 3 pasos (2,6× más rápido en denoising), permite iterar sobre conceptos en menos tiempo en pipelines de diseño.
- **Generación de escenas complejas**: maneja prompts con múltiples sujetos (tres gatitos en una cesta, dos golden retrievers jugando) y escenas de multitud (mercado callejero), útil para composición de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona métricas comparativas propias:

| Metrica | Resultado |
|---|---|
| Pasos de denoising | 8 → 3 |
| Velocidad de denoising a 1024×1024 (float16) | 65,4 s → 24,9 s (2,6× más rápido) |
| Coste del adaptador por llamada | dentro de ~1 % |
| Textura fina (22 prompts, 1824×1024) | 1,70× respecto al profesor de 8 pasos |
| Bandas de 16 y 8 píxeles | 1,56× / 1,77× respecto al profesor |
| Bordes duplicados | 1,01× respecto al profesor (anterior: 1,14×) |
| Color | sin cambios |
| Muestras de entrenamiento | 76.000 |

## Requisitos de hardware

- **VRAM estimada**: no disponible explícitamente; el repositorio ocupa 7,4 GB y el adaptador es un LoRA que se añade al modelo base Krea 2 Turbo.
- **GPU recomendadas**: entrenado en NVIDIA H100, H200 y B300. Para inferencia no se indican GPU recomendadas.
- **GPU de consumo**: no se indica si cabe en GPU de consumo; el adaptador es ligero, pero el modelo base Krea 2 Turbo requiere su propia VRAM (no disponible).
- **Opciones de despliegue**: diffusers (Euler estándar), ComfyUI y MLX; el autor menciona un flujo de trabajo opcional para Apple Silicon mediante MLX y LVNodes.
- **Latencia y throughput**: 24,9 s por imagen a 1024×1024 en float16 (excluyendo codificación de texto y decodificación VAE), con 3 pasos.

## Comparativa con modelos similares

| Modelo | Pasos | Velocidad de denoising | Licencia | Disponibilidad |
|---|---|---|---|---|
| Krea2-Turbo-Distill-3step-LoRA | 3 | 24,9 s (1024×1024, float16) | krea-2-community-license | Hugging Face (diffusers, ComfyUI, MLX) |
| Krea2-Turbo-Distill-4step-LoRA (mismo autor) | 4 | toma tres cuartos del tiempo de denoising del de 4 pasos | no disponible | Hugging Face |
| Krea 2 Turbo (modelo base) | 8 | 65,4 s (1024×1024, float16) | no disponible en la información | Hugging Face |

El LoRA de 3 pasos es más rápido que el de 4 pasos (tres cuartos de su tiempo de denoising), pero la imagen queda un poco más lejos de la del profesor; el de 4 pasos sigue siendo el más cercano a las imágenes propias de Turbo en 8 pasos.

## Limitaciones y advertencias

- Es un proyecto en curso: el autor indica que este checkpoint es utilizable tal cual, pero pueden seguir actualizaciones.
- La imagen generada queda un poco más lejos de la del profesor que con el LoRA de 4 pasos.
- La licencia krea-2-community-license impone restricciones para uso comercial; debe consultarse el PDF de la licencia incluido en el repositorio.
- El último paso se entrena apuntando a imágenes refinadas por un upscaler; aunque no es necesario upscaler en inferencia, esta configuración puede influir en el resultado.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni límites de contexto.
- No se dispone de datos sobre requisitos mínimos de VRAM del modelo base.
- Es un adaptador: requiere el modelo base krea/Krea-2-Turbo para funcionar, no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/lvladikov/Krea2-Turbo-Distill-3step-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- LoRA de 4 pasos del mismo autor: https://huggingface.co/lvladikov/Krea2-Turbo-Distill-4step-LoRA
- Licencia: https://huggingface.co/lvladikov/Krea2-Turbo-Distill-3step-LoRA/blob/main/LICENSE.pdf
- Nodos MLX del autor (LVNodes): https://huggingface.co/lvladikov/Com (enlace parcial en el README)
