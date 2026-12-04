# dduyueyang/Krea-2-Xiao-LoRA

## Resumen

Krea-2-Xiao-LoRA es un adaptador LoRA de personaje para el modelo de difusion texto-a-imagen Krea 2 Raw, desarrollado por el usuario dduyueyang. Reproduce al personaje Xiao (魈) del videojuego Genshin Impact sobre la base Krea 2, y esta pensado para usarse dentro de flujos de trabajo de ComfyUI o cualquier runtime compatible con LoRA de difusion.

El adaptador se entrena con rango 32 y alpha 16 (r32/a16) sobre el modelo base en bf16 mediante la herramienta ai-toolkit, y se distribuye en dos checkpoints (paso 800 y paso 1200) en formato safetensors. El repositorio ocupa aproximadamente 0,5 GB, lo que corresponde al peso de un LoRA de difusion de rango medio; no incluye los pesos del modelo base.

Su relevancia es acotada: no es un modelo fundacional, sino un artefacto de personalizacion para un personaje concreto, orientado a ilustracion estilo anime. La ficha se centra en sus especificaciones reales de adaptador y en las condiciones de uso derivadas de la licencia Krea 2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 Raw |
| Parametros totales | no disponible (adaptador LoRA r32/a16; tamano de repo 0,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base se entrena en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Krea 2 Community License Agreement (license_name: krea-2-community-license) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA de difusion aplicado sobre Krea 2 Raw, con rango 32 y alpha 16. El entrenamiento se realizo con ai-toolkit sobre el modelo base en bf16, con un conjunto de imagenes no especificado en la model card. Se publican dos checkpoints: el paso 800, marcado como recomendado, y el paso 1200 como alternativa. No se documentan el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos totales ni si hubo tecnicas adicionales como regularizacion o captions automaticos.

El unico detalle de prompting documentado es el token disparador "Xiao from Genshin Impact", que debe colocarse al inicio del prompt, seguido de la descripcion de vestuario, pose, expresion e iluminacion. El autor recomienda mantener los LoRA de estilo con peso bajo (0,2 o menos) si el rostro del personaje se degrada.

## Capacidades

- Generacion de imagenes de Xiao (Genshin Impact) condicionada por texto, sobre el modelo base Krea 2 Raw o sobre fine-tunes anime de Krea 2.
- Control de vestuario, pose, expresion e iluminacion mediante prompt de texto, segun las indicaciones del autor.
- Compatibilidad con ComfyUI y con runtimes que admitan LoRA de difusion en safetensors.
- Ajuste de intensidad del adaptador mediante peso entre 0,8 y 1,0 (recomendado empezar en 0,9 o 1,0).
- Combinacion con LoRA de estilo, con la precaucion de mantener estos en peso bajo para evitar deriva facial.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un adaptador texto-a-imagen.

## Casos de uso

- Ilustracion de fan art de Xiao: el adaptador fija la identidad del personaje y permite variar pose, vestuario e iluminacion mediante prompt, reduciendo el trabajo de curacion manual de imagenes.
- Creacion de assets para proyectos de fan game o mods: generar retratos y escenas coherentes del personaje con un coste de inferencia bajo al ser un LoRA pequeno.
- Prototipado de direccion de arte en ComfyUI: usar el checkpoint de paso 800 para iterar rapido sobre composiciones y el de paso 1200 para variantes con mayor ajuste al dataset.
- Series tematicas de publicaciones: producir lotes de imagenes consistentes del personaje para redes o portafolios, manteniendo el mismo token disparador en todos los prompts.
- Combinacion con LoRA de estilo anime: aplicar el adaptador sobre fine-tunes como krea2_anime_uwu_v2 para integrar al personaje en una estetica concreta, con peso de estilo limitado a 0,2.
- Evaluacion comparativa de checkpoints: comparar paso 800 y paso 1200 con prompts fijos para medir fidelidad facial y flexibilidad de pose antes de elegir uno para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial) ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador; el requisito dominante es el del modelo base Krea 2 Raw, que no se detalla en la informacion proporcionada.
- El adaptador en si ocupa aproximadamente 0,5 GB en disco y anade un coste de memoria reducido frente al modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la cuantizacion empleada, datos no incluidos en la model card.
- Opciones de despliegue: ComfyUI (mencionado explicitamente) y cualquier runtime que cargue LoRA en safetensors sobre Krea 2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Rango | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea-2-Xiao-LoRA (dduyueyang) | LoRA de personaje | Krea 2 Raw | r32/a16 | no aplica | Krea 2 Community License | Hugging Face, 0 descargas |
| Krea 2 Raw (krea) | Modelo base texto-a-imagen | - | - | no aplica | Krea 2 Community License | Hugging Face |
| krea2_anime_uwu_v2 | Fine-tune anime de Krea 2 | Krea 2 | - | no aplica | no disponible | mencionado como base de prueba |

No se dispone de datos de otros LoRA de personaje comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un adaptador de personaje, puede sobrerrepresentar rasgos del dataset de entrenamiento y degradar la diversidad de poses o expresiones.
- Riesgo de alucinacion visual: el adaptador puede generar detalles incorrectos del diseno del personaje (vestuario, marcas, color de ojos) cuando el prompt no es explicito.
- Deriva facial al combinar con LoRA de estilo: el propio autor advierte de mantener los LoRA de estilo en peso igual o inferior a 0,2.
- Limitaciones de idioma: no aplica como modelo de lenguaje, pero no se documenta si los prompts deben redactarse en ingles.
- Restricciones de licencia: se distribuye bajo la Krea 2 Community License Agreement, con terminos adicionales en NOTICE.txt y en krea.ai/krea-2-licensing; es necesario revisarlos antes de cualquier uso comercial.
- Falta de afiliacion: el adaptador es una obra derivada de la comunidad y no esta afiliado ni respaldado por Krea.
- Ausencia de validacion externa: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni evaluaciones independientes.
- No se documentan el dataset, el numero de pasos totales ni las condiciones exactas de entrenamiento, lo que dificulta reproducir el resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Xiao-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Coleccion de LoRA de personajes: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
