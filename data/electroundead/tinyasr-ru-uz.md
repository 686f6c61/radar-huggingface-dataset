# ElectroUndead/TinyASR-ru-uz

## Resumen

TinyASR-ru-uz es un modelo de reconocimiento automatico del habla (ASR) compacto desarrollado por ElectroUndead para ruso (ru) y uzbeko en alfabeto latino estandar (uz-Latn). Se distribuye en un unico archivo de 36,01 MB comprimido en gzip (40,29 MB en formato TZF7 descomprimido) y esta pensado para dictado offline en dispositivos moviles, concretamente en teclados Android como Gboard-ASR y SwiftKey-GigaAM-Offline-Voice.

El modelo se obtiene por destilacion con pseudo-etiquetado a partir del modelo docente ai-sage/GigaAM-Multilingual-v2 (776M parametros, cabeza e2e), inicializando los pesos desde el checkpoint oficial TelegramMessenger/TinyASR. Emplea la arquitectura Zapformer v10 cuantizada a INT4 (formato TZF7) con un vocabulario unificado de 3072 tokens que separa los alfabetos mediante una mascara propia (own.json), de modo que la salida en uzbeko es exclusivamente latino estandar (Sh, Ch, O', G') sin diacriticos turcos.

Su relevancia practica es la reduccion de huella: sustituye dos paquetes oficiales (en-ru-uk y uz, unos 69 MB) por un solo paquete de 36 MB, manteniendo puntuacion, mayusculas y digitos, y con una velocidad declarada de 12,8 a 14,1 veces tiempo real en CPU de dos nucleos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer v10 (INT4, formato TZF7) |
| Parametros totales | no disponible (se indica que se transfieren 574/574 pesos del TinyASR oficial; el recuento total no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio, no ventana de texto) |
| Tipos de cuantizacion | INT4 (QAT, exportado en TZF7); entrenamiento base en float32 |
| Idiomas soportados | rus (ru), uzbeko latino estandar (uz-Latn) |
| Licencia | MIT |
| Formato de pesos | TZF7 INT4 comprimido en gzip (models/ru-uz.tzf.gz); no es safetensors ni GGUF |

Datos adicionales: tamano exacto del archivo de 37 761 125 bytes (36,01 MB gzip) y 42 249 587 bytes (40,29 MB TZF7); SHA-256 04dd3b7607056b7c3783538839be60c70b3b9f0771de9b1f4dfad7bbb5d88748; vocabulario de 3072 tokens con mascara de alfabeto own.json; modelo base TelegramMessenger/TinyASR y docente ai-sage/GigaAM-Multilingual-v2.

## Arquitectura y entrenamiento

Zapformer v10 es la arquitectura del TinyASR oficial, que este modelo hereda con una transferencia completa de 574 de 574 pesos desde el checkpoint float32 de TelegramMessenger/TinyASR (variante kk-ky) y el mismo vocabulario de 3072 tokens. Sobre ese punto de partida se aplico destilacion con pseudo-etiquetas generadas por ai-sage/GigaAM-Multilingual-v2 (revision rnnt, cabeza e2e), filtrando las muestras por acuerdo con la referencia con un umbral de CER <= 0,25.

El conjunto de entrenamiento final consta de 39 120 clips filtrados en proporcion 50/50: 19 260 clips de ruso (CER medio de acuerdo 1,73 por ciento), compuestos por 7 500 de bond005/sberdevices_golos_10h_crowd y 12 500 de bond005/rulibrispeech; y 19 860 clips de uzbeko (CER medio 1,39 por ciento) procedentes de OpenLimi/uzbek-speech-1700h-v1, usando la columna text_orig en latino estandar. El recetario incluye 5 000 pasos en float32 con V5_MAX_CUTS=48, promediado de 4 checkpoints de cooldown (model soup) y 600 pasos de QAT en INT4 antes de la exportacion a TZF7. La puntuacion, mayusculas y digitos provienen del docente GigaAM Multilingual v2 e2e.

## Capacidades

- Reconocimiento de voz offline para ruso y uzbeko en latino estandar, sin dependencia de red.
- Formateo de salida con mayusculas y digitos, y capacidad de puntuacion heredada del docente.
- Salida en uzbeko con latino estandar (Sh, Ch, O', G') en lugar de diacriticos turcos, gracias a la mascara own.json.
- Separacion controlada de alfabetos: la salida uz-Latn no mezcla cirilico.
- Ejecucion en CPU con velocidad declarada de 12,8 a 14,1 veces tiempo real en dos nucleos.
- Integracion nativa en teclados Android (Gboard-ASR y SwiftKey-GigaAM-Offline-Voice) y en la libreria Python tinyasr.
- No dispone de tool calling, modo de razonamiento, vision ni audio generativo; es un modelo puramente ASR.

## Casos de uso

- Dictado offline en Android: integrado como preset unico de 36 MB en Gboard-ASR, permite transcribir voz a texto sin conexion tanto en ruso como en uzbeko latino con menos de la mitad de espacio que los dos paquetes oficiales.
- Teclados de terceros para mercados bilingues: SwiftKey-GigaAM-Offline-Voice puede alternar entre ru y uz-Latn con un solo archivo, lo que simplifica la gestion de paquetes y reduce el consumo de almacenamiento.
- Aplicaciones de notas de voz sin red: la velocidad de 12,8 a 14,1 veces tiempo real en CPU de dos nucleos permite transcribir grabaciones largas en tiempo casi interactivo en portatiles o equipos de sobremesa sin GPU.
- Transcipcion de reuniones internas en contextos de baja conectividad: al ser offline y con puntuacion incorporada, sirve para documentar reuniones en entornos corporativos sin enviar audio a la nube.
- Subtitulado o indexacion de archivos de audio en servidores modestos: al no requerir GPU y pesar 36 MB, es viable desplegar decenas de instancias en CPU en un mismo nodo para procesar lotes.
- Pruebas de concepto de ASR en uzbeko latino: dado que el paquete oficial uz usa cirilico, este modelo ofrece una salida directamente alineada con la ortografia latina para prototipos en productos locales.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre 50 clips de desarrollo por idioma, con metricas normalizadas (sin puntuacion ni mayusculas) y brutas.

| Modelo | RU WER NORM | RU CER NORM | RU WER RAW | UZ WER NORM | UZ CER NORM | UZ WER RAW | Velocidad (2 CPU) |
|---|---|---|---|---|---|---|---|
| TinyASR-ru-uz (destilado) | 27,66 % | 12,52 % | 31,06 % | 21,05 % | 5,95 % | 37,15 % | 12,8-14,1x RT |
| Paquetes oficiales en-ru-uk / uz | 26,81 % | 15,88 % | 35,32 % | 34,98 % | 10,04 % | 47,06 % | 16,7-26,5x RT |

Conjuntos de evaluacion: bond005/sberdevices_golos_10h_crowd (split validation, sin puntuacion, numeros en letras) para ruso y OpenLimi/uzbek-speech-1700h-v1 (split validation, columna text_orig) para uzbeko.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU; el modelo es INT4 y pesa 40,29 MB descomprimido, por lo que el consumo de memoria es del orden de decenas de MB, adecuado para CPU y moviles.
- GPU recomendadas: no aplica; el autor reporta ejecucion en CPU de dos nucleos, sin requisitos de GPU.
- GPU de consumo: cabe en cualquier GPU consumer, aunque el diseno apunta a ejecucion en CPU y Android.
- Opciones de despliegue: runtime nativo del formato TZF7 dentro de Gboard-ASR, SwiftKey-GigaAM-Offline-Voice y la libreria Python tinyasr. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Rendimiento declarado: 12,8-14,1 veces tiempo real en CPU de dos nucleos, inferior a los 16,7-26,5 veces tiempo real de los paquetes oficiales.
- Latencia absoluta: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Idiomas | WER UZ NORM | WER RU NORM | Licencia |
|---|---|---|---|---|---|---|
| TinyASR-ru-uz | no disponible (heredado de TinyASR) | TZF7 INT4, 36,01 MB gzip | ru, uz-Latn | 21,05 % | 27,66 % | MIT |
| TinyASR oficial (en-ru-uk + uz) | no disponible | TZF7, unos 69 MB en dos paquetes | ru, en, uk y uz (cirilico) | 34,98 % | 26,81 % | MIT (segun proyecto TelegramMessenger/TinyASR) |
| ai-sage/GigaAM-Multilingual-v2 | 776M | checkpoint docente e2e | multilingue | no disponible | no disponible | no disponible |

La comparativa directa disponible es con los paquetes oficiales de TinyASR: el modelo destilado mejora de forma marcada el uzbeko latino (CER normalizado 5,95 % frente a 10,04 %) y empeora ligeramente el ruso (WER normalizado 27,66 % frente a 26,81 %), a cambio de un unico archivo de 36 MB frente a unos 69 MB y una velocidad en CPU aproximadamente un 30-45 % menor.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados, sobre solo 50 clips por idioma, por lo que la varianza estadistica es alta.
- El uzbeko se cubre unicamente en alfabeto latino estandar (uz-Latn); para uzbeko cirilico hay que usar el paquete oficial uz.tzf.gz de TelegramMessenger/TinyASR.
- Dependencia de un docente: la calidad en uzbeko y ruso esta acotada por la del filtrado de pseudo-etiquetas de GigaAM Multilingual v2 (umbral CER <= 0,25).
- El modelo no tiene licencia de terceros restrictiva (MIT), pero se apoya en pesos de TelegramMessenger/TinyASR y en el docente GigaAM; conviene revisar las condiciones de esos proyectos para uso comercial en produccion.
- Formato propietario TZF7: no se puede cargar con herramientas estandar de safetensors, GGUF, ONNX ni con servidores de inferencia habituales.
- No dispone de marcas de tiempo por palabra, diarizacion de hablantes ni deteccion de idioma automatica.
- Al ser un modelo ASR sin modulo de contexto linguistico externo, puede producir errores en nombres propios, terminologia tecnica o numeros, especialmente en la modalidad RAW (WER 31,06 % en ruso y 37,15 % en uzbeko).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ElectroUndead/TinyASR-ru-uz
- Archivo de pesos: https://huggingface.co/ElectroUndead/TinyASR-ru-uz/resolve/main/models/ru-uz.tzf.gz
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Modelo docente: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio Gboard-ASR: https://github.com/ElectroUndead/Gboard-ASR
- Repositorio SwiftKey-GigaAM-Offline-Voice: https://github.com/ElectroUndead/SwiftKey-GigaAM-Offline-Voice
- Cuaderno de destilacion: https://github.com/ElectroUndead/Gboard-ASR/blob/dev/tools/TinyASR_ru_uz_GigaAM_Distillation.ipynb
- Dataset ruso Golos Crowd: https://huggingface.co/datasets/bond005/sberdevices_golos_10h_crowd
- Dataset ruso RuLibriSpeech: https://huggingface.co/datasets/bond005/rulibrispeech
- Dataset uzbeko: https://huggingface.co/datasets/OpenLimi/uzbek-speech-1700h-v1
