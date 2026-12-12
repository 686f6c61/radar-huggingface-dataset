# leok7v/supertonic

## Resumen

Supertonic es un modelo de síntesis de voz (text-to-speech) orientado a ejecución en dispositivo, desarrollado originalmente por Supertone y republicado en este repositorio por el usuario leok7v. El modelo base es Supertone/supertonic-3, con aproximadamente 99M de parámetros, salida a 44,1 kHz y soporte para 31 idiomas. Este repositorio no entrena nada nuevo: reempaqueta los pesos originales en un único archivo safetensors, a precisión completa, 8 bits y 4 bits, pensado para un motor de inferencia implementado en un solo archivo de C o de Swift.

La relevancia de esta ficha radica en el formato. Cada archivo contiene el modelo completo: los cuatro módulos (predictor de duración, codificador de texto, campo vectorial y vocoder), diecisiete voces, la tabla de caracteres y las tablas Unicode del frontend de texto. El archivo está dispuesto para que un motor pueda leerlo con un único `mmap` y sin analizador JSON, lo que lo hace adecuado para despliegues embebidos y de bajos recursos.

Además, el autor añade siete voces nuevas generadas por descenso de gradiente a través del modelo congelado, usando un modelo de verificación de hablante como objetivo y sin grabaciones de personas reales. La licencia se mantiene, sin cambios, en BigScience Open RAIL-M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal con cuatro módulos: predictor de duración, codificador de texto, campo vectorial y vocoder |
| Parámetros totales | ~99M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32, int8 (q8), 4 bits en bloques de 32 pesos (q4); float16 en módulos concretos |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | BigScience Open RAIL-M |
| Formato de pesos | safetensors (fp32, q8, q4) con tabla de índice interna |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de síntesis de voz en cuatro etapas: un predictor de duración que determina la longitud de cada unidad de texto, un codificador de texto que transforma la entrada en representaciones latentes, un campo vectorial que genera las trayectorias acústicas y un vocoder que convierte esas representaciones en forma de onda a 44,1 kHz. Los pesos provienen de la revisión `724fb5abbf5502583fb520898d45929e62f02c0b` de Supertone/supertonic-3, pasados por mlx-community/supertonic-3-mlx, cuyos tensores son idénticos a los inicializadores de los archivos ONNX originales.

Este repositorio no reentrena ningún peso. En el archivo fp32 los 698 tensores float32 se conservan byte a byte. En el archivo q8, cada matriz de 4096 elementos o más se redondea a int8 con una escala float32 por rebanada del primer eje; el predictor de duración y la primera convolución del vocoder pasan a float16, y los embeddings de caracteres permanecen en float32, con una desviación del 0,8% al 1,3% de la norma. En el archivo q4 las matrices se codifican en bloques de 32 pesos con escala y suelo propios (4,625 bits por peso); tres matrices del vocoder (`pwconv2`, `head.layer1` y `head.layer2`) se mantienen más anchas para evitar ruido audible, con una desviación del 5% al 8% de la norma. El formato incluye una tabla `tts.index` con registros de 160 bytes ordenados por nombre y tensores de relleno `hole.NNNN` para alinear los datos a páginas de 16 KB.

## Capacidades

- Síntesis de voz multilingüe en 31 idiomas, con salida a 44,1 kHz.
- Diecisiete voces incluidas: diez originales de Supertone (F1 a F5 y M1 a M5) y siete añadidas por el autor (F6 a F8 y M6 a M9).
- Ejecución en dispositivo sin dependencias de servidor, gracias al empaquetado en un único archivo.
- Lectura mediante `mmap` sin analizador JSON, con tabla de índice interna.
- Frontend de texto con tablas Unicode 15.0 (NFKD y límites de palabra) incluidas en el propio archivo.
- Tres niveles de precisión intercambiables (fp32, q8, q4) para ajustar calidad y tamaño.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo exclusivamente de síntesis de voz.
- No se documentan capacidades de visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura por voz en aplicaciones móviles y de escritorio: el archivo q8 de 112 MB cabe en el almacenamiento de una aplicación y el motor puede cargarlo con `mmap`, sin servidor ni conexión de red.
- Asistentes de voz embebidos en dispositivos de recursos limitados: los ~99M de parámetros y el archivo q4 de 79 MB permiten ejecución en hardware modesto con latencia baja.
- Accesibilidad para personas con discapacidad visual: la síntesis multilingüe a 44,1 kHz cubre la lectura de contenido en los 31 idiomas soportados sin cambiar de modelo.
- Generación de audiolibros y contenido narrado: la calidad del fp32 y las diecisiete voces permiten alternar narradores y mantener una salida de alta frecuencia de muestreo.
- Localización de productos: un mismo archivo sirve para doblar interfaces y avisos en mercados con idiomas como checo, estonio, letón, esloveno o vietnamita, poco cubiertos por otros TTS.
- Integración en pipelines de C o Swift: el formato de un solo archivo con tabla de índice evita dependencias de Python y simplifica el empaquetado en binarios nativos.
- Prototipado de sistemas de voz sin GPU: el modelo está pensado para ejecución en dispositivo y no requiere infraestructura de aceleración dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta pruebas de escucha subjetivas: en diez voces, en inglés y ruso, el archivo q8 no se distinguió del fp32, y el autor recomienda q8 salvo que importen los 32 MB de diferencia. El archivo q4 es el más alejado del fp32 y su mezcla se eligió escuchando el ruido añadido por el redondeo (siseo por encima de 12 kHz y ruido en las pausas).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, el fp32 ocupa 399 MB, el q8 112 MB y el q4 79 MB en memoria o almacenamiento.
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecución en dispositivo, no para aceleradores de centro de datos.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos, aunque la model card no detalla requisitos de GPU.
- Opciones de despliegue: motor propio de un archivo en C o en Swift (leok7v/supertonic.tts); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| leok7v/supertonic (este) | ~99M | 31 | no disponible | Open RAIL-M | safetensors fp32/q8/q4 | Hugging Face, 0 descargas |
| Supertone/supertonic-3 | ~99M | 31 | no disponible | Open RAIL-M | ONNX original | Hugging Face |
| KittenML/kitten-tts-nano-0.1 | no disponible | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |

La comparación con kitten-tts-nano-0.1 es parcial: solo se cita como referencia para las voces sintéticas añadidas, no como alternativa funcional completa. No se dispone de datos de rendimiento comparado entre estos modelos.

## Limitaciones y advertencias

- Los archivos son copias modificadas del modelo original; el reempaquetado no está afiliado ni respaldado por Supertone.
- El archivo q8 no reproduce la salida fp32 muestra a muestra: es un modelo numérico distinto, aunque las pruebas de escucha no lo distingan.
- El archivo q4 introduce ruido audible si no se mantienen anchas determinadas matrices del vocoder; es el más alejado del fp32.
- Las siete voces añadidas (F6 a F8 y M6 a M9) no son de Supertone y se generaron por optimización hacia hablantes sintéticos, sin grabaciones reales; su comportamiento fuera de las pruebas realizadas no está documentado.
- La licencia Open RAIL-M impone restricciones de uso: no es una licencia permisiva y debe revisarse antes de uso comercial.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de artefactos acústicos y errores de pronunciación en idiomas o textos poco representados.
- No hay datos publicados de sesgos, cobertura por idioma ni evaluación objetiva de calidad.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en producción.
- La tabla de índice y el formato de relleno son específicos de este reempaquetado; otros motores safetensors los leerán como tensores adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leok7v/supertonic
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Motor de inferencia: https://github.com/leok7v/supertonic.tts
- Versión MLX intermedia: https://huggingface.co/mlx-community/supertonic-3-mlx
- Voces sintéticas de referencia: https://huggingface.co/KittenML/kitten-tts-nano-0.1
