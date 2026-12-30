# kefallrain/AniMos-Apex-experimental

## Resumen

AniMos-Apex-experimental es un ajuste fino completo de un transformer de difusion para generacion de imagen texto-a-imagen, especializado en ilustracion anime 2D. Lo desarrolla el usuario kefallrain sobre el modelo base KBlueLeaf/MOSS-Image-heal, que a su vez deriva de OpenMOSS-Team/MOSS-Image-Base. El objetivo es servir como base generica de ilustracion anime manteniendo el prompt en lenguaje natural, la composicion de multiples personajes y el renderizado de texto en chino e ingles del modelo original, con un sesgo estetico orientado a un grupo concreto de ilustradores.

El repositorio no contiene un unico modelo final, sino un conjunto de snapshots experimentales de todo el proceso de entrenamiento (5.694 steps), cada uno con los pesos EMA del transformer en BF16 (unos 10,2 GB por fichero). El repo pesa 71,2 GB en total. Se recomienda usar los dos ultimos snapshots: `s05294` (mas estable, proporciones mas naturales) y `s05694` (400 steps mas, linea y color mas marcados y mayor arrastre hacia los ilustradores entrenados).

Es relevante ahora porque el modelo se distribuye como fichero unico safetensors compatible con ComfyUI mediante `UNETLoader`, y porque sus snapshots permiten comparar el efecto del entrenamiento continuado con prompts y seeds identicos, algo util para evaluar el equilibrio entre adherencia al estilo y estabilidad anatomica. La model card no publica parametros totales del transformer ni datos de contexto, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (text-to-image, linaje MOSS-Image); proyecciones de atencion q, k y v almacenadas por separado en lugar de qkv fusionado |
| Parametros totales | no disponible (la model card solo indica que el transformer EMA en BF16 ocupa unos 10,2 GB por snapshot) |
| Parametros activos | no aplica (no es un MoE) |
| Longitud de contexto | no disponible (modelo de difusion, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (los ficheros publicados son BF16; la model card no documenta cuantizaciones) |
| Idiomas soportados | No disponibles como campo del repo; la model card indica que acepta prompts en chino e ingles |
| Licencia | Apache-2.0 (heredada de OpenMOSS-Team/MOSS-Image-Base) |
| Formato de pesos | safetensors (un fichero por snapshot, pesos EMA del transformer en BF16, ~10,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino a parametros completos de un transformer de difusion derivado de la familia MOSS-Image. La model card especifica que las proyecciones de atencion se guardan como tensores `q`, `k` y `v` independientes, en lugar del tensor `qkv` fusionado de los ficheros de `comfyui/` de MOSS-Image-heal, lo que condiciona el nodo de carga y la cadena de inferencia en ComfyUI. No se detalla el numero de bloques, la dimension de los embeddings ni el mecanismo exacto de integracion del texto.

El entrenamiento consistio en 5.694 steps de ajuste fino sobre KBlueLeaf/MOSS-Image-heal, con snapshots encadenados desde 2.814 hasta 5.694 steps y los pesos EMA del transformer en BF16. El conjunto de datos de entrenamiento, el numero de imagenes, la composicion del dataset y si se aplico alguna tecnica de alineacion (RLHF, DPO o similar) no estan disponibles en la informacion proporcionada. La model card si indica que se entrenaron cinco nombres de ilustrador (`club3`, `kook`, `asanagi`, `yumesaki eden`, `nae-nae`) y ocho etiquetas de formato (`Galgame CG.`, `Tachie.`, `Light novel illustration.`, `Anime screenshot.`, `Character sheet.`, `Webtoon.`, `Manga page.`, `Chibi.`).

## Capacidades

- Generacion de imagen texto-a-imagen con prompts en lenguaje natural, listas cortas de etiquetas o frases en chino.
- Ilustracion anime 2D con ocho modos de formato controlables mediante prefijo de prompt (CG de galgame, tachie, ilustracion de novela ligera, captura de anime, hoja de personaje, webtoon, pagina de manga, chibi).
- Control de estilo por ilustrador mediante el prefijo `Art by <name>.` con cinco nombres entrenados.
- Composicion de multiples personajes y renderizado de texto en chino e ingles, capacidades heredadas de MOSS-Image.
- Reconocimiento de personajes conocidos mediante la sintaxis `<Character> from <Series>`.
- Inferencia en ComfyUI con nodos de la familia diffusion: `UNETLoader`, con text encoder y VAE de la cadena descrita en la pagina de AniMos v2.
- No dispone de tool calling, function calling, modo agente ni capacidades de vision o audio, por ser un modelo de difusion.

## Casos de uso

- Generacion de sprites y retratos de personaje: los formatos `Tachie.` y `Character sheet.` permiten producir poses y expresiones coherentes para novelas visuales, con el estilo fijado por el prefijo de ilustrador.
- Fondos para videojuegos de formato galgame: `Galgame CG.` a resoluciones 896x1152 o 1152x896 con CFG 3.0 y 50 steps, validado en la model card con ejemplos por prompt y seed.
- Material promocional de manga: `Manga page.` y `Webtoon.` para bocetos o paginas de prueba; conviene revisar manualmente el texto de rotulacion, que suele salir corrupto.
- Creacion de ilustraciones para novelas ligeras: `Light novel illustration.` con prompts descriptivos largos y control de estilo para aproximar la estetica de un ilustrador concreto.
- Prototipado de stories y keyframes: `Anime screenshot.` para generar fotogramas de referencia en fases de preproduccion, con poses de accion menos fiables en manos y miembros solapados.
- Exploracion de estilo y comparativa de checkpoints: el repo conserva todos los snapshots con prompts y seeds identicos, lo que permite A/B testing sistematico entre `s05294` y `s05694` para elegir el punto de equilibrio entre adherencia al estilo y naturalidad anatomica.
- Canal de又称为? No: descartado. Caso adicional valido: generacion de avatares chibi: `Chibi.` para iconos y stickers, con prompts cortos y control del formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion cualitativa son las hojas de muestra del repositorio (22 de 24 prompts a seed fija para comparar los dos ultimos snapshots, y 36 de 40 imagenes con dos seeds para los nombres de ilustrador), sin metricas numericas como FID, CLIP score ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM: cada fichero de checkpoint ocupa unos 10,2 GB en BF16, pero el total del repo es de 71,2 GB y la generacion carga ademas text encoder y VAE; como minimo habria que reservar entre 16 y 24 GB de VRAM para inferencia sin cuantizar (estimacion, no publicada en la model card).
- GPU recomendadas: no especificadas por el autor. Por la huella estimada, encajan tarjetas de 24 GB o mas (RTX 4090, A100 40/80 GB, H100).
- GPU de consumo: un checkpoint de 10,2 GB en BF16 no cabe integro en GPUs de 12 GB sin cuantizacion o offload; no se documentan cuantizaciones publicadas.
- Despliegue: orientado a ComfyUI con `UNETLoader` y la cadena de text encoder, VAE y nodos descrita en la pagina de AniMos v2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un fichero de difusion.
- Latencia y throughput: no disponibles. En las muestras se usan 50 steps con sampler `euler` y scheduler `simple`, lo que orienta sobre el coste computacional por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AniMos-Apex-experimental | Finetune anime de MOSS-Image-heal (difusion) | no disponible (~10,2 GB en BF16 EMA) | no aplica | Sin benchmarks; evaluacion cualitativa por hojas de muestra | Apache-2.0 | Hugging Face, safetensors, ComfyUI |
| KBlueLeaf/MOSS-Image-heal (base) | Modelo base MOSS-Image | no disponible | no aplica | No disponible | Segun el modelo base (no detallado) | Hugging Face |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base MOSS-Image | no disponible | no aplica | No disponible | Apache-2.0 | Hugging Face |
| kefallrain/AniMos-v2 | Finetune anime anterior del mismo autor | no disponible | no aplica | No disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgo estetico marcado: las figuras tienden a proporciones de pecho grandes, y los snapshots avanzados y los nombres de ilustrador lo intensifican a veces hasta pasar las proporciones naturales. La model card recomienda añadir rasgos al prompt (`small breasts`, `slim`) o usar `s05294`.
- La vestimenta puede salir mas reveladora de lo pedido, por lo que hay que describir la ropa explicitamente cuando importe.
- Riesgo de alucinacion tipografica: los letreros y textos en segundo plano suelen salir corruptos y algunas imagenes incluyen una firma garabateada.
- Manos y miembros solapados siguen fallando en poses de accion.
- Inestabilidad con prompts muy cortos (por ejemplo `A woman.`) en el snapshot `s05694`; prompts largos descriptivos funcionan mejor, especialmente en `s05294`, y el snapshot de 2.814 steps tendia a derivar a un aspecto pictorico o fotografico si no se precedia de `anime illustration,`.
- El snapshot de 2.814 steps funciona mejor con prompts descriptivos largos; conviene no usarlo con prompts muy cortos.
- Los snapshots son experimentales: no hay validacion productiva ni benchmarks que respalden la estabilidad.
- Licencia Apache-2.0 heredada de OpenMOSS-Team/MOSS-Image-Base: permite uso comercial, pero no se documentan condiciones adicionales del autor ni del modelo base.
- No se especifica la longitud de prompt maxima, el tokenizador ni los idiomas de entrenamiento mas alla de chino e ingles.
- No hay cuantizaciones oficiales, de modo que el uso en GPUs de consumo depende de offload o de herramientas de cuantizacion de terceros no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kefallrain/AniMos-Apex-experimental
- Modelo base: https://huggingface.co/KBlueLeaf/MOSS-Image-heal
- Modelo base original: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Checkpoints anteriores del mismo autor: https://huggingface.co/kefallrain/AniMos-v2
