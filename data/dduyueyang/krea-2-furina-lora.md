# dduyueyang/Krea-2-Furina-LoRA

## Resumen

Krea-2-Furina-LoRA es un adaptador LoRA de personaje para el modelo de difusion texto-a-imagen Krea-2-Raw, desarrollado por el usuario dduyueyang. Su funcion es introducir en el modelo base la representacion visual de Furina, personaje del videojuego Genshin Impact, de modo que el modelo pueda generar imagenes coherentes de dicho personaje a partir de descripciones textuales. Se trata de un derivado comunitario independiente, no afiliado ni respaldado por Krea.

El adaptador se entrena sobre Krea-2-Raw en precision bf16 con rango y alpha de 16 (r16/a16), empleando la herramienta ai-toolkit. El repositorio ocupa aproximadamente 0,2 GB e incluye dos checkpoints: uno recomendado en el paso 800 y una alternativa en el paso 1000. No se dispone de informacion sobre el volumen del dataset de entrenamiento ni sobre la composicion de las imagenes utilizadas.

Su relevancia es acotada: se dirige a creadores que ya trabajan con Krea-2 o con fine-tunes de anime derivados y necesitan un LoRA de personaje ligero y facil de integrar en flujos de ComfyUI. No aporta innovaciones arquitectonicas propias, sino que actua como complemento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen; rango 16, alpha 16 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se detalla en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors (el modelo base se entrena en bf16) |
| Idiomas soportados | no disponible (las indicaciones de prompt del autor estan en ingles) |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors |
| Modelo base | krea/Krea-2-Raw |
| Herramienta de entrenamiento | ai-toolkit |
| Checkpoints incluidos | krea2_furina_000000800.safetensors (paso 800, recomendado) y krea2_furina.safetensors (paso 1000) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 entrenado sobre Krea-2-Raw en bf16 mediante ai-toolkit. No se especifica la arquitectura interna del modelo base (tipo de backbone de difusion, mecanismo de atencion ni variante de scheduler), por lo que no es posible detallar mas alla de que se trata de un modelo de difusion texto-a-imagen. Tampoco se indica el numero de pasos de entrenamiento totales, el tamano del dataset, la procedencia de las imagenes ni si se aplicaron tecnicas de regularizacion o captions automaticos.

El unico dato de entrenamiento verificable es la existencia de dos checkpoints (paso 800 y paso 1000), lo que sugiere un entrenamiento de al menos 1000 pasos. El autor recomienda el checkpoint del paso 800 como opcion principal. No se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de imagenes de Furina (Genshin Impact) a partir de texto, condicionada por la palabra de activacion "Furina from Genshin Impact".
- Control de indumentaria, pose, expresion y iluminacion mediante descripcion textual, segun las recomendaciones del autor.
- Compatibilidad con Krea-2-Raw y con fine-tunes de anime de Krea-2 (probado en krea2_anime_uwu_v2).
- Integracion en flujos de ComfyUI, segun las etiquetas del repositorio.
- Ajuste de intensidad del efecto mediante peso del LoRA, recomendado entre 0,8 y 1,0.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking, al tratarse de un modelo de generacion de imagen.

## Casos de uso

- Ilustracion de fan art de Genshin Impact: el LoRA permite generar retratos y escenas de Furina con coherencia de personaje, usando la palabra de activacion al inicio del prompt y describiendo despues el atuendo y la pose.
- Creacion de assets para proyectos de anime: integrado en ComfyUI, sirve para producir variaciones de un mismo personaje con iluminacion y encuadre controlados, manteniendo consistencia entre imagenes.
- Prototipado de personajes en produccion audiovisual: permite explorar disenos y expresiones de Furina antes de encargar arte final, reduciendo el coste de iteracion.
- Generacion de material para comunidades y redes: creacion rapida de imagenes promocionales o contenido para foros de fans, con control del estilo mediante el peso del LoRA.
- Composicion con otros LoRAs de estilo: el autor indica que se pueden combinar con LoRAs de estilo manteniendo su peso bajo (0,2 o menos) para evitar la deriva del rostro, lo que facilita pipelines de estilizacion.
- Pruebas de investigacion sobre personalizacion de modelos de difusion: sirve como caso de estudio de un LoRA de personaje de bajo rango (r16) entrenado con ai-toolkit sobre un modelo base reciente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion; depende enteramente del modelo base Krea-2-Raw, cuyos requisitos no se detallan. El adaptador en si ocupa aproximadamente 0,2 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; condicionada por el modelo base.
- Opciones de despliegue: ComfyUI (mencionado en las etiquetas del repositorio); otras opciones no disponibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Furina-LoRA (dduyueyang) | LoRA de personaje sobre Krea-2-Raw, r16/a16 | no disponible | no aplica | krea-2-community-license | Hugging Face, 0 descargas, 0 likes |
| Krea-2-Character-LoRAs (coleccion del mismo autor) | Coleccion de LoRAs de personaje | no disponible | no aplica | krea-2-community-license | Hugging Face |
| Otros LoRAs de personaje para Krea-2 | Adaptadores LoRA | no disponible | no aplica | variable | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo genera representaciones de Furina; no es un modelo generalista.
- Riesgo de deriva del rostro al combinarlo con LoRAs de estilo con peso alto; el autor recomienda mantener estos por debajo de 0,2.
- Dependencia total del modelo base Krea-2-Raw o de fine-tunes compatibles; su comportamiento fuera de ese ecosistema no esta documentado.
- Sin datos publicados sobre sesgos, tasa de alucinacion visual (artefactos, anatomia incorrecta) ni calidad en prompts complejos.
- Sin informacion sobre el dataset de entrenamiento, lo que impide evaluar posibles sesgos de representacion o problemas de derechos sobre las imagenes fuente.
- La licencia krea-2-community-license impone condiciones especificas para uso comercial; es necesario revisar el acuerdo, el archivo NOTICE.txt y la pagina de licencias de Krea antes de desplegarlo en produccion.
- El autor declara que es un derivado comunitario independiente, no afiliado ni respaldado por Krea.
- Sin descargas ni likes registrados en el momento de la consulta, lo que limita la evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Furina-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Coleccion de LoRAs de personaje del autor: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
