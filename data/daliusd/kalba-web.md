# daliusd/kalba-web

## Resumen

kalba-web es un repositorio de artefactos ONNX derivados, publicado por daliusd, que agrupa los pesos que la aplicación web Kalba descarga para ejecutarse íntegramente en el navegador del visitante sin enviar datos a un servidor. Incluye dos piezas: un acentuador léxico para lituano (`accent.q4.onnx`) y un modelo de síntesis de voz (`sau.onnx`), ambos en formato ONNX para su ejecución con onnxruntime-web.

El acentuador deriva de kristijonas/banano-kirtis-v2 (XLM-RoBERTa-large, 2,2 GB en su versión original) y ha sido comprimido: pesos del encoder a 4 bits, embeddings a 8 bits y vocabulario reducido de 250.002 a 28.685 piezas. El modelo de voz deriva de daliusd/lt_LT-sau-medium sin cambios de pesos, con la adición de una entrada `dur_scale` que escala la duración de cada fonema. El tablero es relevante como ejemplo de despliegue TTS y etiquetado de estrés silábico 100% en cliente, lo que elimina costes de inferencia y problemas de privacidad.

El repositorio ocupa 0,3 GB y está licenciado de forma mixta: cada archivo tiene su propia licencia. No consta información sobre arquitectura interna de ambos modelos más allá del tipo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (XLM-RoBERTa-large) para el acentuador; arquitectura del sintetizador no detallada, derivada de daliusd/lt_LT-sau-medium |
| Parametros totales | No disponible (el modelo base del acentuador tiene ~560M; los pesos están cuantizados a 4/8 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (encoder del acentuador), 8 bits (embeddings) |
| Idiomas soportados | Lituano (lt) |
| Licencia | Mixta: CC BY 4.0 (`accent.q4.onnx`, `accent.vocab.json`), CC BY-SA 4.0 (`lexicon.tsv.gz`), NewGenLTU OpenRAIL-D 1.0 (`sau.onnx`) |
| Formato de pesos | ONNX (ejecución con onnxruntime-web) |

## Arquitectura y entrenamiento

El acentuador procede de kristijonas/banano-kirtis-v2, un modelo basado en XLM-RoBERTa-large de 2,2 GB. La compresión aplicada reduce pesos del encoder a 4 bits, embeddings a 8 bits y recorta el vocabulario del tokenizador de 250.002 a 28.685 piezas; los scripts de conversión se publican en el directorio `tools/` del repositorio GitHub de Kalba. No se detallan en la información disponible el dataset de entrenamiento, los tokens vistos ni técnicas de ajuste (RLHF/DPO).

El sintetizador de voz es una derivación de daliusd/lt_LT-sau-medium (esquema TTS de Coqui/SAU) a la que se ha añadido una entrada ONNX adicional `dur_scale` que actúa como factor sobre la duración de cada fonema, modificando el habla sin cambiar los pesos. La conversión permite cargar el modelo con onnxruntime-web y ejecutarlo en el navegador. No hay detalles adicionales sobre entrenamiento o innovaciones técnicas en la información disponible.

## Capacidades

- Marcado de acentuación léxica (kirtis) en texto lituano: asigna estrés silábico a las palabras.
- Síntesis de voz (TTS) en lituano a partir de texto/fonemas, con control de velocidad mediante `dur_scale`.
- Ejecución 100% en el navegador mediante onnxruntime-web, sin llamadas a servidor.
- Aplicación y combinación con un lexicón precompilado (`lexicon.tsv.gz`) que cubre acentuación de palabras.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no, solo lituano.

## Casos de uso

- Acentuación automática en editores web: el modelo recibe texto lituano y devuelve las palabras con la marca de estrés; los 0,3 GB totales permiten dar de alta la aplicación y descargar los pesos bajo demanda desde el navegador.
- Práctica de pronunciación en educación de lituano: combinar el acentuador con el sintetizador (`sau.onnx`) en una app que resalta la sílaba tónica y la lee en voz alta al estudiante.
- Accesibilidad web en sitios lituanos: leer artículos completos en voz alta en el cliente evitando enviar texto a terceros y sin costes de inferencia por petición.
- Audioguías o marcadores en el navegador: generar audio bajo demanda con `dur_scale` ajustado al ritmo del narrador deseado, sin servidor backend.
- Pruebas de calidad de dicción y ritmo: generar el mismo texto con distintos valores de `dur_scale` para corpus comparables y evaluar la naturalidad del habla en lituano.
- Prototipado offline: desarrollo de extensiones o PWA que funcionan sin conexión una vez descargados los modelos, útil en entornos con red intermitente.
- Normalización de texto para pipelines lingüísticos: generar versiones acentuadas de corpus lituanos (por ejemplo, subtítulos) antes de analizarlos morfológicamente.
- Demostraciones de TTS en navegador para portales de prensa con lectura de artículos y modo privado sin subida de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato publicado en la model card es la precisión de acentuación sobre dos muestras de 500 frases revisadas: 96,8 % y 97,5 % con `accent.q4.onnx` y el lexicón; 98,2 % con los dos modelos lituanos de tamaño completo.

## Requisitos de hardware

- Tamaño del repositorio: 0,3 GB en disco; el acentuador `accent.q4.onnx` en 4/8 bits y el sintetizador `sau.onnx` (tamaño individual no especificado).
- Inferencia 100% en CPU vía onnxruntime-web (WebAssembly/WebGPU) dentro del navegador; no requiere GPU dedicada.
- Apta para cualquier ordenador personal o portátil moderno con navegador compatible con WebAssembly; el punto crítico es la memoria del navegador, no la VRAM.
- Despliegue: cualquier CDN estática más un frontend que ejecute onnxruntime-web; no aplica vLLM, llama.cpp, Ollama ni TGI porque los artefactos son ONNX para el navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Si se quiere ejecutar con servidor Python, puede usarse onnxruntime estándar; no consta script de despliegue.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamaño | Licencia | Contexto |
|---|---|---|---|---|---|
| kalba-web | ONNX derivado (acentuador + TTS lituano) | XLM-RoBERTa-large y lt_LT-sau-medium | 0,3 GB en repo | Mixta (CC BY, CC BY-SA, OpenRAIL-D) | No disponible |
| kristijonas/banano-kirtis-v2 | Modelo original de acentuación lituana | XLM-RoBERTa-large | 2,2 GB | No disponible en la ficha | No disponible |
| daliusd/lt_LT-sau-medium | Modelo TTS lituano original | SAU | No disponible | OpenRAIL-D 1.0 | No disponible |
| kirtis (lexicón) | Herramienta de acentuación por reglas/lexicón | — | No disponible | CC BY-SA | No aplica |

No se dispone de otros modelos comparables lituanos de TTS+acentuación en la información disponible; la comparativa se limita a los modelos de origen.

## Limitaciones y advertencias

- Solo cubre lituano (lt); no es un modelo multilingüe.
- La voz es sintética y su licencia (NewGenLTU OpenRAIL-D 1.0) restringe ciertos usos; el audio publicado debe declararse como generado por IA.
- Licencias mixtas por archivo: revisar el archivo que vaya a distribuirse; `lexicon.tsv.gz` es CC BY-SA 4.0 y obliga a compartir derivados con la misma licencia.
- Los modelos son copias reducidas derivadas; para usos fuera de la web Kalba el autor recomienda emplear los modelos originales.
- El acentuador ha perdido piezas de vocabulario (de 250.002 a 28.685) y cuantiza a 4/8 bits; la precisión puede degradarse con vocabulario fuera de la tabla y no hay benchmarks independientes.
- Posible riesgo de alucinación en la acentuación de palabras raras o neologismos no cubiertos por el lexicón.
- No consta longitud máxima de entrada utilizable por el acentuador ni la expresión concreta del sintetizador (límite de caracteres por frase).
- Directorio con 0 descargas y 0 likes; el proyecto puede tener bajo mantenimiento externo y los scripts de conversión viven en GitHub `tools/`.

## Enlaces

- Hugging Face: https://huggingface.co/daliusd/kalba-web
- Modelo base del acentuador: https://huggingface.co/kristijonas/banano-kirtis-v2
- Modelo base del TTS: https://huggingface.co/daliusd/lt_LT-sau-medium
- Aplicación y scripts: https://github.com/daliusd/kalba
- Herramienta kirtis: https://github.com/Algiras/kirtis
- Dataset lt-stressed-corpus: https://huggingface.co/datasets/meldynamics/lt-stressed-corpus
- Diccionario lituano en kaikki.org: https://kaikki.org/dictionary/Lithuanian/
- Dataset g2p-lt-lexicon: https://huggingface.co/datasets/svogunas/g2p-lt-lexicon
- Licencia OpenRAIL-D del TTS: https://huggingface.co/daliusd/kalba-web/blob/main/LICENSE-sau
