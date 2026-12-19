# Mexes/booru-scene-model-v2

## Resumen

Booru Scene Model v2 es un transformador pequeno (6,4 millones de parametros) desarrollado por Mexes que genera la parte de "escena" de un prompt de etiquetas al estilo Danbooru: ropa, objetos, lugar, iluminacion, pose, expresion y encuadre. Recibe como condiciones una calificacion de contenido, etiquetas de personas, rasgos corporales, personaje y serie, y va emitiendo etiquetas de una o dos en una hasta completar la escena.

El modelo esta disenado para ejecutarse en el navegador mediante onnxruntime-web en un web worker: el archivo int8 de 6,7 MB es el que carga el interruptor "Invented scenes" del modo Pack de la aplicacion booru-prompt-gallery. No describe rasgos identificativos de personajes (pelo, ojos), que se anaden desde un pack de personajes aparte, lo que reduce el vocabulario y el tamano del modelo.

Su relevancia radica en ser un ejemplo de modelo generativo de etiquetas muy compacto, con vocabulario cerrado de 4.421 etiquetas, condiciones estructuradas y muestreo determinista por semilla, pensado para prompt engineering de text-to-image en local y sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm de 6 capas, ancho 256, 4 cabezas de atencion, FFN de 1.024 |
| Parametros totales | 6,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo lee la secuencia como un conjunto sin embeddings posicionales) |
| Tipos de cuantizacion | int8 (con una escala por fila en la tabla de etiquetas) y float32 de referencia |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (opset 20), ejecutable en onnxruntime (CPU) y onnxruntime-web (WASM) |

## Arquitectura y entrenamiento

El modelo es un transformer pre-norm de seis capas con anchura 256, cuatro cabezas de atencion y una capa feed-forward de 1.024. Cada pasada construye una secuencia de ids de token compuesta por un token `SUMMARY`, los tokens de condicion y las etiquetas ya elegidas. No emplea embeddings posicionales, de modo que el modelo lee la secuencia como un conjunto y el orden de las etiquetas no influye. La ultima capa solo calcula la posicion `SUMMARY`; su salida pasa por una layer norm final y se multiplica por la tabla de embeddings de etiquetas (pesos atados) mas un sesgo, produciendo un logit por etiqueta (4.421) y uno para END (id 4421).

Las condiciones incluyen calificacion de contenido (4 valores: general, sensitive, questionable, explicit), nivel de detalle (4 niveles derivados de cuartiles del numero de etiquetas descriptivas por publicacion), etiquetas de personas (19), rasgos corporales (futanari, furry, tail, animal_ears, horns, wings), 6.964 personajes y 1.206 series. Los tokens de personaje y serie usan vectores de 64 dimensiones proyectados al ancho del modelo, lo que evita que 8.000 tokens extra anadan aproximadamente un cuarto del tamano. El muestreo no forma parte del archivo ONNX: `generate_scene.py` y `lib/scene-model/sampler.ts` implementan las mismas reglas (exclusion de etiquetas implicadas y colores alternativos de una prenda, penalizacion `alpha × ln(frequency)` con alpha por defecto 0,1, y normalizacion de puntuaciones). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de etiquetas de escena para prompts de text-to-image al estilo Danbooru: ropa y accesorios, objetos sostenidos, lugar, iluminacion, fondo, accion, postura, expresion y encuadre.
- Generacion condicionada por calificacion de contenido, nivel de detalle, etiquetas de personas, rasgos corporales, personaje y serie.
- Soporte de etiquetas fijas (`--fixed`) que la escena debe contener, con reordenacion de etiquetas implicadas al final.
- Muestreo determinista por semilla: misma semilla y mismas condiciones producen la misma escena.
- Exposicion de logits por etiqueta (4.422 salidas) para integrar el muestreo en aplicaciones propias.
- Ejecucion en navegador mediante onnxruntime-web (WASM) y en CPU con onnxruntime.
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision, audio ni capacidades multilingues (solo en).

## Casos de uso

- Generacion de prompts en el navegador: el modelo se carga con onnxruntime-web en un web worker y produce escenas de etiquetas sin servidor, lo que permite integrarlo en aplicaciones de cliente como booru-prompt-gallery.
- Prompt engineering para text-to-image: dado un personaje y una serie, el modelo completa la escena con ropa, objetos y encuadre coherentes, reduciendo el trabajo manual de componer etiquetas.
- Generacion de variantes controladas: fijando etiquetas como `kimono` y variando la semilla se obtienen escenas distintas que respetan la condicion, util para explorar disenos.
- Filtrado por calificacion de contenido: la condicion de rating (g, s, q, e) permite generar escenas adecuadas a un publico o a una politica de contenido concreta.
- Creacion de datasets sinteticos de etiquetas: el modelo puede generar combinaciones de etiquetas de escena para entrenar o aumentar datos de prompt engineering.
- Prototipado de herramientas de edicion de prompts: al exponer logits por etiqueta, un desarrollador puede implementar su propio muestreo o interfaz de seleccion sobre las mismas condiciones.
- Demostraciones educativas de transformers pequenos: con 6,4 M de parametros y 6,7 MB en int8, sirve para ilustrar inferencia ONNX en navegador y modelos de vocabulario cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el archivo int8 ocupa 6,7 MB y el float32 de referencia 30,3 MB, mas el vocabulario de 316 KB.
- GPU recomendadas: no requiere GPU; funciona en CPU con onnxruntime y en navegador con onnxruntime-web (WASM).
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: onnxruntime (CPU), onnxruntime-web (WASM en navegador), y el script Python `generate_scene.py` con numpy y huggingface_hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion de etiquetas de escena Danbooru con este tamano y formato ONNX.

## Limitaciones y advertencias

- Vocabulario cerrado de 4.421 etiquetas: no puede generar etiquetas fuera de ese conjunto ni texto libre.
- Excluye deliberadamente rasgos identificativos de personajes (pelo, ojos), que deben anadirse desde un pack de personajes externo.
- Solo soporta ingles en las etiquetas; no hay capacidades multilingues.
- El muestreo no esta incluido en el archivo ONNX: hay que implementar las reglas del sampler en la aplicacion para obtener resultados equivalentes.
- La etiqueta `not-for-all-audiences` y la condicion de rating explicit indican que el modelo puede generar contenido para adultos; debe filtrarse segun el caso de uso.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones de atribucion en produccion.
- Riesgo de alucinacion en el sentido de combinaciones de etiquetas incoherentes entre si; el sampler aplica exclusiones de implicaciones y colores, pero no garantiza coherencia semantica completa.
- No se dispone de datos de entrenamiento, evaluacion ni benchmarks publicados, por lo que el rendimiento en produccion no esta cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/Mexes/booru-scene-model-v2
- Repositorio booru-prompt-gallery: https://github.com/Mexes-GM/booru-prompt-gallery
- Sampler en TypeScript: https://github.com/Mexes-GM/booru-prompt-gallery/blob/main/lib/scene-model/sampler.ts
- Dataset relacionado (booru-tags-to-natural-language): https://huggingface.co/datasets/Mexes/booru-tags-to-natural-language
- Articulo en Civitai sobre el dataset: https://civitai.com/articles/37490/booru-tags-to-natural-language-open-source-dataset
