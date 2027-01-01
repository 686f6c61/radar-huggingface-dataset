# JuicyKaraageNo1/kenbunshoku-onepiece

## Resumen

Kenbunshoku One Piece (release B2.8) es un conjunto de dos modelos ONNX de visión por computador orientados al reconocimiento de cartas del juego de cartas coleccionables One Piece en fotogramas de vídeo de partidas (YouTube, Twitch). El proyecto lo mantiene el usuario JuicyKaraageNo1 (vinculado al repositorio `ryangswe/kenbunshoku`) y es una herramienta no oficial, sin afiliación con Bandai ni con los editores del juego.

El sistema se divide en un detector YOLOX-Nano (3,7 MB, fp32, dos clases: cara y dorso de carta) que localiza las cartas en la imagen, y un reconocedor MobileNetV3-Small con una proyección que convierte cada recorte de cara en un vector de 128 valores (4,0 MB, fp32). La identificación final se resuelve por búsqueda de vecino más cercano contra un banco de 5.880 vectores (`bank.json`), uno por cada una de las 5.880 cartas con arte del catálogo de 5.893 entradas.

Su relevancia es práctica: ambos modelos suman menos de 8 MB en fp32 y están pensados para ejecutarse en el navegador mediante el runtime TypeScript `cardvision-browser`, lo que permite mostrar el arte oficial de una carta al pasar el puntero sobre ella en un vídeo sin enviar fotogramas a un servidor. La release B2.8 (28 de diciembre de 2026) añade 6 impresiones de EB-06 y acumula 391 impresiones nuevas desde la release B2 evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLOX-Nano (CNN, 2 clases) + reconocedor MobileNetV3-Small con proyección a vector de 128 dimensiones; búsqueda por similitud sobre banco de embeddings |
| Parametros totales | no disponible (tamaños en disco: detector 3,7 MB, reconocedor 4,0 MB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | fp32 (única precisión publicada; no se ofrecen variantes cuantizadas) |
| Idiomas soportados | no disponible (sin capacidades de texto; el catálogo incluye algunas impresiones solo en japonés, lo que no implica soporte de cartas japonesas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`detector.onnx`, `recognizer.onnx`) + JSON (`bank.json`, `bank.identity-groups.json`, `catalog.json`, `accept.json`, `release.json`) |

## Arquitectura y entrenamiento

El detector es un YOLOX-Nano de dos clases (cara de carta y dorso) que devuelve caja, puntuación y clase. El reconocedor toma el recorte de la cara y produce un embedding de 128 valores mediante características de MobileNetV3-Small seguidas de una proyección. La identificación se realiza comparando ese vector con el banco de 5.880 vectores de carta, aplicando una regla de aceptación fija: tau 0,62, delta 0,05 y reintento por rotación activado (`accept.json`). Existe además una etapa geométrica opcional, cuyo índice se reconstruye en cada release.

El entrenamiento se realizó con el toolkit open source `cardvision` (`ryangswe/riftsight-vision`, paquete de Python en PyPI y runtime TypeScript `cardvision-browser`). Las etiquetas viven en el dataset compañero `ryangdev/kenbunshoku-onepiece-labels`. Las comprobaciones descritas en la model card usan 23 fotogramas etiquetados y 400 escenas generadas como datos de desarrollo, sin fotogramas de test reservado. Las 391 impresiones añadidas desde B2 se incorporaron en pasos (B2.2 a B2.8) con vectores calculados por el mismo reconocedor a partir de la imagen de cada impresión; en B2.8 se añadieron 6 cartas de EB-06 recortadas de las imágenes publicadas por la cuenta oficial en inglés de Bandai en X. Cada paso se validó bajo una regla congelada previamente con huella sha256 documentada.

## Capacidades

- Detección de cartas en fotogramas de vídeo con caja delimitadora, puntuación y clase (cara o dorso).
- Reconocimiento de identidad de carta mediante embeddings de 128 dimensiones y búsqueda de vecino más cercano sobre 5.880 vectores.
- Agrupación por identidad: 3.063 identidades que unifican una carta con sus otras impresiones; todas las variantes DON!! se consideran una sola identidad.
- Reintento por rotación para cartas mostradas con orientación girada.
- Etapa geométrica opcional que mejora el reconocimiento (en las comprobaciones de B2.8, del 59,4 % al 73,7 % de nombres correctos).
- Catálogo estructurado con identificadores, nombres, tipos y facetas de 5.893 cartas.
- Ejecución en navegador mediante ONNX y runtime TypeScript (`cardvision-browser`), sin envío de imágenes a servidor.
- No genera imágenes ni incluye arte de cartas; solo lee e identifica.
- No dispone de capacidades de texto, tool calling, agentes ni multilingües.

## Casos de uso

- Extensión de navegador para vídeos de partidas: la extensión Kenbunshoku muestra el arte oficial de una carta al pasar el puntero sobre ella en YouTube o Twitch, usando los dos modelos ONNX en local.
- Herramienta de streaming para creadores: detección automática de las cartas visibles en pantalla durante una partida para generar superposiciones o listados de cartas jugadas.
- Segmentación y análisis de grabaciones: extracción de las cartas presentes en cada fotograma para construir timelines de partidas y estadísticas de uso de cartas.
- Indexación de contenido de torneos: reconocimiento de cartas en vídeos largos y etiquetado automático de momentos por carta o por identidad.
- Catalogación de colecciones mediante fotogramas de vídeo: el banco de 5.880 embeddings permite identificar impresiones y resolver su identidad (3.063 identidades) sin subir las imágenes.
- Integración en pipelines de análisis de meta: combinando `catalog.json` (tipos y facetas) con las cartas reconocidas para extraer estadísticas de composición de mazos en vídeos.
- Aplicaciones de escritorio o web con `cardvision`: uso del paquete Python o del runtime TypeScript para construir visores de cartas y herramientas de asistencia en partidas.

## Benchmarks y rendimiento

Resultados medidos en la release B2 (no remedidos en B2.8) y en las comprobaciones de desarrollo de B2.8, según la model card:

| Prueba | Métrica | Resultado |
|---|---|---|
| B2, set reservado | no disponible en el extracto | no disponible |
| B2.8 vs B2.7, fotogramas etiquetados (408 eventos hover) | hovers cambiados | 0 |
| B2.8 vs B2.7, escenas generadas (4.064 eventos) | hovers cambiados | 0 |
| B2.8, 200 escenas generadas con las 6 impresiones nuevas (1.865 caras legibles), sin etapa geométrica | nombre correcto | 59,4 % (referencia 58,8 %) |
| B2.8, mismas escenas, con etapa geométrica | nombre correcto | 73,7 % (referencia 73,0 %) |
| B2.8, mismas escenas, sin etapa geométrica | nombre incorrecto sobre mostradas | 4,0 % (referencia 5,2 %) |
| B2.8, mismas escenas, con etapa geométrica | nombre incorrecto sobre mostradas | 3,5 % (referencia 5,0 %) |
| B2.8 frente al banco previo a añadir las impresiones | caras con nombre incorrecto | de 171 a 44 (sin etapa) y de 260 a 45 (con etapa) |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks; no aplican a este tipo de modelo. Las cifras de B2.8 son comprobaciones de desarrollo sobre escenas generadas, no un test reservado.

## Requisitos de hardware

- VRAM estimada: los pesos suman aproximadamente 7,7 MB en fp32 (3,7 MB detector + 4,0 MB reconocedor); el grueso de la memoria la consume el banco de 5.880 vectores de 128 valores y las imágenes del fotograma.
- Caben en cualquier GPU de consumo y también en CPU; el diseño apunta a ejecución en navegador con ONNX.
- GPU recomendadas: no aplica; no requiere A100, H100 ni RTX 4090. Cualquier GPU o CPU moderna es suficiente.
- Opciones de despliegue: runtime ONNX en navegador mediante `cardvision-browser` (TypeScript), paquete Python `cardvision` en PyPI, o cualquier runtime ONNX (ONNX Runtime, etc.).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de detección y reconocimiento de cartas de One Piece (u otros juegos de cartas) con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un proyecto no oficial, sin afiliación ni respaldo de Bandai ni de los editores; los nombres y el arte de las cartas pertenecen a sus propietarios.
- El modelo no genera imágenes y no incluye arte de cartas; solo devuelve identificadores y vectores.
- Existe riesgo de confusión entre cartas: la regla de aceptación (tau 0,62, delta 0,05) puede aceptar o rechazar identificaciones erróneas, y añadir o reagrupar cartas puede cambiar candidatos y segundas opciones de otras cartas aunque los pesos sean idénticos.
- Las comprobaciones de B2.8 se hicieron sobre datos de desarrollo (23 fotogramas etiquetados, 400 escenas generadas), no sobre un test reservado, y no garantizan la precisión de la extensión en las cartas añadidas.
- Las 6 cartas de EB-06 de B2.8 se recortaron de imágenes publicadas en X y se sustituirán cuando Bandai publique el set completo; los nombres y facetas se leyeron de esas imágenes.
- El catálogo incluye algunas impresiones solo en japonés, lo que no debe interpretarse como soporte de cartas japonesas.
- 13 entradas del catálogo no tienen arte y no están en el banco, por lo que no pueden reconocerse.
- La licencia Apache-2.0 cubre los pesos; el uso de nombres y arte de cartas de terceros queda fuera de esa licencia.
- No hay resultados publicados de B2 en el extracto más allá de las referencias; las métricas de B2.8 son solo de desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuicyKaraageNo1/kenbunshoku-onepiece
- Extensión Kenbunshoku: https://github.com/ryangswe/kenbunshoku
- Toolkit de entrenamiento: https://github.com/ryangswe/riftsight-vision
- Dataset de etiquetas: https://huggingface.co/datasets/ryangdev/kenbunshoku-onepiece-labels
