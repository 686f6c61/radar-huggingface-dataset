# litert-community/PaddleOCR-VL-1.8

## Resumen

PaddleOCR-VL-1.8 es el modelo de reconocimiento del pipeline de análisis de documentos PaddleOCR-VL-1.8, desarrollado por PaddlePaddle (equipo de Baidu) y empaquetado aquí por la comunidad litert-community en un único archivo LiteRT-LM. Recibe una imagen (una página completa o un recorte de una fórmula o de un bloque de ecuaciones) junto con un prompt de tarea y devuelve el texto reconocido: `OCR:` para texto plano, `Table Recognition:` para tablas, `Spotting:` para texto con coordenadas de cajas y `Formula Recognition:` para fórmulas en LaTeX.

La relevancia de esta versión concreta radica en su orientación a dispositivos: el archivo `PaddleOCR-VL-1.8-560.litertlm` ocupa 1,39 GB y se ejecuta en móviles (Pixel 11 Pro, Galaxy S26) y en equipos de escritorio con Apple M4 Max o Linux x86-64 mediante LiteRT-LM, con el modelo de lenguaje en GPU y el codificador de visión en CPU. El modelo de layout previo del pipeline completo (PP-DocLayoutV4) no está incluido, por lo que la detección de regiones debe hacerse externamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM multimodal (imagen-texto a texto) basada en PaddleOCR-VL-1.8; el detalle interno no se especifica en la información disponible |
| Parámetros totales | No disponible (el sufijo "560" del archivo remite a la resolución de imagen de 560×560, no a un recuento de parámetros) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Protegido en formato LiteRT-LM (quantized respecto al modelo base); no se detalla el esquema de cuantización |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo único de 1,39 GB |

## Arquitectura y entrenamiento

El artefacto distribuido es una conversión cuantizada del modelo base PaddlePaddle/PaddleOCR-VL-1.8 a un único archivo LiteRT-LM, empaquetado para inferencia en dispositivo mediante el runtime LiteRT-LM (versión 0.19.2 en línea de comandos). La arquitectura combina un codificador de visión que procesa imágenes redimensionadas por el runtime a 560×560 píxeles y un modelo de lenguaje que genera la salida textual; ambos bloques pueden asignarse a backends distintos (`--backend gpu --vision-backend cpu`).

No se publican en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste con RLHF o DPO, ni innovaciones técnicas del entrenamiento. El pipeline original de PaddleOCR-VL-1.8 ejecuta primero un modelo de layout (PP-DocLayoutV4) que no forma parte de este archivo, de modo que la segmentación en bloques y recortes corre por cuenta del usuario.

## Capacidades

- OCR de texto: reconocimiento de texto impreso en páginas y recortes con el prompt `OCR:`.
- Reconocimiento de tablas: extracción de celdas mediante `Table Recognition:` (el modelo card recomienda usar tablas recortadas).
- Reconocimiento de fórmulas: conversión de fórmulas a LaTeX con `Formula Recognition:` (temperatura de decodificación codiciosa, `--top-k 1`).
- Detección con coordenadas: `Spotting:` devuelve el texto junto a coordenadas de cajas.
- Capacidades anunciadas en el modelo original pero no probadas en este archivo: `Chart Recognition:` y `Seal Recognition:`.
- Reconocimiento de etiquetas de paquetería, notas de reuniones, avisos de biblioteca e informes, según las páginas de prueba empleadas.
- Ejecución en dispositivo en Android (aplicación de ejemplo Formula Reader), macOS Apple Silicon y Linux x86-64.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Digitalización de facturas y albaranes en móvil: una aplicación Android envía una foto del documento con `OCR:` o `Table Recognition:` y obtiene el texto o la tabla sin salir del dispositivo, evitando enviar datos fiscales a la nube gracias a que el archivo LiteRT-LM de 1,39 GB cabe en un terminal de gama alta.
- Escaneo de fórmulas para estudio: la aplicación Formula Reader encuadra una fórmula fotografiada y muestra su representación LaTeX renderizada en el teléfono, útil para apuntes y ejercicios de matemáticas o física.
- Extracción de tablas de informes y hojas de cálculo impresas: recortar la tabla y lanzar `Table Recognition:` con el recorte aislado devuelve todas las celdas de las páginas de prueba verificadas.
- Procesamiento de etiquetas de paquetería en logística de campo: lectura de direcciones y códigos en puntos de recogida con ejecución local en el dispositivo, sin dependencia de conectividad.
- Localización de texto con cajas para OCR de dos etapas: `Spotting:` proporciona coordenadas además del texto, lo que permite mapear las palabras detectadas sobre la imagen original en visores o editores de PDF escaneados.
- Cumplimiento y privacidad en la administración: al ejecutarse íntegramente en dispositivo (móvil o portátil con GPU), permite procesar documentos personales o confidenciales sin transmitirlos fuera del equipo, algo relevante bajo normativas de protección de datos.
- Análisis de documentos históricos o escaneados de una sola página: con una imagen por conversación nueva y decodificación codiciosa, puede procesarse página a página un archivo en un script local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La verificación documentada consiste en comparaciones cualitativas entre el archivo LiteRT-LM y el modelo original en Transformers (float32) sobre cinco páginas de prueba en inglés, con decodificación codiciosa y límite de 512 tokens; los resultados coinciden en texto e IDs de token en CPU Linux, Mac M4 Max y Pixel 11 Pro (salvo diferencias de 1 o 2 unidades en algunas coordenadas de `Spotting:`).

## Requisitos de hardware

- VRAM/tamaño: el archivo `.litertlm` ocupa 1,39 GB; el modelo de lenguaje puede ejecutarse en GPU y el codificador de visión en CPU. No se detalla la memoria RAM o VRAM pico.
- Dispositivos verificados: Pixel 11 Pro (CPU y GPU+CPU), Galaxy S26, Mac con Apple M4 Max, Linux x86-64 con CPU.
- GPU de escritorio: no hay datos para A100, H100 o RTX 4090 en la información disponible.
- Cabe en móviles de gama alta y en equipos con GPU integrada Apple Silicon; sin GPU funciona con `--backend cpu`.
- Despliegue: LiteRT-LM (CLI `litert-lm run --from-huggingface-repo ...` o C API; se requiere litert-lm 0.19.2 o inferior compatible y Python 3.10 o superior).
- Limitación conocida del backend: el codificador de visión en GPU falla con `CONV_2D: Unsupported quantization scale size` en el Mac; mantener `--vision-backend cpu`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 (LiteRT-LM, este repo) | No disponible (archivo 1,39 GB) | No disponible | OCR, tablas, fórmulas, spotting en dispositivo | Apache-2.0 | Hugging Face, `litert-community/PaddleOCR-VL-1.8` |
| PaddleOCR-VL-1.8 original | No disponible | No disponible | Mismo reconocimiento, formato Transformers y pipeline completo con PP-DocLayoutV4 | Apache-2.0 | Hugging Face, `PaddlePaddle/PaddleOCR-VL-1.8` |
| Otros OCR/VLM de documento | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es la del propio archivo LiteRT-LM frente al modelo original en Transformers, que coincide en texto e IDs de token sobre las cinco páginas de prueba; no hay datos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona bien con una única imagen al inicio de una conversación nueva, sin system prompt; con un prompt solo de texto y una pregunta de seguimiento el archivo respondió mal sin dar error.
- Fórmulas manuscritas y algunas fórmulas impresas pueden fallar: se documentan errores de símbolos por recortes mal encuadrados, motas del escaneo leídas como diacríticos y una línea manuscrita incorrecta en los tres intentos.
- Para `Formula Recognition:` conviene encuadrar la fórmula completa sin elementos ajenos; los recortes anchos se leen mal sin rellenar con un marco blanco.
- No se han probado `Chart Recognition:` ni `Seal Recognition:` en este archivo.
- El modelo de layout PP-DocLayoutV4 no está incluido: hay que segmentar y recortar previamente las regiones.
- El codificador de visión debe ir en CPU; en GPU falla en Mac y en la primera versión del archivo fallaba en Pixel 11 Pro.
- Riesgo de descargas corruptas o antiguas: litert-lm 0.19.2 reutiliza archivos parciales del caché sin validar su tamaño, y el archivo se sustituyó el 2026-12-08 (UTC); verificar el SHA-256 `5d958494bb36abbfed4e4118ae577e538c7959f058e0180734f715fd8aba1d39`.
- Sesgos y tasa de alucinación: no disponibles; no hay datos sobre idiomas distintos del inglés (pruebas realizadas en inglés).
- Licencia Apache-2.0, permisiva para uso comercial; el modelo base PaddleOCR-VL-1.8 también se distribuye bajo Apache-2.0 según los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/PaddleOCR-VL-1.8
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Aplicación de ejemplo Formula Reader: https://github.com/john-rocky/LiteRT-Models/tree/main/paddleocr-formula
