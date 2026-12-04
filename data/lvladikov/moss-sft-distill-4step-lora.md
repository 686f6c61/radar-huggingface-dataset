# lvladikov/MOSS-SFT-Distill-4step-LoRA

## Resumen

MOSS-SFT-Distill-4step-LoRA es un adaptador LoRA para el modelo de difusion texto-a-imagen MOSS-Image SFT, desarrollado por el usuario lvladikov. Su funcion es destilar el comportamiento del modelo profesor (que requiere 50 pasos de muestreo con CFG 3, es decir, 100 llamadas al modelo por imagen) en un adaptador que genera imagenes en solo 4 pasos con CFG 1, lo que equivale a 4 llamadas al modelo. El resultado es una reduccion de aproximadamente 14 veces en tiempo de GPU por imagen: 26,6 segundos frente a 387,3 segundos para el mismo lote de 22 imagenes a 1024x1024 en Comfy Cloud.

El adaptador se entrena mediante distribution matching contra el profesor de 50 pasos, con un critico que compara las imagenes generadas tanto con las del profesor como con fotografias reales. El checkpoint publicado (chk00060000) acumula 60.000 muestras de entrenamiento con rango 64 y 252 modulos, y fue entrenado primero en una NVIDIA B300 (51.000 muestras, unas 102 horas) y despues en una NVIDIA H200 (9.000 muestras, unas 11 horas). El repositorio ocupa 5,6 GB e incluye dos ficheros de pesos: uno para diffusers/Python y otro optimizado para ComfyUI.

La relevancia de este adaptador radica en que hace viable la generacion de imagenes de alta resolucion (hasta 1824x1024 y 1024x1824) en entornos con recursos limitados, manteniendo el detalle fino del profesor (1,07 veces su textura fina) y una capacidad notable de renderizar texto legible en las imagenes. Esta ultima caracteristica lo distingue de alternativas como el LoRA de 4 pasos de akhaliq, que acierta el texto solicitado en 12 de 15 pruebas frente a las 14 de este adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto-a-imagen (MOSS-Image SFT) |
| Parametros totales | no disponible (rango 64, 252 modulos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible (pesos bf16 en el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers y ComfyUI) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 que modifica 252 modulos del modelo base MOSS-Image SFT. Se entrena mediante step distillation con distribution matching: el objetivo es que el estudiante de 4 pasos reproduzca la distribucion de salida del profesor de 50 pasos con CFG 3. Para ello se emplea un critico que compara las imagenes del estudiante con las del profesor y con fotografias reales, lo que ayuda a preservar tanto la fidelidad al profesor como el realismo fotografico.

El conjunto de entrenamiento combina 34.000 prompts del dataset de 3 millones de prompts de Lakonik, 2.877 prompts que deletrean palabras explicitas (letreros, menus, posters, etiquetas), y aproximadamente 8.000 recortes fotograficos con caption junto con imagenes del propio profesor. Se entrenaron 12 resoluciones, desde 768x512 y 512x768 hasta 1824x1024 y 1024x1824. El muestreo utiliza el sampler y el schedule propios de MOSS con 4 pasos, y el adaptador se distribuye en dos ficheros: uno exacto para diffusers/Python y otro para ComfyUI que debe usarse a strength 1.0, ya que ComfyUI suma el LoRA a los pesos bf16 y redondea, lo que puede perder alrededor del 7% del adaptador.

## Capacidades

- Generacion de imagenes texto-a-imagen en 4 pasos con CFG 1, frente a los 50 pasos con CFG 3 del profesor.
- Renderizado de texto legible en imagenes: acierta la cadena solicitada en 14 de 15 prompts de prueba a 1024x1024.
- Soporte de 12 resoluciones de entrenamiento, incluyendo formatos anchos, altos y cuadrados.
- Generacion fotorrealista, ilustracion, estilo anime, acuarela, claymation y arte promocional de videojuegos.
- Compatibilidad con flujos de trabajo de ComfyUI: texto a imagen, layout, edicion de imagen y PiD 4x.
- Modo experimental con CFG 2 y prompt negativo para mayor control.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de difusion, no un LLM).
- Capacidades multilingues: no disponible (los prompts de prueba incluyen texto en chino, como "深夜食堂" y "OPEN 24H").

## Casos de uso

- Generacion rapida de imagenes en produccion: el adaptador reduce de 100 a 4 llamadas al modelo por imagen, lo que permite servir peticiones de texto-a-imagen en entornos con GPUs limitadas manteniendo la calidad del profesor de 50 pasos.
- Prototipado de conceptos visuales: con 26,6 segundos por lote de 22 imagenes en Comfy Cloud, un disenador puede iterar sobre variaciones de un prompt sin esperar minutos por cada render.
- Creacion de material grafico con texto integrado: menus, letreros, posters y etiquetas se renderizan con texto legible en 14 de 15 casos, lo que sirve para mockups publicitarios y pruebas de packaging.
- Ilustracion editorial y de videojuegos: los prompts de ejemplo cubren estilos como anime, splash art de videojuego y acuarela, adecuados para arte conceptual y assets de produccion.
- Generacion de imagenes fotorrealistas para fotografia de producto o wildlife: los ejemplos incluyen retratos con luz de ventana, leopardos de las nieves y martines pescadores, utiles para bancos de imagenes o presentaciones.
- Edicion y layout en ComfyUI: los diez flujos de trabajo publicados permiten integrar el adaptador en pipelines de edicion de imagen y composicion con PiD 4x.
- Despliegue en la nube con coste reducido: al requerir 14 veces menos tiempo de GPU, el coste por imagen en servicios como Comfy Cloud disminuye de forma proporcional.

## Benchmarks y rendimiento

| Metrica | Este LoRA (4 pasos, CFG 1) | Profesor MOSS-Image SFT (50 pasos, CFG 3) | LoRA de akhaliq (4 pasos) |
|---|---|---|---|
| Llamadas al modelo por imagen | 4 | 100 | no disponible |
| Tiempo de GPU (22 imagenes, 1024x1024, Comfy Cloud) | 26,6 s | 387,3 s | no disponible |
| Textura fina (relativa al profesor) | 1,07x | 1,00x | no disponible |
| Haze (relativo al profesor) | 0,94x | 1,00x | no disponible |
| Color (relativo al profesor) | 0,98x | 1,00x | no disponible |
| Luminosidad L* (escala 0-100) | 3,4 puntos mas claro | referencia | no disponible |
| Texto correcto en 15 prompts | 14/15 | 15/15 | 12/15 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base MOSS-Image SFT y el adaptador (5,6 GB de repo) requieren una GPU con memoria suficiente para el modelo de difusion completo en bf16.
- GPU utilizadas en entrenamiento: NVIDIA B300 (51.000 muestras, unas 102 horas) y NVIDIA H200 (9.000 muestras, unas 11 horas).
- GPU consumer: no disponible; no se especifica si cabe en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: diffusers (Python) y ComfyUI (fichero `_comfyui` a strength 1.0); tambien Comfy Cloud.
- Latencia: 26,6 segundos de GPU para 22 imagenes a 1024x1024 en Comfy Cloud (aproximadamente 1,2 segundos por imagen).
- Throughput: no disponible mas alla del dato anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-SFT-Distill-4step-LoRA (este) | LoRA rango 64, 252 modulos | no aplica | 4 pasos, 26,6 s por 22 imagenes, texto 14/15 | Apache 2.0 | Hugging Face, diffusers, ComfyUI |
| MOSS-Image SFT (profesor) | no disponible | no aplica | 50 pasos, 387,3 s por 22 imagenes, texto 15/15 | no disponible | Hugging Face (OpenMOSS-Team) |
| akhaliq/MOSS-Image-SFT-4-steps | no disponible | no aplica | 4 pasos, texto 12/15 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador genera imagenes en promedio 3,4 puntos L* mas claras que el profesor en la escala 0-100, lo que puede requerir ajuste de exposicion en produccion.
- En ComfyUI es imprescindible usar el fichero `_comfyui` a strength 1.0; usar el fichero de diffusers o un strength distinto puede perder alrededor del 7% del adaptador por el redondeo de la suma con los pesos bf16.
- El texto se acierta en 14 de 15 prompts, no en todos; el profesor acierta 15 de 15.
- El modo con CFG 2 y prompt negativo es experimental y no esta validado al mismo nivel que el modo de 4 pasos con CFG 1.
- No se especifican sesgos conocidos, riesgos de alucinacion visual ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base MOSS-Image SFT tiene su propia licencia que debe verificarse por separado.
- No hay datos publicados sobre cuantizacion ni sobre requisitos de VRAM para GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA alternativo de akhaliq: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- Dataset de prompts de Lakonik: https://huggingface.co/datasets/Lakonik/t2i-prompts-3m
- README detallado (referenciado en la model card): DETAILED-README.md (ruta relativa en el repositorio)
- Paper referenciado en los tags: arxiv:2611.17194
