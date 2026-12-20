# localir/MMH3_Sulphur3Eros_Loras-MLP-energy-patches

## Resumen

MMH3_Sulphur3Eros_Loras-MLP-energy-patches es un repositorio de adaptadores LoRA extraidos y recomprimidos por el usuario localir a partir de LoRAs de terceros para el modelo base MiniMax-H3 (en su variante de imagen/video). No es un modelo fundacional: es una coleccion de parches LoRA de bajo rango que solo conservan las capas MLP, obtenidos mediante una tecnica propia de "energy downranking" descrita en la model card.

El objetivo declarado es que estos LoRAs apilen mejor sobre modelos fusionados o ajustados (concretamente Sulphur-3 y Eros), reduciendo el colapso que el autor atribuye al apilamiento excesivo de LoRAs de rango alto en los bloques 10-30 del transformer. El autor sostiene que limitar el rango a ~32 y quedarse solo con MLP preserva audio y movimiento con menor impacto en la trayectoria visual del modelo.

La relevancia practica es acotada: el pipeline es text-to-video con etiqueta `not-for-all-audiences`, el repo tiene 0 descargas y 0 likes, y la licencia no esta declarada. Es material experimental de la comunidad, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre MiniMax-H3; extraccion MLP-only |
| Parametros totales | no disponible (repo de 1,2 GB con varios LoRAs) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: contiene adaptadores LoRA derivados de LoRAs publicados en Civitai, procesados con un script propio (`resize_lora.py`) en modo `--mode energy`. La extraccion aplica un umbral de energia (por ejemplo `--energy-threshold 0.995`), fija un rango nuevo (`--new-rank 8`, con `--rank-floor 4`) y filtra por categoria (`--include-category mlp`), eliminando todas las demas capas del adaptador original.

La hipotesis tecnica del autor, presentada explicitamente como "observacion no fundamentada", es que los LoRAs entrenados tienden a concentrarse en los bloques 10-30, tanto en atencion como en MLP, y que el desajuste de forma en las capas de atencion desestabiliza el resto del modelo, produciendo desenfoque extremo, rejillas cuadradas o salidas destruidas. El sobreapilamiento de MLP, en cambio, se manifiesta como salida sin sentido, problemas de dialogo e ignorancia del prompt. La reduccion de rango y la extraccion MLP buscan mitigar ambos fenomenos.

El autor indica que los LoRAs resultantes dependen de modelos fusionados como Sulphur-3 o Eros, que ya aportan anatomia y movimiento general, y funcionan como modificadores o refuerzos sobre ellos. Los LoRAs incluidos cubren conceptos NSFW explicitos (eyaculacion, lactancia, estilos anime, movimiento) con fuerzas de uso recomendadas entre 0,2 y 2,0 segun el adaptador. No hay informacion sobre datos de entrenamiento, tokens, RLHF ni DPO.

## Capacidades

- Generacion de video texto-a-video (pipeline `text-to-video`) mediante adaptadores LoRA sobre MiniMax-H3.
- Modificacion de movimiento y audio del modelo base, segun la model card.
- Refuerzo de conceptos visuales especificos mediante prompts y fuerza de LoRA ajustable.
- Compatibilidad declarada con modelos fusionados Sulphur-3 y Eros.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta modo de pensamiento, vision ni audio como capacidades del adaptador (solo como efecto sobre el modelo base).

## Casos de uso

- Investigacion sobre apilamiento de LoRAs: el repo sirve para estudiar como la extraccion MLP-only y el recorte de rango afectan a la estabilidad de modelos fusionados, comparando salidas con y sin el parche.
- Reproduccion del pipeline de downranking: el script `resize_lora.py` documentado permite replicar el proceso sobre otros LoRAs propios con umbral de energia y rango configurables.
- Ajuste fino de fuerza de adaptadores en flujos de video: las fuerzas recomendadas por adaptador (0,4-0,8 para NSFW Unlocked, 0,7-1,0 para Anime NSFW, etc.) permiten calibrar intensidad sin reentrenar.
- Composicion de multiples LoRAs en un mismo prompt: el diseno busca que varios parches coexistan sin colapsar la estructura del modelo base.
- Experimentacion con modelos derivados: el autor invita a subir fusiones que funcionen manteniendo el nombre de Civitai del original.
- Evaluacion de fidelidad de captura: el modo `--dry-run` permite medir el porcentaje de captura y decidir si subir el rango antes de usar el adaptador.
- Uso en entornos de generacion de video para adultos con modelos tipo Sulphur-3/Eros, siempre que se resuelva la licencia (no declarada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 1,2 GB en adaptadores; el consumo real depende del modelo base MiniMax-H3, cuyos requisitos no se detallan.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aparecen). El flujo descrito es por linea de comandos con Python y safetensors.
- Latencia y throughput: no disponibles.
- Nota del autor: el script "no esta optimizado para configuraciones de memoria pequena".

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMH3_Sulphur3Eros_Loras-MLP-energy-patches | Coleccion de LoRAs MLP-only | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| LoRAs originales en Civitai (HM Cumshot, NSFW Unlocked, VBVR Pro v2, etc.) | LoRAs completos de rango alto | no disponible | no disponible | segun cada autor en Civitai | Civitai |
| Sulphur-3 (FusionCow) | Modelo fusionado base | no disponible | no disponible | no disponible | Hugging Face |
| MiniMax-H3-Image (Comfy-Org) | Modelo base | no disponible | no disponible | no disponible | Hugging Face |

No hay datos publicados de rendimiento que permitan comparar cuantitativamente.

## Limitaciones y advertencias

- Contenido explicitamente NSFW: la etiqueta `not-for-all-audiences` y la descripcion de los adaptadores lo confirman; no es apto para entornos generales.
- Licencia no declarada: no hay base legal clara para uso comercial ni para redistribucion.
- La hipotesis tecnica del autor sobre el apilamiento en bloques 10-30 se presenta como "observacion no fundamentada"; no hay evidencia publicada que la respalde.
- Los adaptadores dependen de modelos fusionados concretos (Sulphur-3, Eros); su comportamiento en otros modelos base no esta documentado.
- Riesgo de alucinacion y de ignorar el prompt cuando el apilamiento de MLP es excesivo, segun la propia model card.
- El script de procesado no esta optimizado para poca memoria.
- Repositorio sin descargas ni likes: no hay validacion de la comunidad ni soporte.
- Varios LoRAs originales pueden haber desaparecido de Civitai (el autor menciona no encontrar FinalCut).
- No hay informacion sobre sesgos, idiomas ni evaluaciones de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/localir/MMH3_Sulphur3Eros_Loras-MLP-energy-patches
- Modelo base Comfy-Org/MiniMax-H3-Image: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Modelo base FusionCow/Sulphur-3: https://huggingface.co/FusionCow/Sulphur-3
- HM Cumshot (HearmemanAI): https://civitai.red/models/2857340/hmcumshot-cumshot-lora-for-minimax-h3?modelVersionId=3515758
- NSFW Unlocked (The_Midnight_Lab): https://civitai.red/models/2925727/minimax-h3-nsfw-unlocked
- VBVR Pro v2 (MisticRain69): https://civitai.red/models/2497207/h3-ltx-23-i2v-t2v-video-reasoning-lora-vbvr?modelVersionId=3449495
- Anime NSFW v0.5 (tazmannner379): https://civitai.red/models/2861135/2d-anime-style-nsfw-lora-h3?modelVersionId=3386948
- Ass Jiggle (blo01): https://civitai.red/models/2880033/h3-ass-jiggle-i2v
- Breast play jiggle v2 (definitelynotadog): https://civitai.red/models/2856004/breast-play-and-jiggle-for-minimax-h3?modelVersionId=3278283
- Cum Facial (alternative_penguin): https://civitai.red/models/2909163/minimax-cumshot?modelVersionId=3290361
- Furry Cumshot: https://civitai.red/models/2854342/furry-cumshot-and-cum-physics-for-minimax-h3-ref2va?modelVersionId=3242952
- FinalCut (Felldude): https://civitai.red/models/2970219/fast-animation-nsfw-minimaxh3?modelVersionId=3365799
- Lactation (2_as_1): https://civitai.red/models/3043582/lactation-lactating-breasts-minimax-h3?modelVersionId=3459759
