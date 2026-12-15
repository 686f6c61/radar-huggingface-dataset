# islomov/gapi-uz-gapiring-v1

## Resumen

Gapiring v1 es un sistema de síntesis de voz (text-to-speech) en uzbeko desarrollado por el usuario islomov, construido sobre el modelo base `kyutai/pocket-tts` de Kyutai y distribuido en formato ONNX. Se ofrece en dos variantes: Gapiring Edge v1 (110M parámetros, unos 117 MB) pensada para ejecutarse en CPU convencional o directamente en navegador mediante WebAssembly, y Gapiring Large v1 (336M parámetros) orientada a servidores o equipos de escritorio con mayor calidad de sonido.

El modelo resuelve la generación de voz en uzbeko con control explícito de rol y estilo de habla: dos voces (`f1` femenina y `m1` masculina), una selección de roles (`operator`, `assistant`, `assistant_formal`, `emotional`) y un conjunto de maneras de hablar que incluye modos emocionales (enfadado, preocupado, cansado, etc.). Emite audio en streaming a 24 kHz mono en float32, lo que permite reproducir mientras se sintetiza.

Es relevante porque el uzbeko es un idioma con pocos recursos en TTS de calidad y este proyecto ofrece despliegue multiplataforma (Python, JavaScript/Node, Android, iOS) sin necesidad de GPU ni de PyTorch, con librerías publicadas (`pip install gapiring`, `npm install gapiring`, Maven y Swift Package). La versión v1 está marcada como obsoleta por el autor en favor de Gapiring v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz basada en Kyutai Pocket TTS (detalles internos no disponibles) |
| Parametros totales | 110M (Edge v1) / 336M (Large v1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (sufijo `_int8` en los grafos ONNX); precisión por defecto no especificada |
| Idiomas soportados | Uzbeko (`uz`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (grafos para onnxruntime y onnxruntime-web) |

## Arquitectura y entrenamiento

El modelo deriva de `kyutai/pocket-tts` y se distribuye como grafos ONNX ejecutables con onnxruntime (Python) y onnxruntime-web (navegador). El repositorio incluye un runtime propio (`runtime/pocket_onnx.py` y `runtime/web/pocket_tts.js`) que gestiona la carga del bundle, la normalización de texto (`--normalize literary`), un léxico de palabras inglesas (`lexicon/en_uz.tsv`) y la síntesis en streaming. La salida se entrega en fragmentos float32 a 24 kHz mono a medida que se generan.

No se han publicado en la información disponible detalles sobre la composición del dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas de ajuste como RLHF o DPO. El control de rol y manera de hablar sugiere un condicionamiento por etiquetas durante el entrenamiento o el ajuste, pero el mecanismo concreto no está documentado. El autor indica que Edge es aproximadamente 2,5 veces más rápido que Large y que Large ofrece un sonido más limpio.

## Capacidades

- Síntesis de voz en uzbeko con dos voces: `f1` (femenina) y `m1` (masculina).
- Control de rol mediante el parámetro `role`: `operator`, `assistant`, `assistant_formal` y `emotional`.
- Control de manera de hablar mediante `manner`, con opciones por rol: `neutral`, `warm`, `cheerful`, `empathetic`, `calm`, `dictation`, `persuasive`, `brisk`, `soothing`, y en el rol `emotional`: `angry`, `upset`, `irritated`, `worried`, `tired`, `sceptical`, `confused`, `hurried`, `joking`, `grateful`, `curious`, `friendly`, `elderly`.
- Dos estilos de asistente: `assistant` (locución viva con pequeñas vacilaciones) y `assistant_formal` (entrega uniforme y medida, para anuncios, menús de voz e instrucciones).
- Streaming de audio: los fragmentos se emiten a medida que se sintetizan (float32, 24 kHz mono).
- Normalización de texto en modo `literary` y diccionario opcional de palabras inglesas.
- Ejecución sin GPU: CPU en Python, WebAssembly en navegador y Node, y paquetes nativos para Android (7.0+) e iOS (15.1+) / macOS 14+ en Apple silicon.
- No se documentan capacidades de visión, audio de entrada, tool calling ni razonamiento multi-paso; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Asistentes de voz en uzbeko para atención al cliente: el rol `assistant` con manera `warm` o `empathetic` permite locuciones naturales en conversaciones de servicio, y el streaming reduce la latencia percibida al empezar a reproducir antes de completar la frase.
- Menús de voz e IVR telefónico: el rol `assistant_formal` con manera `calm` o `dictation` ofrece una entrega uniforme y clara para anuncios, opciones de menú e instrucciones, donde la consistencia importa más que la expresividad.
- Integración en aplicaciones móviles sin conexión: el paquete Android (Edge, unos 100 MB embebidos) y el Swift Package para iOS (unos 150 MB) permiten leer textos en uzbeko en el dispositivo sin red ni servidor, útil en apps de accesibilidad o lectura de notificaciones.
- Lectura de contenido en navegador: el modelo Edge con onnxruntime-web se carga una vez y sintetiza en WebAssembly, adecuado para portales web uzbeko que necesiten leer artículos o formularios sin backend de TTS.
- Locución de avisos y notificaciones en sistemas internos: el modelo Large en servidor con precisión int8 puede generar avisos pregrabados o dinámicos para aplicaciones empresariales, con control de tono mediante `manner`.
- Generación de audio para contenidos formativos o e-learning: la combinación de roles y maneras permite producir narraciones con distintos registros (por ejemplo, `operator` con `persuasive` para módulos comerciales o `assistant_formal` con `dictation` para material técnico).
- Prototipado de interfaces conversacionales en uzbeko: las librerías `gapiring` en Python y JavaScript facilitan integrar TTS en pipelines de agentes o chatbots existentes sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo indica cualitativamente que Edge es aproximadamente 2,5 veces más rápido que Large y que Large ofrece un sonido más limpio; no se aportan métricas objetivas como MOS, WER ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU (Python con onnxruntime) o en navegador (WebAssembly). No se documenta requisito de GPU.
- GPU recomendadas: no disponibles; el proyecto no requiere GPU.
- Cabe en hardware de consumo: sí, en CPU convencional; Edge (117 MB) está pensado para CPU y dispositivos móviles, y Large (346 MB en la distribución de la librería) para servidor o escritorio.
- Opciones de despliegue: onnxruntime en Python (`runtime/pocket_onnx.py`), onnxruntime-web en navegador y Node (`runtime/web/`), librería `gapiring` en Python y npm, paquete Android vía Maven y Swift Package para iOS/macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS ONNX.
- Latencia y throughput: no disponibles de forma numérica; el autor afirma que Edge es unas 2,5 veces más rápida que Large y que ambos emiten audio en streaming a 24 kHz.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos TTS en uzbeko en la información disponible. Como referencia estructural, el propio proyecto ofrece dos variantes internas:

| Modelo | Parametros | Tamano | Enfoque | Licencia |
|---|---|---|---|---|
| Gapiring Edge v1 | 110M | 117 MB | CPU, navegador, movil | CC-BY-4.0 |
| Gapiring Large v1 | 336M | 346 MB (libreria) | Servidor, escritorio | CC-BY-4.0 |
| Gapiring v2 | No disponible | No disponible | Sucesor recomendado por el autor | No disponible |

Alternativas externas de TTS multilingüe o para idiomas de bajos recursos: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Versión obsoleta: el autor marca Gapiring v1 como deprecated y recomienda Gapiring v2; las librerías `gapiring` desde 0.2.0 usan v2 por defecto, y los ficheros de este repositorio solo se mantienen para quien fije `gapiring<0.2`.
- Cobertura lingüística limitada al uzbeko; no se documenta soporte de otros idiomas, y las palabras inglesas se tratan mediante un léxico opcional (`lexicon/en_uz.tsv`).
- No hay métricas objetivas publicadas de calidad (MOS, inteligibilidad, WER), por lo que la evaluación en producción debe hacerse con pruebas propias.
- El control de emociones y maneras depende de etiquetas predefinidas; no se documenta la robustez de estas etiquetas ante textos largos o fuera de dominio.
- Riesgo de pronunciación incorrecta en nombres propios, siglas o extranjerismos no cubiertos por el léxico y la normalización.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos de atribución y las condiciones del modelo base `kyutai/pocket-tts` antes de distribuir productos derivados.
- El tamaño del repositorio (2,1 GB) incluye grafos, runtimes y artefactos para varias plataformas; el despliegue debe seleccionar solo los bundles necesarios.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/islomov/gapi-uz-gapiring-v1
- Gapiring v2 (sucesor recomendado): https://huggingface.co/islomov/gapi-uz-gapiring-v2
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Demo Space (Edge en navegador): `islomov/gapi-uz-gapiring-v1` (referenciado en la model card)
- Paquete iOS (Swift Package): https://github.com/Islomov49/gapiring-ios
- Repositorio Maven para Android: https://huggingface.co/islomov/gapi-uz-gapiring-v1/resolve/main/android/maven
- Librerías: `pip install gapiring`, `npm install gapiring`
