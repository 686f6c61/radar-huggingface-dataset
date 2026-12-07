# aiparkmsg/silero-tts-v5_5-ru

## Resumen

`aiparkmsg/silero-tts-v5_5-ru` es un paquete redistribuido del modelo Silero TTS v5.5 en ruso, preparado por el autor `aiparkmsg` para el motor movil AIPark. No se trata de un checkpoint original de Silero, sino de una reordenacion de los mismos pesos (`v5_5_ru.pt`) fragmentada en tres componentes ejecutables: un modulo TorchScript Lite para la conversion texto-mel, un backbone de vocoder en ExecuTorch con XNNPACK y una cabeza iSTFT en TorchScript Lite. El paquete completo ocupa aproximadamente 215 MB.

El modelo resuelve sintesis de voz en ruso con cinco voces (`aidar`, `baya`, `kseniya`, `eugene`, `xenia`) y salida WAV a 48 kHz, con soporte para tipos de frase (afirmacion, pregunta) y acento lexico mediante marcado `*palabra*`. Su proposito es alimentar el motor `silero-et` de la aplicacion AIPark en Android, donde no es viable cargar un checkpoint PyTorch completo. Es relevante ahora porque demuestra un patron de despliegue de TTS en dispositivos moviles con formatos ligeros (ExecuTorch, TorchScript Lite) y preparacion de texto basada en ONNX.

La licencia es CC BY-NC-SA 4.0, heredada de los modelos de `snakers4/silero-models`, por lo que el uso comercial esta prohibido sin licencia separada de Silero. El paquete no incluye un conjunto ONNX completo del modelo, solo los modulos de preparacion de texto, por lo que no puede ejecutarse en ONNX Runtime de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: texto a mel (TorchScript Lite) + vocoder (ExecuTorch/XNNPACK) con cabeza iSTFT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el pack usa formatos Lite y ExecuTorch, no cuantizacion declarada) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | TorchScript Lite (`.ptl`), ExecuTorch (`.pte`), ONNX (solo preparacion de texto) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el modelo Silero TTS v5.5 para ruso, un sistema de sintesis en dos etapas: un modulo texto a mel-espectrograma (`tts_mel.ptl`, 28,2 MB) y un vocoder dividido en backbone (`backbone.pte`, 53,4 MB, en ExecuTorch con XNNPACK, que consume aproximadamente el 77 % del tiempo de inferencia) y cabeza iSTFT (`head.ptl`, 5,0 MB). La preparacion del texto (acentos, letra "yo", numeros, homografos) se delega a dos modelos ONNX: `silero_stress.onnx` (117,1 MB) y `ngram_core.onnx` (8,2 MB). La salida es PCM a 48 kHz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este paquete no esta en el modelo en si, sino en su empaquetado: division en formatos ligeros para movil, forward con 13 argumentos (11 base mas `typeIds` y `focusMask`), soporte de tipos de frase y acento logico, y un manifiesto `pack.json` con formato 2 que incluye mapa de hablantes y tabla de simbolos.

## Capacidades

- Sintesis de voz en ruso con cinco voces: `aidar`, `baya`, `kseniya`, `eugene`, `xenia`.
- Generacion de audio WAV a 48 kHz (la aplicacion admite tambien 8 y 24 kHz).
- Control de tipo de frase mediante `typeIds` (afirmacion, pregunta, etc.).
- Control de acento lexico mediante marcado `*palabra*` (focus mask).
- Preparacion de texto integrada: acentuacion, conversion de la letra "yo", expansion de numeros y desambiguacion de homografos via modulos ONNX.
- Inferencia en dispositivo movil mediante ExecuTorch con backend XNNPACK.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente de sintesis de voz.
- Capacidad multilingue: solo ruso.

## Casos de uso

- Lectura de textos en aplicaciones Android: el pack esta disenado para cargarse desde el motor `silero-et` de AIPark, permitiendo narrar articulos o notificaciones con cinco voces rusas y control de entonacion por tipo de frase.
- Asistentes de voz en movil sin conexion: al ejecutarse con ExecuTorch/XNNPACK en el dispositivo, permite sintesis local sin enviar texto a servidores, adecuado para escenarios de privacidad.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en ruso con salida a 48 kHz y control de acentos para mejorar la inteligibilidad de nombres propios y terminos tecnicos.
- Audiolibros y contenido narrado: la seleccion entre cinco voces y el marcado de acento permiten generar narraciones con entonacion controlada por frase.
- Avisos y navegacion por voz: la baja latencia del backbone en XNNPACK y la salida configurable a 8/24/48 kHz facilitan anuncios cortos en entornos con recursos limitados.
- Prototipado de interfaces de voz en ruso: el paquete sirve como referencia de integracion de TTS ligero en apps moviles, con verificacion de integridad via `SHA256SUMS` y manifiesto `MANIFEST.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para GPU; el paquete esta orientado a inferencia en dispositivo movil (CPU/NPU via XNNPACK). El tamano del pack es de aproximadamente 215 MB en almacenamiento.
- GPU recomendadas: no disponible; el formato ExecuTorch/XNNPACK no esta pensado para despliegue en A100/H100/RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el diseno es para Android mediante la aplicacion AIPark.
- Opciones de despliegue: aplicacion AIPark (motor `silero-et`); no es compatible con `torch.hub`, Colab ni `snakers4/silero-models` directamente. ONNX Runtime no es viable con este pack porque falta el conjunto ONNX completo del modelo (solo hay modulos de preparacion de texto).
- Latencia y throughput: no disponible; la model card indica que el backbone del vocoder consume aproximadamente el 77 % del tiempo de inferencia, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `aiparkmsg/silero-tts-v5_5-ru` | no disponible | no aplica | ruso | CC BY-NC-SA 4.0 | TorchScript Lite, ExecuTorch, ONNX parcial | Hugging Face (pack movil) |
| Silero TTS v5.5 original (`v5_5_ru.pt`) | no disponible | no aplica | ruso | CC BY-NC-SA 4.0 | PyTorch (`.pt`) | models.silero.ai, `snakers4/silero-models` |
| `aiparkmsg/silero-tts-v5_6-ru` | no disponible | no aplica | ruso | no disponible en la informacion | ONNX completo | Hugging Face (pack movil) |

La diferencia principal frente al checkpoint original es el formato: el original se ejecuta con PyTorch y `torch.hub`, mientras que este pack esta fragmentado para el motor movil AIPark y no funciona fuera de el. El pack `v5_6-ru` del mismo autor incluye el conjunto ONNX completo, lo que permite ejecucion en ONNX Runtime, capacidad de la que carece este `v5_5-ru`.

## Limitaciones y advertencias

- Solo soporta ruso; no hay capacidades multilingues.
- No es un checkpoint original: no funciona con `snakers4/silero-models`, Colab ni `torch.hub`; requiere el motor `silero-et` de AIPark.
- No incluye el conjunto ONNX completo, por lo que el motor ONNX de v5.5 esta deshabilitado en la aplicacion; para ONNX hay que usar `silero-tts-v5_6-ru`.
- Requiere descargar el repositorio completo (aproximadamente 215 MB) y respetar la estructura de directorios; no funciona por archivos sueltos ni con renombrados.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin licencia separada de Silero; las obras derivadas deben distribuirse bajo la misma licencia y con atribucion a Silero Team.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la sintesis puede producir pronunciaciones incorrectas en palabras no cubiertas por los modulos de acentuacion y homografos.
- Sesgos: no disponibles en la informacion proporcionada; al ser un modelo de voz, puede reflejar sesgos de los datos de entrenamiento originales de Silero, no documentados aqui.
- Dependencia de ficheros auxiliares: si falta cualquiera de los seis archivos obligatorios (`pack.json`, `tts_mel.ptl`, `backbone.pte`, `head.ptl`, `onnx/silero_stress.onnx`, `onnx/ngram_core.onnx`), el motor rechaza la carga (partial-load).
- No apto para produccion en servidor ni para pipelines de CI/CD de generacion de codigo; su ambito es la sintesis de voz en movil.

## Enlaces

- Hugging Face: https://huggingface.co/aiparkmsg/silero-tts-v5_5-ru
- Repositorio upstream de Silero: https://github.com/snakers4/silero-models
- Licencia upstream: https://github.com/snakers4/silero-models/blob/master/LICENSE
- Pesos originales v5.5 ruso: https://models.silero.ai/models/tts/ru/v5_5_ru.pt
- Pack con ONNX completo (mismo autor): https://huggingface.co/aiparkmsg/silero-tts-v5_6-ru
