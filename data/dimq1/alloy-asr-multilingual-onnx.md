# DimQ1/alloy-asr-multilingual-onnx

## Resumen

alloy-asr-multilingual-onnx es un modelo de reconocimiento automático del habla (ASR) en streaming, distribuido en formato ONNX y desarrollado por el usuario DimQ1. Combina dos arquitecturas existentes, Parakeet-TDT-0.6B-v3 de NVIDIA y GigaAM-v4, mediante técnicas de fusión de modelos sin entrenamiento (ridge regression, análisis discriminante lineal y mínimos cuadrados), de modo que comparte un tronco codificador común y enruta cada idioma hacia una pila superior distinta según un identificador de idioma integrado en el propio grafo.

El resultado es un único paquete de 727 MB (carpeta `int4-int8-v2`) que reconoce ruso, inglés y el resto de idiomas europeos de Parakeet v3 con puntuación y mayúsculas, algo que la rama rusa original de GigaAM no ofrecía en su versión inicial. La relevancia actual reside en que demuestra que es posible especializar y mejorar un ASR multilingüe sin ningún paso de gradiente, solo con álgebra lineal en espacio cerrado, y desplegarlo en CPU mediante ONNX Runtime con streaming en vivo y texto revisable.

El modelo está pensado para el reconocedor `ParakeetTdtRecognizer` del proyecto VoiceType / SpeechLib y se publica bajo licencia CC-BY-4.0, con 10 idiomas medidos en Common Voice 17 y soporte para los 25 idiomas europeos de Parakeet v3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: tronco compartido Parakeet Ultra (transformer) + pila superior GigaAM-v4 para ruso y pila Parakeet Ultra para el resto, con enrutado por ONNX `If` |
| Parámetros totales | no disponible (modelo base Parakeet-TDT-0.6B-v3 de 0,6 B; tamaño del repo 1,5 GB, descarga de la carpeta v2 727 MB) |
| Parámetros activos | no disponible |
| Longitud de contexto | Ventana de streaming de 5 s a la izquierda y 0,96 s a la derecha, paso de 0,32 s |
| Tipos de cuantización | Parakeet en INT4 (MatMulNBits, bloque 64); GigaAM en INT8 (bloque 128, `accuracy_level` 4) |
| Idiomas soportados | en, ru, de, es, fr, it, nl, pt, pl, el (medidos); hasta 25 idiomas europeos de Parakeet v3 en teoría |
| Licencia | CC-BY-4.0 (componentes: MIT de GigaAM, Apache-2.0) |
| Formato de pesos | ONNX (`encoder-model.onnx`, `decoder_joint-model.onnx`, `nemo128.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje de dos modelos ASR existentes. El tronco compartido son las capas 0 a 19 de Parakeet Ultra (un Parakeet-TDT-0.6B-v3 post-entrenado), cuantizadas en INT4. Sobre la salida de la capa 19 se aplica un identificador de idioma basado en análisis discriminante lineal (LDA) que decide entre ruso y "todo lo demás". Si es ruso, un adaptador ridge (contexto de un frame a cada lado) transforma los frames de Parakeet para que sustituyan la entrada de la capa 10 de GigaAM-v4, y se ejecuta la pila superior de GigaAM (etapas 1 y 2, INT8) con su cabeza RNN-T e2e que produce puntuación y mayúsculas. Para el resto de idiomas, incluido el inglés, se ejecutan las capas 20 a 23 de Parakeet Ultra con su cabeza TDT en INT4. Solo se ejecuta la rama seleccionada gracias al operador `If` de ONNX.

El entrenamiento es completamente libre de gradientes: todos los pasos son en forma cerrada (regresión ridge, LDA, asignación y mínimos cuadrados). El adaptador ridge y el identificador de idioma se ajustaron sobre audio de validación de Common Voice 17 (CC0). Las dos cabezas (TDT a 80 ms por frame y RNN-T a 40 ms) se reconcilian en el grafo del decodificador y comparten un vocabulario fusionado de 8193 piezas de Parakeet más 1024 piezas e2e de GigaAM, con el token blank (id 8192) compartido. Las convoluciones puntuales se reescribieron como MatMul para poder cuantizarlas.

## Capacidades

- Reconocimiento automático del habla en streaming con texto revisable (preview activado).
- Salida con puntuación y mayúsculas en todos los idiomas, incluido el ruso (cabeza e2e de GigaAM).
- Soporte multilingüe para 10 idiomas medidos (en, ru, de, es, fr, it, nl, pt, pl, el) y hasta 25 idiomas europeos de Parakeet v3.
- Identificación de idioma interna en el grafo (LDA sobre frames de la capa 19), sin necesidad de selector externo.
- Ejecución en CPU mediante ONNX Runtime, con RTF de 0,37 en la revisión 2.
- Decodificación TDT (Parakeet) y RNN-T (GigaAM) en un único decodificador con vocabulario fusionado.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada más allá del propio ASR ni modo de razonamiento.

## Casos de uso

- Transcripción en vivo de reuniones y llamadas: el modelo procesa audio en streaming con ventana de 5 s y paso de 0,32 s, y devuelve texto revisable con puntuación y mayúsculas, adecuado para subtitulado o actas en tiempo real en entornos sin GPU.
- Atención al cliente multilingüe: al cubrir 10 idiomas europeos con un único modelo de 727 MB y ejecutarse en CPU, puede integrarse en servidores modestos para transcribir llamadas y alimentar sistemas de análisis de calidad.
- Subtitulado automático de vídeo en plataformas europeas: la salida con puntuación y mayúsculas reduce el postprocesado, y el soporte de 25 idiomas europeos de Parakeet v3 cubre la mayoría de mercados de la UE.
- Transcripción de contenido en ruso: la rama GigaAM reduce el WER en ruso un 40 % respecto a Parakeet cuando se trata la "ё" como "е", lo que la hace adecuada para medios y archivos en ruso.
- Dictado y asistentes de voz en dispositivos de borde: el formato ONNX con cuantización INT4/INT8 y RTF 0,37 permite desplegar en CPU sin GPU dedicada, por ejemplo en estaciones de trabajo o servidores de bajo coste.
- Pipeline de accesibilidad para vídeo y podcast: la transcripción en streaming con texto revisable facilita la generación de transcripciones sincronizadas y búsquedas sobre audio.
- Evaluación comparativa de ASR en investigación: al ser un modelo de fusión sin entrenamiento con scripts de construcción publicados, sirve como referencia reproducible para estudiar técnicas de model merging en ASR.

## Benchmarks y rendimiento

Resultados en Common Voice 17 TEST (250 clips por idioma, streaming, CPU, configuración fija). WER = errores micro-promediados / palabras de referencia.

| Idioma | Rama | WER (estricto) | WER (e/ё plegada) | Notas |
|---|---|---|---|---|
| ru | GigaAM e2e | 5,51 % | 3,19 % | 40 % menos errores que Parakeet con e/ё plegada; nivel con Parakeet en comparación estricta |
| en | Parakeet Ultra | no disponible | no disponible | Comparable al Parakeet Ultra INT4 |
| de, es, fr, it, nl, pt, pl, el | Parakeet Ultra | no disponible | no disponible | Comparable al Parakeet Ultra INT4 |

Datos adicionales: RTF 0,37 en la revisión 2 (frente a 0,57 en la revisión 1). El resto de números por idioma no están desglosados en la información disponible. Los clips de test nunca se usaron para ajustar, afinar ni elegir nada, y todas las cifras provienen de ejecuciones en CPU ociosa.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete descargable ocupa 727 MB (carpeta `int4-int8-v2`); al ejecutarse en CPU con ONNX Runtime, el consumo de memoria es del orden de 1 GB o menos, aunque no se publica una cifra exacta.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU con ONNX Runtime. No se documentan requisitos de GPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM si se ejecuta con ONNX Runtime en modo GPU, aunque no es el escenario previsto.
- Opciones de despliegue: ONNX Runtime mediante `ParakeetTdtRecognizer` del proyecto VoiceType / SpeechLib; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR ONNX).
- Latencia y throughput: RTF 0,37 en CPU ociosa (revisión 2), lo que implica procesar audio más rápido que en tiempo real; el paso de streaming es de 0,32 s con ventana de 5 s a la izquierda y 0,96 s a la derecha.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| alloy-asr-multilingual-onnx (este modelo) | ~0,6 B (base Parakeet) | Streaming 5 s izq. / 0,96 s der. | 10 medidos, hasta 25 europeos | CC-BY-4.0 | ONNX INT4/INT8 | Fusión sin entrenamiento; ruso mejorado con GigaAM |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | 25 europeos | no disponible en la información | no disponible | Modelo base del tronco; sin puntuación/mayúsculas garantizadas en ruso |
| GigaAM-v4 | no disponible | no disponible | ru (principalmente) | MIT | no disponible | Cabeza e2e con puntuación y mayúsculas; rama rusa de este modelo |
| moondream/parakeet-ultra | no disponible | no disponible | no disponible | no disponible | no disponible | Parakeet-TDT-0.6B-v3 post-entrenado; tronco compartido |

Los datos de parámetros, contexto y licencia de los modelos comparables no están completos en la información proporcionada; las celdas "no disponible" reflejan esa ausencia.

## Limitaciones y advertencias

- No soporta idiomas fuera de los 25 europeos de Parakeet v3 (por ejemplo, chino, japonés, árabe o hindi): la rama Parakeet no tiene vocabulario para ellos.
- Solo se midieron 10 idiomas (en, ru, de, es, fr, it, nl, pt, pl, el); el rendimiento en el resto de idiomas europeos de Parakeet v3 no está medido.
- En ruso, la cabeza e2e escribe "ё" donde las referencias de Common Voice suelen escribir "е" (50 de 250 salidas frente a 4 de 250 referencias), lo que infla el WER estricto hasta 5,51 %; con e/ё plegada baja a 3,19 %.
- La revisión 1 (`int4-int8`) se conserva sin cambios y usa la cabeza cruda de GigaAM para en/ru, con minúsculas y sin puntuación; no debe confundirse con la revisión 2.
- El modelo está pensado para el reconocedor `ParakeetTdtRecognizer` de VoiceType / SpeechLib; usarlo fuera de ese entorno puede requerir adaptar el grafo ONNX.
- Las cifras de benchmark provienen de ejecuciones en CPU ociosa y pueden variar con carga del sistema (variación run-to-run).
- Licencia CC-BY-4.0: permite uso comercial con atribución; los componentes tienen licencias MIT (GigaAM) y Apache-2.0, cuyos textos se incluyen en `licenses/`.
- Al ser un modelo ASR, no dispone de razonamiento, tool calling ni capacidades de agente; su riesgo de alucinación se limita a errores de transcripción.
- No se publican datos sobre sesgos por acento, género o dominio; la evaluación se limita a Common Voice 17.

## Enlaces

- Hugging Face: https://huggingface.co/DimQ1/alloy-asr-multilingual-onnx
- Modelo base Parakeet-TDT-0.6B-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Proyecto VoiceType / SpeechLib (scripts de construcción en `tools/converters/Alloy`, `build_multi.py`): no se proporciona URL en la información disponible
- Common Voice 17 (dataset de evaluación, CC0): no se proporciona URL en la información disponible
