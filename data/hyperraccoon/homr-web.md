# hyperraccoon/homr-web

## Resumen

`hyperraccoon/homr-web` es un repositorio de pesos en formato ONNX que empaqueta los modelos del programa de reconocimiento óptico de partituras (OMR, optical music recognition) `homr`, preparados para su ejecución en navegador mediante el proyecto `homr-web`. No es un modelo de lenguaje: es un conjunto de seis redes especializadas (segmentación de página, encoder y decoder transformer por pentagrama, y tres modelos auxiliares de relaciones, unión de fragmentos y lectura de números) que convierten una imagen de partitura en notación musical legible por máquina.

El repositorio es un espejo automatizado: los archivos son copias sin modificar de la release `onnx_checkpoints` del proyecto original `liebharc/homr`, verificadas por SHA-256 en un flujo de GitHub Actions. El tamaño total del repositorio es de 0,2 GB y la licencia es CC BY-SA 4.0, heredada de los pesos originales. Su relevancia radica en que permite desplegar OMR completo del lado del cliente (sin servidor ni GPU) en una aplicación web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de redes: segmentador tipo U-Net/CNN (`segnet`), transformer encoder-decoder por pentagrama, y modelos auxiliares (relaciones entre pentagramas, unión de fragmentos, lectura de números) |
| Parametros totales | No disponible (solo se publican tamaños de archivo: 57,3 MB + 52,8 MB + 47,4 MB + 1,6 MB + 1,4 MB + 14,2 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos ONNX ya exportados; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (entrada de imagen, salida de notación musical); el modelo `numbers_v1` lee cifras numéricas de la partitura |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (6 archivos `.onnx` con SHA-256 publicado) |

## Arquitectura y entrenamiento

El pipeline se compone de seis modelos ONNX independientes. `segnet_308` localiza líneas de pentagrama, notas y otros símbolos sobre la página completa. `encoder_pytorch_model_617` codifica la imagen de un pentagrama individual y `decoder_pytorch_model_617` genera la notación de ese pentagrama token a token, en una arquitectura transformer encoder-decoder. Los modelos auxiliares resuelven tareas estructurales: `staff_relations_pdmx2` decide qué pentagramas pertenecen al mismo sistema, `staff_pieces_h1` une fragmentos de un mismo pentagrama detectados por separado, y `numbers_v1` lee cifras impresas en la página (por ejemplo, el 3 de un tresillo).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino o refuerzo. Los pesos corresponden al commit `a48efead7d740e536288f41edeeaaa7280d42273` del repositorio `liebharc/homr` y a su release `onnx_checkpoints`; el repositorio `homr-web` solo descarga, verifica el SHA-256 y publica copias idénticas.

## Capacidades

- Reconocimiento óptico de partituras impresas: detección de pentagramas, notas, silencios y símbolos sobre una imagen de página.
- Transcripción de cada pentagrama a notación musical simbólica mediante un decoder autorregresivo token a token.
- Resolución de estructura de la partitura: agrupación de pentagramas en sistemas y reconstrucción de pentagramas fragmentados.
- Lectura de cifras numéricas impresas en la partitura (tresillos, indicaciones numéricas).
- Ejecución en navegador mediante ONNX Runtime Web, sin dependencia de servidor.
- No dispone de generación de texto, razonamiento, código, visión general, tool calling ni capacidades multilingües.

## Casos de uso

- Digitalización de partituras en el navegador: una aplicación web puede cargar una imagen o PDF de partitura y ejecutar el pipeline ONNX localmente con ONNX Runtime Web, sin enviar el documento a un servidor, lo que reduce costes de infraestructura y preserva la privacidad del usuario.
- Aplicaciones educativas de música: transcripción de ejercicios o partituras de método para comparar la interpretación del alumno con la notación de referencia, aprovechando que el pipeline corre en el cliente y no requiere backend.
- Gestión de archivos musicales en bibliotecas y coros: conversión masiva de partituras escaneadas a formatos simbólicos (MusicXML o similar) para indexación y búsqueda, usando los modelos `segnet` y `encoder`/`decoder` por pentagrama.
- Herramientas de accesibilidad: generación de representaciones simbólicas de partituras que después puedan convertirse a audio o a notación braille musical, con el procesamiento ocurriendo íntegramente en el dispositivo del usuario.
- Edición y corrección asistida: integración en un editor de partituras que importe una imagen escaneada y permita al usuario corregir la transcripción, usando `staff_relations` y `staff_pieces` para reconstruir sistemas completos antes de la revisión manual.
- Prototipado e investigación en OMR: el repositorio permite reproducir el pipeline exacto de `homr` en entornos web para experimentar con mejoras de postprocesado o comparar resultados sin montar la herramienta de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el conjunto de pesos suma aproximadamente 174 MB en ONNX, por lo que la huella en memoria es del orden de unos cientos de MB durante la ejecución.
- GPU recomendadas: no se especifican; el caso de uso declarado es ejecución en navegador con ONNX Runtime Web, que puede usar WebGPU o CPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no se documentan requisitos mínimos concretos.
- Opciones de despliegue: ONNX Runtime Web (navegador, vía `homr-web`), ONNX Runtime en servidor o escritorio, y el propio programa `homr` que consume estos mismos checkpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hyperraccoon/homr-web` | Pipeline OMR ONNX (6 redes) | No disponible (~174 MB en pesos) | No aplica | CC BY-SA 4.0 | Hugging Face, GitHub (`homr-web`) |
| `homr` (liebharc) | Programa OMR de escritorio con los mismos pesos | No disponible | No aplica | CC BY-SA 4.0 | GitHub (`liebharc/homr`) |
| Otras alternativas OMR (Audiveris, OMR engines comerciales) | No disponible en la información proporcionada | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- Es un espejo de pesos, no un modelo entrenado por el autor del repositorio; cualquier mejora o corrección debe hacerse en `liebharc/homr` y volver a exportar.
- La licencia CC BY-SA 4.0 exige atribución y compartir derivados bajo la misma licencia; es un requisito relevante para uso comercial o integración en productos propietarios.
- No se documentan sesgos, tasas de error ni cobertura de tipos de partitura (manuscritas, impresas antiguas, polifonía compleja); no hay benchmarks publicados en la información disponible.
- El rendimiento en navegador depende de ONNX Runtime Web y del soporte de WebGPU del dispositivo; no se publican cifras de latencia.
- El modelo `numbers_v1` está orientado a cifras impresas en la partitura; no se garantiza la lectura de anotaciones manuscritas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción ni mantenimiento independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hyperraccoon/homr-web
- Proyecto `homr-web`: https://github.com/claudiamatosa/homr-web
- Proyecto `homr` original: https://github.com/liebharc/homr
- Release `onnx_checkpoints` de `homr`: https://github.com/liebharc/homr/releases/tag/onnx_checkpoints
- Commit de referencia: https://github.com/liebharc/homr/commit/a48efead7d740e536288f41edeeaaa7280d42273
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
