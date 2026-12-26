# akal-lm/Akal-Voice-ID

## Resumen

Akal-Voice-ID es un sistema de síntesis de voz (text-to-speech) en indonesio desarrollado por Akal LM Research Initiative, diseñado para ejecutarse íntegramente en CPU sin GPU ni conexión a internet. Se apoya en el runtime en Rust `pokka-tts` y en un vocoder Vocos, con una arquitectura de decodificación basada en flow-matching. El modelo soluciona la conversión de texto a audio en escenarios de edge computing y entornos con recursos limitados, donde no hay aceleración gráfica disponible.

Su rasgo diferencial es la inclusión de un normalizador de texto para indonesio y terminología islámica (divisas Rupiah, fechas, zonas horarias WIB/WITA/WIT, unidades técnico-científicas y citas coránicas como QS. o HR.), junto con clonación de voz zero-shot a partir de un clip de 5 a 10 segundos que se almacena como perfil local `.npy` de unos 8 KB. Está publicado bajo licencia Apache-2.0 en Hugging Face, con soporte declarado de indonesio e inglés.

El repositorio ocupa 0,1 GB. La model card describe varias variantes (Mini-ID Q4 y Q8 de 91M de parámetros, y un runtime flagship de 421M en Q8), aunque la ficha del repositorio indica que el recuento de parámetros no está verificado, por lo que las cifras de tamaño deben tomarse como orientativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con decodificador flow-matching y vocoder Vocos sobre runtime Rust `pokka-tts` (arquitectura base `bgub/pokka`) |
| Parametros totales | 91M (variantes Mini-ID) y 421M (runtime flagship baseline), segun la model card; no verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (Mini-ID), Q8 (Mini-ID y runtime flagship) |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema combina un decodificador de flow-matching para la generacion de audio con un vocoder Vocos que produce muestras a 24 kHz, ejecutado sobre el runtime `pokka-tts` escrito en Rust (Apache-2.0). La model card indica que la variante Mini-ID se ha entrenado mediante fine-tuning sobre `google/fleurs id_id`; no se especifican el numero de tokens, la composicion completa del dataset ni si se aplicaron etapas de RLHF o DPO.

Entre las innovaciones tecnicas descritas destacan un mecanismo de proteccion anti-silent-collapse que evita que el decodificador flow-matching genere audio silencioso en frases cortas, y un ajuste adaptativo de RMS que recorta de forma automatica el room-tone inicial y final. La clonacion de voz zero-shot opera con clips de 5 a 10 segundos en formato `.wav`, `.ogg` o `.mp3`, guardando un perfil `.npy` de aproximadamente 8 KB en disco.

## Capacidades

- Sintesis de voz (text-to-speech) offline a 24 kHz en CPU, sin GPU ni internet.
- Normalizador de texto en indonesio con cobertura de divisas Rupiah (`Rp 1.500.000`), fechas y zonas horarias (WIB, WITA, WIT), unidades tecnicas (`°C`, `%`, `ms`, `KB`, `MB`, `GB`) y citas o terminos islamicos (QS., HR., SAW, SWT, RA, AS).
- Clonacion de voz zero-shot a partir de un clip limpio de 5 a 10 segundos, con perfiles reutilizables en disco.
- Estabilidad de sintesis con 0% de silent collapse segun las pruebas descritas.
- Soporte de bilingue indonesio-ingles en los tags del modelo.
- No se declaran capacidades de tool calling, razonamiento multi-paso, vision ni audio de salida adicionales.

## Casos de uso

- Atencion al cliente automatica en indonesio: el modelo puede leer respuestas con importes en Rupiah, fechas y porcentajes correctamente verbalizados, evitando errores tipicos de sintesis en textos de negocio.
- Automatizacion de telemetria IoT: convierte lecturas de sensores (`28°C`, `65%`, `ms`, `KB`) en avisos hablados en dispositivos edge x86 o ARM sin GPU.
- Aplicaciones de estudio religioso y contenido islamico: el normalizador interpreta correctamente referencias como QS. Al-Baqarah: 255 o HR. Bukhari al verbalizar las citas.
- Avisos y notificaciones de voz en sistemas locales: la ejecucion offline en CPU permite integrarlo en entornos sin acceso a la nube o con requisitos de privacidad estrictos.
- Clonacion de voz para accesibilidad o personalizacion: con 5 a 10 segundos de muestra se puede generar una voz personalizada estable para narrar documentos propios.
- Narracion de contenidos en aplicaciones de escritorio o minipc ligeros: la variante Mini-ID Q4, de unos 105 MB, cabe en equipos modestos y puede generar audio en tiempo real (1,23x a 2,14x RT segun las pruebas de la model card).
- Interfaces de voz locales a traves de la CLI o la Web UI de `akal-starter` en el puerto 8010, sin dependencias externas.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a un benchmark local en CPU (0 GPU, 24 kHz) sobre seis escenarios:

| Caso de prueba | Categoria | Duracion audio | Tiempo CPU | RTF | RMS | Estado |
|---|---|---|---|---|---|---|
| `short_greeting` | Frase corta | 2,46 s | 1,70 s | 1,45x RT | 0,1401 | PASS |
| `business_cs_rupiah` | Atencion al cliente y Rupiah | 10,36 s | 4,90 s | 2,12x RT | 0,0978 | PASS |
| `islamic_fiqih` | Contenido islamico | 8,87 s | 4,46 s | 1,99x RT | 0,1305 | PASS |
| `iot_telemetry` | Telemetria IoT | 8,77 s | 4,10 s | 2,14x RT | 0,1056 | PASS |
| `very_short` | Respuesta corta | 2,28 s | 1,86 s | 1,23x RT | 0,1045 | PASS |
| `voice_clone_short` | Clonacion 5 s | 3,77 s | 5,50 s | 0,68x RT | 0,1328 | PASS |

Resumen declarado por el autor: normalizador indonesio 6/6 (100%), estabilidad de sintesis 6/6 (100%) con 0% de silent collapse y velocidad media en CPU de 1,60x tiempo real, con picos de 2,14x RT. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con 0 GPU; el runtime `pokka-tts` en Rust esta orientado a CPU-first.
- Tamanos de bundle segun la model card: Mini-ID Q4 ~105 MB, Mini-ID Q8 ~162 MB y runtime flagship 421M Q8 ~500 MB. El tamano del repositorio en Hugging Face es de 0,1 GB.
- Cabe en cualquier equipo consumidor, incluidos portatiles ligeros, minipc y placas edge ARM/x86, dado el tamano de los bundles y la ausencia de requisito de GPU.
- Opciones de despliegue documentadas: CLI `akal_voice_cli.py` y Web UI local del paquete `akal-starter` en `http://localhost:8010`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: entre 1,23x y 2,14x RT en sintesis y 0,68x RT en el caso de clonacion de 5 segundos, sobre el equipo de pruebas del autor (caracteristicas no especificadas).
- No se detalla VRAM porque no aplica; el pipeline es de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Akal-Voice-ID | 91M (Mini) / 421M (flagship), segun model card | no disponible | indonesio, ingles | Apache-2.0 | TTS offline en CPU con clonacion zero-shot |
| bgub/pokka | no disponible | no disponible | no disponible | Apache-2.0 | Arquitectura base sobre la que se construye Akal-Voice-ID |
| google/fleurs id_id | no disponible | no disponible | indonesio | dataset (no disponible en la informacion) | Dataset empleado para fine-tuning de Mini-ID |

No se han proporcionado resultados comparativos frente a otros modelos TTS de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado segun la propia ficha de Hugging Face; las cifras de 91M y 421M proceden de la model card y deben confirmarse antes de dimensionar despliegues.
- El modelo declara soporte de indonesio e ingles, pero los benchmarks y el normalizador son especificos de indonesio; el rendimiento en ingles no esta cuantificado.
- La clonacion de voz conlleva riesgo de uso indebido; el autor exige consentimiento expreso del propietario de la voz original.
- No se documentan sesgos, tasas de alucinacion ni calidad subjetiva (MOS) del audio.
- No se especifican los datos de entrenamiento completos ni las caracteristicas del hardware donde se ejecutaron las pruebas, por lo que los RTF medidos pueden no trasladarse a otros equipos.
- La licencia Apache-2.0 permite uso comercial, pero hereda condiciones de las dependencias (`pokka-tts` y Vocos, ambas Apache-2.0); revisar atribuciones.
- El modelo se ha publicado el 26 de diciembre de 2026 con 0 descargas y 0 likes, por lo que no existe validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/akal-lm/Akal-Voice-ID
- Repositorio akal-starter: https://github.com/luqni/akal-starter
- Portal del proyecto: https://luqni.github.io/akal-lm-web/
- Arquitectura base `bgub/pokka`: https://huggingface.co/bgub/pokka (referencia citada en la model card)
- Dataset `google/fleurs id_id`: referencia citada en la model card como fuente de fine-tuning
