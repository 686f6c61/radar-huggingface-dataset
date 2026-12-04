# dduyueyang/Krea-2-Lemuen-LoRA

## Resumen

Krea-2-Lemuen-LoRA es un adaptador LoRA de personaje para el modelo de difusion texto-a-imagen Krea 2 Raw, desarrollado por el usuario dduyueyang. Reproduce a Lemuen (蕾缪安), personaje del videojuego movil Arknights, sobre la base Krea 2, y esta pensado para integrarse en flujos de trabajo de ComfyUI mediante el nodo de carga de LoRA habitual. Se trata de un derivado comunitario independiente, no afiliado ni respaldado por Krea.

Tecnicamente es un LoRA de rango 32 y alpha 32, entrenado con ai-toolkit sobre Krea 2 Raw en precision bf16. El repositorio ocupa 0,5 GB e incluye dos checkpoints: uno recomendado en el paso 1000 y una alternativa en el paso 1600. No se publican datos de descargas ni de valoracion (0 descargas, 0 likes en el momento de la consulta), por lo que su adopcion es practicamente nula y no existe evidencia externa de calidad.

Su relevancia es limitada y muy especifica: sirve para generar imagenes consistentes de un personaje concreto de Arknights dentro del ecosistema Krea 2, y su interes depende enteramente de que el modelo base Krea 2 Raw este disponible y sea el adecuado para el proyecto. No aporta capacidades nuevas de razonamiento, codigo ni texto; es exclusivamente un parche de pesos para generacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen; rango r32, alpha a32 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Krea 2 Raw no publica cifras en esta informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; sin ventana de texto definida en la informacion) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base se uso en bf16 para el entrenamiento) |
| Idiomas soportados | no disponible (los prompts se redactan en ingles segun los ejemplos de la model card) |
| Licencia | Krea 2 Community License Agreement (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre Krea 2 Raw, un modelo de difusion texto-a-imagen. El entrenamiento se realizo con ai-toolkit en precision bf16 y genero al menos dos checkpoints: el paso 1000 (recomendado por el autor) y el paso 1600 (alternativo). No se especifican el numero de imagenes de entrenamiento, la composicion del dataset, la resolucion de entrenamiento ni si se aplicaron tecnicas de regularizacion o captioning especial. Tampoco se documenta el learning rate ni la duracion total del entrenamiento.

La unica innovacion reseñable es de uso, no de arquitectura: el autor recomienda colocar el token disparador al inicio del prompt y mantener los LoRA de estilo con pesos bajos (inferiores o iguales a 0,2) para evitar que la cara del personaje derive. Se ha probado sobre el base Krea 2 Raw y sobre el fine-tune comunitario krea2_anime_uwu_v2.

## Capacidades

- Generacion de imagenes de Lemuen (Arknights) a partir de prompts de texto, con el token disparador "Lemuen from Arknights".
- Control de indumentaria, pose, expresion e iluminacion mediante descripcion textual tras el disparador.
- Compatibilidad con ComfyUI y con el ecosistema de nodos de carga de LoRA.
- Composicion con LoRA de estilo, con la advertencia de mantener su peso bajo para preservar el parecido facial.
- Funcionamiento sobre Krea 2 Raw y sobre fine-tunes de anime del mismo base (probado en krea2_anime_uwu_v2).
- No ofrece tool calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador exclusivamente de imagen.

## Casos de uso

- Ilustracion de fan art de Arknights: generar imagenes de Lemuen con poses y vestuario variables usando el disparador al inicio del prompt y pesos de 0,8 a 1,0, adecuado para creadores que ya trabajan con Krea 2.
- Creacion de assets para proyectos de rol o narrativa: producir retratos consistentes del personaje para fichas, mods o material de campana, aprovechando que el LoRA fija la identidad visual.
- Prototipado de personajes en pipelines de ComfyUI: encadenar el LoRA con nodos de upscaling, inpainting o ControlNet para iterar sobre variantes de una misma escena.
- Composicion con estilos artisticos: combinar con LoRA de estilo a peso bajo (hasta 0,2) para adaptar la estetica sin perder el rostro, util en pruebas de direccion de arte.
- Generacion de variaciones para seleccion de concepto: usar los dos checkpoints (paso 1000 y 1600) para comparar fidelidad y flexibilidad antes de fijar uno en produccion.
- Integracion en un fine-tune de anime: aplicar el adaptador sobre krea2_anime_uwu_v2 cuando el proyecto ya usa ese base y necesita el personaje con estetica anime coherente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Krea 2 Raw, no del adaptador, que solo anade 0,5 GB de pesos.
- GPU recomendadas: no disponible en la informacion; el entrenamiento se hizo en bf16, lo que sugiere GPUs con soporte de bf16 (gama profesional o consumer reciente).
- Cabe en GPU consumer: no confirmado; el adaptador en si es ligero, pero el base condiciona el requisito real de VRAM.
- Opciones de despliegue: ComfyUI (mencionado explicitamente en los tags y en la model card); otros entornos no documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Rango | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Lemuen-LoRA (este) | LoRA de personaje | Krea 2 Raw | r32/a32 | Krea 2 Community License | Hugging Face, 0 descargas |
| krea2_anime_uwu_v2 | Fine-tune de anime | Krea 2 | no disponible | no disponible | Mencionado como base de prueba |
| Otros LoRA de personaje de Krea 2 | LoRA de personaje | Krea 2 Raw | no disponible | Krea 2 Community License | Coleccion dduyueyang/Krea-2-Character-LoRAs |

No se dispone de datos de rendimiento comparativo entre estos adaptadores; la comparativa se limita a tipo, base y licencia.

## Limitaciones y advertencias

- Sin evidencia de calidad: 0 descargas y 0 likes; no hay evaluaciones independientes ni comparaciones publicadas.
- Riesgo de deriva facial al combinarlo con LoRA de estilo de peso alto; el autor recomienda mantenerlos en 0,2 o menos.
- Dependencia estricta del base Krea 2 Raw o de fine-tunes compatibles; no funcionara correctamente sobre otros modelos de difusion.
- Documentacion incompleta: no se detallan dataset, resolucion de entrenamiento, numero de pasos totales ni metricas.
- Posibles sesgos del dataset de entrenamiento no documentados, incluyendo sesgos de representacion del personaje y del estilo anime.
- Licencia Krea 2 Community License: conviene revisar el texto completo (LICENSE, NOTICE.txt y krea.ai/krea-2-licensing) antes de cualquier uso comercial, ya que impone condiciones adicionales a las licencias abiertas habituales.
- Derivado comunitario no afiliado a Krea; el soporte y el mantenimiento dependen del autor individual.
- Al ser un modelo de imagen, puede generar contenido no deseado o inexacto respecto al diseno oficial del personaje; no hay garantia de fidelidad canonica.

## Enlaces

- Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Lemuen-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Coleccion de LoRA de personajes: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
