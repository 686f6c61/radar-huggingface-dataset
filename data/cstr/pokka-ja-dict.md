# cstr/pokka-ja-dict

## Resumen

`cstr/pokka-ja-dict` no es un modelo neuronal de pesos entrenados, sino un paquete de diccionarios GGUF (107.531.176 parámetros equivalentes al total de pesos en el repositorio, 0,3 GB) que acompaña al backend de síntesis de voz Pokka TTS de CrispASR. Lo publica el usuario `cstr` (repositorio CrispStrobe/CrispASR) el 24 de diciembre de 2026 y su función es exclusivamente proporcionar el análisis morfológico y la lectura de kanji en japonés necesarios para generar habla.

El paquete incluye dos artefactos: `pokka-ja-dict.gguf`, que reproduce byte a byte el diccionario Open JTalk / MeCab compilado que distribuye pyopenjtalk-plus 0.4.1.post11 (basado en NAIST-JDIC), y `pokka-ja-sudachi.gguf`, que contiene SudachiDict core 20261015 junto con los ficheros `char.def`, `unk.def`, `rewrite.def` y `sudachi.json` de SudachiPy 0.7.0. Su relevancia radica en que el port a C++ de pyopenjtalk-plus incluido en CrispASR replica exactamente las lecturas y acentos de tono del motor Pokka original, con una validación de error de carácter 0,000 en 60 muestras.

Es un recurso auxiliar para quien despliegue Pokka Mini (`cstr/pokka-mini-GGUF`) o Pokka 421M (`cstr/pokka-GGUF`) en japonés desde CrispASR, no un modelo autónomo de generación de texto ni de audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: diccionarios léxicos compilados (Open JTalk/MeCab y SudachiDict) en contenedor GGUF; no es una red neuronal |
| Parámetros totales | 107.531.176 (contabilidad de pesos del Hub; corresponde a entradas de diccionario, no a pesos entrenados) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantización | No disponible; el formato GGUF se usa como contenedor, no se documentan cuantizaciones del diccionario |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | BSD-3-Clause y Apache-2.0 (`other`), con componentes adicionales MIT y BSD modificado |
| Formato de pesos | GGUF (`pokka-ja-dict.gguf`, `pokka-ja-sudachi.gguf`); tamaño del repositorio 0,3 GB |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual: el repositorio empaqueta datos léxicos ya existentes. `pokka-ja-dict.gguf` contiene el diccionario compilado de Open JTalk / MeCab de pyopenjtalk-plus 0.4.1.post11 (NAIST-JDIC), y `pokka-ja-sudachi.gguf` contiene SudachiDict core 20261015 (`system.dic`) más los ficheros de definición y configuración de SudachiPy 0.7.0. Ambos se copian byte a byte desde sus proyectos de origen y se almacenan en GGUF con metadatos de sha256 para verificación de integridad.

La innovación técnica relevante está en el consumidor, CrispASR: porta a C++ tanto pyopenjtalk-plus como el tokenizador en modo C de SudachiPy. Por defecto se usa Sudachi para resolver lecturas homógrafas (por ejemplo 風 como カゼ o フウ) y lecturas de kanji ausentes en Open JTalk; si el fichero de Sudachi no está presente, las lecturas siguen el comportamiento de pyopenjtalk-plus con `use_sudachi_kanji_yomi=False`. La validación reportada por el autor indica error de carácter 0,000 en 60 muestras (dos frases × cinco semillas × dos tamaños de modelo × Q8_0/F16/upstream) y coincidencia de identificadores de token con el motor original en 5.145 frases japonesas, además de coincidencia del port de Sudachi con SudachiPy en 34.881 líneas de prueba.

## Capacidades

- Proporcionar análisis morfológico y lecturas en japonés (`kana`/`kanji`) para el backend Pokka TTS de CrispASR.
- Resolución de homógrafos y lecturas de kanji mediante SudachiDict core 20261015 en modo C de SudachiPy.
- Reproducción exacta de lecturas y acentos de tono del motor Pokka upstream (pokka 1.0.5, pyopenjtalk-plus 0.4.1.post11, SudachiPy 0.7.0).
- Verificación de integridad mediante sha256 almacenado en metadatos GGUF y fijado en `tools/make_pokka_ja_dict.py`.
- Descarga automática desde la CLI de CrispASR (`--auto-download` o confirmación interactiva) o carga manual mediante las variables de entorno `CRISPASR_POKKA_JA_DICT` y `CRISPASR_POKKA_JA_SUDACHI`.
- No genera texto, ni audio, ni realiza razonamiento, tool calling ni capacidades multimodales por sí mismo.

## Casos de uso

- Síntesis de voz en japonés con Pokka Mini o Pokka 421M: el diccionario aporta las lecturas de kanji y los acentos que el backend necesita para convertir texto japonés en fonemas; sin él el motor no puede procesar entrada `ja`.
- Lectura de topónimos y nombres propios japoneses en sistemas de atención al cliente: SudachiDict core resuelve lecturas que Open JTalk no cubre, evitando errores de pronunciación en nombres de usuario o direcciones.
- Audiolibros y locuciones en japonés: la coincidencia de identificadores de token con el motor upstream en 5.145 frases permite migrar de pyopenjtalk-plus a CrispASR sin cambiar la pronunciación de salida.
- Integración en pipelines de TTS en C++ sin dependencia de Python: al ser un port a C++ con los diccionarios en GGUF, evita desplegar Python, MeCab y SudachiPy en producción.
- Evaluación y pruebas de regresión de TTS: los 34.881 casos de validación del tokenizador Sudachi y las 5.145 frases de paridad sirven como banco de pruebas para verificar cambios en el backend.
- Reproducción de investigaciones sobre TTS japonés: permite reconstruir el comportamiento exacto de pokka 1.0.5 en entornos sin GPU y con instalación reproducible (validación hecha en Kaggle CPU con whisper-large-v3-turbo como evaluador).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la información disponible. Sí se documentan métricas de validación del propio diccionario:

| Prueba | Resultado |
|---|---|
| Error de carácter (Pokka Mini y Pokka 421M, 2 frases × 5 semillas, Q8_0/F16/upstream) | 0,000 en las 60 muestras |
| Paridad de identificadores de token frente al motor upstream (pokka 1.0.5, pyopenjtalk-plus 0.4.1.post11, SudachiPy 0.7.0) | Igual en 5.145 frases japonesas |
| Paridad del port de Sudachi con SudachiPy | Igual en 34.881 líneas de prueba |

## Requisitos de hardware

- VRAM: no aplica; es un recurso léxico. El peso del repositorio es de 0,3 GB en disco y se carga en memoria RAM/CPU.
- GPU: no se requiere GPU; la validación reportada se ejecutó en CPU de Kaggle.
- Encaja en cualquier equipo: el tamaño de 0,3 GB es compatible con portátiles, Raspberry Pi y contenedores de baja memoria.
- Despliegue: CLI de CrispASR (`crispasr --backend pokka-tts`), con descarga automática o carga manual por variables de entorno; no se documentan otros servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) para este fichero.
- Latencia y throughput: no disponible; el coste dominante será el del modelo TTS que consume los diccionarios, no el de los propios diccionarios.

## Comparativa con modelos similares

| Recurso | Contenido | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cstr/pokka-ja-dict` (este) | Open JTalk/MeCab NAIST-JDIC + SudachiDict core 20261015 y ficheros de SudachiPy 0.7.0 | GGUF | BSD-3-Clause / Apache-2.0 (con MIT y BSD modificado) | Hugging Face |
| pyopenjtalk-plus 0.4.1.post11 | Diccionario pyopenjtalk y dependencia SudachiPy | Paquete Python | MIT | GitHub / PyPI |
| SudachiPy 0.7.0 + SudachiDict core 20261015 | Tokenizador y diccionario | Python / binario `system.dic` | Apache-2.0 | GitHub / PyPI |
| Open JTalk | Diccionario y motor de conversión texto-fonema | C | BSD modificado | Web del proyecto |

## Limitaciones y advertencias

- Solo cubre japonés (`ja`); no contiene recursos para otros idiomas.
- No es un modelo: no debe evaluarse ni desplegarse como si generase texto, audio o embeddings.
- Depende del backend Pokka TTS de CrispASR; fuera de ese contexto el fichero GGUF no tiene utilidad práctica.
- La licencia efectiva es una combinación de BSD-3-Clause y Apache-2.0 con componentes bajo NAIST-JDIC (BSD modificado), MIT (pyopenjtalk-plus) y BSD modificado (Open JTalk); hay que revisar `COPYING-NAIST-JDIC`, `LICENSE-Sudachi-Apache-2.0.txt`, `LICENSE-pyopenjtalk-plus.md` y `COPYING-Open-JTalk` antes de redistribuir o integrar en producción.
- La licencia declarada en el Hub es `other`, lo que puede complicar su aceptación automática en pipelines de cumplimiento; conviene documentar las licencias de cada componente por separado.
- Si el fichero de Sudachi falta o no se carga, las lecturas cambian: se pierde la resolución de homógrafos y las lecturas de kanji que Open JTalk no incluye.
- Los diccionarios son instantáneas fijas de versiones concretas (pyopenjtalk-plus 0.4.1.post11, SudachiDict core 20261015, SudachiPy 0.7.0); actualizar el motor sin actualizar el diccionario puede romper la paridad de tokenización.
- El histograma de descargas del repositorio es muy bajo (110 descargas, 0 likes en el momento de la consulta), por lo que la base de usuarios y el soporte de la comunidad son limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cstr/pokka-ja-dict
- CrispASR: https://github.com/CrispStrobe/CrispASR
- Pokka Mini GGUF: https://huggingface.co/cstr/pokka-mini-GGUF
- Pokka GGUF (421M): https://huggingface.co/cstr/pokka-GGUF
- pyopenjtalk-plus: https://github.com/tsukumijima/pyopenjtalk-plus
- SudachiPy: https://github.com/WorksApplications/SudachiPy
