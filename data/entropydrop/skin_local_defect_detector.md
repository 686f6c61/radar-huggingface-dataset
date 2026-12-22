# EntropyDrop/skin_local_defect_detector

## Resumen

Skin Local Defect Detector (SLD) es un detector de defectos locales para skins de Minecraft de formato Classic (PNG de 64 × 64). Lo desarrolla EntropyDrop y se distribuye en Hugging Face bajo licencia AGPL-3.0. El modelo recibe directamente el mapa UV de la skin, sin necesidad de renders, fotos de referencia ni clasificadores semanticos externos, y devuelve una lista priorizada de celdas de la capa externa (overlay) que merecen revision humana, indicando coordenadas UV, parte del cuerpo, cara y accion sugerida (anadir o eliminar pixel).

La relevancia practica del modelo es acotada pero concreta: automatiza la revision de skins en flujos de moderacion o control de calidad de contenido, donde revisar manualmente cientos de celdas de un mapa UV es lento. No es un modelo de lenguaje ni un modelo generativo: es un detector especializado con arquitectura de red neuronal sobre grafo UV, entrenado con perturbaciones sinteticas y pares de reparacion antes/despues. El repositorio no incluye los datos de entrenamiento ni los pesos del profesor semantico, solo codigo, documentacion y dos conjuntos de pesos en safetensors.

El modelo se distribuye con dos variantes de pesos: SLD-1D (por defecto, orientada a revision de cuerpo completo, especialmente cabeza) y SLD-1B (opcional, enfocada a puños de manga). El rendimiento es modesto y los propios autores advierten que las puntuaciones no estan calibradas y que una skin sin defectos tambien recibe una lista priorizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sobre grafo UV (3.264 posiciones UV validas emparejadas en 1.632 nodos de capa interna/externa); detalles de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija: PNG 64 × 64) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | zh, en (documentacion y etiquetas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (3 ficheros por variante: `weights/` y `weights_aux/`) |

## Arquitectura y entrenamiento

El modelo opera sobre el mapa UV de una skin Classic de Minecraft: 3.264 posiciones UV validas se emparejan en 1.632 nodos que representan la relacion entre capa interna y capa externa. La propagacion de informacion se realiza a lo largo de las aristas compartidas de la superficie cubica, combinando diferencias de color locales, oclusion, contexto de la misma parte del cuerpo y correspondencia especular. La simetria izquierda-derecha se trata como una pista blanda, no como una restriccion dura.

El entrenamiento combina perturbaciones sinteticas con pares de reparacion antes/despues anotados manualmente. La model card describe una progresion de variantes (A: estructura y color; B: supervision semantica auxiliar; C: entrada semantica externa con validacion cruzada; D: supervision semantica auxiliar con ranking por pares antes/despues de reparacion). La variante D es la mejor evaluada en el conjunto de regresion historico. Los datos de entrenamiento, las anotaciones humanas, los pesos del profesor semantico y los informes por caso no se incluyen en el repositorio. El detalle completo de entrenamiento esta en `TRAINING.md`.

## Capacidades

- Deteccion y priorizacion de celdas de la capa externa que merecen revision humana en skins Classic 64 × 64.
- Clasificacion de la accion sugerida por celda: `add_outer` (anadir pixel en capa externa transparente) y `remove_outer` (eliminar pixel en capa externa existente).
- Canales experimentales `recolor_inner` y `recolor_outer` que indican posiciones donde podria proceder un cambio de color (no predicen el color).
- Salida estructurada con coordenadas UV, parte del cuerpo, cara, coordenadas dentro de la cara y puntuacion por celda.
- Filtrado por parte del cuerpo (`--part arms`, `--part torso`, etc.) y numero de candidatos (`--top N`).
- Generacion de informe HTML interactivo con visor rotatorio del personaje y comparacion con el mapa UV.
- Inferencia completamente offline en CPU por defecto; tambien admite ejecucion en GPU via parametro `device`.
- Exportacion de `review.json` (candidatos priorizados) y `scores.npz` (matriz 64 × 64 × 4 con puntuaciones, mascara de elegibilidad y nombres de canales).
- Reutilizacion del modelo cargado en un mismo proceso Python mediante la clase `Reviewer`.

## Casos de uso

- Moderacion de contenido en plataformas de skins: el detector prioriza las celdas sospechosas de la capa externa para que un revisor humano confirme, reduciendo el tiempo de inspeccion manual de mapas UV de 64 × 64.
- Control de calidad en pipelines de generacion de skins: tras un generador automatico de skins, el detector senala celdas de overlay que probablemente sean artefactos (pixeles huerfanos, huecos, manchas) antes de publicar.
- Revision de skins personalizadas en servidores de Minecraft: los administradores pueden pasar las skins subidas por el comando `python -m localdefect skin.png --top 5 --html --out runs/review` y revisar el informe HTML.
- Herramienta de edicion asistida: integracion en un editor de skins que muestre al usuario los candidatos ordenados y las acciones sugeridas (`add_outer` / `remove_outer`) para aceptar o descartar.
- Auditoria retroactiva de catalogos: procesar en lote un conjunto de skins historicas para localizar las que tienen mas probabilidad de contener defectos en la capa externa y priorizar su revision.
- Investigacion sobre deteccion de defectos en pixel art: el modelo sirve como referencia reproducible (codigo, pesos y tests incluidos) para experimentar con deteccion de anomalias sobre mapas UV y arte pixelado.
- Filtrado por region anatomica: usar `--part arms` con la variante SLD-1B para revisiones centradas en puños de manga, o `--part torso` con SLD-1D para revisiones del torso.

## Benchmarks y rendimiento

Los datos proceden del conjunto de regresion historico de 46 skins, 40 de ellas con modificaciones manuales en la capa externa. Se evaluan las 5 primeras celdas propuestas por skin, exigiendo coincidencia simultanea de coordenadas UV y direccion de la accion (anadir o eliminar). Las metricas se calculan con peso igual por skin sobre las 40 skins modificadas.

| Metodo | Top-5 aciertos | Precision | Cobertura media | Al menos un acierto |
|---|---:|---:|---:|---:|
| Regla de vecindad | 44 / 200 | 22,0 % | 14,2 % | 24 / 40 |
| Solo preentrenamiento sintetico | 37 / 200 | 18,5 % | 16,2 % | 22 / 40 |
| A · Estructura y color | 51 / 200 | 25,5 % | 19,3 % | 25 / 40 |
| B · Supervision semantica auxiliar | 62 / 200 | 31,0 % | 21,3 % | 28 / 40 |
| C · Entrada semantica externa con validacion cruzada | 63 / 200 | 31,5 % | 25,0 % | 29 / 40 |
| D · Supervision semantica y ranking por pares antes/despues | 73 / 200 | 36,5 % | 28,6 % | 36 / 40 |

La variante D alcanza al menos un acierto en 36 de las 40 skins modificadas (90 %). Sobre el total de 441 celdas modificadas de esas 40 skins, la cobertura agregada es del 16,6 %. La cobertura media se calcula primero por skin y luego se promedia entre personajes para reducir el peso de modificaciones extensas en una sola skin.

En una comprobacion de desarrollo con validacion cruzada de cinco pliegues sobre 18 muestras recientes (16 con modificacion de la capa externa), B obtuvo 37 / 80 aciertos en top-5 y D obtuvo 27 / 80. Este conjunto solapa con 4 skins del conjunto de regresion. Los autores indican que la muestra es pequena y no confirma que B sea mejor para todos los estilos nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el modelo se ejecuta por defecto en CPU y el tamano del repositorio es de 0,0 GB (pesos ligeros).
- GPU recomendadas: no disponibles; no se documenta ningun requisito especifico de GPU. El parametro `device` de la clase `Reviewer` permite seleccionar CPU o GPU.
- Cabe en GPU de consumo: si, previsiblemente, dado el tamano reducido del repositorio, aunque no se documenta una estimacion concreta.
- Opciones de despliegue: paquete Python propio (`python -m localdefect`), con dependencias en `requirements.txt`; soporte de ejecucion en un mismo proceso mediante `Reviewer("weights", device="cpu")`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplica, al no ser un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han documentado modelos comparables en la informacion disponible. La model card compara variantes internas del propio detector (regla de vecindad, preentrenamiento sintetico y variantes A, B, C y D) en la seccion de benchmarks, pero no con modelos externos.

## Limitaciones y advertencias

- Las puntuaciones no estan calibradas: una skin sin defectos tambien recibe una lista priorizada de candidatos.
- Los resultados deben usarse para ahorrar tiempo de revision humana; los autores desaconsejan explicitamente eliminar celdas automaticamente, rechazar skins o interpretar la puntuacion como una medida de calidad global de la skin.
- Las modificaciones manuales pueden incluir decisiones estilisticas, y posiciones no modificadas pueden contener defectos reales; el detector no distingue entre defecto y eleccion de estilo.
- El conjunto de regresion historico se uso durante el analisis y el diseno de la variante D se apoyo en resultados de una ronda anterior, por lo que las metricas no sustituyen una prueba ciega con personajes nuevos.
- Con un umbral alto fijado tras la validacion, la variante D siguio marcando 10 de las 46 imagenes reparadas.
- La muestra de validacion cruzada reciente es pequena (18 skins) y solapa parcialmente con el conjunto de regresion.
- Solo admite geometria Classic de 64 × 64 con transparencia binaria en la capa externa; la capa interna debe ser opaca. No se deben usar skins Slim, skins antiguas de 64 × 32 ni skins con capa externa semitransparente.
- La comprobacion geometrica detecta algunos errores de formato, pero no identifica de forma fiable todos los tipos de modelo mal etiquetados.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo y las obras derivadas distribuidas o expuestas en red; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- El informe HTML incrusta la skin original; la model card recomienda guardarlo solo en local.
- El repositorio no incluye datos de entrenamiento, anotaciones humanas, pesos del profesor semantico ni informes por caso, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EntropyDrop/skin_local_defect_detector
- Documentacion de entrenamiento (referenciada en la model card): `TRAINING.md` dentro del repositorio
- Pruebas del repositorio: `python -m unittest discover -s tests -v`
