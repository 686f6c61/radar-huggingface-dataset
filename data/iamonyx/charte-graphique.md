# iamonyx/charte-graphique

## Resumen

`iamonyx/charte-graphique` no es un modelo de lenguaje ni una red neuronal: es un repositorio de documentación de marca y de scripts de generación de piezas gráficas para el proyecto Onyx, una "peluche virtual" creada en un taller de Montreal. El repositorio contiene la carta gráfica (paleta, tipografía, formatos, reglas de composición) y una colección de constructores en Python que producen gabarits, logotipos y planchas tipográficas de forma reproducible a partir de dicha carta.

El sistema de identidad visual se denomina "sistema D3" y se caracteriza por fondos blancos dominantes, una paleta de personaje bloqueada (`#FC8B32`, `#C95D1D`, `#812900`, `#FFFFFF`) y un color de acento distinto por serie de contenido. El repositorio se publica en francés y actúa como fuente de verdad visual para otros repositorios del taller, como una puerta de fidelidad que compara imágenes generadas con la carta y unos gabarits 3D que verifican proporciones.

Su relevancia radica en el enfoque de "infraestructura de marca como código": los contrastes se verifican programáticamente (27 combinaciones WCAG calculadas, cero fallos en la entrega) y cada pieza se regenera de forma determinista. No obstante, no contiene pesos, arquitectura ni capacidades de inferencia, por lo que no es evaluable como modelo de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; repositorio de scripts Python y documentación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | francés (`fr`) |
| Licencia | `other` (scripts bajo MIT; carta, logotipo y marcas propiedad del taller, ver `LICENCE.md`) |
| Formato de pesos | no disponible (el repositorio contiene scripts `.py`, documentos `.md` y activos gráficos; tamaño del repo: 0.0 GB) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni pesos. Su "arquitectura" es un conjunto de scripts Python reproductibles organizados en dos directorios principales: `gabarits/`, que genera plantillas de publicación (G1–G5: plancha 3:4, story/reel 9:16, miniatura, post 4:5 y banners), y `typo-logo/`, que produce el logotipo "Onyx®", el icono-cabeza en sus variantes (claro, oscuro, monocromo) y la plancha de espécimen tipográfico.

Los datos de "entrenamiento" no existen; en su lugar hay una carta gráfica normativa (`CHARTE-GRAPHIQUE.md`) que fija paleta, tipografías (Fredoka para display, Nunito para texto, ambas con licencias OFL incluidas en `typo-logo/`), formatos estándar (1080 × 1440 para planchas 3:4), reglas de encuadre del personaje y la regla del fondo blanco único. La innovación técnica destacable es la verificación automatizada de contraste WCAG sobre los gabarits y la reproductibilidad determinista de cada pieza al relanzar los scripts.

## Capacidades

- Generación programática de plantillas gráficas (planchas 3:4, story/reel 9:16, miniaturas, posts 4:5, banners) parametrizadas por el color de serie.
- Generación de logotipo "Onyx®" e icono-cabeza en variantes clara, oscura y monocroma.
- Generación de plancha de espécimen tipográfico.
- Verificación de contraste WCAG sobre combinaciones de color de los gabarits.
- Documentación de decisión tipográfica en `typo-logo/CHOIX.md` (candidatas comparadas, criterios, decisión).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües más allá del francés de su documentación.

## Casos de uso

- Producción de portadas y planchas para redes sociales: los scripts `build_gabarits_series.py` generan plantillas G1–G5 parametrizadas por el color de serie, garantizando coherencia visual sin retoques manuales posteriores.
- Generación de logotipos y variantes de marca: `build_logo.py` produce el logotipo "Onyx®" y el icono-cabeza en versiones clara, oscura y monocroma, útiles para cabeceras, avatares y materiales impresos.
- Auditoría de fidelidad visual: el repositorio sirve como referencia para la "puerta de fidelidad" (`porte-fidelite`), que compara imágenes generadas con los colores de la carta para detectar desviaciones.
- Verificación de proporciones en 3D: los gabarits 3D (`gabarits-porte-3d`) contrastan sus proporciones con las definidas en la carta, permitiendo validar modelos del personaje antes de publicarlos.
- Documentación de marca para colaboradores: `CHARTE-GRAPHIQUE.md` actúa como fuente de verdad para diseñadores y desarrolladores que necesitan aplicar el sistema D3 sin ambigüedad.
- Automatización de espécimen tipográfico: `build_specimen.py` genera planchas de muestra de Fredoka y Nunito para evaluar jerarquías y tamaños antes de fijar plantillas definitivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de calidad es la verificación de contraste: 27 combinaciones WCAG calculadas con 0 fallos en el momento de la entrega.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no hay modelo ni inferencia).
- GPU recomendadas: no aplica; los scripts Python pueden ejecutarse en CPU.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: ejecución local de scripts Python; no se mencionan contenedores, servidores de inferencia ni frameworks como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el repositorio ocupa 0.0 GB y no se reportan tiempos de generación.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no se han identificado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de visión: no puede usarse para tareas de inferencia, generación de texto, código o razonamiento.
- La licencia es `other`: los scripts son MIT, pero la carta, el logotipo y las marcas son propiedad del taller y no pueden reutilizarse para representar otro producto o personaje (ver `LICENCE.md`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción externa.
- La documentación está únicamente en francés, lo que limita su uso fuera de ese idioma.
- El tamaño del repositorio es 0.0 GB, lo que sugiere que los activos gráficos pueden no estar incluidos o son mínimos; conviene verificar el contenido real antes de depender de él.
- No se dispone de información sobre mantenimiento activo más allá de las fechas de creación (2026-11-23) y actualización (2026-11-27).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamonyx/charte-graphique
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
