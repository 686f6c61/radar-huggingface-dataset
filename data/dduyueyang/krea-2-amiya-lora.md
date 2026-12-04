# dduyueyang/Krea-2-Amiya-LoRA

## Resumen

Krea-2-Amiya-LoRA es un adaptador LoRA de personaje para el modelo de difusion texto-a-imagen Krea 2 Raw, desarrollado por el usuario dduyueyang. Su funcion es incorporar el personaje Amiya (阿米娅), de la franquicia Arknights, en las generaciones del modelo base, de modo que el modelo pueda producir imagenes consistentes de dicho personaje sin necesidad de reentrenar el modelo completo.

El adaptador se entrena con ai-toolkit sobre Krea 2 Raw en precision bf16 y con rango/alva LoRA de 32 (r32/a32), y se distribuye en un repositorio de 0,5 GB con checkpoints intermedios en formato safetensors. Es un artefacto de nicho orientado al ecosistema ComfyUI y a la generacion de imagenes anime, no un modelo fundacional autonomo: requiere el modelo base Krea 2 Raw o un fine-tune anime derivado del mismo.

Su relevancia es acotada: sirve a quienes ya trabajan con Krea 2 y quieren un personaje concreto con un disparador estable ("Amiya from Arknights"). La licencia es la Krea 2 Community License, con restricciones que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 Raw |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos distribuidos en bf16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors (checkpoints `krea2_amiya_000001200.safetensors` y `krea2_amiya_000001000.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje, no de un modelo completo. El entrenamiento se realizo con ai-toolkit sobre el checkpoint krea/Krea-2-Raw en bf16, con rango y alfa de 32 (r32/a32). El repositorio incluye dos checkpoints: el recomendado en el paso 1200 y una alternativa en el paso 1000. El tamano del repositorio es de 0,5 GB, coherente con un adaptador de rango medio y no con un modelo completo.

No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, la resolucion de entrenamiento ni si hubo etapas de refinamiento. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio esquema LoRA. El disparador definido por el autor es "Amiya from Arknights", y el peso recomendado de aplicacion esta entre 0,8 y 1,0, empezando en torno a 0,9 o 1,0.

## Capacidades

- Generacion de imagenes de Amiya (Arknights) condicionada por texto, integrada en el pipeline texto-a-imagen de Krea 2.
- Control de indumentaria, pose, expresion e iluminacion mediante prompt, colocando el disparador al inicio.
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes anime derivados (probado por el autor en `krea2_anime_uwu_v2`).
- Composicion con otros LoRA de estilo, con la recomendacion de mantener los de estilo fuerte en un peso igual o inferior a 0,2 si la cara del personaje se degrada.
- Integracion en flujos de ComfyUI, segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking; no aplican a un adaptador de difusion.

## Casos de uso

- Ilustracion de fanart de Arknights: aplicar el LoRA sobre Krea 2 Raw con el disparador al inicio del prompt para obtener representaciones consistentes de Amiya en distintas poses y vestuarios.
- Creacion de assets para proyectos de comunidad: generar variaciones del personaje para banners, avatares o material promocional de contenido no comercial, verificando antes los terminos de la licencia.
- Prototipado de personajes en pipelines de ComfyUI: encadenar el LoRA con nodos de control (pose, referencia) para explorar composiciones antes de encargar arte final.
- Pruebas de consistencia de personaje: comparar los checkpoints de paso 1000 y 1200 para evaluar estabilidad facial y de vestuario en un mismo prompt.
- Composicion con LoRA de estilo: mezclar el adaptador con estilos anime suaves (peso menor o igual a 0,2) para adaptar la estetica sin perder el parecido del personaje.
- Generacion de escenas narrativas: producir ilustraciones de escenas con contexto de iluminacion y expresion descritos en el prompt, utiles para ficcion o dojinshi.
- Evaluacion tecnica de adaptadores: usar el repositorio como referencia para estudiar el efecto del rango r32/a32 y del paso de entrenamiento en la fidelidad del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Krea 2 Raw y de la resolucion de generacion, no del adaptador (0,5 GB de pesos).
- GPU recomendadas: no disponibles; el requisito dominante es el del modelo base, no el del LoRA.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ComfyUI (mencionado por el autor); otros entornos de difusion no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Amiya-LoRA (dduyueyang) | LoRA de personaje sobre Krea 2 Raw | no disponible (repo de 0,5 GB) | no disponible | krea-2-community-license | Hugging Face |
| Krea 2 Raw (krea) | Modelo base texto-a-imagen | no disponible | no disponible | krea-2-community-license | Hugging Face |
| Otros LoRA de personaje del mismo autor (coleccion Krea-2-Character-LoRAs) | LoRA de personaje | no disponible | no disponible | krea-2-community-license | Hugging Face |

No se dispone de datos de rendimiento comparado ni de alternativas externas documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador dependiente del modelo base: no funciona de forma autonoma y requiere Krea 2 Raw o un fine-tune compatible.
- Riesgo de deriva facial al combinarlo con LoRA de estilo de peso alto; el autor recomienda mantenerlos en 0,2 o menos.
- El parecido del personaje depende del peso aplicado (rango recomendado 0,8-1,0) y de colocar el disparador al inicio del prompt.
- No hay datos publicados sobre sesgos, tasa de alucinacion visual ni cobertura idiomatica.
- La licencia Krea 2 Community License impone condiciones especificas para uso comercial; deben revisarse el archivo LICENSE, NOTICE.txt y https://krea.ai/krea-2-licensing antes de cualquier despliegue productivo.
- El autor declara que es un derivado comunitario independiente, sin afiliacion ni respaldo de Krea.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.
- Posible conflicto de derechos sobre el personaje Amiya (Arknights); la licencia del adaptador no concede derechos sobre la propiedad intelectual de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Amiya-LoRA
- Coleccion de LoRA de personajes del autor: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2: https://krea.ai/krea-2-licensing
