# litert-community/MiniCPM-OCR-1.0

## Resumen

MiniCPM-OCR-1.0 es un modelo de vision-lenguaje especializado en OCR y analisis de documentos, desarrollado originalmente por OpenBMB (publicado el 21 de octubre de 2026) y distribuido aqui por la comunidad litert-community como una conversion al formato LiteRT-LM (`.litertlm`) de Google para ejecucion on-device en moviles, Macs y equipos de escritorio. El modelo base tiene 1,3B parametros y se entrena sobre MiniCPM-V 4.6, combinando un codificador de vision de 27 capas con un decodificador de texto hibrido de estilo Qwen3.5 (18 capas GatedDeltaNet y 6 capas de atencion).

El modelo resuelve la extraccion de texto, tablas, formulas, sellos y graficos a partir de imagenes, asi como la extraccion de campos con nombre. Una imagen de 448x448 se convierte en 256 tokens de imagen; las imagenes mayores se dividen en una vista general mas hasta 9 recortes. Es relevante ahora porque ofrece OCR de calidad en dispositivo sin depender de la nube: en un Galaxy S26 lee una region de texto de 448x448 en unos 10 segundos por peticion en CPU y una pagina A4 en 25-26 segundos, con un uso maximo de 2,9 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador de vision de 27 capas + decodificador de texto hibrido (18 capas GatedDeltaNet + 6 capas de atencion, estilo Qwen3.5) |
| Parametros totales | 1,3B (modelo base) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinamico por canal (decodificador y tabla de embeddings), int8 dinamico (codificador de vision en la variante `int8vis`), fp16 (codificador de vision y adaptador en la variante `int8`), fp32 declarado para activaciones en GPU |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo base `openbmb/MiniCPM-OCR-1.0` se construye sobre MiniCPM-V 4.6. El componente de vision es un codificador de 27 capas; el decodificador de texto es un transformer hibrido con 18 capas GatedDeltaNet (mecanismo de atencion lineal/state-space) y 6 capas de atencion clasica, siguiendo el diseno de Qwen3.5. Cada imagen de 448x448 se tokeniza en 256 tokens de imagen; las imagenes de mayor tamano se procesan como una vista general con relleno a cuadrado blanco mas hasta 9 recortes (maximo 10 imagenes).

La conversion a LiteRT-LM aplica cuantizacion int8 dinamica por canal al decodificador (las 36 proyecciones de decaimiento/gate de GatedDeltaNet permanecen en float), tabla de embeddings en int8, codificador de vision en fp16 o int8 segun variante, y adaptador de vision en fp16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento de texto (OCR) en imagenes y documentos.
- Reconocimiento de tablas, formulas matematicas (salida en LaTeX) y sellos.
- Interpretacion de graficos y extraccion de campos con nombre.
- Procesamiento de imagenes en dos regimenes: region (linea, parrafo, tabla, formula, recibo) y pagina completa (vista general mas hasta 9 recortes).
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion on-device en CPU y GPU mediante LiteRT-LM.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en movil: el modelo procesa paginas A4 en 25-26 segundos en un Galaxy S26 con 2,9 GB de memoria maxima, adecuado para escanear facturas o formularios sin conexion.
- Extraccion de campos de recibos y formularios: la capacidad de extraer campos con nombre permite poblar bases de datos estructuradas a partir de fotos de documentos.
- Conversion de formulas matematicas a LaTeX: util para digitalizar apuntes cientificos o libros tecnicos, con la salvedad de que algunas formulas pueden devolver espacios extra en el LaTeX.
- Reconocimiento de tablas en documentos: permite convertir tablas impresas o en pantalla en datos estructurados para hojas de calculo.
- Lectura de sellos y graficos: aplicable a verificacion documental y extraccion de informacion de graficos en informes.
- OCR offline en entornos sin conectividad: al ejecutarse integramente en dispositivo con LiteRT-LM, es adecuado para escenarios con requisitos de privacidad o sin red.
- Procesamiento por regiones en Mac: para lineas o parrafos sueltos, la variante `VL_int8vis` en CPU tarda 12,9 segundos frente a 14,7 segundos de `VL_int8`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de latencia y memoria:

| Escenario | Dispositivo | Tiempo | Notas |
|---|---|---|---|
| Region 448x448 (CPU) | Galaxy S26 | 10 s por peticion | Incluye creacion del motor; maximo 2,9 GB |
| Pagina A4 (CPU) | Galaxy S26 | 25-26 s | Alternativas mas rapidas: 11 s y 34 s |
| Region (CPU) | Mac | 12,9 s (`VL_int8vis`) vs 14,7 s (`VL_int8`) | — |
| Pagina (GPU vision encoder) | Mac | 20,0 s (`VL_int8`) vs 22,2 s (`VL_int8vis`) | — |

En el Galaxy S26 el modelo leyo correctamente las diez regiones de prueba con respuesta conocida, salvo una formula que devolvio espacios extra (`\frac{n (n + 1) (2 n + 1)}{6}`, mismo LaTeX).

## Requisitos de hardware

- VRAM/memoria estimada: entre 1,55 GB y 2,00 GB segun el archivo `.litertlm` elegido; en Galaxy S26 el uso maximo es de 2,9 GB.
- GPU recomendadas: GPU de Mac, GPU de Pixel 11 Pro (con LiteRT-LM v0.20.2 en Android) y GPU de Pixel 8a (configuracion de menor memoria con el codificador de vision en GPU).
- Cabe en GPU consumer: si, en telefonos moviles y Macs; no se proporcionan datos para GPUs de escritorio dedicadas.
- Opciones de despliegue: LiteRT-LM (runtime de Google); los archivos `v0200` requieren LiteRT-LM 0.20.1 o posterior, y los `VL_int8`/`VL_int8vis` basicos se generaron para LiteRT-LM 0.18.1 y 0.19.0 con la herramienta `hf-to-litertlm`.
- Latencia y throughput: 10 s por region y 25-26 s por pagina A4 en Galaxy S26 (CPU); 12,9-14,7 s por region en Mac (CPU); 20,0-22,2 s por pagina en Mac con codificador de vision en GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza el rendimiento en otros idiomas.
- El runtime redimensiona cada imagen a 448x448 sin mantener la relacion de aspecto ni la orientacion EXIF, por lo que es necesario preparar las imagenes manualmente (region centrada en cuadrado blanco o pagina dividida en vista general mas recortes).
- Algunas formulas devuelven espacios extra en el LaTeX de salida.
- El codificador de vision de `VL_int8vis` debe mantenerse en CPU: en la GPU de Mac con directorio de cache devolvio `[Non-Text]`.
- Los archivos `v0200` requieren LiteRT-LM 0.20.1 o posterior.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base OpenBMB.
- El modelo esta especializado en OCR y analisis de documentos; no es un modelo de proposito general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/MiniCPM-OCR-1.0
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- LiteRT-LM (Google): https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
