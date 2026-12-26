# iamonyx/charte-graphique

## Resumen

`iamonyx/charte-graphique` no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que contiene la carta gráfica (sistema de identidad visual) del atelier Onyx, creador del personaje de videojuego del mismo nombre modelado en Blender y animado en Unreal Engine 5. El repositorio aloja el documento normativo de la identidad visual junto con una serie de scripts Python reproducibles que generan las piezas gráficas (gabarits, logotipo, espécimen tipográfico) de forma determinista.

El sistema se denomina "sistema D3" y se basa en fondos blancos dominantes, una paleta del personaje bloqueada y una tipografía definida. Su propósito es garantizar que todas las piezas derivadas de la marca sean conformes desde el origen, en lugar de requerir correcciones posteriores.

Es relevante como ejemplo de gobernanza de identidad visual versionada en un repo de Hugging Face: la carta gráfica actúa como fuente de verdad que consumen otros repositorios del atelier (el control de fidelidad de imágenes, los gabarits 3D y los sitios y redes sociales). El repositorio no contiene pesos de modelo, datos de entrenamiento ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; repositorio de documentacion y scripts Python) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr (frances) |
| Licencia | other (scripts bajo MIT; carta grafica, logotipo y marcas documentados como propiedad del atelier) |
| Formato de pesos | no disponible (no hay pesos; el repo contiene Markdown y scripts Python) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no existe red neuronal ni proceso de entrenamiento. La estructura del repositorio se organiza en dos capas. La primera es la carta gráfica en `CHARTE-GRAPHIQUE.md`, que fija la paleta del personaje (`#FC8B32`, `#C95D1D`, `#812900`, `#FFFFFF`), la regla de contraste asociada (el texto naranja claro sobre fondo claro no supera los requisitos, por lo que se emplea `#812900`), la tipografía (Fredoka para titulares y Nunito para texto, con licencias OFL incluidas en `typo-logo/`), los colores de serie en calidad de acento (azul `#1B6AC9`, verde `#2E7D32`, rojo `#C62F24`, amarillo `#FFC53D`, coral `#EF6351`), los formatos estándar (planchas 3:4 de 1080 × 1440, con reglas de encuadre de busto y cuerpo entero, y sin hashtags) y la regla de fondo único blanco.

La segunda capa son los constructores, scripts Python reproducibles que regeneran las piezas. `gabarits/build_gabarits_series.py` produce los gabarits G1–G5 de publicaciones (plancha 3:4, story/reel 9:16, miniatura, post 4:5 y banners) parametrizados por la única variable de color de serie. `gabarits/build_gabarit.py` genera el gabarit de planchas 3:4 y 4:5 con zonas, márgenes y rejilla de comparación. `typo-logo/build_logo.py` construye el logotipo "Onyx®" y la icono-cabeza en sus variantes clara, oscura y monocromas, y `typo-logo/build_specimen.py` genera la plancha de espécimen tipográfico. El documento `typo-logo/CHOIX.md` registra la decisión tipográfica.

## Capacidades

- Generación determinista de piezas gráficas: los constructores son scripts Python reproducibles que devuelven siempre la misma pieza al volver a ejecutarse.
- Definición de un sistema cromático cerrado con paleta del personaje y colores de acento por serie de contenido.
- Verificación de contrastes WCAG: el autor declara 27 combinaciones calculadas con 0 fallos en el momento de la entrega.
- Marco tipográfico con dos familias (Fredoka y Nunito) y licencias OFL incluidas en el repositorio.
- Normalización de formatos: planchas 3:4 de 1080 × 1440 como estándar, más story/reel 9:16, miniatura, post 4:5 y banners.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo: no es un modelo de IA.

## Casos de uso

- Generación de planchas de publicación conformes: ejecutar `gabarits/build_gabarits_series.py` con el color de la serie correspondiente produce el gabarit 3:4 de 1080 × 1440 listo para reutilizar, evitando correcciones manuales posteriores.
- Producción de banners y formatos por plataforma: el mismo constructor parametrizado por color de serie cubre story/reel 9:16, miniatura y post 4:5, útil para mantener coherencia entre redes sociales.
- Creación de logotipo y marca: `typo-logo/build_logo.py` genera el logotipo "Onyx®" y la icono-cabeza en versiones clara, oscura y monocromas, adecuado para todas las plataformas públicas del atelier.
- Documentación tipográfica: `typo-logo/build_specimen.py` y `typo-logo/CHOIX.md` sirven como referencia auditable de la decisión tipográfica y de la comparativa de candidatas evaluadas.
- Control de fidelidad visual: el repositorio `porte-fidelite` contrasta las imágenes producidas con los colores de la carta, y `gabarits-porte-3d` lo hace con sus proporciones; la carta funciona como fuente de verdad para ambas comprobaciones automáticas.
- Aplicación web y redes sociales: los sitios del atelier y las cuentas de redes adoptan el sistema blanco descrito, por lo que cualquier cambio de la carta se propaga de forma versionada al resto del ecosistema.
- Verificación de accesibilidad de color: las reglas de contraste (uso de `#812900` cuando el naranja claro no supera el umbral WCAG sobre fondo claro) sirven para auditar combinaciones de texto y fondo antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo relacionado con calidad es la declaración del autor de 27 combinaciones de contraste WCAG calculadas con 0 fallos en el momento de la entrega.

## Requisitos de hardware

- El repositorio tiene un tamaño declarado de 0.0 GB en Hugging Face y no contiene pesos ni tensores; no requiere GPU para su descarga.
- Ejecutar los scripts de generación gráfica (Python) no necesita CUDA; la carga es de CPU y depende de las librerías de imagen que usen los scripts, no especificadas en la información disponible.
- GPU recomendadas: no aplica; cualquier máquina capaz de renderizar las piezas rasterizadas puede ejecutar los constructores.
- Opciones de despliegue: no aplica como modelo de inferencia. El uso previsto es la ejecución directa de los scripts Python del repositorio y el consumo de `CHARTE-GRAPHIQUE.md` como referencia por parte de otros repositorios del atelier.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se han encontrado modelos comparables en la información proporcionada. El repositorio no es un modelo de IA, y no hay datos de otros proyectos similares de carta gráfica versionada para establecer una comparación técnica rigurosa.

## Limitaciones y advertencias

- Licencia de uso restringida: los scripts son MIT, pero la carta gráfica, el logotipo y las marcas quedan documentados como propiedad del atelier y no pueden reutilizarse para representar otro producto o personaje (ver `LICENCE.md`).
- No es un modelo de IA: no ofrece inferencia, generación de texto, código ni otras capacidades de un LLM; no debe catalogarse como tal.
- Idioma: la documentación del repositorio está en francés, y el campo `language` declara únicamente `fr`.
- Confusión de catálogo: su presencia en Hugging Face con 0 descargas y 0 likes indica que puede aparecer en listados de modelos sin serlo; conviene verificar el contenido antes de incluirlo en pipelines de modelos.
- Las capacidades declaradas de verificación de contraste (27 combinaciones y 0 fallos) proceden de la propia model card y no están acompañadas de informes externos ni de resultados reproducibles publicados en el repositorio.
- Los scripts dependen de librerías no especificadas; no se documenta la versión de Python ni las dependencias necesarias para reproducir la generación, lo que puede afectar la reproducibilidad en entornos distintos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamonyx/charte-graphique
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demostraciones adicionales.
