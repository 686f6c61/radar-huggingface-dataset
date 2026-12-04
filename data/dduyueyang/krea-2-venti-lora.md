# dduyueyang/Krea-2-Venti-LoRA

## Resumen

Krea 2 - Venti LoRA es un adaptador LoRA de personaje para el modelo de difusion texto-a-imagen Krea 2 Raw, desarrollado por el usuario dduyueyang. Reproduce a Venti, personaje del videojuego Genshin Impact, y se distribuye como un conjunto de pesos de bajo rango que se cargan sobre el modelo base sin modificarlo. El repositorio ocupa 0,7 GB e incluye cuatro ficheros safetensors en dos variantes de rango: r32/a32 (v2, con captions generados por VLM) y r16/a16 (v1, mas ligera).

El adaptador resuelve un problema acotado: la generacion consistente de un personaje concreto con fidelidad de identidad, vestuario y expresion sobre un modelo base generalista. No es un modelo autonomo ni un checkpoint completo; requiere Krea 2 Raw o un fine-tune de anime compatible (el autor cita krea2_anime_uwu_v2 como probado). Se entrena con ai-toolkit en bf16 y se integra en flujos de ComfyUI mediante el disparador textual "Venti from Genshin Impact".

La relevancia es practica para ilustracion de personajes y pipelines de generacion de imagenes con identidad fija. La licencia Krea 2 Community License condiciona el uso comercial, y el autor declara explicitamente que es un derivado comunitario no afiliado ni respaldado por Krea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 Raw |
| Parametros totales | no disponible (adaptador; el modelo base no se distribuye en este repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en safetensors, entrenados en bf16 |
| Idiomas soportados | no disponible (el prompt se interpreta segun el modelo base) |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors (4 ficheros: r32/a32 en pasos 800 y 1200; r16/a16 en pasos 800 y 1000) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA: matrices de bajo rango inyectadas en las capas del modelo base de difusion, de modo que solo se entrenan esos pesos adicionales mientras el resto de Krea 2 Raw permanece congelado. Se ofrecen dos configuraciones de rango, r32/a32 y r16/a16, que equilibran capacidad de captura de identidad frente a tamano y riesgo de sobreajuste. El entrenamiento se realizo con ai-toolkit sobre Krea 2 Raw en bf16.

La variante v2 incorpora captions generadas por un modelo vision-lenguaje (VLM) y mayor rango, lo que segun el autor mejora la descripcion semantica de las imagenes de entrenamiento. El autor publica checkpoints intermedios (pasos 800, 1000 y 1200) para permitir elegir el punto de convergencia. No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset ni si hubo etapas de refinamiento posteriores.

## Capacidades

- Generacion de imagenes de Venti (Genshin Impact) condicionada por texto, con fidelidad de identidad, vestuario, pose, expresion e iluminacion descritos en el prompt.
- Control de estilo mediante el prompt y combinacion con LoRAs de estilo, con la recomendacion del autor de mantener los LoRAs de estilo fuertes en peso menor o igual a 0,2 si la cara se desvia.
- Ajuste de intensidad del adaptador mediante peso entre 0,8 y 1,0, con punto de partida sugerido de 0,9 o 1,0.
- Integracion en ComfyUI y en flujos de difusion compatibles con LoRA sobre Krea 2 Raw.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de audio; es exclusivamente texto-a-imagen.
- Capacidad multilingue: no disponible; depende del tokenizador y del modelo base.

## Casos de uso

- Ilustracion de personaje con identidad consistente: usar el disparador "Venti from Genshin Impact" seguido de la descripcion de vestuario y pose para generar variaciones coherentes del personaje en una misma serie de ilustraciones.
- Produccion de fan art y contenido para comunidades de Genshin Impact: el adaptador reduce el esfuerzo de prompt engineering necesario para obtener rasgos reconocibles del personaje en cada generacion.
- Creacion de assets para proyectos derivados no comerciales: hojas de personaje, poses de referencia y escenas narrativas, sujetas a los terminos de la Krea 2 Community License.
- Composicion de escenas con multiples elementos: combinar el LoRA de personaje con LoRAs de estilo en peso bajo (menor o igual a 0,2) para mantener el estilo visual sin degradar la cara.
- Iteracion rapida en ComfyUI: cargar la variante r16 en paso 800 para pruebas de concepto con menor coste, y cambiar a r32 en paso 800 para la version final con mayor fidelidad.
- Prototipado de narrativa visual: generar secuencias de imagenes del personaje en distintos estados de animo e iluminacion para guiones o storyboards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Krea 2 Raw y de la resolucion de generacion, no del adaptador, que ocupa 0,7 GB en disco.
- GPU recomendadas: no disponible. El adaptador LoRA anade una sobrecarga de memoria marginal frente al modelo base.
- Compatibilidad con GPU de consumo: no disponible; condicionada por los requisitos del modelo base.
- Opciones de despliegue: ComfyUI (mencionado por el autor); otros entornos compatibles con LoRA sobre Krea 2 Raw no estan documentados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Rangos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 - Venti LoRA (dduyueyang) | LoRA de personaje | Krea 2 Raw | r32/a32 y r16/a16 | krea-2-community-license | Hugging Face, 0 descargas, 0 likes |
| Otros LoRAs de la coleccion Krea-2-Character-LoRAs | LoRA de personaje | Krea 2 Raw | no disponible | krea-2-community-license | Hugging Face (indice de coleccion del mismo autor) |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de alternativas equivalentes documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de personaje, no un modelo general: su utilidad se limita a la generacion de Venti y no cubre otras tareas.
- Riesgo de desviacion de identidad si se combina con LoRAs de estilo de peso alto; el autor recomienda mantenerlos en 0,2 o menos.
- Dependencia estricta del modelo base Krea 2 Raw o de fine-tunes de anime compatibles; el comportamiento con otros checkpoints no esta garantizado.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un personaje de ficcion, los sesgos relevantes proceden del dataset del modelo base.
- Riesgo de alucinacion visual: el modelo puede generar detalles de vestuario o rasgos incorrectos, especialmente en poses o angulos poco representados en el entrenamiento.
- Restricciones de licencia: la Krea 2 Community License condiciona el uso comercial; es responsabilidad del usuario revisar LICENSE y NOTICE.txt antes de desplegar en produccion.
- El autor declara que es un derivado comunitario independiente, sin afiliacion ni respaldo de Krea.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria documentada.
- No se especifican limitaciones de idioma ni de longitud de prompt; dependen del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Venti-LoRA
- Coleccion de LoRAs de personajes: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2: https://krea.ai/krea-2-licensing
