# borderlessint/Krea-2-Libertine-1797-LoRA

## Resumen

Krea 2 Libertine 1797 es un adaptador LoRA de estilo para generacion de imagenes por texto (text-to-image), desarrollado por borderlessint y publicado bajo la licencia Sint.fyi. Se aplica sobre el modelo base Krea-2-Turbo (con versiones adicionales para Z-Image Turbo y MOSS Image) y reproduce la estetica de los grabados a buril del siglo XVIII, en concreto el estilo de las laminas de la edicion de 1797 de *La Nouvelle Justine* del marques de Sade, asi como una variante fotorrealista denominada Tableau Vivant.

El adaptador se activa mediante dos palabras disparadoras: `buril1797` para el estilo de grabado (rayado cruzado, tinta sepia sobre papel crema, interiores panelados) y `sade1797` para la puesta en escena fotografica de epoca (luz de velas y ventana, grano de pelicula). El repositorio pesa 0,8 GB e incluye cuatro ficheros safetensors entre 138 MB y 218 MB, cada uno destinado a un modelo base distinto.

Es relevante porque demuestra el uso de LoRA ligeros y especializados para transferir estilos historicos muy concretos sobre modelos de difusion modernos sin reentrenar el modelo base, y porque incorpora contenido explicito para adultos con restricciones de licencia especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image |
| Parametros totales | no disponible (adaptador; ficheros de 138-218 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no disponible) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | sint-fyi-model-license (license: other) |
| Formato de pesos | safetensors (compatible con diffusers y ComfyUI) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se superpone a los pesos de un modelo de difusion base. El modelo base principal es Krea-2-Turbo, aunque el autor publica variantes para Z-Image Turbo (ZIT 1.0 Engraving, 162 MB) y MOSS Image (MOSS 1.0 Engraving, 138 MB), ademas de dos versiones para Krea 2: Krea 2.0 Tableau Vivant y Krea 1.0 Engraving (218 MB cada una). El pipeline declarado es text-to-image y la libreria diffusers.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el metodo de entrenamiento ni si se emplearon tecnicas como DPO o refinamiento. La model card describe el resultado estetico (grabado a buril, aguafuerte, rococo, siglo XVIII) y las palabras disparadoras, pero no detalles tecnicos del proceso de entrenamiento.

## Capacidades

- Generacion de imagenes por texto en estilo grabado a buril del siglo XVIII mediante la palabra disparadora `buril1797`.
- Generacion de escenas fotorrealistas de epoca (Tableau Vivant) mediante la palabra disparadora `sade1797`.
- Transferencia de estilo historico: rayado cruzado, piel punteada, tinta sepia sobre papel crema, interiores panelados y camas con dosel a rayas.
- Composicion de escenas de epoca: tabernas, salones, palcos de opera, retratos de medio cuerpo con marcos de laurel.
- Control de desnudo explicito en los prompts (contenido para adultos, 18+).
- Compatibilidad con ComfyUI (carpeta `models/loras`) y con el ecosistema diffusers.
- Generacion online sin instalacion a traves de la pagina de Civitai del autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision; es exclusivamente un modelo de generacion de imagen.

## Casos de uso

- Ilustracion editorial de epoca: generar laminas con estetica de grabado del siglo XVIII para portadas, libros o articulos historicos usando `buril1797` y describiendo la escena; el disparador aporta el rayado y la tinta sepia.
- Direccion de arte para cine o teatro: producir referencias visuales de epoca con `sade1797` (luz de velas, grano de pelicula) para vestuario, decorados y paletas antes de rodar.
- Creacion de contenido para adultos: el LoRA permite generar escenas explicitas de epoca con control de estilo, destinadas a plataformas con verificacion de edad y cumplimiento de la licencia.
- Prototipado de estampas y merchandising: disenar laminas decorativas o posters con acabado de grabado historico, ajustando fuerza del LoRA (1.0 en Krea 2, 0.8 en Z-Image Turbo).
- Investigacion sobre transferencia de estilo con LoRA: usar el adaptador como caso de estudio de como un LoRA pequeno (138-218 MB) transfiere un estilo historico concreto sobre distintos modelos base.
- Generacion de retratos historicos ficticios: crear retratos de personajes inventados de la epoca (con marcos, pelucas empolvadas, abanicos) para juegos de rol, novelas o material de ambientacion.
- Flujos en ComfyUI: integrar el LoRA en pipelines de generacion por lotes para producir series coherentes de imagenes con la misma estetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base sobre el que se aplique el LoRA (Krea-2-Turbo, Z-Image Turbo o MOSS Image), no del adaptador en si.
- El LoRA ocupa entre 138 MB y 218 MB en disco, por lo que la carga adicional en memoria es minima respecto al modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: ComfyUI (carpeta `models/loras`), diffusers, y generacion online en la pagina de Civitai del autor.
- Ajustes de inferencia indicados por el autor: Krea 2 Turbo a 10 pasos y CFG 1; MOSS SFT a 30 pasos y CFG 3; Z-Image Turbo a 8 pasos y CFG 1.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Libertine 1797 (este) | LoRA de estilo sobre Krea-2-Turbo | 138-218 MB por fichero | no aplica | sint-fyi-model-license | Hugging Face y Civitai |
| LoRA de estilo generico (cualquiera) | LoRA de estilo | variable | no aplica | variable | Hugging Face / Civitai |
| Modelo base Krea-2-Turbo | Modelo de difusion completo | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos (18+): el modelo esta marcado como `not-for-all-audiences` y genera contenido explicito; no debe usarse para representar personas reales ni a menores de 18 anos, segun la licencia.
- Licencia restrictiva: la sint-fyi-model-license (license: other) impone condiciones especificas de uso; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- El grabado elimina el color: las salidas de la variante `buril1797` son monocromas en tinta sepia.
- En Krea 2 y Z-Image el modelo puede escribir la palabra disparadora en carteles, letreros y cartas; conviene dar texto propio al letrero o pedir letreros en blanco. MOSS no presenta este problema.
- Las escenas callejeras modernas pueden derivar hacia una fotografia realista en lugar de grabado.
- En la version Tableau Vivant un dormitorio puede incluir una lampara moderna; conviene especificar la iluminacion en el prompt.
- En Z-Image, escenas vestidas (salones, bailes, jardines con estatuas) pueden desnudarse; hay que describir explicitamente la ropa.
- Krea 2 base viste los prompts de desnudo; este LoRA no, por lo que "nude" produce desnudo real.
- Riesgo de alucinacion visual y de composicion: como cualquier modelo de difusion, puede generar anatomias o detalles historicos incorrectos.
- No hay datos publicados sobre sesgos, idiomas soportados ni rendimiento cuantitativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/borderlessint/Krea-2-Libertine-1797-LoRA
- Pagina de Civitai (generacion online y muestras explicitas): https://civitai.red/models/3035777
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
