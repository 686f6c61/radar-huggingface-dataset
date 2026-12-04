# JWarner1883/wan2.2-rough-sex-anal

## Resumen

Wan2.2-rough-sex-anal es un adaptador LoRA para los modelos de generación de vídeo Wan2.2 de Alibaba (Wan-AI), concretamente sobre las variantes text-to-video (T2V-A14B) e image-to-video (I2V-A14B) en formato Diffusers. Lo publica el usuario JWarner1883 en Hugging Face y su finalidad es especializar el modelo base en la generación de contenido sexual explícito de temática concreta (sexo anal). No es un modelo independiente: requiere cargar el modelo base Wan2.2 junto con el LoRA para funcionar.

El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador LoRA y no con un modelo completo de 14.000 millones de parámetros. El autor declara un entrenamiento muy ligero: 320 pasos sobre ruido alto y solo 2 vídeos editados de 80 fotogramas cada uno, con un coste declarado de 8 dólares. La model card reconoce explícitamente que la técnica empleada (denominada por el autor HLR + LCD) reduce la flexibilidad del LoRA y provoca que funcione solo con ángulos de cámara similares a los del material de entrenamiento.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación de bajo perfil, sin descargas ni interacciones en el momento de la consulta, con licencia no declarada y sin benchmarks. Su interés técnico está en documentar cómo se especializan modelos de difusión de vídeo mediante LoRA y qué limitaciones prácticas conlleva un ajuste tan reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión de vídeo Wan2.2 (transformer) |
| Parametros totales | no disponible (el LoRA ocupa 0,2 GB; el base Wan2.2-A14B tiene 14B según su denominación) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a difusión de vídeo; el base trabaja con 80 fotogramas por clip según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo Diffusers, 0,2 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El artefacto es un LoRA pensado para inyectarse en el modelo de difusión de vídeo Wan2.2, en sus variantes T2V-A14B e I2V-A14B. Wan2.2 es un modelo de difusión para generación de vídeo con arquitectura transformer y, según la nomenclatura del autor, 14.000 millones de parámetros en el modelo base. El LoRA se ha entrenado únicamente sobre la etapa de ruido alto (high noise), por lo que el autor indica que es necesario combinarlo con un LoRA de ruido bajo (low noise) que ya sepa generar anatomía, citando DR34ML4Y v2 como ejemplo.

El entrenamiento declarado es extremadamente reducido: 320 pasos, dos vídeos editados de 80 fotogramas cada uno y un coste de 8 dólares. El autor menciona una técnica propia llamada HLR + LCD, que describe como aprendizaje rápido que sacrifica flexibilidad a cambio de resultados estables con pocos recursos. No se documentan datos sobre composición del dataset, tokens de entrenamiento, RLHF/DPO ni innovaciones de decodificación. Tampoco se especifica la resolución de entrenamiento ni la configuración de hardware empleada.

## Capacidades

- Generación de vídeo a partir de texto (T2V) mediante el modelo base Wan2.2-T2V-A14B, con el LoRA aplicado en la etapa de ruido alto.
- Generación de vídeo a partir de imagen (I2V) mediante Wan2.2-I2V-A14B, incluyendo transiciones de tipo "cut to" entre escenas según los ejemplos de la model card.
- Especialización en contenido sexual explícito de temática concreta, con prompts estructurados que describen acciones y posiciones.
- Control de la escala del LoRA: el autor recomienda 1,0 en ruido alto para I2V, entre 0,5 y 0,8 para T2V, y 1,0 en ruido bajo en ambos casos, con shift 4.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; son capacidades no aplicables a un modelo de difusión de vídeo.
- No se declara soporte de audio ni de otras modalidades.

## Casos de uso

- Investigación sobre especialización de modelos de difusión de vídeo: el LoRA sirve como caso de estudio de cómo un ajuste de 320 pasos sobre dos clips modifica el comportamiento de un modelo base de 14B, útil para estudiar sobreajuste y pérdida de flexibilidad.
- Pruebas de pipeline Diffusers con LoRA en dos etapas (ruido alto y ruido bajo): permite validar la carga combinada de adaptadores y el ajuste de escalas y shift en entornos de experimentación.
- Estudio de la técnica HLR + LCD descrita por el autor: comparar su estabilidad y su rigidez frente a métodos de fine-tuning convencionales en generación de vídeo.
- Generación de clips cortos de 80 fotogramas en flujos creativos para adultos, siempre que se cumplan los requisitos legales y de consentimiento aplicables y las políticas de la plataforma de despliegue.
- Evaluación de la degradación de creatividad en LoRA de bajo coste: medir cuánto responde el adaptador a prompts distintos de los de entrenamiento y documentar los fallos de generalización.
- Análisis de sesgos y seguridad en modelos generativos: usar el artefacto como muestra de contenido no apto para todos los públicos y como base para diseñar filtros y clasificadores de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en sí ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base Wan2.2-A14B (T2V o I2V) en formato Diffusers, con un coste de VRAM muy superior al del adaptador.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; por el tamaño de 14B y el formato Diffusers, se requiere GPU de datacenter con memoria amplia (A100, H100) o configuraciones equivalentes, sin cifra confirmada.
- No se confirma que quepa en GPU de consumo (RTX 4090 u otras); no disponible.
- Opciones de despliegue: Diffusers con carga de LoRA; el autor no documenta vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusión de vídeo de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-rough-sex-anal (este) | LoRA sobre Wan2.2 T2V/I2V | 0,2 GB de adaptador; base 14B | 80 fotogramas por clip (según model card) | no disponible | Hugging Face, 0 descargas |
| Wan-AI/Wan2.2-T2V-A14B-Diffusers | Modelo base T2V | 14B (según denominación) | no disponible | no disponible en esta ficha | Hugging Face (oficial) |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers | Modelo base I2V | 14B (según denominación) | no disponible | no disponible en esta ficha | Hugging Face (oficial) |
| DR34ML4Y v2 (low noise citado por el autor) | LoRA de ruido bajo para Wan2.2 | no disponible | no disponible | no disponible | no verificada en esta ficha |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- Contenido sexual explícito: el modelo está etiquetado como NSFW y no apto para todos los públicos; su uso requiere verificación de edad y cumplimiento de la legislación aplicable.
- Licencia no declarada: no hay información sobre permisos de uso comercial, por lo que no debe asumirse ningún derecho de explotación.
- Entrenamiento mínimo: 320 pasos y dos vídeos de 80 fotogramas implican un riesgo alto de sobreajuste y de reproducir los personajes y ángulos del material de entrenamiento.
- El autor advierte de que el LoRA probablemente solo funcione con el mismo ángulo de cámara, que no responda a prompts distintos y que fuerce los personajes originales.
- Requiere combinarse con un LoRA de ruido bajo externo (el autor cita DR34ML4Y v2), lo que añade dependencias no incluidas en el repositorio.
- No hay información sobre sesgos, idiomas soportados ni evaluación de calidad; los prompts de ejemplo están en inglés.
- Riesgo de alucinación visual y de artefactos anatómicos propio de los modelos de difusión de vídeo, agravado por el escaso ajuste.
- Sin descargas ni validación comunitaria en el momento de la consulta; no hay evidencia independiente de su funcionamiento.
- Posibles restricciones de las plataformas de despliegue (Hugging Face, proveedores cloud) sobre contenido NSFW, que pueden impedir su publicación o ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/JWarner1883/wan2.2-rough-sex-anal
- Modelo base T2V: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Modelo base I2V: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- LoRA de ruido bajo citado por el autor (DR34ML4Y v2): no disponible (no se proporciona enlace verificado)
