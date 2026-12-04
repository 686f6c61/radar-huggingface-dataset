# changh95/Kokoro-82M

## Resumen

Kokoro-82M es un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por hexgrad, basado en la arquitectura StyleTTS 2 con un vocoder iSTFTNet. Con solo 82 millones de parámetros, genera audio a 24 kHz con 54 voces en 9 idiomas, lo que lo sitúa como una alternativa extremadamente ligera frente a los modelos TTS de gran escala. La versión empaquetada en este repositorio es un port de terceros realizado por changh95 para hardware Tenstorrent p150, sin modificar los pesos originales.

El interés de esta ficha radica en que muestra un caso de despliegue de un modelo TTS pequeño sobre aceleradores específicos (Tenstorrent), con optimizaciones a nivel de kernel: las recurrencias LSTM bidireccionales se ejecutan como megakernel persistente en 16 núcleos, y las operaciones AdaIN y activaciones se fusionan en kernels únicos. El resultado es un servidor HTTP con endpoint compatible con OpenAI para síntesis de voz de baja latencia.

La relevancia actual está en la combinación de un modelo TTS de código abierto con licencia Apache 2.0, tamaño reducido (1,1 GB de repositorio, ~0,4 GB de pesos y voces) y soporte multilingüe (inglés americano y británico, español, francés, hindi, italiano, portugués brasileño, japonés y mandarín), lo que lo hace atractivo para interfaces de voz, accesibilidad y lectura en voz alta en entornos con hardware especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 con vocoder iSTFTNet; encoder de fonemas ALBERT, predictor de duración (LSTM bidireccional), contornos de pitch y energía, decoder condicionado por estilo y vocoder iSTFTNet con fuente armónica-más-ruido |
| Parametros totales | 82 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; límite de 510 fonemas por fragmento (hasta 20.000 caracteres por petición, `KOKORO_MAX_CHARS`) |
| Tipos de cuantizacion | no disponible (los pesos se usan sin modificar; el port no documenta cuantización) |
| Idiomas soportados | 9 idiomas: inglés americano (a), inglés británico (b), español (e), francés (f), hindi (h), italiano (i), portugués brasileño (p), japonés (j), mandarín (z) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos descargados del repositorio original de hexgrad; el contenedor usa caché de tt-model) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS 2: el texto se convierte a fonemas en el host mediante misaki (G2P), se divide en fragmentos de como máximo 510 fonemas (o por frase en modo streaming) y cada fragmento se sintetiza en una pasada. El pipeline incluye un encoder de fonemas ALBERT, un predictor de duración basado en LSTM bidireccionales, contornos de pitch y energía, un decoder condicionado por estilo y un vocoder iSTFTNet con fuente armónica-más-ruido. La excitación armónica-más-ruido con su STFT y la STFT inversa se ejecutan en la CPU del host.

En este port para Tenstorrent p150, las seis recurrencias LSTM bidireccionales se ejecutan como un megakernel persistente (MK-RNN: 16 núcleos, pesos recurrentes residentes en L1, estado oculto intercambiado por multicast NoC en cada paso). Cada operación AdaIN + snake / LeakyReLU de las redes de prosodia, decoder y vocoder se fusiona en un único kernel (MK-NORM). ALBERT, las convoluciones y las proyecciones se ejecutan con operaciones tt-nn; cada fragmento reproduce cuatro trazas capturadas al arranque (lado texto por bucket de tokens, prosodia/decoder/vocoder por bucket de frames). No se documentan en la información disponible los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO); la model card remite a la model card original de hexgrad para esos datos.

## Capacidades

- Síntesis de voz a 24 kHz con 54 voces en 9 idiomas.
- Mezcla de voces por petición: mezcla equitativa (`af_bella,af_sky`) o ponderada (`af_bella:0.7,af_sky:0.3`), hasta 8 voces.
- Ajuste de velocidad entre 0,25 y 4,0.
- Timestamps a nivel de palabra para peticiones en inglés.
- Streaming por frases: el audio se reproduce mientras se sintetiza el resto.
- Endpoint compatible con OpenAI `POST /v1/audio/speech` (campos `model`, `input`, `voice`, `response_format`, `speed`, `stream_format`) y ruta nativa `POST /tts`.
- Endpoints auxiliares: `GET /voices` (lista las 54 voces), `GET /health`, `GET /info` (motores, configuración, dispositivo, límites, valores por defecto) y `GET /v1/models`.
- Entrada de texto (hasta 20.000 caracteres) o fonemas crudos (máximo 510 por línea).
- Semilla y ruido configurables para reproducibilidad.
- No expone una API de chat compatible con OpenAI; la forma de petición y respuesta es la propia del modelo.

## Casos de uso

- Interfaces de voz de baja latencia: el modelo sintetiza cada fragmento en una pasada y permite streaming por frases, lo que encaja en asistentes conversacionales donde la respuesta hablada debe empezar antes de completar el texto.
- Lectura en voz alta de documentos largos: admite hasta 20.000 caracteres por petición y divide automáticamente en fragmentos de 510 fonemas, adecuado para artículos, informes o libros.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual o dificultades de lectura, con 54 voces y velocidad ajustable entre 0,25 y 4,0.
- Localización de contenido multilingüe: un mismo pipeline puede generar audio en español, francés, italiano, portugués brasileño, hindi, japonés, mandarín e inglés americano y británico, útil para doblaje o versiones regionales.
- Generación de audio para formación y e-learning: timestamps a nivel de palabra en inglés para sincronizar subtítulos o resaltado de texto con el audio.
- Integración en pipelines de CI/CD o herramientas de desarrollo: el servidor HTTP con endpoint compatible con OpenAI permite sustituir un servicio TTS en la nube por uno local sobre Tenstorrent p150, con mezcla de voces para pruebas A/B.
- Prototipado de voces personalizadas: la mezcla ponderada de hasta 8 voces por petición permite explorar timbres sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del port no incluye métricas objetivas (MOS, WER, latencia medida) ni comparaciones numéricas con otros modelos TTS. Los únicos datos de rendimiento documentados son operativos: el primer arranque compila unos 6.000 kernels de dispositivo en la caché de tt-model (33 minutos en un host de 8 núcleos con carga ~20); los arranques posteriores reutilizan la caché y tardan unos 90 segundos en el perfil `default` y unos 10 minutos en el perfil `ttnn`.

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent p150 (el port no está pensado para GPU convencionales).
- Espacio en disco: unos 0,4 GB para los pesos y los 54 paquetes de voz, más la imagen de contenedor.
- VRAM estimada: no disponible; el modelo usa memoria del dispositivo p150 y caché de tt-model, pero no se documenta el consumo exacto.
- GPU recomendadas: no aplica; el port requiere Tenstorrent p150. Para ejecución en GPU convencional habría que usar el repositorio original de hexgrad/kokoro, no este paquete.
- ¿Cabe en GPU de consumo? No disponible para este port; el modelo original de 82 M de parámetros es apto para hardware modesto, pero esta ficha no documenta cifras.
- Opciones de despliegue: `tt serve changh95/Kokoro-82M` (Tenstorrent CLI) o `tt-model serve changh95/Kokoro-82M`; servidor HTTP propio en el puerto 20000 (o el siguiente libre). Perfiles de servicio: `default` (megakernels, menor latencia), `ttnn` (referencia A/B, recurrencias en CPU del host) y `cpu` (referencia fp32 limpia en CPU, sin trabajo en dispositivo, lenta).
- Latencia y throughput: no se publican cifras de latencia por petición ni de throughput; solo los tiempos de arranque mencionados arriba.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos TTS comparables (parámetros, contexto, rendimiento, licencia o disponibilidad) que permitan una comparación rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Es un port de terceros, no afiliado ni respaldado por hexgrad; los pesos son los originales sin modificar, pero el comportamiento del servidor y los kernels es responsabilidad del autor del port.
- El endpoint no es una API de chat compatible con OpenAI; solo `POST /v1/audio/speech` sigue el esquema de OpenAI. Las formas de petición y respuesta de la ruta nativa son propias del modelo.
- Límite de 510 fonemas por fragmento y de 20.000 caracteres por petición; textos más largos deben trocearse.
- El primer arranque es lento (unos 33 minutos en un host de 8 núcleos) por la compilación de kernels; hay que prever un timeout de readiness de ese orden.
- Dependencia de hardware específico (Tenstorrent p150); no es desplegable en GPU convencionales sin recurrir al repositorio original.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo TTS, puede heredar sesgos de las voces y datos de entrenamiento originales, pero no se detallan.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero la síntesis puede producir pronunciaciones incorrectas en palabras ambiguas o fuera del vocabulario fonético; no se documenta una evaluación de errores de pronunciación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia de los paquetes de voz y del código original de hexgrad.
- El modelo está pensado para una secuencia de audio a la vez (una emisión por vez según la model card); no se documenta concurrencia ni escalado multi-stream.
- Idiomas: aunque soporta 9 idiomas, no se detalla la calidad relativa por idioma ni la cobertura de voces por idioma.

## Enlaces

- Repositorio del port: https://huggingface.co/changh95/Kokoro-82M
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- Código oficial: https://github.com/hexgrad/kokoro
- G2P misaki: https://github.com/hexgrad/misaki
- Arquitectura StyleTTS 2: https://github.com/yl4579/StyleTTS2
- Paper iSTFTNet: https://arxiv.org/abs/2203.02395
- Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
