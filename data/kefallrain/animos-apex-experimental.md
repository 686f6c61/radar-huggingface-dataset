# kefallrain/AniMos-Apex-experimental

## Resumen

AniMos Apex (Experimental) es un ajuste fino completo (full-parameter finetune) del modelo de difusion MOSS-Image-heal, desarrollado por el usuario kefallrain. Su objetivo es crear una base generalista de ilustracion anime 2D que conserve las capacidades de MOSS-Image: prompting en lenguaje natural, composicion de multiples personajes y renderizado de texto en chino e ingles, con un estilo visual orientado hacia un conjunto seleccionado de ilustradores.

El repositorio contiene todos los snapshots intermedios del entrenamiento (5.694 pasos en total, repartidos en dos fases), lo que lo convierte en un recurso util tanto para evaluar la evolucion del ajuste fino como para seleccionar el checkpoint mas adecuado segun el resultado deseado (proporciones mas naturales en el paso 5.294 frente a un estilo mas marcado en el paso 5.694).

Se distribuye en formato safetensors (pesos EMA del transformer en BF16, unos 10,2 GB por checkpoint) bajo licencia Apache 2.0, e incluye instrucciones detalladas para su uso en ComfyUI con el nodo `UNETLoader`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (transformer tipo DiT, segun la nomenclatura `SkipLayerGuidanceDiTSimple` y las proyecciones de atencion `q`/`k`/`v` separadas) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el prompt se procesa mediante un text encoder externo, no incluido en el repo) |
| Tipos de cuantizacion | No disponible; los checkpoints publicados estan en BF16 |
| Idiomas soportados | Chino e ingles (renderizado de texto en chino/ingles segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EMA del transformer en BF16, ~10,2 GB por snapshot) |

## Arquitectura y entrenamiento

AniMos Apex es un ajuste fino de parametros completos sobre KBlueLeaf/MOSS-Image-heal. La model card indica que el transformer almacena las proyecciones de atencion como tensores `q`, `k` y `v` separados, en lugar del tensor `qkv` fusionado que usan los archivos de `comfyui/` del modelo base. El entrenamiento se dividio en dos fases: una primera etapa (hasta el paso 2.814) de adaptacion amplia al dominio anime y una segunda etapa de refinamiento estilistico ponderado hacia cinco ilustradores seleccionados (`club3`, `kook`, `asanagi`, `yumesaki eden`, `nae-nae`).

Los datos de entrenamiento, el numero de tokens o imagenes y la composicion exacta del dataset no se detallan en la informacion disponible. La model card si documenta que en la segunda fase se incorporaron progresivamente imagenes de los ilustradores seleccionados, las ocho palabras de formato (`Galgame CG.`, `Tachie.`, `Light novel illustration.`, `Anime screenshot.`, `Character sheet.`, `Webtoon.`, `Manga page.`, `Chibi.`), captions con personajes conocidos y su serie, captions cortas en formato tag-list, frases de una sola linea, captions en chino, entrenamiento del prompt vacio y captions que comienzan con etiquetas de calidad comunes. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de imagenes text-to-image en estilo ilustracion anime 2D.
- Prompting en lenguaje natural: frases completas, listas cortas de etiquetas o frases en chino.
- Composicion de multiples personajes.
- Renderizado de texto en chino e ingles (con limitaciones, ver seccion de limitaciones).
- Control de estilo mediante nombres de ilustrador al inicio del prompt (`Art by <name>.`).
- Control de formato mediante palabras clave al inicio del prompt (`Galgame CG.`, `Tachie.`, `Character sheet.`, etc.).
- Reconocimiento de personajes conocidos mediante la sintaxis `<Character> from <Series>` (por ejemplo, `Rem from Re:Zero`).
- Integracion en ComfyUI mediante `UNETLoader` y la cadena de nodos del modelo base.
- No dispone de tool calling, agentes, vision de entrada ni modo de razonamiento, al ser un modelo de generacion de imagen.

## Casos de uso

- Generacion de ilustraciones para novelas ligeras: el modelo admite la palabra de formato `Light novel illustration.` al inicio del prompt, lo que permite producir imagenes de portada o interiores con coherencia estilistica.
- Diseno de personajes para juegos visuales: con `Tachie.` y `Character sheet.`, se pueden generar hojas de personaje y retratos de estilo galgame para prototipado rapido.
- Creacion de assets para proyectos de anime o manga independiente: las palabras `Anime screenshot.` y `Manga page.` permiten generar paneles o fotogramas de referencia con prompt en lenguaje natural.
- Produccion de ilustraciones con estilo de autor especifico: mediante `Art by <name>.` al inicio del prompt se puede dirigir el resultado hacia uno de los cinco ilustradores entrenados (`club3`, `kook`, `asanagi`, `yumesaki eden`, `nae-nae`), util para explorar direcciones artisticas antes de contratar a un ilustrador.
- Prototipado en pipelines de ComfyUI: al cargarse con `UNETLoader` y seguir la configuracion documentada (euler/simple, 50 pasos, CFG 3.0, shift 5.0, `SkipLayerGuidanceDiTSimple` en capa 22, resolucion 896x1152 o 1152x896), se puede integrar en flujos de trabajo automatizados de generacion de imagenes.
- Generacion de imagenes con personajes reconocibles: la sintaxis `<Character> from <Series>` permite crear fan art o ilustraciones de personajes existentes sin necesidad de describir su apariencia completa.
- Experimentacion e investigacion sobre ajuste fino de modelos de difusion: al conservar todos los snapshots (pasos 2.814, 3.694, 4.094, 4.494, 4.894, 5.294 y 5.694), el repositorio sirve para estudiar el efecto de cada fase de entrenamiento sobre el estilo y la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparativas visuales cualitativas entre los checkpoints de los pasos 5.294 y 5.694 con los mismos prompts y semillas, pero no ofrece metricas numericas (FID, CLIP score, etc.).

## Requisitos de hardware

- Cada checkpoint del transformer pesa aproximadamente 10,2 GB en BF16, por lo que la VRAM necesaria para inferencia sera al menos de ese orden, mas la memoria del text encoder y del VAE (no incluidos en el repositorio).
- No se especifican GPU recomendadas en la informacion disponible.
- El modelo base MOSS-Image-heal y la cadena de nodos de ComfyUI sugieren que se puede ejecutar en GPU de consumo con VRAM suficiente (no se confirma el modelo concreto).
- Opciones de despliegue documentadas: ComfyUI mediante `UNETLoader`, con la cadena de nodos del modelo base MOSS-Image-heal. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput estimados: no disponibles. Los ajustes de inferencia documentados son 50 pasos, CFG 3.0, shift 5.0 y resolucion 896x1152 o 1152x896.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AniMos Apex (Experimental) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (kefallrain/AniMos-Apex-experimental) |
| MOSS-Image-heal (modelo base) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (KBlueLeaf/MOSS-Image-heal) |
| AniMos v2 | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (kefallrain/AniMos-v2) |

## Limitaciones y advertencias

- Sesgo de proporcion corporal: las figuras tienden a salir con pecho grande, y el paso 5.694 junto con los nombres de ilustrador acentuan este sesgo, a veces hasta proporciones no naturales. Incluir en el prompt indicaciones como `small breasts` o `slim` ayuda; el paso 5.294 es la opcion mas contenida.
- La ropa puede resultar mas reveladora de lo solicitado en el prompt; conviene describir la vestimenta cuando sea relevante.
- Los letreros y textos en fondos suelen salir corruptos, y algunas imagenes incluyen una firma garabateada.
- Las manos y las extremidades superpuestas siguen fallando en poses de accion.
- Prompts muy cortos como `A woman.` son inestables en el paso 5.694.
- Riesgo de alucinacion visual y de artefactos en detalles finos, comun en modelos de difusion.
- La model card no documenta sesgos adicionales ni limitaciones de idioma mas alla del renderizado de texto en chino e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; no obstante, se recomienda verificar la licencia del modelo base MOSS-Image-heal antes de uso comercial.
- El repositorio es experimental y conserva todos los snapshots; no se garantiza la estabilidad de los resultados entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kefallrain/AniMos-Apex-experimental
- Modelo base MOSS-Image-heal: https://huggingface.co/KBlueLeaf/MOSS-Image-heal
- Checkpoints anteriores AniMos v2: https://huggingface.co/kefallrain/AniMos-v2
