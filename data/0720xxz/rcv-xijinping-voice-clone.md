# 0720xxz/rcv-xijinping-voice-clone

## Resumen

`0720xxz/rcv-xijinping-voice-clone` es un repositorio de pesos de síntesis de voz (TTS) construido sobre GPT-SoVITS V2ProPlus, publicado por el usuario 0720xxz. No es un modelo de lenguaje sino un paquete de checkpoints de clonación de voz: un peso GPT (`wen3-e16.ckpt`) y un peso SoVITS (`Xi_e12_s2292.pth`) que, cargados conjuntamente en GPT-SoVITS, generan audio con la voz de una persona real concreta (Xi Jinping). El repositorio incluye además variantes empaquetadas para Android (GSV Mobile 3.2.1) en formato `.gsvm`, con paquete de CPU y anexo QNN para NPU.

El autor declara explícitamente un uso defensivo: detección de deepfakes, verificación de identidad de voz, antifraude y seguridad de contenidos. El repositorio ocupa 5,4 GB e incluye documentación, muestras WAV de prueba y un fichero `SHA256SUMS.txt`. La relevancia de esta ficha es fundamentalmente evaluativa y de riesgo: se trata de un artefacto de clonación de voz de una figura pública, sin licencia declarada, y con implicaciones legales y éticas que un equipo técnico debe conocer antes de tocarlo.

No hay información sobre arquitectura interna más allá de la pertenencia al framework GPT-SoVITS V2ProPlus, ni sobre datos de entrenamiento cuantificados, ni sobre benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS V2ProPlus (framework de síntesis de voz; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo TTS) |
| Tipos de cuantizacion | no disponible; el repo distribuye `.ckpt`, `.pth`, `.gsvm` y `.qnn.gsvm` |
| Idiomas soportados | no disponible (las muestras de referencia corresponden a voz en chino) |
| Licencia | no disponible |
| Formato de pesos | `.ckpt` (GPT), `.pth` (SoVITS), `.gsvm` y `.qnn.gsvm` (Android), WAV de muestra, `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura del modelo. Por el framework declarado (GPT-SoVITS V2ProPlus), se trata de un sistema TTS de dos etapas: un componente autoregresivo tipo GPT que modela la secuencia de tokens acústicos y un componente SoVITS (variante de VITS) que convierte esas representaciones en audio. Los ficheros entregados son los pesos ajustados para una voz concreta, no un modelo base completo.

El autor indica que el material de entrenamiento procede de discursos públicos y grabaciones audiovisuales, pero no publica número de horas, composición del dataset, ni si hubo etapas de ajuste fino supervisado o preferencias. No se documenta ninguna innovación técnica propia: el valor del repositorio está en los pesos ajustados y en el empaquetado para móvil, no en aportaciones algorítmicas.

## Capacidades

- Síntesis de voz (texto a audio) con la voz clonada de una persona real concreta, mediante GPT-SoVITS V2ProPlus en escritorio.
- Paquete de voz para Android con GSV Mobile 3.2.1: variante de CPU (`Xi_e12.gsvm`) y variante con aceleración NPU vía QNN (`Xi_e12.qnn.gsvm`).
- Anexo de pipeline compartido para NPU (`Dplus_e16-pipeline.qnn.gsvm`), necesario para el modo QNN.
- Ajuste de velocidad de síntesis en escritorio: el autor recomienda escuchar desde 0,75x y comparar con 0,70x, 0,80x y 0,85x; el modo QNN solo admite 1,0x.
- Muestras WAV de prueba incluidas en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada.

## Casos de uso

- Investigación en detección de deepfakes de voz: el paquete permite generar muestras sintéticas etiquetadas con una voz conocida para entrenar y validar clasificadores de audio falso, comparando la señal sintética frente a grabaciones reales.
- Verificación de identidad de voz y antifraude: disponer de una voz sintética de referencia permite calibrar sistemas de autenticación por voz y medir su tasa de falsos positivos ante ataques de clonación.
- Evaluación de sistemas de content safety: equipos de moderación pueden usar el paquete como caso de prueba controlado para comprobar si sus pipelines detectan audio deepfake de una figura pública.
- Auditoría de marcas de agua y trazabilidad de audio: útil para probar si las marcas de agua o metadatos de contenido sintético sobreviven a la conversión y al reempaquetado en móvil.
- Pruebas de despliegue en dispositivo: el empaquetado `.gsvm` con variante QNN permite evaluar latencia y consumo de un modelo TTS en Android con aceleración NPU, sin necesidad de servidor.
- Docencia y concienciación sobre desinformación: generar ejemplos controlados y etiquetados para explicar los riesgos de la clonación de voz, siempre con identificación visible de contenido sintético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 5,4 GB en total, pero incluye documentación, WAV y varios formatos; el tamaño de los pesos cargados simultáneamente no se detalla.
- GPU recomendadas: no disponibles. El autor no indica requisitos de GPU para la ruta de escritorio con GPT-SoVITS V2ProPlus.
- Ejecución en GPU de consumo: no confirmada. Al ser un modelo TTS de tamaño moderado en el ecosistema GPT-SoVITS, es plausible su ejecución en GPU de consumo, pero no hay datos en la información proporcionada.
- Despliegue en escritorio: GPT-SoVITS V2ProPlus, con el entorno de ejecución instalado aparte (el autor indica que el runtime no está incluido).
- Despliegue en móvil: GSV Mobile 3.2.1 en Android, con ruta CPU y ruta NPU mediante QNN; el modo QNN requiere importar el pipeline `Dplus_e16-pipeline.qnn.gsvm` y el anexo de voz correspondiente.
- Latencia y throughput: no disponibles; el modo QNN está limitado a velocidad de síntesis 1,0x.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita, no hay autorización clara para uso comercial ni para redistribución; en la práctica debe tratarse como uso restringido a investigación defensiva.
- Clonación de voz de una persona real y figura pública: el propio autor prohíbe su uso para suplantación, fraude, falsificación de declaraciones o difusión de información falsa, y advierte de que el contenido sintetizado debe etiquetarse conforme a la normativa de contenido sintético (en China, las disposiciones sobre servicios de información de síntesis profunda).
- Riesgo legal y ético elevado: el material de entrenamiento procede de discursos públicos y grabaciones audiovisuales; el autor no acredita permisos de los titulares de derechos y se compromete a retirar el repositorio ante reclamación.
- Riesgo de alucinación y artefactos de audio: no hay evaluación publicada de calidad, inteligibilidad ni estabilidad de la voz; el autor recomienda escuchar a velocidades reducidas, lo que sugiere que la calidad a 1,0x no está garantizada.
- Limitación de idioma: no se documentan idiomas soportados; las muestras disponibles son en chino, por lo que el comportamiento en castellano es desconocido.
- Limitación funcional en móvil: el modo QNN solo admite velocidad 1,0x, lo que restringe el ajuste de prosodia en esa ruta.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: sin validación comunitaria, sin revisión de terceros y sin historial de mantenimiento.
- Riesgo de seguridad de la cadena de suministro: los pesos se distribuyen como ficheros binarios (`.ckpt`, `.pth`, `.gsvm`) y el autor remite a `SHA256SUMS.txt`; conviene verificar hashes antes de cargar cualquier peso en un entorno de producción.
- Advertencia de uso responsable: cualquier despliegue debe limitarse a entornos de investigación controlados, con registro de auditoría y sin exposición pública del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/0720xxz/rcv-xijinping-voice-clone
- Repositorio GitHub mencionado en la model card (documentación, WAV de muestra, `SHA256SUMS.txt`, `GSV-INDEX.md`, `GSV-SPEED.txt`): URL no disponible en la información proporcionada.
- Paper o blog del framework GPT-SoVITS: no disponible en la información proporcionada.
- Demo o espacio asociado: no disponible en la información proporcionada.
