# kudaliar/tiny-voca-id

## Resumen
tiny-voca-id es un modelo de texto a voz (TTS) en indonesio desarrollado por el usuario kudaliar, de código abierto (licencia Apache 2.0) y pensado para ejecutarse en local sin internet ni tarjeta gráfica. Con apenas 4,5 millones de parámetros, genera audio a 24 kHz a partir de texto escrito, incluyendo normalización de números, importes monetarios, horas y abreviaturas. Ofrece cuatro voces sintéticas (mujer, hombre, niña y niño), ninguna de las cuales imita a personas reales.

El proyecto se publica como vista previa: la naturalidad de las voces todavía no ha sido evaluada por hablantes nativos. El repositorio ocupa unos 0,1 GB e incluye pesos en formato ONNX (14,6 MB en versión estándar de 16 bits, 9,8 MB en versión ligera y 9,2 MB en int8). La arquitectura tiny-voca convierte la secuencia de sonidos del texto en duraciones, tono y, finalmente, onda de audio.

Su relevancia radica en ser un modelo TTS de muy bajo coste computacional, entrenado desde cero con un presupuesto de aproximadamente 24 dólares en RunPod, con datos de entrenamiento, reglas de pronunciación y receta de entrenamiento completamente abiertos. Esto lo hace útil para demostraciones, prototipos y aplicaciones sin GPU en indonesio, un idioma con poca cobertura en TTS abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (modelo neuronal de conversion de sonidos a duraciones, tono y onda de audio a 24 kHz) |
| Parametros totales | ~4,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto conversacional) |
| Tipos de cuantizacion | 16 bits (estandar y ligera) e int8 |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces disponibles | 4 (mujer, hombre, niña, niño) |
| Tamano de los pesos | 14,6 MB (estandar), 9,8 MB (ligera), 9,2 MB (int8) |
| Requiere GPU | no (ejecucion en CPU y navegador) |

## Arquitectura y entrenamiento
tiny-voca-id se basa en la arquitectura tiny-voca de Muhammed Nazeem, entrenada desde cero, con una receta derivada de tiny-voca-any-language y un motor de entrenamiento inspirado en tiny-voca-it. El pipeline tiene dos etapas: primero, un procesador de texto convierte, por ejemplo, "Rp12.500" en "dua belas ribu lima ratus rupiah" y transforma cada palabra en una secuencia de sonidos mediante reglas en archivos de datos compartidos entre Python y JavaScript; después, la red neuronal predice la duración de cada sonido, su tono y la señal de audio resultante a 24 kHz.

Los datos de entrenamiento son sintéticos y generados por ordenador: 19.463 clips (17,3 horas) leídos por el modelo maestro VoxCPM2 con voces ficticias, filtrados con Whisper y con un alineador de fonemas. La versión estándar emplea un vocoder (Vocos) y la versión ligera ("bawaan") usa el generador de voz original de tiny-voca. El autor documenta una receta de reentrenamiento en RunPod con un coste aproximado de 24 dólares. No se informa de RLHF ni de DPO.

## Capacidades
- Síntesis de voz en indonesio a partir de texto, en local y sin conexión a internet.
- Cuatro voces sintéticas: mujer, hombre, niña y niño.
- Normalización de texto: convierte números, importes como "Rp12.500", horas, abreviaturas y nombres en la pronunciación esperada.
- Control de velocidad de habla mediante el parámetro `kecepatan` (por ejemplo, `kecepatan=1.2`).
- API de Python que devuelve un array de numpy (`suara.ucap(...)`) y permite guardar archivos WAV (`suara.simpan(...)`).
- Personalización de pronunciación: permite enseñar palabras nuevas en tiempo de ejecución (`suara.depan.ajari(...)`) y ampliar el léxico con archivos TSV.
- Ejecución en navegador mediante ONNX y despliegue web estático.
- No dispone de tool calling, agentes, visión ni otras modalidades que no sean texto a voz.

## Casos de uso
- Lectura por voz de aplicaciones y sitios web en indonesio: la API ligera (9,8 MB, 72 veces tiempo real en un Ryzen 5 6600H) permite narrar contenido dinámico en el cliente sin GPU.
- Accesibilidad para personas con discapacidad visual: el modelo puede leer en voz alta textos, cifras y precios ya normalizados, con varias voces para adecuar la locución al contexto.
- Prototipado de asistentes de voz en indonesio: su API de Python permite integrar la síntesis en un pipeline de ASR y diálogo sin dependencias de servicios en la nube.
- Demostraciones offline en aplicaciones de escritorio: el primer uso descarga 14,6 MB y verifica el SHA-256; a partir de ahí funciona sin internet, lo que encaja en entornos aislados.
- Locución de contenido educativo o informativo en indonesio para prototipos y didácticas: la separación entre normalización de texto y voz facilita generar anuncios con precios y horas pronunciados correctamente.
- Evaluación e investigación de TTS de bajo consumo: el proyecto publica dataset, reglas de pronunciación y receta de entrenamiento, lo que lo convierte en una base abierta para experimentar con modelos ligeros en otros idiomas.
- Generación de audio para pruebas automáticas: la disponibilidad de tres cuantizaciones y un modo int8 permite comparar calidad y rendimiento en entornos de CI sin recursos dedicados.

## Benchmarks y rendimiento
Los datos publicados en la model card (medidos el 26 de diciembre de 2026) comparan la versión maestra (VoxCPM2), la versión con vocoder estandar y la versión ligera ("bawaan"):

| Metrica | Maestro | Vocoder | Ligera |
|---|---|---|---|
| Tasa de caracteres mal reconocidos por Whisper (480 clips de prueba) | 0,27% | 0,28% | 0,29% |
| Tasa de palabras mal reconocidas por Whisper (mismos clips) | 1,8% | 2,0% | 2,0% |
| Caracteres mal reconocidos en frases dificiles (800 clips) | 6,9% | 0,7% | 0,7% |
| Tamano del archivo en 16 bits | no disponible | 14,6 MB | 9,8 MB |
| Velocidad en portatil (Ryzen 5 6600H) | no disponible | 33x tiempo real | 72x tiempo real |
| Velocidad en navegador (mismo portatil) | no disponible | 5x | 12x |
| Memoria en portatil | no disponible | 150 MB | 125 MB |
| UTMOS (voz masculina) | no disponible | 3,4 | 2,5 |

Notas del autor: las frases difíciles incluyen números, dinero, horas, abreviaturas, nombres, palabras con la letra e y mezcla de inglés; el maestro lee texto sin preprocesar y el resto recibe texto normalizado, por lo que su cifra (6,9%) no es directamente comparable. Los clips de prueba del maestro ya pasaron el filtro de Whisper, lo que mejora ligeramente sus cifras. UTMOS no está calibrado para el indonesio y solo se usa para comparar versiones del propio modelo. No hay más benchmarks en la información disponible.

## Requisitos de hardware
- VRAM no aplica: el modelo se ejecuta en CPU y en navegador sin GPU.
- Memoria RAM estimada: 150 MB con la versión con vocoder y 125 MB con la versión ligera en un portátil con Ryzen 5 6600H.
- Rendimiento en ese mismo portátil: 33 veces tiempo real (versión con vocoder) y 72 veces tiempo real (versión ligera); en navegador, 5x y 12x respectivamente.
- Tamaño en disco: 14,6 MB (16 bits estandar), 9,8 MB (ligera) y 9,2 MB (int8).
- No se informa de la velocidad en teléfonos móviles ni en Safari.
- Opciones de despliegue: paquete de Python `tiny-voca-id`, runtime ONNX (incluido en navegador mediante ONNX Runtime Web) y ejecución desactivando la telemetría con `ORT_DISABLE_TELEMETRY=1`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo TTS y no de un LLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-id | ~4,5 M | no disponible | indonesio (id) | Apache 2.0 | ONNX, repo pequeño y despliegue en navegador |
| tiny-voca (base, Muhammed Nazeem) | no disponible en la informacion | no disponible | no disponible | no disponible | Publicado en GitHub, arquitectura de referencia |
| tiny-voca-any-language (go-wombat) | no disponible en la informacion | no disponible | varios (receta) | no disponible | GitHub |
| tiny-voca-it (carbogninalberto) | no disponible en la informacion | no disponible | italiano | no disponible | GitHub |
| VoxCPM2 (OpenBMB) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face; usado como maestro para generar el dataset |

Los modelos base y las derivaciones de tiny-voca comparten arquitectura y enfoque; los datos concretos de parametros, contexto y licencia de esas alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Estado de vista previa: la naturalidad del habla no ha sido evaluada por hablantes nativos de indonesio.
- Alucinacion y errores de pronunciacion: las palabras fuera del léxico se adivinan; de 3.023 palabras ocultas a propósito, el 76% se leyeron correctamente. Nombres propios, topónimos y extranjerismos son los más propensos a fallos.
- La letra e (sonidos é o ê) solo está revisada por un hablante en las 500 palabras más frecuentes; el resto se generó en gran medida con ayuda de IA y se contrastó con el audio del maestro.
- Los homógrafos como "apel" se desambiguan con solo tres palabras de contexto, por lo que pueden leerse mal.
- El acento y la prosodia siguen al modelo maestro; no hay variantes regionales ni control de emociones.
- El tono de la voz de niño es ligeramente más agudo que el de la voz de niña.
- En la versión ligera, la voz masculina obtiene un UTMOS notablemente inferior (2,5 frente a 3,4); las otras tres voces apenas cambian.
- Uso responsable: debe indicarse que la voz es sintética al distribuir el audio; no debe usarse como única fuente para dosis de medicamentos o instrucciones de emergencia; prohibido su uso para suplantación o engaño.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, sin garantías.
- Telemetría: el paquete desactiva la telemetría de ONNX Runtime hacia Microsoft; si se importa `onnxruntime` antes que el paquete, hay que definir `ORT_DISABLE_TELEMETRY=1` manualmente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kudaliar/tiny-voca-id
- Dataset: https://huggingface.co/datasets/kudaliar/tiny-voca-id
- Demo en navegador: https://kudaliar-tiny-voca-id.static.hf.space/
- Evaluacion de pronunciacion (hablantes nativos): https://kudaliar-tiny-voca-id.static.hf.space/dengar/
- Repositorio GitHub: https://github.com/0xNoramiya/tiny-voca-id
- README en ingles: https://github.com/0xNoramiya/tiny-voca-id/blob/main/README.en.md
- Guia de contribucion: https://github.com/0xNoramiya/tiny-voca-id/blob/main/KONTRIBUSI.md
- Documentacion de reglas de sonido: https://github.com/0xNoramiya/tiny-voca-id/blob/main/docs/bunyi.md
- Guia de entrenamiento en RunPod: https://github.com/0xNoramiya/tiny-voca-id/blob/main/docs/runpod.md
- Arquitectura tiny-voca: https://github.com/n4ze3m/tiny-voca
- Receta tiny-voca-any-language: https://github.com/go-wombat/tiny-voca-any-language
- Motor de entrenamiento tiny-voca-it: https://github.com/carbogninalberto/tiny-voca-it
- Modelo maestro VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Vocos: https://github.com/gemelo-ai/vocos
