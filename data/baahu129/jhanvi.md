# baahu129/jhanvi

## Resumen

JHVKP7 Realism es un LoRA de personaje (Character LoRA) entrenado de forma independiente y no oficial sobre el checkpoint base Krea 2 RAW, cuyo objetivo es reproducir los rasgos faciales reconocibles de la actriz india Janhvi Kapoor en imagenes generadas por IA. No se trata de un modelo de lenguaje ni de un transformer generativo completo, sino de un adaptador de bajo rango que se aplica sobre un modelo de difusion texto-a-imagen para condicionar la identidad facial del sujeto generado.

El adaptador fue entrenado durante 1.200 pasos de optimizacion con un conjunto curado de 55 fotografias de la actriz, empleando el framework Musubi Tuner. El foco del entrenamiento es la consistencia de identidad facial, las texturas de piel realistas, la anatomia facial natural y la flexibilidad fotografica ante distintos entornos, vestimentas, iluminaciones y angulos de camara.

Es relevante en el contexto actual de personalizacion de modelos de difusion: los LoRA de identidad permiten fijar un rostro concreto con un unico token disparador (`jhvkp7`) y un peso recomendado de 0,8, sin necesidad de reentrenar el checkpoint base. El repositorio ocupa 0,9 GB y se distribuye bajo licencia MIT, aunque el uso del checkpoint base Krea 2 queda sujeto a sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la cuantizacion depende del checkpoint base) |
| Idiomas soportados | no disponible (los prompts se procesan mediante el text encoder del checkpoint base) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA disenado para el ecosistema Krea 2, concretamente entrenado sobre el checkpoint Krea 2 RAW. La arquitectura subyacente es la de un modelo de difusion texto-a-imagen (no se detalla en la informacion disponible si emplea UNet, DiT o una variante hibrida), y el LoRA inyecta matrices de bajo rango en las capas del modelo base para especializarlo en un rostro concreto. El entrenamiento se realizo con Musubi Tuner durante 1.200 pasos de optimizacion sobre 55 fotografias curadas que cubren distintos angulos faciales, expresiones, ropa e iluminaciones.

El token disparador `jhvkp7` se utilizo en las leyendas de entrenamiento y se recomienda incluirlo en el prompt, aunque el adaptador tambien puede influir en la generacion si se carga sin el token. No se especifica en la informacion disponible el rango del LoRA, la tasa de aprendizaje, el optimizador, la resolucion de entrenamiento ni si se aplicaron tecnicas de regularizacion o aumento de datos. Tampoco se documenta el numero de tokens ni la composicion del dataset mas alla de las 55 imagenes.

## Capacidades

- Generacion de retratos fotorrealistas con identidad facial consistente del sujeto entrenado.
- Reproduccion de texturas de piel realistas, poros, imperfecciones sutiles y detalles oculares.
- Variedad de expresiones faciales: neutra, sonrisa candida y retratos expresivos.
- Versatilidad de vestuario: ropa tradicional india (saree), ropa casual y fotografia editorial.
- Composiciones flexibles: primer plano, medio cuerpo y cuerpo completo.
- Adaptacion a distintos entornos, iluminaciones y angulos de camara dentro de los limites del entrenamiento.
- Compatibilidad con el ecosistema Krea 2: Krea 2 RAW como base principal y pruebas experimentales con Krea 2 Turbo y variantes como Krea2-SAT-DirtyRealism.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de un LLM; es exclusivamente un modelo texto-a-imagen.

## Casos de uso

- Retratos fotograficos sinteticos: generar retratos de estudio con iluminacion difusa y fondo neutro usando el token `jhvkp7` y una fuerza de LoRA de 0,8, aprovechando la consistencia de identidad entrenada.
- Fotografia editorial de moda: producir imagenes de estilo editorial con vestuario contemporaneo o tradicional indio, manteniendo rasgos faciales estables entre tomas.
- Contenido audiovisual y previsualizacion: crear storyboards o frames de referencia con un rostro consistente para proyectos creativos que requieran repetibilidad de identidad.
- Pruebas de concepto en investigacion de personalizacion: evaluar tecnicas de LoRA de identidad, comparando la deriva de identidad entre angulos y niveles de fuerza del adaptador.
- Generacion de variaciones controladas: explorar cambios de vestuario, iluminacion y encuadre manteniendo el mismo sujeto, util para catalogos visuales o moodboards.
- Experimentacion con checkpoints alternativos: probar el adaptador sobre Krea 2 Turbo o variantes derivadas para medir la transferibilidad del LoRA entre checkpoints arquitectonicamente compatibles.
- Docencia y divulgacion sobre difusion: demostrar el funcionamiento de un LoRA de personaje con un caso documentado de 1.200 pasos y 55 imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las caracteristicas descritas son objetivos de entrenamiento y no garantias de rendimiento verificadas de forma independiente. Los criterios de evaluacion sugeridos por el autor son la semejanza facial, la textura de piel natural, la adherencia al prompt, la flexibilidad de expresion, el rendimiento en multiples angulos y la generalizacion a fondos y vestuarios no vistos, pero no se aportan metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del checkpoint base Krea 2 y de la precision de carga. El adaptador LoRA en si ocupa una fraccion del repositorio de 0,9 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; el requisito real lo marca el checkpoint base Krea 2, no el LoRA.
- Compatibilidad con GPU de consumo: no confirmada; depende del checkpoint base y de la cuantizacion aplicada al mismo.
- Opciones de despliegue: flujos de inferencia compatibles con Krea 2 y cargadores de LoRA para Krea 2; la libreria declarada en Hugging Face es diffusers. Musubi Tuner se menciona como framework de entrenamiento, no necesariamente de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, este adaptador se posiciona frente a otros LoRA de identidad del ecosistema Krea 2 y frente a adaptadores equivalentes para otras familias de difusion, pero no se dispone de cifras para contrastar.

## Limitaciones y advertencias

- La semejanza facial puede variar segun el prompt, el checkpoint y la fuerza del LoRA.
- Las poses complejas y los angulos de camara extremos pueden introducir deriva de identidad.
- Una fuerza de LoRA excesiva puede reducir la flexibilidad del prompt.
- Las diferencias entre variantes de Krea 2 pueden afectar a la calidad de la imagen.
- Las imagenes generadas pueden contener detalles irreales o artefactos visuales.
- Es un proyecto no oficial y no esta afiliado, autorizado ni respaldado por Janhvi Kapoor.
- Las imagenes generadas deben identificarse como contenido sintetico y no presentarse como fotografias autenticas, declaraciones publicas o respaldos.
- Prohibido su uso para suplantacion enganosa, fraude, acoso o imagenes intimas no consentidas.
- El usuario es responsable de cumplir las leyes aplicables, los derechos de imagen, los permisos sobre los datos de entrenamiento y los terminos de licencia del modelo base.
- Aunque el adaptador se distribuye bajo licencia MIT, el checkpoint base Krea 2 tiene sus propios terminos que condicionan el uso comercial.
- El conjunto de entrenamiento es reducido (55 imagenes) y el modelo no ha sido evaluado de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baahu129/jhanvi
- Modelo base referenciado: Comfy-Org/Krea-2
- Framework de entrenamiento: Musubi Tuner (no se proporciona URL en la informacion disponible)
- Imagenes de muestra: incluidas en la model card del repositorio de Hugging Face
