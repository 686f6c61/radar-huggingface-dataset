# akal-lm/Akal-Voice-ID

## Resumen

Akal-Voice-ID es un modelo de síntesis de voz (text-to-speech) en indonesio desarrollado por Muhammad Luqni Baehaqi dentro de la iniciativa Akal LM Research Initiative. Su rasgo diferencial es que está diseñado para ejecutarse íntegramente en CPU, sin GPU ni conexión a internet, sobre el runtime en Rust `pokka-tts` a 24 kHz. Incluye un normalizador de texto específico para indonesio y terminología islámica (moneda, fechas, unidades, citas coránicas) y clonación de voz zero-shot con 5 segundos de audio de referencia.

El repositorio se publicó el 26 de diciembre de 2026 y contiene 0,3 GB de pesos en formato safetensors. La model card describe tres variantes: Mini-ID Q4 (91M, ~105 MB), Mini-ID Q8 (91M, ~162 MB) y un runtime flagship de 421M Q8 (~500 MB) basado en `bgub/pokka`. Solo la variante flagship figura como verificada en producción; las dos Mini-ID se presentan como objetivos de lanzamiento.

Su relevancia reside en el nicho: TTS offline en indonesio para dispositivos edge, atención al cliente local y contenidos islámicos, con licencia Apache-2.0 y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador flow-matching con vocoder Vocos (base `bgub/pokka`), runtime Rust `pokka-tts` |
| Parametros totales | 421M (flagship Q8 verificado); 91M (variantes Mini-ID Q4/Q8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 y Q8 |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 24 kHz |
| Clonacion de voz | Zero-shot con 5–10 s de audio; perfil local `.npy` (~8 KB) |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura abierta `bgub/pokka` (Apache-2.0) con un decodificador de flow-matching y el vocoder Vocos, ejecutado mediante el runtime Rust `pokka-tts`. La model card menciona dos mecanismos de estabilización añadidos: protección anti-silent-collapse (evita que el decodificador produzca audio silencioso en frases cortas) y recorte adaptativo por RMS que elimina el room-tone inicial y final.

En cuanto a datos de entrenamiento, la model card indica que las variantes Mini-ID están orientadas a un ajuste fino sobre `google/fleurs id_id`, pero no se detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni de atención lineal. El autor incluye un paper de investigación (Vol. 6) enlazado desde el repositorio.

## Capacidades

- Síntesis de voz en indonesio a 24 kHz completamente offline y en CPU.
- Normalización de texto para indonesio: moneda Rupiah (`Rp 1.500.000` → "satu juta lima ratus ribu rupiah"), fechas y zonas horarias (`WIB/WITA/WIT`), unidades técnicas (`°C`, `%`, `ms`, `KB`, `MB`, `GB`).
- Normalización de terminología islámica: citas coránicas (`QS. Al-Baqarah: 255`), hadices (`HR. Bukhari`) y abreviaturas (`SAW`, `SWT`, `RA`, `AS`).
- Clonación de voz zero-shot con 5–10 segundos de audio limpio en `.wav`, `.ogg` o `.mp3`, con almacenamiento del perfil en un archivo `.npy` de ~8 KB.
- Soporte multilingüe limitado a indonesio e inglés (etiqueta de idioma `en` en la model card, sin más detalle).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente local en Indonesia: el normalizador convierte correctamente importes en Rupiah y fechas, y el modelo se ejecuta en CPU sin conexión, lo que permite desplegarlo en mini PC o servidores de bajo coste con datos sensibles que no salen de la instalación.
- Contenido religioso y educativo islámico: la normalización de citas coránicas, hadices y abreviaturas (`SAW`, `SWT`) evita errores de pronunciación en la lectura de pasajes, algo crítico en este dominio.
- Telemetría e IoT: la model card reporta un caso de prueba `iot_telemetry` con RTF de 2,14× en CPU, adecuado para anuncios hablados de temperatura, humedad o estado de dispositivos en entornos sin GPU.
- Sistemas de accesibilidad en kioscos y dispositivos arm/x86: el bundle Q4 de ~105 MB cabe en hardware edge para lectores de pantalla en indonesio sin depender de la nube.
- Clonación de voz para locuciones personalizadas: con 5 segundos de audio de referencia se genera un perfil `.npy` de ~8 KB reutilizable, útil para mantener una voz consistente en contenidos de marca o podcasts.
- Transcripción de datos administrativos a voz: facturas, formularios o notificaciones con cifras y fechas se locutan de forma legible gracias al normalizador de moneda y unidades.

## Benchmarks y rendimiento

La model card reporta una batería de pruebas locales en CPU (0 GPU, 24 kHz) ejecutada con `bench_akal_voice.py`:

| Caso de prueba | Categoría | Duración audio | Tiempo CPU | RTF | RMS | Estado |
|---|---|---|---|---|---|---|
| `short_greeting` | Frase corta | 2,46 s | 1,70 s | 1,45× | 0,1401 | PASS |
| `business_cs_rupiah` | Atención al cliente y Rupiah | 10,36 s | 4,90 s | 2,12× | 0,0978 | PASS |
| `islamic_fiqih` | Contenido islámico | 8,87 s | 4,46 s | 1,99× | 0,1305 | PASS |
| `iot_telemetry` | Telemetría IoT | 8,77 s | 4,10 s | 2,14× | 0,1056 | PASS |
| `very_short` | Respuesta muy corta | 2,28 s | 1,86 s | 1,23× | 0,1045 | PASS |
| `voice_clone_short` | Clonación 5 s | 3,77 s | 5,50 s | 0,68× | 0,1328 | PASS |

Resumen declarado: normalizador 6/6 (100 % PASS), estabilidad de síntesis 6/6 (100 % PASS, 0 % de colapso silencioso) y velocidad media de 1,60× tiempo real, con máximo de 2,14×. Los datos no incluyen MOS, WER ni comparación con otros modelos TTS, por lo que la calidad perceptual no está cuantificada de forma objetiva.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- Bundle flagship verificado (421M Q8): ~500 MB en disco y, presumiblemente, en RAM para la carga de pesos.
- Variantes Mini-ID: ~105 MB (Q4) y ~162 MB (Q8).
- Hardware objetivo: portátiles ligeros, mini PC y dispositivos edge ARM/x86; la model card no recomienda GPU específicas porque no las requiere.
- Despliegue: runtime Rust `pokka-tts`; el repositorio `akal-starter` ofrece CLI (`akal_voice_cli.py`) y UI web local en `http://localhost:8010` vía `run_voice.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: RTF medio 1,60× en CPU (hasta 2,14× en frases largas; 0,68× en clonación de voz). No se publican cifras de latencia por petición ni de throughput concurrente.

## Comparativa con modelos similares

La información disponible no incluye comparaciones con otros sistemas TTS, y no se han encontrado alternativas equivalentes en la búsqueda web (los resultados se refieren a empresas ajenas al modelo). La comparativa interna entre variantes publicadas es la siguiente:

| Variante | Parametros | Bundle | Destino | Estado |
|---|---|---|---|---|
| Akal-Voice-Mini-ID (Q4) | 91M | ~105 MB | Laptop ligera, mini PC, edge ARM/x86 | Objetivo de lanzamiento |
| Akal-Voice-Mini-ID (Q8) | 91M | ~162 MB | Laptop/PC CPU estándar | Objetivo de lanzamiento |
| Akal-Voice-ID Runtime (flagship, Q8) | 421M | ~500 MB | Laptop/PC CPU y servidor local | Verificado en vivo |

Comparativa con terceros como VITS, XTTS v2, Piper o Coqui TTS: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a indonesio e inglés; no hay evaluación pública de la calidad en inglés.
- La model card no documenta sesgos, tamaño del dataset ni evaluación de alucinación (en TTS, errores de pronunciación o prosodia); no hay datos objetivos de MOS o WER.
- La clonación de voz requiere consentimiento del propietario de la voz según la nota ética del autor; sin esa salvaguarda, puede emplearse para suplantación.
- Solo la variante flagship de 421M figura como verificada en producción; las Mini-ID Q4/Q8 de 91M son objetivos de lanzamiento y sus resultados no están avalados por los benchmarks publicados.
- La licencia Apache-2.0 permite uso comercial, pero la arquitectura subyacente `bgub/pokka` y Vocos tienen sus propias atribuciones que conviene revisar.
- Repositorio reciente (creado el 26 de diciembre de 2026) con 127 descargas y 0 likes: no hay historial de mantenimiento ni comunidad que valide la estabilidad a largo plazo.
- El alcance del recuento de parámetros no está verificado, por lo que las cifras de 91M y 421M proceden de la model card y no de un análisis independiente.
- No hay soporte documentado para despliegue en frameworks estándar como vLLM o TGI, lo que limita su integración en infraestructuras existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akal-lm/Akal-Voice-ID
- Demo y galería de voz (Hugging Face Spaces): https://huggingface.co/spaces/akal-lm/Akal-Voice-ID-Demo
- Paper de investigación Vol. 6 (PDF): https://huggingface.co/akal-lm/Akal-Voice-ID/resolve/main/Akal_Vol6_Voice_ID_Research_Paper.pdf
- Muestra de audio: https://huggingface.co/akal-lm/Akal-Voice-ID/resolve/main/samples/sample_intro.ogg
- Studio web local (CLI y UI): https://github.com/luqni/akal-starter/tree/main/voice
- Portal de Akal LM: https://luqni.github.io/akal-lm-web/
- Arquitectura base `bgub/pokka`: no se proporciona URL directa en la información disponible.
