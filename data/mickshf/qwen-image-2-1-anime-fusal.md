# MicksHF/Qwen-Image-2.1-Anime-Fusal

## Resumen

Qwen-Image-2.1-Anime-Fusal es un adaptador LoRA de estilo anime e ilustración para el modelo de difusión texto-a-imagen Qwen-Image-2.1, desarrollado por Qwen (Alibaba). El adaptador lo publica el usuario MicksHF en Hugging Face y se distribuye en dos familias separadas, cada una asociada a un checkpoint base distinto: una para el modelo original `Qwen/Qwen-Image-2.1` (versión recomendada, R80 V3, más una vista previa V4 en pruebas) y otra experimental para `Qwen/Qwen-Image-2.1-Turbo` (E6 Preview R128). No es un modelo autónomo: requiere cargar el checkpoint base correspondiente y el adaptador encima.

El objetivo del LoRA es especializar el modelo base en la generación de ilustración anime con control fino de estilo. La versión V3 corrige el ruido de textura tipo cartón que aparecía en V2 y añade cinco disparadores de estilo controlables (cel plano, cel moderno limpio, semi-impasto pulido, pintura densa tipo gouache y acuarela con tinta). El repositorio ocupa 34,8 GB e incluye el text encoder BF16 "Heretic" con el que se entrenaron los embeddings de prompt y referencia.

Es relevante porque demuestra un flujo de especialización por LoRA sobre un modelo de difusión grande con soporte de múltiples referencias de imagen (multi-reference) y compatibilidad con ComfyUI y diffusers. La licencia es `qwen-research`, lo que restringe el uso comercial, y el autor declara explícitamente que el modelo es para adultos y uso de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (base Qwen-Image-2.1) con adaptador LoRA |
| Parámetros totales | No disponible (el adaptador LoRA no declara recuento; el repo pesa 34,8 GB incluyendo text encoder BF16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantización | No disponible (se distribuyen pesos en safetensors; el README no detalla cuantizaciones) |
| Idiomas soportados | No disponible (los prompts del README están en inglés) |
| Licencia | `qwen-research` (license: other) |
| Formato de pesos | safetensors (adaptadores LoRA y text encoder incluido) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen-Image-2.1, un modelo de difusión texto-a-imagen con soporte de image-to-image y multi-reference. El LoRA se entrena sobre los embeddings de prompt y de referencia cacheados con el text encoder BF16 Heretic incluido en el repositorio, lo que explica su presencia en el paquete. Según el autor, en V3 se bloquearon los bloques tardíos `img_mlp` del decodificador de píxeles (ciegos al texto) y se redirigió la adaptación de estilo hacia las capas de atención frontales y medias, que sí son conscientes del texto; con ello se elimina la textura de cartón que se filtraba a pieles lisas y superficies cel-shaded.

No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplica en un modelo de difusión de esta naturaleza). La innovación destacable es el control de estilo mediante cinco frases disparadoras en V3 y la incorporación de control por imagen de referencia de pose en la vista previa V4. El autor advierte que el LoRA para Turbo pierde calidad y conocimiento de estilo de forma significativa porque los modelos destilados por pasos aprenden peor estilos matizados.

## Capacidades

- Generación texto-a-imagen de ilustración anime con estilos controlables mediante disparadores de prompt.
- Edición y transformación imagen-a-imagen (pipeline declarado: image-to-image).
- Soporte de múltiples referencias de imagen (multi-reference) para composición y consistencia.
- Cinco estilos en V3: cel plano, cel moderno limpio, semi-impasto pulido, pintura densa/gouache y acuarela con tinta.
- Control por imagen de referencia de pose en la vista previa V4 (en pruebas).
- Formato de prompt estructurado con secciones `[TASK]`, `[Subject]`, `[Appearance]`, `[Pose]`, `[Composition]`, `[Environment]`, `[Lighting]` y `[Style]`.
- Compatibilidad con ComfyUI y con la librería diffusers.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio (no aplica a un modelo de imagen).

## Casos de uso

- Ilustración de personajes para videojuegos o cómics: con el disparador de estilo adecuado y una referencia de pose, el LoRA permite generar variaciones consistentes de un personaje manteniendo el mismo tratamiento de cel o pintura.
- Creación de key art y portadas: el estilo semi-impasto o gouache denso resulta adecuado para ilustraciones de portada con iluminación y composición controladas por las secciones `[Lighting]` y `[Composition]`.
- Storyboards y bocetos de acuarela: el disparador de acuarela con tinta permite generar bocetos rápidos con estética de cuaderno de artista para previsualización de secuencias.
- Adaptación de fotografía a ilustración: usando el pipeline image-to-image, se puede convertir una foto de referencia en una ilustración anime conservando la pose y la composición.
- Prototipado de assets para animación: la coherencia de estilo entre múltiples generaciones facilita producir un conjunto de expresiones y poses de un mismo personaje antes de pasar a producción.
- Exploración de dirección de arte: los cinco disparadores permiten comparar tratamientos visuales sobre el mismo sujeto para decidir el estilo final de un proyecto.
- Integración en flujos de ComfyUI: el adaptador se puede encadenar en grafos de nodos con el modelo base original para automatizar lotes de ilustraciones con parámetros fijos (fuerza 0,7, 25 pasos, CFG 1,5-2,0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README únicamente aporta parámetros de inferencia recomendados: fuerza del LoRA de 0,7 (rango 0,7-1,0), `true_cfg_scale` de 1,5-2,0 para el base original (con coste aproximado de 2× en velocidad frente a CFG 1,0), 25 pasos de muestreo por defecto (20 pasos ya dan buenos resultados en composiciones simples, 30-40 para escenas complejas) y 8 pasos fijos para la variante Turbo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo pesa 34,8 GB e incluye el text encoder BF16, por lo que la carga en BF16 requiere GPUs de gama alta con memoria amplia.
- GPU recomendadas: no disponible en la información; por el tamaño del paquete se orienta a GPUs de datacenter (A100, H100) o consumer de gama alta con suficiente VRAM, sin cifras confirmadas.
- ¿Cabe en GPU consumer? No confirmado. El tamaño del repo (34,8 GB con text encoder) sugiere que en BF16 no cabe en GPUs de 24 GB sin cuantización o descarga parcial, pero no hay datos oficiales.
- Opciones de despliegue: diffusers (librería declarada), ComfyUI (etiqueta y flujo documentado) y el Space oficial de playground en Hugging Face.
- Latencia y throughput: no disponibles; solo se indica que subir CFG de 1,0 a 1,5-2,0 duplica aproximadamente el tiempo de generación, y que Turbo usa 8 pasos frente a los 25 del base original.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Estilos controlables | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Anime-Fusal (este) | LoRA de estilo anime | Qwen-Image-2.1 / Turbo | 5 disparadores en V3 | `qwen-research` | Hugging Face, ComfyUI, diffusers |
| Qwen-Image-2.1 (base) | Modelo de difusión texto-a-imagen | — | No aplica (sin LoRA de estilo) | No disponible en la información | Hugging Face |
| Qwen-Image-2.1-Turbo (base) | Modelo de difusión destilado por pasos | — | No aplica | No disponible en la información | Hugging Face |
| Otras familias LoRA anime | Adaptadores de estilo | Distintos bases | Variable | Variable | No disponible |

No se dispone de datos de benchmarks ni de otros LoRA comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso comercial; verificar el archivo LICENSE antes de cualquier despliegue en producción.
- El autor declara el modelo para adultos y uso de investigación exclusivamente.
- Los adaptadores no son intercambiables: cargar el LoRA del base original sobre Turbo (o viceversa) degrada el resultado; tampoco deben apilarse V2, V3, V4 y Turbo.
- La variante Turbo es una vista previa experimental con pérdida significativa de calidad y conocimiento de estilo frente al base original.
- La vista previa V4 está en pruebas y puede cambiar o presentar comportamiento inestable.
- Riesgo de alucinación visual y de desviación del prompt si no se respeta el formato estructurado; el autor recomienda no usar instrucciones libres de estilo chat.
- Con CFG 1,0 la adherencia al prompt disminuye; es necesario subir a 1,5-2,0 con el consiguiente coste de velocidad.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre cobertura de idiomas distintos del inglés en los prompts.
- El paquete incluye un text encoder BF16 específico; usar otro encoder puede alterar los resultados respecto a los ejemplos del autor.
- Sin datos publicados de benchmarks, latencia o requisitos mínimos de VRAM, la planificación de producción requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MicksHF/Qwen-Image-2.1-Anime-Fusal
- Space de demostración: https://huggingface.co/spaces/MicksHF/Qwen-Image-2.1-Anime-Fusal-Playground
- Modelo base original: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
