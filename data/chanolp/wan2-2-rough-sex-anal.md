# Chanolp/wan2.2-rough-sex-anal

## Resumen

`Chanolp/wan2.2-rough-sex-anal` es un LoRA de contenido para adultos publicado por el usuario Chanolp el 30 de diciembre de 2026, pensado para ser aplicado sobre los modelos base Wan-AI/Wan2.2-T2V-A14B-Diffusers y Wan-AI/Wan2.2-I2V-A14B-Diffusers. Se enmarca en el pipeline `image-text-to-video` y activa un modo de generacion concreto (escena explicita de contenido sexual) a partir de prompts de texto o de una imagen inicial.

El repositorio ocupa 0,2 GB, lo que corresponde al peso tipico de un adaptador LoRA y no al de un modelo completo. No incluye pesos del transformer de difusion: el adaptador debe combinarse en tiempo de inferencia con el modelo base Wan 2.2 de 14 mil millones de parametros (arquitectura Mixture of Experts con dos expertos de alto y bajo ruido, segun el esquema de Wan 2.2). El autor documenta un entrenamiento muy reducido (320 pasos sobre high noise, con dos videos de 80 fotogramas), lo que da una idea clara del alcance limitado y del caracter experimental del adaptador.

Es relevante unicamente para desarrolladores que trabajen con el stack de Wan 2.2 y necesiten evaluar adaptadores LoRA de dominio especifico, o para investigar los efectos de tecnicas de entrenamiento acelerado (que el autor denomina HLR + LCD) sobre la flexibilidad de un LoRA. La model card no proporciona datos de benchmarks, licencia explicita ni idiomas. El repositorio esta marcado como `not-for-all-audiences`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer de difusion Wan 2.2; el modelo base usa arquitectura MoE con dos expertos (alto y bajo ruido) |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base Wan2.2-T2V-A14B/I2V-A14B tiene 14 mil millones por expertos, segun la nomenclatura A14B) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de generacion de video, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los prompts de la model card estan en ingles) |
| Licencia | No disponible |
| Formato de pesos | No disponible (pesos de LoRA en el repositorio; capturado en un repo de 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA disenado para el pipeline de Wan 2.2 en sus variantes text-to-video (T2V-A14B) e image-to-video (I2V-A14B). Wan 2.2 emplea un esquema Mixture of Experts en el transformer de difusion, donde dos expertos se reparten el rango de niveles de ruido: uno de alto ruido y otro de bajo ruido. El LoRA publicado solo entrena el experto de alto ruido, segun indica el autor en la model card; para el bajo ruido recomienda usar un LoRA de bajo ruido de otro proyecto (menciona "DR34ML4Y v2").

El entrenamiento descrito es minimo: 320 pasos sobre high noise con dos videos editados de 80 fotogramas cada uno. El autor menciona haber usado "HLR + LCD", acronimos que el mismo define como inventados "solo para confundir", y no documenta la receta tecnica. El coste declarado es de 8 dolares. No hay informacion sobre despreciado (descartado), learning rate, rank del LoRA ni composicion de dataset mas alla de los dos videos mencionados.

Las escala de uso recomendadas por el autor son LoRA de alto ruido 1,0 en I2V y entre 0,5 y 0,8 en T2V (para mayor creatividad), con LoRA de bajo ruido 1,0 y `Shift: 4`. Las etiquetas `think` no aparecen en la model card.

## Capacidades

- Generacion de video text-to-video (T2V) y image-to-video (I2V) a traves del pipeline Wan 2.2.
- Aplicacion de un LoRA de dominio especifico para contenido explicito, activado por prompts en ingles.
- Soporte de cortes de escena ("hardcut") en prompts de I2V, segun los ejemplos de la model card.
- Control de la estructura de la accion: el autor indica que se puede cambiar "todo excepto la estructura de las acciones".
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta capacidad multilingue: los ejemplos de prompt estan exclusivamente en ingles.

## Casos de uso

- Evaluacion de adaptadores LoRA sobre Wan 2.2: un investigador puede medir el impacto de 320 pasos de entrenamiento sobre el experto de alto ruido y comparar la fidelidad de seguimiento del prompt frente al modelo base sin LoRA.
- Estudio de tecnicas de entrenamiento acelerado: el proyecto permite analizar el compromiso entre velocidad de entrenamiento (HLR + LCD, segun el autor) y flexibilidad, observando si las afirmaciones del autor sobre perdida de creatividad y fijacion de angulo de camara se cumplen.
- Banco de pruebas de pipelines I2V: dado que el LoRA funciona con una imagen inicial, sirve para validar cadenas de procesado de imagen-a-video con control de angulo de camara y continuidad de personaje.
- Verificacion de la interaccion entre LoRA de alto y bajo ruido: el flujo documentado (LoRA propio en alto ruido y LoRA de terceros en bajo ruido) permite probar la compatibilidad y el efecto de las escalas recomendadas (1,0 y 0,5-0,8).
- Analisis de calidad de video generado (frames por segundo, coherencia temporal, disolucion de identidad) en condiciones controladas de entorno (GPU consumer).
- Documentacion reproducible de prompts: los ejemplos T2V e I2V de la model card son un conjunto reducido de casos que permiten comparar versiones de adaptadores o de linaje de cuadernos de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se dispone de mediciones de VRAM del adaptador en la informacion disponible; el repositorio ocupa 0,2 GB.
- El modelo base Wan 2.2 T2V-A14B/I2V-A14B tiene 14 mil millones de parametros por experto y suele ejecutarse en GPUs de datacenter (A100/H100) o, con cuantizacion, en GPUs consumer de gama alta (RTX 4090) segun la documentacion oficial del modelo base; no hay datos concretos para este LoRA.
- Opciones de despliegue: Diffusers (compatible con los pipelines de Wan 2.2, segun el campo `base_model` con sufijo `-Diffusers`); no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Chanolp/wan2.2-rough-sex-anal | LoRA de difusion de video | Wan2.2 T2V/I2V-A14B | 0,2 GB (adaptador) | No aplica | No disponible | Hugging Face (0 descargas, 0 likes) |
| Wan-AI/Wan2.2-T2V-A14B-Diffusers | Modelo base T2V | Wan 2.2 | 14B por experto | No aplica | Licencia del modelo base (consultar repositorio) | Hugging Face |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers | Modelo base I2V | Wan 2.2 | 14B por experto | No aplica | Licencia del modelo base (consultar repositorio) | Hugging Face |
| Otros LoRA de contenido explicito sobre Wan 2.2 | Adaptadores | Wan 2.2 | Variable | No aplica | Variable | No disponible en la informacion facilitada |

La comparativa de rendimiento frente a otros adaptadores no esta disponible: no hay benchmarks ni evaluaciones publicadas para este repositorio.

## Limitaciones y advertencias

- Contenido sexual explicito y restringido a mayores de edad; el repositorio esta marcado como `not-for-all-audiences` y no debe usarse en entornos sin control de edad.
- Riesgo de sesgos y representaciones estereotipadas derivadas de un dataset de entrenamiento de solo dos videos.
- Riesgo alto de alucinacion visual y deriva de identidad: el propio autor advierte de que la tecnica de entrenamiento usada puede forzar los personajes originales de los videos de entrenamiento.
- Limitacion de encuadre y de prompt: el autor advierte de que el LoRA probablemente solo funcione con el mismo angulo de camara y con alta probabilidad de no responder a prompts distintos.
- Dependencia de un LoRA de bajo ruido de terceros ("DR34ML4Y v2"): sin el, el autor indica que el adaptador no funcionara correctamente, porque solo se entreno el experto de alto ruido.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; en produccion debe tratarse como restringido hasta obtener la licencia del autor y del modelo base.
- El modelo base Wan 2.2 tiene su propia licencia; hay que cumplirla ademas de la del adaptador.
- Artefactos de video esperables (parpadeo, incoherencia temporal, anatomias incorrectas) en un LoRA entrenado con 320 pasos.
- No hay documentacion de idiomas: los prompts de la model card son solo en ingles, aunque Wan 2.2 soporta otros idiomas segun su documentacion oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chanolp/wan2.2-rough-sex-anal
- Modelo base T2V: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Modelo base I2V: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Previews enlazados en la model card (hospedados en `Aisha-AI-Official`): `preview_ti2v_1.mp4`, `preview_t2v_1.mp4`, `preview_t2v_2.mp4`, `preview_i2v_cut_1.mp4`, `preview_i2v_cut_2.mp4` bajo https://huggingface.co/Aisha-AI-Official/wan2.2-rough-sex-anal/resolve/main/
