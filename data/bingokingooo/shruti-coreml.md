# bingokingooo/shruti-coreml

## Resumen

Shruti Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla (ASR) Shruti, desarrollado originalmente por Udgam Labs y portado a Apple Core ML por bingokingooo (Koash). El objetivo es ofrecer transcripción de voz totalmente offline y on-device en dispositivos Apple (iOS y macOS), cubriendo 22 idiomas de la India más inglés. Cada paquete de idioma se distribuye de forma independiente con un tamaño de descarga de entre 49,5 MB y 54,1 MB, lo que permite a los desarrolladores incluir solo los idiomas necesarios en sus aplicaciones.

La relevancia de esta ficha radica en que resuelve un problema concreto: la transcripción privada y sin conexión para lenguas índicas en el ecosistema Apple, un nicho poco cubierto por los modelos ASR convencionales. La versión original en FP32 ocupaba unos 208 MB por idioma; esta release comprime los pesos con cuantización mixta 4/8 bits o INT8 según el idioma, reduciendo el tamaño a menos de una cuarta parte y manteniendo los paquetes compilables para iOS 26. El repositorio completo ocupa 5,7 GB e incluye los archivos `.mlpackage`, tokenizador, metadatos del decodificador y la licencia Apache 2.0 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR convertido a Core ML; arquitectura base no especificada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo ASR, no de lenguaje) |
| Tipos de cuantizacion | Mixta 4/8 bits e INT8 (segun idioma); archivos FP32 originales tambien disponibles |
| Idiomas soportados | 22 idiomas indicos: as, bn, brx, doi, en, gu, hi, kn, kok, ks, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur (cada paquete acepta tambien ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage); archivos ZIP por idioma con tokenizer y metadatos del decodificador |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo Shruti original (si es un transformer encoder-decoder, Conformer, CTC o hibrido). Se sabe que el modelo fue desarrollado por Udgam Labs y que esta release es un port de sus pesos publicados a Apple Core ML, con el objetivo de que desarrolladores de iOS y macOS puedan evaluar transcripcion indico usando los frameworks nativos de Apple.

El proceso de conversion incluyo una primera exportacion en FP32 (aproximadamente 208 MB por idioma) y una posterior compresion de pesos que reduce cada paquete a 49,5-54,1 MB. La cuantizacion aplicada es mixta 4/8 bits en la mayoria de idiomas e INT8 en algunos (brx, or, te, ur). El runner de referencia reutiliza la busqueda por haz (beam search) en Python de Udgam y ejecuta la inferencia con Core ML. No se ha proporcionado informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline y on-device en 22 idiomas indicos mas ingles.
- Cada paquete de idioma acepta tambien entradas en ingles, permitiendo cierto grado de cambio de idioma dentro de la misma grabacion.
- Inferencia totalmente local: no requiere conexion a internet ni envio de audio a servidores.
- Salida con tokenizador y metadatos del decodificador incluidos en cada paquete.
- Ejecucion mediante Core ML en Apple Silicon (iOS 26 y macOS).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades propias de modelos de lenguaje, al tratarse de un modelo ASR.

## Casos de uso

- Aplicaciones de notas de voz privadas en iPhone: el modelo permite transcribir grabaciones sin salir del dispositivo, algo adecuado para apps de productividad que quieren garantizar privacidad y funcionamiento sin conexion.
- Subtitulado o transcripcion en tiempo real en apps de reunion para usuarios de lenguas indicas: al soportar 22 idiomas con paquetes independientes, la app puede descargar solo los idiomas que el usuario necesita y mantener el tamaño de la app bajo.
- Accesibilidad para usuarios que hablan lenguas indicas minoritarias (bodo, dogri, konkani, maithili, manipuri, santali, etc.): el modelo cubre idiomas poco representados en otros sistemas ASR comerciales.
- Dictado por voz en apps de mensajeria o edicion de texto en iOS/macOS: la inferencia local evita latencia de red y problemas de conectividad.
- Evaluacion de transcripcion indico por desarrolladores: el repositorio incluye un runner de referencia en Python que acepta un archivo WAV local y permite forzar el idioma del paquete o ingles, util para pruebas comparativas.
- Integracion en pipelines de procesamiento de audio en macOS: al ejecutarse con Core ML, se puede incorporar en herramientas de escritorio que necesiten transcribir lotes de grabaciones sin depender de servicios externos.
- Aplicaciones de investigacion linguistica de campo: la transcripcion offline en dispositivos Apple permite recoger y transcribir muestras en zonas sin cobertura, con paquetes ligeros de menos de 55 MB por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de benchmarks enlazada, pero no se incluyen cifras concretas (WER, CER, latencia o throughput) en el material proporcionado.

## Requisitos de hardware

- Inferencia on-device en Apple Silicon (iPhone, iPad, Mac con chip Apple). No se especifican requisitos de VRAM porque Core ML usa memoria unificada en estos dispositivos.
- Tamano de cada paquete de idioma: 49,5-54,1 MB comprimido; los archivos FP32 originales ocupan aproximadamente 208 MB por idioma.
- No se ha documentado compatibilidad con GPU NVIDIA ni con CUDA; el formato Core ML esta orientado a Apple.
- Opciones de despliegue: Core ML en iOS 26 y macOS; runner de referencia en Python con `coremltools==9.0`, `numpy==2.0.2`, `onnxruntime==1.19.2` y `soundfile==0.13.1`.
- No se dispone de datos de latencia ni throughput estimados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos ASR (como Whisper, NeMo o modelos indicos equivalentes), por lo que no es posible establecer una comparacion rigurosa.

## Limitaciones y advertencias

- No se ha documentado la arquitectura base ni los datos de entrenamiento, lo que dificulta evaluar sesgos y calidad por idioma.
- Riesgo de alucinacion y errores de transcripcion en idiomas con menos recursos (bodo, dogri, konkani, maithili, manipuri, santali, etc.), aunque no se han publicado tasas de error.
- La cobertura linguistica se limita a 22 idiomas indicos mas ingles; no hay soporte documentado para otras lenguas.
- El modelo esta restringido al ecosistema Apple (Core ML); no es directamente desplegable en Linux, Windows o GPU NVIDIA sin conversion adicional.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo deriva de pesos de Udgam Labs y cada paquete incluye la licencia y aviso originales; conviene revisar las condiciones de atribucion.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica que es una release muy reciente y poco validada por la comunidad.
- No se proporcionan garantias de precision ni de comportamiento en entornos de produccion con ruido o acentos marcados.

## Enlaces

- Hugging Face: https://huggingface.co/bingokingooo/shruti-coreml
- Repositorio upstream de Shruti (Udgam Labs): https://github.com/udgamlabs/shruti
- Aplicacion Koash: https://koash.app
- Manifiesto de la release comprimida: https://huggingface.co/bingokingooo/shruti-coreml/blob/main/compressed-manifest.json
- Manifiesto de archivos FP32: https://huggingface.co/bingokingooo/shruti-coreml/blob/main/manifest.json
