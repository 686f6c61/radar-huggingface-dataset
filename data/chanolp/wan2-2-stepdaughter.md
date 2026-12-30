# Chanolp/wan2.2-stepdaughter

## Resumen

`Chanolp/wan2.2-stepdaughter` es un LoRA (Low-Rank Adaptation) para los modelos de generacion de video Wan 2.2 de Alibaba, concretamente sobre las variantes `Wan-AI/Wan2.2-I2V-A14B-Diffusers` (imagen-texto a video) y `Wan-AI/Wan2.2-T2V-A14B-Diffusers` (texto a video), ambas de 14.000 millones de parametros en arquitectura Mixture of Experts. El LoRA ha sido entrenado por el usuario Chanolp para especializar el modelo base en la generacion de contenido sexual explicito (NSFW) con una estructura de acciones concreta: escenas de azotes entre dos mujeres.

El repositorio tiene un tamano de 0,2 GB, lo que corresponde al peso de los adaptadores LoRA en formato safetensors, no al modelo base completo. El pipeline declarado es `image-text-to-video`. No se proporciona informacion sobre la licencia, los idiomas soportados ni resultados de benchmarks, y el propio autor indica que el LoRA se entreno unicamente sobre el componente de alto ruido ("high noise") del pipeline de difusion, por lo que requiere combinarse con un LoRA de bajo ruido para funcionar correctamente.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: se trata de un adaptador de nicho, con 0 descargas y 0 likes en el momento de la consulta, publicado el 30 de diciembre de 2026, y marcado como `not-for-all-audiences`. No obstante, ilustra el patron habitual de personalizacion de modelos de video generativo mediante LoRA sobre arquitecturas MoE de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan 2.2 (modelo base de difusion para video, arquitectura MoE de 14B) |
| Parametros totales | no disponible (el LoRA ocupa 0,2 GB en disco; el modelo base declara A14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Wan 2.2, un modelo de difusion para generacion de video disponible en dos variantes: T2V (texto a video) e I2V (imagen y texto a video), ambas denominadas A14B y basadas en una arquitectura Mixture of Experts. El LoRA en si es un adaptador de bajo rango que modifica los pesos del modelo base y se distribuye como un unico fichero safetensors de aproximadamente 0,2 GB.

Segun la model card, el entrenamiento consistio en 390 pasos sobre el componente de alto ruido del pipeline, utilizando 2 videos editados de 80 fotogramas cada uno. El autor no reporta datos sobre el dataset completo, la tasa de aprendizaje, el rango del LoRA ni la composicion de los datos. Una limitacion tecnica importante es que el adaptador solo cubre el paso de alto ruido: segun el propio autor, es necesario emparejarlo con un LoRA de bajo ruido de terceros para obtener resultados coherentes, con escalas recomendadas de 1,2 para el LoRA de alto ruido y 1,0 para el de bajo ruido, y un valor de shift de 4.

## Capacidades

- Generacion de video a partir de texto (T2V) y a partir de imagen mas texto (I2V) mediante el modelo base Wan 2.2.
- Especializacion en contenido sexual explicito (NSFW) con escenas de azotes entre dos personajes femeninos.
- Control de la estructura de acciones mediante prompts descriptivos; el autor indica que se pueden modificar los atributos de los personajes pero no la secuencia de acciones.
- Soporte de prompts largos y estructurados con descripciones de escena, vestuario, encuadre y cronologia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues propias del LoRA.
- No dispone de modo de pensamiento ("thinking mode") ni capacidades de audio.

## Casos de uso

- Investigacion sobre personalizacion de modelos de video generativo: el LoRA sirve como caso de estudio de ajuste fino con muy pocos datos (2 videos, 390 pasos) sobre un modelo MoE de 14B, util para estudiar el sobreajuste y la transferencia de conceptos con datasets minimos.
- Evaluacion de tecnicas de entrenamiento dividido por niveles de ruido: permite analizar por que un adaptador entrenado solo en alto ruido necesita un LoRA de bajo ruido complementario y como afecta el escalado (1,2 / 1,0) al resultado final.
- Analisis de seguridad y moderacion de contenido: el repositorio sirve como ejemplo real de adaptadores NSFW publicados en Hugging Face, util para disenar filtros y politicas de moderacion en plataformas que alojan modelos.
- Estudio de pipelines de difusion T2V/I2V con prompts estructurados: los ejemplos de la model card muestran el uso de descripciones jerarquicas (escena, personajes, acciones) que pueden extrapolarse a tareas no NSFW de direccion de video.
- Pruebas de reproducibilidad y trazabilidad de adaptadores: el repositorio incluye enlaces a ficheros externos al propio repo (LoRA de bajo ruido alojado en otro espacio), lo que permite evaluar problemas de dependencias entre adaptadores.
- Docencia sobre riesgos de licencias y contenido en modelos abiertos: sirve como ejemplo de repositorio sin licencia declarada y con restricciones de acceso por contenido para adultos, util en formacion sobre gobernanza de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA ocupa 0,2 GB en disco, pero la inferencia requiere cargar el modelo base Wan 2.2 A14B completo; no hay datos oficiales de VRAM en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base (A14B) se situa en la categoria de GPU de centro de datos (A100, H100) o GPUs de consumo de gama alta con cuantizacion, aunque este dato no esta confirmado por el autor.
- No se confirma que quepa en GPU de consumo; no disponible.
- Opciones de despliegue: no disponible en la model card; el pipeline declarado es `image-text-to-video` con formato de pesos safetensors y ficheros `.mp4` de ejemplo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chanolp/wan2.2-stepdaughter | LoRA sobre Wan 2.2 | 0,2 GB (adaptador); base A14B | no disponible | no disponible | 0 descargas, 0 likes |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers | Modelo base I2V | A14B | no disponible | no disponible | Modelo oficial |
| Wan-AI/Wan2.2-T2V-A14B-Diffusers | Modelo base T2V | A14B | no disponible | no disponible | Modelo oficial |
| Aisha-AI-Official/wan2.2-how-to-train-your-stepdaughter | LoRA NSFW de la misma tematica (referenciado en la model card) | no disponible | no disponible | no disponible | Disponible en Hugging Face |
| Aisha-AI-Official low noise LoRA | LoRA de bajo ruido complementario | no disponible | no disponible | no disponible | Disponible en Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks, metricas de calidad de video) para ninguno de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido explicito: el repositorio esta marcado como NSFW y `not-for-all-audiences`; no es apto para entornos de produccion generalistas ni para usuarios no adultos.
- Licencia no declarada: al no especificarse licencia, no puede asumirse ningun derecho de uso comercial ni de redistribucion.
- Dependencia de terceros: el LoRA solo funciona correctamente combinado con un LoRA de bajo ruido externo, alojado en otro repositorio, lo que introduce una dependencia de un artefacto ajeno y sin garantias.
- Entrenamiento minimo: 390 pasos con 2 videos de 80 fotogramas implica un riesgo alto de sobreajuste y baja generalizacion a otras poses, encuadres o personajes.
- Estructura rigida: el autor advierte de que solo pueden cambiarse atributos descriptivos; alterar la secuencia de acciones degrada el resultado.
- Sin datos de idiomas, cuantizacion, benchmark ni requisitos de hardware.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion de video, agravado por el bajo numero de pasos de entrenamiento.
- Posibles sesgos derivados de los dos unicos videos de entrenamiento.
- La ficha no avala el uso del modelo para generar contenido que implique a personas reales, menores o situaciones no consentidas; el propio titulo y los prompts de ejemplo deben tratarse con cautela legal y etica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chanolp/wan2.2-stepdaughter
- Modelo base I2V: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Modelo base T2V: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Repositorio referenciado (misma tematica): https://huggingface.co/Aisha-AI-Official/wan2.2-how-to-train-your-stepdaughter
- LoRA de bajo ruido referenciado: https://huggingface.co/Aisha-AI-Official/backups/resolve/main/wan2.2_i2v_low_ulitmate_pussy_asshole.safetensors
- Plataforma del autor: https://beta.aisha-ai.com
