# KiraPGR/Krea-2-chibi-sketch

## Resumen

Krea 2 chibi sketch es un adaptador LoRA de estilo para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario independiente KiraPGR sobre el checkpoint base krea/Krea-2-Raw. El adaptador impone una estetica concreta: personajes con cabezas sobredimensionadas, marcas de rubor suaves y trazos de lapiz sueltos, con lineas rotas en pelo y ropa y sombreado a rayas dentro de los ojos. Funciona tanto con personajes humanos como con animales.

El modelo resuelve un problema acotado pero muy demandado en flujos de ilustracion: obtener de forma consistente un estilo de boceto chibi sin tener que describirlo con prompts largos ni recurrir a ingenieria de prompts. Se activa con la frase detonante "chibi sketch" y esta pensado para usarse junto a Krea 2 Turbo, la variante destilada de pocos pasos del modelo base, con 8 pasos de inferencia y guidance scale 0.0.

Es relevante ahora porque demuestra el patron habitual de la comunidad: adaptadores ligeros (0,1 GB de repositorio, LoRA de rango 16) que especializan un modelo fundacional grande sin reentrenarlo. La ficha es, por tanto, la de un adaptador y no la de un modelo completo: los parametros totales, el contexto y los idiomas dependen del modelo base Krea 2, del que la informacion disponible no ofrece detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de transformer (adaptador sobre Krea 2, modelo de difusion texto-a-imagen) |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | BF16 para el adaptador; el pipeline de ejemplo usa BF16. Otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors (chibi-sketch.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de transformer con rango 16 y alpha 16, entrenado en precision BF16 a resolucion 1024 x 1024. Se entreno durante 600 pasos con AdamW de 8 bits, tasa de aprendizaje constante de 0,0003, tamano de lote 1 y semilla de entrenamiento 5341, sobre una unica NVIDIA A100 de 80 GB. El flujo de trabajo es el descrito como Krea Raw-to-Turbo: se parte de Krea 2 Raw y se usa el entrenador de Diffusers para Krea 2 (train_dreambooth_lora_krea2.py), en una revision concreta del repositorio. El SHA-256 de los pesos es 552a55c6f977327199cf9a957c0083e31db54aa60d37cb87b1f87dfc32aa7327.

El conjunto de entrenamiento son 44 imagenes con igual peso: ocho referencias aportadas y 36 ilustraciones nuevas generadas con generacion de imagenes de OpenAI y seleccionadas por revision visual. Cada caption describe sujeto, accion y expresion. La distribucion de expresiones es de 19 abiertas o semiabiertas, 18 cerradas tipo guion, cuatro sonrisas o entrecerrados y tres vistas con los ojos ocultos. Las imagenes originales no son publicas. El checkpoint seleccionado es el de 600 pasos con fuerza 1.0, que segun el autor conserva mejor la distincion entre ojos abiertos y cerrados; a 0.85 el retrato de ejemplo gana reflejos brillantes y produce un efecto mas suave.

## Capacidades

- Generacion de imagenes texto-a-imagen con estilo de boceto chibi mediante la frase detonante "chibi sketch".
- Control de expresion facial: el prompt puede alternar entre ojos abiertos y cerrados, y el adaptador responde dibujando ojos sombreados o dos trazos de lapiz.
- Aplicable a personajes humanos y a animales (el ejemplo de la nutria con tortitas lo demuestra).
- Estilo consistente de lineas rotas en pelo y tela, rubor suave y sombreado a rayas en los ojos.
- Compatible con el pipeline Krea2Pipeline de Diffusers y con carga de pesos LoRA (load_lora_weights) y ajuste de fuerza por adaptador.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de texto: es exclusivamente un adaptador de imagen.
- Capacidad multilingue limitada al ingles en los prompts, segun la etiqueta de idioma del repositorio.

## Casos de uso

- Ilustracion de personajes para libros infantiles y juvenile: el adaptador genera retratos de medio cuerpo sobre papel marfil con la estetica de boceto pedida, lo que acelera la fase de exploracion de personajes antes del arte final.
- Diseno de avatares y stickers para comunidades y apps de mensajeria: con 8 pasos de inferencia y resolucion 1024 x 1024, se pueden producir lotes de avatares coherentes en estilo chibi con coste computacional bajo.
- Prototipado rapido de personajes para videojuegos indie: sirve para fijar direccion de arte de personajes con cabezas grandes y expresiones legibles a tamano pequeno, antes de encargar el modelado.
- Creacion de contenido para redes sociales y merchandising: la frase detonante y los prompts en lenguaje natural permiten a perfiles no tecnicos generar ilustraciones de mascotas o personajes con un estilo homogeneo.
- Exploracion de variaciones de expresion en una misma semilla: util para hojas de expresiones de un personaje, ya que el autor documenta que cambiar "Both brown eyes are open" por "Both eyes are closed" transforma los ojos sombreados en dos trazos.
- Ilustracion de fauna antropomorfa: el adaptador funciona con animales, de modo que sirve para mascotas de marca o personajes animalisticos con el mismo tratamiento de lapiz.
- Integracion en pipelines de generacion por lotes con Diffusers: al ser un LoRA de 0,1 GB, se puede cargar y descargar por adaptador en un servicio de generacion de imagenes sin duplicar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta una comparacion cualitativa de checkpoints (Turbo solo frente a 200, 400 y 600 pasos a fuerza 1.0, y 600 pasos a 0.85) sobre seis prompts y 30 renders, pero sin metricas numericas.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB; el coste real lo determina el pipeline Krea 2 Turbo en BF16, que el autor indica que requiere una GPU CUDA con memoria suficiente para el pipeline completo en BF16 (no se especifica la cifra exacta).
- El entrenamiento documentado se realizo en una NVIDIA A100 de 80 GB, con lote 1 y 600 pasos.
- No se dispone de datos sobre si el pipeline completo cabe en GPU de consumo (RTX 4090, 3090, etc.); la informacion no lo confirma.
- Despliegue mediante Diffusers con Krea2Pipeline y load_lora_weights; el autor fija una revision concreta de Diffusers que ajusta internamente el desplazamiento de timesteps de Turbo.
- Ajustes de inferencia recomendados: 8 pasos, guidance scale 0.0, 1024 x 1024, fuerza LoRA 1.0 (0.85 para un efecto mas suave).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores de estilo chibi ni de modelos comparables, y no se dispone de metricas para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- El conjunto de prueba cubre imagenes cuadradas y mayoritariamente un solo sujeto; las escenas con mucha gente y las composiciones panoramicas no se han probado.
- Con iluminacion fria pueden aparecer ojos mas redondos de lo deseado, segun el propio autor.
- Las manos, el lettering fino y las esferas de reloj pueden perder detalle.
- Riesgo de alucinacion visual y de deriva de estilo fuera de la frase detonante; el adaptador esta entrenado con solo 44 imagenes, lo que limita su cobertura.
- Los prompts deben ir en ingles segun la etiqueta de idioma; no hay evidencia de soporte en castellano.
- La licencia es la Krea 2 Community License Agreement (license: other), no una licencia de codigo abierto estandar: es obligatorio revisar sus terminos antes de cualquier uso comercial y cumplir el aviso de atribucion (Notice.txt).
- El acceso al repositorio y al modelo base Krea 2 Turbo puede requerir autenticacion con una cuenta autorizada (hf auth login).
- Las imagenes de entrenamiento originales no son publicas, lo que dificulta auditar sesgos del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KiraPGR/Krea-2-chibi-sketch
- Modelo base Krea 2 Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo recomendado para inferencia Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Repositorio del flujo Krea Raw-to-Turbo: https://github.com/krea-ai/krea-2
- Entrenador LoRA de Krea 2 en Diffusers: https://github.com/huggingface/diffusers/blob/c09288269fc9aa6902686dc29c38ef6af77c8d65/examples/dreambooth/train_dreambooth_lora_krea2.py
- Revision de Diffusers usada en las pruebas: https://github.com/huggingface/diffusers/tree/c09288269fc9aa6902686dc29c38ef6af77c8d65
- Licencia: LICENSE (incluida en el repositorio)
- Aviso de atribucion: Notice.txt (incluido en el repositorio)
