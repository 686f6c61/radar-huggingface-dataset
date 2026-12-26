# LiseTY/Krea-2-White-Album-2-LoRA

## Resumen

Krea 2 White Album 2 es un LoRA (adaptador de bajo rango) para el modelo de difusion text-to-image Krea 2, entrenado por el usuario LiseTY. Captura el estilo visual de la serie de anime *White Album 2* y la apariencia de cinco de sus personajes (Kazusa Touma, Setsuna Ogiso, Haruki Kitahara, Takeya Iizuka e Io Mizusawa), etiquetados como `char_kazusa`, `char_setsuna`, `char_haruki`, `char_takeya` y `char_io`. Ademas, permite aplicar el estilo sin referenciar personajes concretos, lo que lo hace util para generar escenas anime con la estetica de la serie en contextos originales.

El adaptador se distribuye como un unico fichero safetensors de rango 32 (alpha 32, pesos BF16) sobre el modelo base `krea/Krea-2-Raw`, con un tamano de repositorio de 0,3 GB. Esta pensado para usarse en ComfyUI junto a Krea 2 Turbo en BF16, con el text encoder Qwen3-VL 4B (tipo `krea2`) y el VAE de Qwen Image. Su relevancia radica en que demuestra un flujo de entrenamiento reproducible con AI Toolkit 0.14.7 sobre un dataset pequeno y curado (609 frames de 13 episodios), con seleccion de checkpoint documentada.

La licencia es la Krea 2 Community License, por lo que las condiciones de uso comercial dependen de los terminos del modelo base y deben consultarse en el enlace oficial de licencias de Krea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Krea 2 |
| Parametros totales | No disponible (adaptador de rango 32; el modelo base no reporta cifras en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica ventana de contexto) |
| Tipos de cuantizacion | Pesos del adaptador en BF16; el modelo base se entreno desde Krea 2 Raw con cuantizacion qfloat8 |
| Idiomas soportados | No disponible (prompts en ingles segun la model card; sin lista oficial de idiomas) |
| Licencia | krea-2-community-license (https://www.krea.ai/krea-2-licensing) |
| Formato de pesos | safetensors (`Krea-2-White-Album-2-v1.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 y alpha 32 con pesos en BF16, entrenado sobre Krea 2 Raw con cuantizacion qfloat8 del modelo base y entrenamiento en BF16. El trainer empleado fue AI Toolkit 0.14.7, con el optimizador Automagic5 y una tasa de aprendizaje de 0,0001. La resolucion de entrenamiento se configuro en 768 y 1024, con batch 1, repeats 1 y caption dropout de 0,05.

El dataset consta de 609 frames de entrenamiento extraidos de 13 episodios, mas 30 frames reservados para validacion. De ellos, 592 son frames completos y 17 son recortes horizontales que aislan a una persona; todos conservan su altura original de 1080 pixeles. Hay 144 imagenes sin etiquetas de personaje, incluidas 36 escenas sin personajes. Las captions describen el contenido visible en lenguaje natural. El checkpoint seleccionado corresponde a 17.750 actualizaciones (epoch 14 en los metadatos), tras comparar los checkpoints de 17.500, 17.750 y 18.000 sobre Krea 2 Turbo: las diferencias eran pequenas y se eligio 17.750 por su combinacion de parecido de personajes, composicion de dos personas e iluminacion de aula calida.

## Capacidades

- Generacion de imagenes text-to-image en estilo anime 2D con la estetica de *White Album 2*.
- Aplicacion del estilo sin personajes: el prefijo `2d anime style, White Album 2 style,` permite trasladar la estetica a escenas originales (campos de arroz, veleros, estaciones lluviosas, museos).
- Representacion de cinco personajes mediante etiquetas dedicadas: `char_kazusa`, `char_setsuna`, `char_haruki`, `char_takeya` y `char_io`.
- Escenas multi-personaje con control posicional: se puede indicar quien ocupa cada lado del plano y quien sostiene cada objeto.
- Cambio de vestuario y contexto manteniendo la identidad del personaje (por ejemplo, Kazusa en un museo con ropa distinta).
- Generacion de retratos, planos medios, planos de dos personas y escenas de paisaje con luz atmosferica.
- Integracion en ComfyUI mediante workflow de comparacion con dos ramas (modelo base frente a modelo base mas LoRA) que comparten prompt, lienzo y semilla.
- Compatibilidad con Krea 2 Turbo BF16, Euler / simple, 8 pasos y CFG 1.
- No soporta tool calling, funciones de agente, vision de entrada ni audio: es un modelo puramente text-to-image.

## Casos de uso

- Ilustracion de fan art de *White Album 2*: generar escenas de los personajes con prompts descriptivos y etiquetas de personaje, utiles para portadas, banners o galerias personales con una fidelidad alta al diseno original.
- Creacion de fondos y escenas atmosfericas: usar solo el prefijo de estilo para producir paisajes (estaciones lluviosas, aulas, rios al atardecer) que encajen visualmente con la serie sin necesidad de personajes.
- Prototipado de key visuals para proyectos derivados: generar composiciones de dos personajes en un plano medio para evaluar encuadres antes de encargar ilustraciones finales.
- Generacion de imagenes para juegos de texto o novelas visuales indie: producir variaciones de personajes y escenarios con coherencia estilistica usando el mismo adaptador y semilla controlada.
- Comparativa de estilos en investigacion: el workflow incluido permite comparar el modelo base y el modelo con LoRA con la misma semilla, util para estudiar el efecto de adaptadores de bajo rango en modelos de difusion.
- Automatizacion de contenido para redes sociales: generar banners y posts con estetica anime coherente mediante scripts que invoquen ComfyUI en modo headless.
- Experimentos de reestilizacion: aplicar el estilo a escenas cotidianas (cruces de calle, estaciones, aulas) manteniendo la paleta fria caracteristica de la serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una comparacion cualitativa entre los checkpoints de 17.500, 17.750 y 18.000 actualizaciones sobre Krea 2 Turbo, sin metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la ficha. Depende del modelo base Krea 2 Turbo en BF16 y del text encoder Qwen3-VL 4B, no del adaptador (0,3 GB).
- GPU recomendadas: no especificadas en la informacion proporcionada; el uso de BF16 y un text encoder de 4B sugiere GPUs con al menos 16-24 GB de VRAM, aunque el dato no esta confirmado en la ficha.
- Encaje en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: ComfyUI (flujo documentado con workflow de comparacion, nodo de carga de LoRA solo de modelo y condicion negativa a cero). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 White Album 2 LoRA (este) | LoRA sobre Krea 2 | Rango 32, alpha 32, BF16 | No aplica | krea-2-community-license | Hugging Face, repo de 0,3 GB |
| Krea 2 Raw (modelo base) | Modelo de difusion text-to-image | No disponible | No aplica | krea-2-community-license | Hugging Face (`krea/Krea-2-Raw`) |
| Krea 2 Turbo | Modelo de difusion text-to-image | No disponible | No aplica | krea-2-community-license | Uso local segun la model card |

No se dispone de datos de benchmarks ni de otros LoRA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el adaptador aprende el estilo y los personajes de una obra concreta; puede reproducir sesgos de genero, edad y apariencia presentes en el material original.
- Alucinacion y deriva de identidad: la model card documenta un caso de fallo con Io, donde un prompt corto le asigno el pelo largo de Kazusa; se requiere anadir descripciones de pelo y ojos para recuperar su apariencia. Un retrato con jersey neutro tambien derivo hacia Haruki.
- Consistencia en escenas de dos personas: el contacto visual y las manos pueden desviarse aunque se fijen posiciones; los ejemplos de intercambio de props usan semillas distintas.
- Idiomas: los prompts estan pensados en ingles; no se documenta soporte multilingue.
- Restricciones de licencia: la Krea 2 Community License puede imponer condiciones al uso comercial; deben revisarse los terminos en https://www.krea.ai/krea-2-licensing antes de desplegar en produccion.
- Dependencias: requiere el modelo base Krea 2 (Turbo o Raw), el text encoder Qwen3-VL 4B de tipo `krea2` y el VAE de Qwen Image; no es un modelo autonomo.
- Datos de entrenamiento: el dataset no se distribuye con el repositorio.
- Ajustes recomendados: fuerza 1.0 del LoRA, 8 pasos, CFG 1, Euler / simple; desviarse de estos valores puede degradar el resultado.
- Repositorio recien publicado (0 descargas, 0 likes en el momento de la consulta): sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LiseTY/Krea-2-White-Album-2-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia: https://www.krea.ai/krea-2-licensing
- Workflow de ComfyUI: `workflows/Krea-2-White-Album-2-Compare.json` (en el repositorio)
- Galeria de imagenes y prompts: `gallery/index.md` (en el repositorio)
