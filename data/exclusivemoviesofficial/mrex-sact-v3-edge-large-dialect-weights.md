# ExclusiveMoviesOfficial/mrex-sact-v3-edge-large-dialect-weights

## Resumen

`mrex-sact-v3-edge-large-dialect-weights` es un clasificador de dialectos de arabe desarrollado por ExclusiveMoviesOfficial dentro del proyecto MREX (SACTv3Edge). Su unica funcion es asignar un texto en arabe a una de cinco clases de dialecto (msa, egypt, gulf, levant, magreb); no es un modelo generativo ni sigue instrucciones. La arquitectura es un transformer con backbone de 319,885,312 parametros al que se anaden las cabezas de SACTv3Edge hasta alcanzar 414,890,033 parametros totales, con una cabeza de cumplimiento (compliance head) que no fue entrenada en esta ejecucion.

El entrenamiento se realizo sobre las etiquetas dialectales de ArSarcasm-v2, filtradas a las cinco clases, con particiones reproducibles mediante hashes SHA-256. El checkpoint alcanza 0.7026 de accuracy y 0.3025 de macro-F1 en dev, y 0.68 de accuracy y 0.2543 de macro-F1 en test (0.4238 en la variante de tres clases msa/egypt/gulf). La licencia es propietaria (EXCLUSIVE MOVIES LTD), lo que limita su uso comercial fuera del titular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone y cabezas SACTv3Edge (clasificador) |
| Parametros totales | 414,890,033 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el codigo de carga admite `quantize=False`; no se documentan formatos) |
| Idiomas soportados | arabe (ar) |
| Licencia | proprietary-exclusive-movies-ltd |
| Formato de pesos | PyTorch (`model.pt`, 1,659,663,635 bytes) |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer de 319,885,312 parametros y le anade las cabezas de SACTv3Edge, entre ellas una cabeza de clasificacion dialectal de cinco clases y una cabeza de cumplimiento que no se entreno en esta ejecucion y cuyas salidas son, segun el autor, sin significado. El preset `large` es el unico que consume estos pesos: una carga estricta con los presets `medium` o `small` falla por claves inesperadas `backbone.layers.*`.

El entrenamiento se ejecuto en CUDA durante 1797.7 segundos para 1059 pasos, 3 epocas y sin AMP, sobre las filas dialectales de ArSarcasm-v2 filtradas a cinco etiquetas. Las particiones son reproducibles: fit con 11294 filas (sha256 `c1c3d890...`), dev con 1254 filas (sha256 `ef0fd834...`, extraccion estratificada del 10% con semilla 13) y test con 3000 filas (sha256 `c2aec2d1...`). El split de dev selecciono el checkpoint y el de test se puntuo una sola vez. No se documenta uso de RLHF, DPO ni datos adicionales.

## Capacidades

- Clasificacion de texto arabe en cinco clases de dialecto: msa, egypt, gulf, levant y magreb.
- Entrada: un texto. Salida: cinco logits (forma `(1, 5)`).
- No genera texto, no responde preguntas, no sigue instrucciones y no evalua cumplimiento.
- No dispone de cabeza de modelado de lenguaje entrenada ni de ajuste por instrucciones.
- La cabeza de cumplimiento incluida en el wrapper `SACTv3Edge` no fue entrenada; sus salidas no deben usarse.
- Capacidades multilingues: solo arabe.

## Casos de uso

- Enrutamiento de atencion al cliente: clasificar el mensaje entrante de un usuario arabe y dirigirlo al equipo o flujo adecuado segun el dialecto (por ejemplo, egypt frente a gulf), siempre que el texto pertenezca a una de las cinco clases cubiertas.
- Analisis de corpus y redes sociales: etiquetar automaticamente publicaciones arabes para estudios sociolinguisticos o de segmentacion por region, usando la salida de cinco logits como probabilidades relativas.
- Filtrado previo en pipelines de datos: separar contenido en arabe estandar (msa) de contenido dialectal antes de alimentar otros modelos o procesos de normalizacion.
- Moderacion auxiliar: como senal secundaria de contexto dialectal en sistemas de moderacion que ya dispongan de su propio clasificador de contenido; el modelo no juzga cumplimiento.
- Investigacion en dialectologia computacional: reproducir las particiones documentadas (fit/dev/test con hashes SHA-256) y comparar resultados con la linea base publicada.
- Deteccion de deriva en encuestas o formularios: comprobar si las respuestas abiertas en arabe se concentran en un dialecto concreto para ajustar la redaccion o la traduccion del instrumento.

## Benchmarks y rendimiento

| Metrica | dev antes | dev despues | test antes | test despues |
|---|---|---|---|---|
| Accuracy | 0.1683 | 0.7026 | 0.1547 | 0.68 |
| Macro-F1 (5 clases) | 0.1261 | 0.3025 | 0.1075 | 0.2543 |
| Macro-F1 (3 clases: msa/egypt/gulf) | 0.1809 | 0.5041 | 0.1701 | 0.4238 |

El autor senala que magreb y levant son clases raras en ArSarcasm y que el modelo acierta sobre todo msa y egypt; la cifra de tres clases (0.4238 en test) refleja mejor lo aprendido. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Pesos en `model.pt` de 1,659,663,635 bytes (aproximadamente 1.55 GiB en disco); en FP32 los 414,890,033 parametros ocupan unos 1.66 GB de memoria.
- Entrenamiento documentado en una T4 durante 1797.7 segundos (3 epocas, sin AMP).
- Inferencia en CPU verificada en un kernel de Kaggle (`mrexai/mrex-row9-load-proof`) con `device_map="cpu"`.
- Cabe en GPUs de consumo (por ejemplo, RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problemas de memoria, dado el tamano del modelo.
- Opciones de despliegue: carga directa con PyTorch mediante `snapshot_download` y `SACTv3Edge`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no debe usarse para generar texto, responder preguntas ni seguir instrucciones.
- La cabeza de cumplimiento incluida no fue entrenada; sus salidas son sin significado y no deben interpretarse como juicio de cumplimiento.
- Rendimiento bajo en las clases magreb y levant, poco representadas en ArSarcasm; el macro-F1 de cinco clases en test es 0.2543.
- Solo soporta arabe y solo las cinco etiquetas documentadas; textos fuera de esas clases se forzaran a una de ellas.
- Licencia propietaria (EXCLUSIVE MOVIES LTD): el uso comercial fuera del titular requiere autorizacion expresa.
- El repositorio publico omite el stack de seguridad de la plataforma, el codigo de entrenamiento y la ruta de verificacion post-cuantica; el loader informa de que no se realizo dicha verificacion y rechaza artefactos que la requieran.
- El paquete `security/` se publica sin `__init__.py`, por lo que resuelve como namespace package y no incluye el endurecimiento de NLTK de la plataforma.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en textos ambiguos o mixtos.
- El modelo se publico en abierto tras un HTTP 403 al intentar crear el repositorio como privado; la licencia no cambia por ello.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sact-v3-edge-large-dialect-weights
- Repositorio de codigo: https://github.com/ExclusiveMoviesOfficial/mrex-sact-v3-edge
- Kernel de verificacion de carga: https://www.kaggle.com/code/mrexai/mrex-row9-load-proof
