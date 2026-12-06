# lvladikov/MOSS-Base-Distill-4step-LoRA

## Resumen

MOSS-Base-Distill-4step-LoRA es un adaptador LoRA de destilación de pasos (step distillation) para el modelo de difusión texto-a-imagen MOSS-Image Base, desarrollado por el usuario lvladikov. Su función es reducir el coste de inferencia de MOSS-Image Base de 50 pasos con CFG 5 (equivalente a 100 llamadas al modelo) a solo 4 pasos con CFG 1 (4 llamadas al modelo), manteniendo la calidad visual y de detalle del modelo profesor. Según la model card, esto supone aproximadamente 17 veces menos tiempo de GPU por imagen: 45,9 segundos frente a 776,7 segundos para el mismo lote de 22 imágenes a 1824×1024 en Comfy Cloud.

El adaptador se entrena mediante distribución de coincidencia (distribution matching) contra el profesor de 50 pasos, usando un crítico que compara las imágenes generadas con las del profesor y con fotografías reales. Emplea el propio sampler y schedule de MOSS, con una llamada al modelo por paso en lugar de dos. El checkpoint publicado (chk00027000) contiene 27.000 muestras de entrenamiento, rango 64 y 252 módulos, y se distribuye bajo licencia Apache 2.0.

La relevancia de este LoRA radica en que hace viable el despliegue de MOSS-Image Base en entornos de producción con requisitos de latencia estrictos, sin necesidad de recurrir a otros modelos de difusión más rápidos pero de menor calidad. Soporta 12 resoluciones entrenadas, desde 768×512 hasta 1824×1024, y mantiene la capacidad de generar texto legible en las imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión texto-a-imagen MOSS-Image Base |
| Parametros totales | no disponible (LoRA de rango 64, 252 módulos; tamaño del repo 1,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible (se distribuye en bf16 para diffusers y ComfyUI) |
| Idiomas soportados | no disponible (el texto de los prompts se procesa en el idioma del codificador de texto del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers y ComfyUI) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre MOSS-Image Base, un modelo de difusión texto-a-imagen. La arquitectura del adaptador es un LoRA de rango 64 con 252 módulos, entrenado mediante destilación de pasos por distribución de coincidencia contra el modelo profesor (MOSS-Image Base a 50 pasos con CFG 5 y prompt negativo de calidad). El entrenamiento utiliza un crítico que compara las imágenes generadas con las del profesor y con aproximadamente 8.000 recortes de fotografías reales con caption, lo que ayuda a preservar textura fina y evitar el aspecto lavado.

El conjunto de entrenamiento consta de 27.000 muestras, con 34.000 prompts provenientes del dataset de 3 millones de prompts de Lakonik y 2.877 prompts que deletrean palabras (letreros, menús, pósters, etiquetas). Se entrenó en GPUs NVIDIA H200 y B300. La innovación principal es la reducción de 50 pasos con CFG 5 (100 llamadas al modelo) a 4 pasos con CFG 1 (4 llamadas), usando el sampler y schedule propios de MOSS. Se incluyen dos archivos: uno exacto para diffusers y otro para ComfyUI con un factor de escala de 1,07 en los valores alpha, ya que ComfyUI redondea la suma de pesos y pierde aproximadamente un 7% del cambio del LoRA.

## Capacidades

- Generación de imágenes texto-a-imagen en 4 pasos con CFG 1, manteniendo la calidad del profesor de 50 pasos.
- Generación de texto legible en imágenes: escribe correctamente las cadenas solicitadas en 13 de 15 prompts de prueba de texto a 1824×1024 (el profesor acierta 15).
- Soporte de 12 resoluciones entrenadas: formatos panorámicos, verticales y cuadrados, desde 768×512 y 512×768 hasta 1824×1024 y 1024×1824.
- Fidelidad de textura fina: 1,04× la textura fina del profesor, con neblina 0,94× y color 0,92× en comparación con el profesor.
- Sin aspecto lavado: frente a MOSS-Image Base a CFG 5 sin prompt negativo, neblina 0,70×, color 1,25×, negros no levantados y textura fina 2,1×.
- Compatibilidad con diffusers (Python) y ComfyUI (archivo `_comfyui` a fuerza 1.0).
- Seis flujos de trabajo de ComfyUI incluidos: texto a imagen, layout y PiD 4×, tanto para ComfyUI local como para Comfy Cloud.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni visión más allá de la generación de imágenes.

## Casos de uso

- Generación de imágenes en producción con latencia reducida: el LoRA permite generar imágenes a 1824×1024 en 4 pasos (45,9 s para 22 imágenes en Comfy Cloud) en lugar de 50 pasos (776,7 s), lo que lo hace adecuado para pipelines de generación de contenido a escala.
- Creación de carteles y letreros con texto legible: el modelo escribe correctamente palabras solicitadas en 13 de 15 prompts de texto, lo que permite generar menús, pósters, etiquetas y señalética con texto integrado sin post-procesado.
- Prototipado rápido de conceptos visuales: con 4 pasos y CFG 1, se pueden iterar muchas variaciones de una idea en poco tiempo, usando los flujos de ComfyUI incluidos para texto a imagen y layout.
- Generación de imágenes para comercio electrónico: la capacidad de mantener textura fina (1,04× la del profesor) y colores saturados (1,25× frente a CFG 5 sin negativo) es adecuada para fotografía de producto y escenas comerciales.
- Ilustración y arte digital: los prompts de ejemplo incluyen estilos como acuarela, anime, claymation y splash art de videojuego, lo que demuestra versatilidad para distintos estilos artísticos con detalle fino.
- Integración en ComfyUI para flujos de trabajo creativos: el archivo `_comfyui` a fuerza 1.0 y los seis flujos incluidos permiten a artistas y desarrolladores incorporar el LoRA en sus pipelines existentes de ComfyUI sin ajustes manuales.
- Generación de imágenes en entornos con GPUs de gama alta: entrenado en H200 y B300, el LoRA reduce el coste computacional por imagen, lo que puede hacer viable el despliegue en clústeres con GPUs profesionales para aplicaciones de generación masiva.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Pasos de inferencia | 4 (CFG 1) frente a 50 (CFG 5) del profesor |
| Llamadas al modelo | 4 frente a 100 del profesor |
| Tiempo de GPU (22 imágenes a 1824×1024, Comfy Cloud) | 45,9 s frente a 776,7 s del profesor |
| Reducción de tiempo de GPU | ~17× |
| Textura fina (vs. profesor) | 1,04× |
| Neblina (vs. profesor) | 0,94× |
| Color (vs. profesor) | 0,92× |
| Brillo L* (vs. profesor) | 3,4 L* más brillante (escala 0–100) |
| Neblina (vs. MOSS-Image Base CFG 5 sin negativo) | 0,70× |
| Color (vs. MOSS-Image Base CFG 5 sin negativo) | 1,25× |
| Textura fina (vs. MOSS-Image Base CFG 5 sin negativo) | 2,1× |
| Precisión de texto (13 de 15 prompts a 1824×1024) | 13/15 (profesor 15/15) |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base MOSS-Image Base y de la resolución de salida (hasta 1824×1024).
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H200 y B300. Para inferencia, se recomienda una GPU con VRAM suficiente para el modelo base en bf16; no se especifican modelos concretos.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Opciones de despliegue: diffusers (Python) y ComfyUI (local y Comfy Cloud). Se incluyen seis flujos de ComfyUI.
- Latencia y throughput: 45,9 s de tiempo de GPU para 22 imágenes a 1824×1024 en Comfy Cloud (aproximadamente 2,09 s por imagen), frente a 776,7 s del profesor (aproximadamente 35,3 s por imagen).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Base-Distill-4step-LoRA (este) | LoRA rango 64, 252 módulos | no aplica | 4 pasos, ~17× menos tiempo de GPU, texto 13/15 | Apache 2.0 | Hugging Face |
| MOSS-Image Base (profesor) | no disponible | no aplica | 50 pasos, CFG 5, texto 15/15 | no disponible | Hugging Face (OpenMOSS-Team) |
| Otros LoRA de destilación de pasos para difusión | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (LoRA de destilación de pasos para modelos de difusión texto-a-imagen) en la información proporcionada.

## Limitaciones y advertencias

- El LoRA está diseñado específicamente para MOSS-Image Base; no es un modelo autónomo y requiere el modelo base para funcionar.
- En ComfyUI, es necesario usar el archivo `_comfyui` a fuerza 1.0; el archivo exacto para diffusers pierde aproximadamente un 7% del cambio debido al redondeo de ComfyUI.
- La precisión de texto es ligeramente inferior a la del profesor: 13 de 15 prompts correctos frente a 15 de 15 del profesor.
- Las imágenes generadas son en promedio 3,4 L* más brillantes que las del profesor (escala 0–100), lo que puede requerir ajuste de exposición en algunos flujos.
- No se especifican sesgos conocidos, riesgos de alucinación (no aplica a generación de imágenes en el mismo sentido que en texto) ni limitaciones de idioma en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base MOSS-Image Base, que no se especifica en la información proporcionada.
- El modelo se publicó el 6 de diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se han publicado benchmarks estándar (FID, CLIP score) que permitan comparar objetivamente con otros modelos.

## Enlaces

- [Hugging Face: lvladikov/MOSS-Base-Distill-4step-LoRA](https://huggingface.co/lvladikov/MOSS-Base-Distill-4step-LoRA)
- [Modelo base: OpenMOSS-Team/MOSS-Image-Base](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base)
- [Dataset de prompts: Lakonik/t2i-prompts-3m](https://huggingface.co/datasets/Lakonik/t2i-prompts-3m)
- [Paper de referencia: arXiv:2611.17194](https://arxiv.org/abs/2611.17194)
