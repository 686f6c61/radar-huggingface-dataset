# dduyueyang/Krea-2-Ganyu-LoRA

## Resumen

Krea-2-Ganyu-LoRA es un adaptador LoRA de personaje para el modelo de difusion texto-a-imagen Krea 2 Raw, desarrollado por el usuario dduyueyang. Su funcion es permitir la generacion fiable de Ganyu, personaje del videojuego Genshin Impact, sobre la base de Krea 2, sin necesidad de reentrenar el modelo completo. Se trata de un derivado comunitario independiente, no afiliado ni respaldado por Krea.

El adaptador se entrena con rango 32 y alpha 32 (r32/a32) en precision bf16 mediante la herramienta ai-toolkit, y se distribuye en formato safetensors con un peso de repositorio de aproximadamente 0,5 GB. Incluye dos checkpoints: uno recomendado en el paso 800 y una alternativa en el paso 1200.

Es relevante para quienes ya trabajan con Krea 2 y necesitan consistencia de personaje en flujos de generacion de imagenes estilo anime, especialmente en ComfyUI. El modelo no dispone de datos publicados de descargas ni de validacion por parte de la comunidad en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 Raw |
| Parametros totales | no disponible (adaptador LoRA con rango 32 y alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors; el modelo base admite bf16) |
| Idiomas soportados | no disponible (la generacion de texto en prompts depende del modelo base) |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 entrenado sobre el modelo base krea/Krea-2-Raw en precision bf16. El entrenamiento se realizo con ai-toolkit, una herramienta habitual para el ajuste fino de modelos de difusion. No se especifican en la informacion disponible el numero de imagenes del dataset, la composicion del mismo, el numero total de pasos ni si se aplicaron tecnicas de regularizacion o captions detallados.

El repositorio incluye dos checkpoints: krea2_ganyu_000000800.safetensors (paso 800, recomendado) y krea2_ganyu_000001200.safetensors (paso 1200, alternativa). El disparador de activacion es la frase "Ganyu from Genshin Impact", que debe colocarse al inicio del prompt. No se documentan innovaciones tecnicas adicionales mas alla del ajuste LoRA estandar.

## Capacidades

- Generacion de imagenes de Ganyu (Genshin Impact) con consistencia de personaje sobre el modelo base Krea 2.
- Control de indumentaria, pose, expresion y iluminacion mediante descripcion textual en el prompt.
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes anime de Krea 2 (probado en krea2_anime_uwu_v2).
- Integracion en flujos de ComfyUI.
- Ajuste de intensidad del efecto mediante peso del LoRA (rango recomendado de 0,8 a 1,0).
- Combinacion con otros LoRA de estilo, con la precaucion de mantener su peso bajo (inferior o igual a 0,2) si se produce deriva facial.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni vision mas alla de la generacion de imagen del modelo base.

## Casos de uso

- Ilustracion de personaje para fan art: generar imagenes de Ganyu con poses y escenarios variados usando el disparador al inicio del prompt y describiendo el resto de la escena, aprovechando la consistencia aportada por el LoRA.
- Creacion de assets para proyectos derivados de Genshin Impact: producir bocetos o ilustraciones de referencia del personaje para uso en maquetas, siempre que la licencia comunitaria lo permita.
- Prototipado rapido de escenas anime: combinar el LoRA con fine-tunes anime de Krea 2 para obtener estilos coherentes en series de imagenes con el mismo personaje.
- Flujos de trabajo en ComfyUI: integrar el adaptador en grafos existentes de generacion texto-a-imagen para incorporar a Ganyu como personaje recurrente sin reentrenar el modelo base.
- Experimentacion con pesos de LoRA: comparar los checkpoints de paso 800 y 1200 y ajustar el peso entre 0,8 y 1,0 para equilibrar fidelidad del personaje y flexibilidad creativa.
- Generacion de variaciones controladas: mantener el disparador fijo y variar indumentaria, expresion e iluminacion para producir un conjunto de imagenes del personaje con identidad visual estable.
- Pruebas de composicion con LoRA de estilo: evaluar la interaccion entre este adaptador de personaje y LoRA de estilo manteniendo estos ultimos en pesos bajos para evitar la perdida de rasgos faciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Krea 2 Raw y de la precision utilizada (bf16 en el entrenamiento). El adaptador en si ocupa aproximadamente 0,5 GB en disco.
- GPU recomendadas: no disponibles en la informacion proporcionada; vendran determinadas por los requisitos del modelo base Krea 2.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base.
- Opciones de despliegue: ComfyUI (mencionado explicitamente en la model card); otras opciones no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Rango | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Ganyu-LoRA (dduyueyang) | LoRA de personaje | krea/Krea-2-Raw | r32/a32 | krea-2-community-license | Hugging Face |
| Otros LoRA de la coleccion Krea-2-Character-LoRAs | LoRA de personaje | krea/Krea-2-Raw | no disponible | krea-2-community-license | Hugging Face |
| LoRA de personaje para otros modelos de difusion (p. ej. SDXL, Flux) | LoRA de personaje | Distintos modelos base | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un LoRA de personaje sobre un modelo base, hereda los sesgos del modelo Krea 2 Raw.
- Riesgo de alucinacion: en generacion de imagen se traduce en deriva del personaje o de sus rasgos, especialmente al combinar con LoRA de estilo con pesos altos.
- Limitaciones de contexto o idioma: no disponibles; la calidad del resultado depende de la comprension del prompt por parte del modelo base.
- Restricciones de licencia: se distribuye bajo la Krea 2 Community License Agreement; es necesario revisar LICENSE, NOTICE.txt y https://krea.ai/krea-2-licensing antes de cualquier uso comercial.
- Es un derivado comunitario independiente, no afiliado ni respaldado por Krea.
- El repositorio no registra descargas ni likes, por lo que no existe validacion publica de la comunidad.
- No se documentan el dataset de entrenamiento ni los pasos totales, lo que limita la reproducibilidad.
- El uso del disparador "Ganyu from Genshin Impact" es obligatorio para activar el personaje; sin el, el adaptador puede no producir el resultado esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Ganyu-LoRA
- Coleccion de LoRA de personajes: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2: https://krea.ai/krea-2-licensing
