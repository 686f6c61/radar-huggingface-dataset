# darshanvss/cubecheck

## Resumen

CubeCheck es una familia de modelos de visión por computador desarrollada por darshanvss que resuelve una tarea muy concreta del mundo del speedcubing: verificar automáticamente que un cubo de Rubik (de 2×2 a 7×7) ha sido correctamente mezclado antes de iniciar un intento oficial de la WCA. El sistema se compone de varias redes pequeñas que trabajan en cadena: una red localizadora de esquinas, una refinadora de esquinas y un lector de pegatinas, todas ellas dimensionadas para ejecutarse en el navegador mediante ONNX Runtime.

El modelo no es un LLM ni un modelo generativo, sino un pipeline de detección de keypoints e clasificación de imágenes. La versión v0.3.0 añade soporte experimental para skewb, pyraminx y FTO (face-turning octahedron). El repositorio ocupa 0,2 GB y las redes individuales son muy ligeras: el lector de pegatinas tiene 0,72 M de parámetros (2,9 MB) y las redes de esquinas 2,5 M de parámetros cada una (10 MB).

La relevancia de este modelo radica en su enfoque de despliegue en el navegador con modelos de menos de 10 MB y en la validación rigurosa de scrambles con tasas de acierto superiores al 96% en renders sintéticos para tamaños de 2×2 a 6×6, aunque con degradación notable en 7×7 (90,3%) y sin resultados publicados sobre fotografías reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres redes: finder (U-Net pequeña), refiner (U-Net pequeña) y reader (CNN pequeña + position network + 2 capas transformer) |
| Parametros totales | Finder: 2,5 M; refiner: 2,5 M; reader: 0,72 M (por tamaño de cubo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos PyTorch (.pt) y ONNX sin cuantizar |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, weights_only=True) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El pipeline se divide en dos etapas. La primera, de localización, usa dos U-Net pequeñas (finder y refiner) de 2,5 M de parámetros cada una que operan sobre frames de 256×256: el finder detecta si hay un cubo y aproxima las 7 esquinas visibles, y el refiner las precisa sobre un recorte ampliado. La segunda etapa, el lector de pegatinas (reader), recibe las tres caras visibles enderezadas a 24 px por pegatina y clasifica cada una de las 3N² pegatinas en una de 6 colores o como "cubierta". El reader combina una CNN pequeña, una position network y dos capas transformer, con 0,72 M de parámetros.

El entrenamiento es exclusivamente sintético: aproximadamente 127.000 renders 3D de 1280×720 de cubos de 2×2 a 7×7 en habitaciones aleatorias, sostenidos en mano y sobre mesas, con etiquetas exactas para las 7 esquinas y cada pegatina. Se incluyen scrambles de todas las longitudes, vistas de tres caras, de dos caras y una franja, y efectos de cámara aleatorios severos. La versión c7 del detector de esquinas se entrenó con dedos pintados sobre esquinas y bordes completos, y con vistas de dos caras. Para skewb, pyraminx y FTO, cada puzzle tiene sus tres redes propias inicializadas desde los pesos del cubo.

## Capacidades

- Detección de presencia de cubo y localización aproximada de las 7 esquinas visibles en un frame de 256×256.
- Refinamiento preciso de la posición de las esquinas visibles.
- Lectura y clasificación de pegatinas de las tres caras visibles de un cubo de N×N (N de 2 a 7) en uno de 6 colores o como cubierta.
- Verificación de scramble: compara el estado leído con el scramble esperado y emite "correcto" o "re-check".
- Detección de un movimiento deslizado (un giro mal ejecutado) con tasas superiores al 90% en la mayoría de tamaños.
- Soporte experimental de skewb (6 colores), pyraminx (4 colores) y FTO (8 colores).
- Ejecución en navegador mediante ONNX Runtime (WebGPU), con exportación del averaging de pegatinas como producto matricial para evitar un fallo del backend WebGPU con einsum.
- No soporta tool calling, agentes, texto, visión general ni audio.

## Casos de uso

- Verificación de scrambles en competiciones WCA: el sistema se integra en check.cubing.in para que un juez o el propio competidor confirme con una sola imagen que el cubo está correctamente mezclado antes de empezar el intento, reduciendo disputas.
- Práctica personal de speedcubing: el cubista puede comprobar desde el móvil si ha ejecutado bien el scramble generado por una app, gracias a que el modelo corre en el navegador sin subir imágenes a un servidor.
- Arbitraje remoto de competiciones online: en torneos por videollamada, el modelo puede validar el estado inicial del cubo a partir de un frame de la retransmisión, con la ventaja de que el procesamiento es local y no requiere infraestructura de GPU.
- Desarrollo de apps de entrenamiento: integración del pipeline ONNX en aplicaciones web o móviles que generen scrambles y verifiquen automáticamente su ejecución, usando los ficheros reader-N.onnx del tamaño concreto para minimizar la descarga.
- Investigación en visión por computador aplicada a objetos manipulados: el pipeline finder-refiner-reader sirve como caso de estudio de detección de keypoints y clasificación de pegatinas con oclusiones (dedos) y perspectivas oblicuas, con modelos por debajo de 10 MB.
- Automatización de la revisión de intentos grabados: procesar fotogramas de un vídeo de un solve para comprobar el estado inicial y detectar si el scramble se ejecutó correctamente, usando la lógica de esperar a que varios frames coincidan para reducir falsos positivos.
- Soporte experimental para variantes: verificación de scrambles de skewb, pyraminx y FTO en entornos de práctica, con la advertencia de que estos modelos solo han visto un puñado de puzzles reales.

## Benchmarks y rendimiento

Resultados de la versión v0.2.0 sobre renders sintéticos reservados con efectos de cámara aleatorios severos, frames individuales, 300 renders por tamaño:

| Metrica | 2×2 | 3×3 | 4×4 | 5×5 | 6×6 | 7×7 |
|---|---|---|---|---|---|---|
| Scramble correcto detectado como correcto | 98,7% | 99,3% | 100% | 99,0% | 96,3% | 90,3% |
| Falsa alarma (el resto dice "re-check") | 0% | 0,7% | 0% | 0% | 0,7% | 0,3% |
| Movimiento deslizado detectado | 96,7% | 100% | 100% | 99,0% | 96,7% | 90,7% |
| Movimiento deslizado no detectado | 2,0% | 0% | 0% | 0% | 0,3% | 0% |

Sobre 1.000 scrambles completos de 3×3: 99,9% de acierto sin falsas alarmas y 99,5% de detección de un desliz. Con dos caras y una franja visibles (cubo orientado hacia el scrambler): 86–95% de acierto con 0,3–2,7% de falsas alarmas.

Resultados de la versión v0.3.0 (experimental) sobre renders sintéticos reservados:

| Metrica | Skewb | Pyraminx | FTO |
|---|---|---|---|
| Scramble correcto detectado como correcto | 98,3% | 96,7% | 98,3% |
| Falsa alarma | 0,2% | 0% | 0% |
| Movimiento deslizado detectado | 98,4% | 94,7% | 98,1% |

No se han publicado resultados sobre fotografías reales.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para el pipeline completo en FP32; las tres redes suman unos 23 MB de pesos y operan sobre entradas de 256×256.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU es suficiente; el pipeline está pensado para ejecutarse en el navegador del usuario final.
- Cabe en cualquier GPU de consumo e incluso en móviles modernos con WebGPU; no requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: ONNX Runtime (incluido WebGPU para navegador), PyTorch para Python y reentrenamiento; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño de menos de 10 MB por red sugiere inferencia en tiempo interactivo, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de verificación de scrambles de cubos de Rubik con despliegue en navegador. Las alternativas habituales son aplicaciones de reconocimiento de cubos basadas en visión clásica o solvers, pero no se dispone de datos de parámetros, contexto ni rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: no hay resultados publicados sobre fotografías reales, por lo que el rendimiento en condiciones reales de iluminación, cámara y fondo es incierto.
- Degradación en cubos grandes: en 7×7 el acierto cae al 90,3% y el movimiento deslizado no detectado en un 0%, pero el acierto de detección de desliz es del 90,7%, inferior al de tamaños menores.
- Sensibilidad a la orientación: con dos caras y una franja visibles el acierto baja a 86–95% con hasta 2,7% de falsas alarmas; el sistema depende de que varias frames coincidan para compensar.
- Modelos experimentales para skewb, pyraminx y FTO: solo han visto un puñado de puzzles reales y la mayoría de vistas fuera de la orientación habitual producen "re-check".
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling, agentes ni capacidades multilingües.
- Licencia AGPL-3.0: el uso comercial o la integración en productos propietarios requiere cumplir las obligaciones de copyleft de la AGPL, incluida la distribución del código fuente si se ofrece como servicio en red.
- Riesgo de falsos negativos en condiciones de oclusión severa (dedos tapando un borde completo), aunque la versión c7 mejora respecto a la anterior.
- No se publican métricas de latencia, throughput ni consumo energético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darshanvss/cubecheck
- Repositorio de código, entrenamiento y evaluación: https://github.com/darshanvss/cubecheck
- Demo en vivo: https://check.cubing.in
