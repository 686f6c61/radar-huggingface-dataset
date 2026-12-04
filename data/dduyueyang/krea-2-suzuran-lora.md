# dduyueyang/Krea-2-Suzuran-LoRA

## Resumen

Krea-2-Suzuran-LoRA es un adaptador LoRA de personaje para el modelo de difusion texto-a-imagen Krea 2 Raw, desarrollado por el usuario dduyueyang. Su funcion es incorporar el personaje Suzuran (铃兰) del videojuego Arknights al repertorio visual del modelo base, de modo que el usuario pueda generar imagenes coherentes del personaje mediante un prompt de activacion especifico. No es un modelo autonomo, sino un complemento que se carga sobre Krea 2 Raw o sobre fine-tunes de anime derivados de este.

El adaptador se entrena con rango y alpha de 32 (r32/a32) en precision bf16 mediante la herramienta ai-toolkit, y se distribuye en un repositorio de aproximadamente 0,5 GB con dos checkpoints publicados (pasos 1000 y 1400). Su relevancia practica es acotada: sirve a quien ya trabaje con el ecosistema Krea 2 en ComfyUI y necesite consistencia de personaje, un caso de uso habitual en ilustracion, fan art y generacion de assets para comunidades de videojuegos.

Al ser un LoRA de personaje sobre un modelo de difusion, no dispone de contexto de tokens, parametros en el sentido de un LLM ni capacidades de razonamiento o tool calling. Esta ficha lo documenta como lo que es: un adaptador de imagen con un trigger concreto, unos pesos recomendados y una licencia comunitaria heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 Raw |
| Parametros totales | no disponible (adaptador LoRA; rango r32/a32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en bf16 |
| Idiomas soportados | no disponible (prompts en lenguaje natural, sin lista declarada) |
| Licencia | Krea 2 Community License Agreement |
| Formato de pesos | safetensors |
| Modelo base | krea/Krea-2-Raw |
| Trigger | `Suzuran from Arknights` |
| Peso recomendado | 0,8 - 1,0 (inicio en 0,9 - 1,0) |
| Checkpoints | `krea2_suzuran_000001400.safetensors` (recomendado), `krea2_suzuran_000001000.safetensors` (alternativo) |
| Herramienta de entrenamiento | ai-toolkit |
| Tamano del repositorio | 0,5 GB |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 32, entrenado en bf16 sobre el modelo base krea/Krea-2-Raw mediante ai-toolkit. Al tratarse de un LoRA de personaje, el entrenamiento busca asociar el trigger `Suzuran from Arknights` con la apariencia canonica del personaje, sin modificar los pesos del modelo base. El autor no publica el numero de imagenes del dataset, la composicion del mismo, el numero de pasos totales ni si aplico regularizacion o tecnicas de captioned training; toda esa informacion figura como no disponible.

La model card indica que el adaptador se ha probado tambien sobre el fine-tune de anime `krea2_anime_uwu_v2`, lo que sugiere que el entrenamiento se realizo pensando en estilos ilustrados. Se ofrecen dos checkpoints (pasos 1000 y 1400) para permitir al usuario elegir entre un ajuste mas conservador y uno mas fuerte. No se documentan innovaciones tecnicas adicionales, decodificacion especulativa ni tecnicas de atencion lineal, ya que no aplican a este tipo de adaptador.

## Capacidades

- Generacion de imagenes del personaje Suzuran (Arknights) a partir del trigger `Suzuran from Arknights`.
- Control de outfit, pose, expresion e iluminacion mediante descripcion textual posterior al trigger.
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes de anime derivados (probado en `krea2_anime_uwu_v2`).
- Integracion en flujos de ComfyUI, segun las etiquetas del repositorio.
- Combinacion con otros LoRA de estilo, con la recomendacion de mantener estos por debajo de 0,2 si la cara del personaje se degrada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de imagen.
- Capacidades multilingues: no declaradas; el prompt se interpreta en lenguaje natural segun el modelo base.

## Casos de uso

- Fan art de Arknights: generar ilustraciones de Suzuran con outfits y poses concretas escribiendo el trigger seguido de la descripcion, manteniendo consistencia de personaje entre iteraciones.
- Generacion de assets para comunidades y mods: producir retratos o ilustraciones del personaje para wikis, fichas o material promocional no oficial, ajustando el peso del LoRA entre 0,8 y 1,0 segun el grado de fidelidad deseado.
- Prototipado de personajes en produccion de ilustracion: usar el checkpoint de paso 1000 para pruebas rapidas y el de paso 1400 para entregables finales, comparando fidelidad y artefactos.
- Composicion con LoRA de estilo: aplicar el adaptador sobre un fine-tune de anime y bajar el peso de los LoRA de estilo a 0,2 o menos para evitar que la cara del personaje derive.
- Exploracion de variantes de vestuario: describir outfits alternativos tras el trigger para estudiar como generaliza el adaptador fuera del atuendo canonico.
- Integracion en pipelines de ComfyUI: encadenar el LoRA en un grafo de generacion por lotes para producir series de imagenes coherentes del personaje con distintos prompts e iluminaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye imagenes de muestra (`samples/sample_1.jpg` y `samples/sample_2.jpg`) sin metricas cuantitativas de fidelidad, FID, CLIP score ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende enteramente del modelo base Krea 2 Raw, no del adaptador. El LoRA anade una sobrecarga minima (repositorio de 0,5 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada; vendran determinadas por los requisitos de Krea 2 Raw.
- Cabe en GPU de consumo: no confirmado en la documentacion del adaptador; debe consultarse la ficha del modelo base.
- Opciones de despliegue: ComfyUI (mencionado explicitamente en las etiquetas y en la model card); otros entornos compatibles con safetensors y LoRA no se detallan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Trigger | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Suzuran-LoRA (este) | LoRA de personaje | Krea 2 Raw | `Suzuran from Arknights` | Krea 2 Community License | Hugging Face, 0 descargas, 0 likes |
| Krea-2-Character-LoRAs (coleccion del mismo autor) | Conjunto de LoRA de personaje | Krea 2 Raw | variable por personaje | Krea 2 Community License | Hugging Face |
| Krea 2 Raw | Modelo base texto-a-imagen | - | no aplica | Krea 2 Community License | Hugging Face (krea/Krea-2-Raw) |

No se dispone de datos de rendimiento comparativo entre estos adaptadores ni con LoRA de personaje de otros autores, por lo que la comparativa se limita a aspectos de tipo, base, trigger y licencia.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar Krea 2 Raw o un fine-tune compatible; no funciona por si solo.
- Fidelidad dependiente del peso: por encima de 1,0 o en combinacion con LoRA de estilo fuertes, la cara del personaje puede derivar; el autor recomienda mantener los LoRA de estilo en 0,2 o menos.
- Sin datos de entrenamiento publicados: se desconoce el tamano y la composicion del dataset, lo que impide evaluar sesgos o cobertura de poses y expresiones.
- Riesgo de sobreajuste al atuendo canonico: al no documentarse la variedad del dataset, la generalizacion a outfits alternativos es incierta.
- Licencia: Krea 2 Community License Agreement, con terminos especificos en LICENSE y NOTICE.txt; deben revisarse antes de cualquier uso comercial, ya que no es una licencia open source estandar.
- Sin afiliacion con Krea: el autor declara que es un derivado comunitario independiente, no respaldado por Krea.
- Ausencia de validacion externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni evaluaciones de terceros.
- Sin soporte declarado de idiomas: el comportamiento multilingue del prompt depende del modelo base y no esta documentado para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Suzuran-LoRA
- Coleccion de LoRA de personaje del autor: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- Herramienta de entrenamiento ai-toolkit: no disponible enlace en la informacion proporcionada
