# farc077/Sarah-Sofie_Boussnina_KREA2

## Resumen

Sarah-Sofie_Boussnina_KREA2 es un adaptador LoRA de generacion de imagenes por texto (text-to-image) entrenado para reproducir el rostro de la actriz danesa Sarah-Sofie Boussnina sobre el modelo base krea/Krea-2-Raw. Lo publica el usuario farc077 en Hugging Face y ha sido generado con la plataforma oneshotlora.com, un servicio que automatiza el entrenamiento de LoRA de un solo concepto (ONESHOTLORA) a partir de un conjunto reducido de imagenes.

El adaptador no es un modelo autonomo: requiere cargar Krea-2-Raw y aplicar los pesos LoRA para que el concepto de identidad se active con la palabra de disparo (trigger word) `S4R4HS0F13B`. El repositorio ocupa 0,2 GB y no tiene descargas ni likes en el momento de la consulta, por lo que se trata de un artefacto recien creado (30 de diciembre de 2026) y sin validacion comunitaria.

Su relevancia es limitada y muy especifica: sirve como ejemplo de flujo LoRA de un solo sujeto para generacion de retratos fotorrealistas, pero su uso en produccion exige revisar la licencia "other" del autor y del modelo base, asi como las implicaciones legales y eticas de generar imagenes de una persona real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA, no se indica rango ni numero de parametros; tamano de repo 0,2 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende del modelo base; el adaptador se distribuye en precision completa) |
| Idiomas soportados | No disponible (el prompt de ejemplo esta en ingles) |
| Licencia | Other (no se especifican terminos en la model card) |
| Formato de pesos | No disponible (no se detalla el formato de los ficheros del adaptador en la informacion proporcionada) |

## Arquitectura y entrenamiento

Se trata de un LoRA (low-rank adaptation) para un modelo de generacion de imagenes por texto. El adaptador se aplica sobre krea/Krea-2-Raw, que actua como modelo base y aporta toda la capacidad generativa; el LoRA solo anade el conocimiento de identidad del sujeto. No se dispone de informacion sobre el rango del LoRA, los modulos objetivo, el optimizador, la tasa de aprendizaje ni el numero de pasos de entrenamiento.

La model card indica que el entrenamiento se genero con oneshotlora.com y etiqueta el artefacto como ONESHOTLORA, lo que sugiere un flujo de ajuste con pocas imagenes de referencia (one-shot). No hay datos sobre el numero de imagenes del dataset, la resolucion de entrenamiento, el uso de regularizacion (por ejemplo, class images o prior preservation) ni si se aplico algun ajuste adicional sobre el modelo base.

## Capacidades

- Generacion de imagenes fotorrealistas de texto a imagen condicionada por el prompt.
- Reproduccion de la identidad facial de Sarah-Sofie Boussnina al incluir la palabra de disparo `S4R4HS0F13B` en el prompt.
- Control de atributos mediante prompt: vestimenta, entorno, postura y encuadre, como muestran los ejemplos de la model card (camisa formal con blazer en oficina, vestido rosa en un campo de hierba, camiseta blanca y vaqueros frente a una pared).
- Compatibilidad con el pipeline `text-to-image` y con flujos de trabajo basados en ComfyUI, segun los nombres de fichero de las imagenes de ejemplo.
- Capacidades de tool calling, agentes, razonamiento, codigo, matematicas, vision o audio: no disponibles (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles; solo hay prompts de ejemplo en ingles.

## Casos de uso

- Prototipado de personajes para ficcion: el LoRA permite generar variaciones consistentes de un mismo rostro en distintas escenas (vestuario, iluminacion, localizacion) manteniendo la identidad thanks a la palabra de disparo `S4R4HS0F13B`, lo que acelera la creacion de hojas de personaje en preproduccion.
- Pruebas de vestuario y direccion de arte: con prompts como el del ejemplo de la model card (camisa blanca formal y blazer negro en oficina), el adaptador sirve para explorar combinaciones de ropa y entorno antes de un rodaje o una sesion de fotos.
- Generacion de moodboards para proyectos audiovisuales: combinando el LoRA con el modelo base se pueden producir imagenes de referencia con un rostro concreto para presentar a clientes o equipos de produccion.
- Investigacion sobre LoRA de sujeto unico: el artefacto es un ejemplo reproducible de un flujo ONESHOTLORA generado con oneshotlora.com, util para comparar calidad de identidad, deriva facial y sensibilidad a la palabra de disparo frente a otros adaptadores.
- Evaluacion de pipelines ComfyUI: al estar documentado con salidas de ComfyUI, sirve para probar la carga de LoRA, la fuerza de aplicacion (strength) y la interaccion con prompts negativos en un entorno de generacion por nodos.
- Demostraciones educativas de text-to-image: para explicar la diferencia entre modelo base y adaptador, y como una palabra de disparo condiciona la salida del modelo, en talleres o cursos de generacion de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres ejemplos cualitativos de prompt y su imagen de salida (widget), sin metricas objetivas de similitud facial, FID, CLIP score ni comparaciones con otros adaptadores.

## Requisitos de hardware

- VRAM para el adaptador: el LoRA en si ocupa alrededor de 0,2 GB en disco; la VRAM real depende casi por completo del modelo base krea/Krea-2-Raw, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles para el modelo base; para un modelo de difusion text-to-image de ultima generacion se suele necesitar al menos una GPU con 16-24 GB de VRAM en precision media o cuantizada, pero no se confirma este dato en la informacion disponible.
- Compatibilidad con GPU de consumo: no confirmada; dependera de la cuantizacion y del backend utilizado con Krea-2-Raw.
- Opciones de despliegue: la model card referencia salidas de ComfyUI, por lo que ComfyUI es el flujo documentado; otros backends (Diffusers, Automatic1111, Forge) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros LoRA de identidad ni con modelos base alternativos, y no se dispone de metricas para establecer una comparativa objetiva.

## Limitaciones y advertencias

- Licencia "other": el autor no detalla los terminos, por lo que no se puede asumir uso comercial permitido; ademas, el LoRA hereda las restricciones del modelo base krea/Krea-2-Raw, que tampoco se especifican.
- Riesgo legal y etico: el adaptador reproduce el rostro de una persona real (Sarah-Sofie Boussnina). Su uso para generar imagenes que sugieran actividades o declaraciones inexistentes puede vulnerar derechos de imagen, normativa de proteccion de datos y legislacion sobre deepfakes en distintas jurisdicciones.
- El propio autor advierte de que los usuarios son responsables de cumplir las leyes locales, nacionales e internacionales aplicables y de no usar el modelo para fines ilicitos.
- Sesgo y alucinacion visual: no hay evaluacion de como el LoRA generaliza fuera de las condiciones de entrenamiento; pueden aparecer artefactos faciales, rigidez de expresion o deriva de identidad con prompt engineering agresivo.
- Cobertura limitada: solo tres prompts de ejemplo en ingles; no hay evidencia de comportamiento con prompts en otros idiomas ni con estilos no fotorrealistas.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia externa de calidad ni de reproducibilidad.
- Compatibilidad no documentada: no se indica el formato de los pesos del adaptador ni el rango LoRA, lo que puede complicar la carga en backends distintos de ComfyUI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/farc077/Sarah-Sofie_Boussnina_KREA2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Plataforma de generacion del LoRA: https://oneshotlora.com
