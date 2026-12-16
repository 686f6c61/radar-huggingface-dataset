# AEmotionStudio/ace-music-v1-flash-models

## Resumen

ACE Music v1 Flash es un modelo generativo de música desarrollado por ACE Music (TimeDomain, Inc.) que convierte texto y letras en canciones completas de audio estéreo a 48 kHz. El sistema combina tres componentes: un modelo de lenguaje que escribe el plan, la partitura y los tokens musicales; un diffusion transformer (DiT) que transforma esos tokens en latentes; y un decoder que convierte los latentes en audio. El repositorio aquí descrito es un espejo no oficial mantenido por Æmotion Studio para su estación de trabajo Mæstræa.

El modelo es relevante porque cubre el pipeline completo de generación musical (texto a música y letras a canción) con streaming de audio mientras se escribe la canción, lo que permite reproducción progresiva sin esperar a que termine la generación. El espejo incluye los pesos en bf16 del LM, el DiT y el decoder, con un tamaño total de repositorio de 10,5 GB.

La licencia es la ACE Music v1 Flash Community License, que permite uso comercial por debajo de 500.000 USD de ingresos anuales y exige atribución visible a ACE Music.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: LM autorregresivo + diffusion transformer (DiT) + decoder de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el espejo; upstream ofrece lm-int8, lm-int4, lm-fp8, lm-mxfp8; empaquetado a int8 al cargar en Mæstræa |
| Idiomas soportados | no disponible |
| Licencia | ACE Music v1 Flash Community License (codigo Apache 2.0) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

ACE Music v1 Flash se organiza en tres modulos encadenados. El primero, en `lm/`, es un modelo de lenguaje en bf16 que genera el plan de la cancion, la partitura y los tokens musicales. El segundo, en `dit/`, es un diffusion transformer que convierte esos tokens musicales en latentes e incluye el tokenizer de su text encoder. El tercero, en `decoder/`, transforma los latentes en audio estéreo a 48 kHz. El repositorio tambien incluye un `config.json` de nivel superior de upstream.

El espejo es byte a byte identico a upstream en el commit `5d871e92f030e22ff9f2f8b1c61c78ffc7de6549`. No se incluyen los checkpoints cuantizados del LM (`lm-int8/`, `lm-int4/`, `lm-fp8/`, `lm-mxfp8/`), el modelo `drafter/` (decodificacion especulativa) ni la carpeta `assets/`. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de musica a partir de texto (text-to-music).
- Generacion de canciones a partir de letras (lyrics-to-song).
- Generacion condicionada por partitura (score) o sin ella.
- Streaming de audio mientras la cancion se escribe, con reproduccion progresiva.
- Salida de audio estéreo a 48 kHz mediante el decoder.
- No consta soporte de tool calling, function calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- **Prototipado musical rapido**: un compositor introduce una descripcion textual o unas letras y obtiene una cancion completa en estéreo a 48 kHz para evaluar ideas antes de producir.
- **Generacion de bandas sonoras para video**: con el pipeline texto-a-musica, se generan pistas de 60 s, 3 min o 6 min que se pueden montar directamente en editores de video.
- **Integracion en estaciones de trabajo de IA**: el espejo esta pensado para la ruta AI > Create > ACE Music Flash de Mæstræa, lo que permite generar canciones desde una aplicacion local con una RTX 4070 de 12 GB.
- **Aplicaciones de karaoke o demos con letras**: el modo lyrics-to-song convierte letras en una cancion cantada, util para maquetas vocales o demostraciones.
- **Generacion condicionada por partitura**: cuando se dispone de una partitura, el modelo la usa como guia para el resultado musical, adecuado para adaptaciones o arreglos.
- **Contenido para redes o publicidad**: generacion de jingles y pistas cortas de 60 s con streaming inmediato, sin esperar a que termine la generacion completa.
- **Investigacion en generacion musical**: el pipeline LM + DiT + decoder es un caso de estudio de generacion simbolica seguida de sintesis neuronal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es de la prueba de fase 0 de Mæstræa: 18 canciones de benchmark (60 s, 3 min y 6 min, tres semillas cada una, con y sin partitura) se emitieron en streaming con cero underruns en una RTX 4070 de 12 GB.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El espejo ocupa 10,5 GB en bf16; con el LM empaquetado a int8 al cargar, Mæstræa lo ejecuta en una RTX 4070 de 12 GB con la aplicacion en marcha.
- GPU recomendadas: no disponible. La unica referencia es la RTX 4070 de 12 GB.
- Cabe en GPU de consumo: si, segun la prueba con RTX 4070 de 12 GB.
- Opciones de despliegue: ruta de LM con nano-vLLM de upstream, empaquetado a int8 al cargar; el codigo de upstream es Apache 2.0 y se integra en Mæstræa. No consta soporte de vLLM estandar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta streaming sin underruns en las 18 canciones de prueba.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (parametros, contexto, benchmarks y licencia de alternativas como MusicGen, Stable Audio o Suno no aparecen en la documentacion). No disponible.

## Limitaciones y advertencias

- Licencia: uso comercial permitido solo con ingresos anuales inferiores a 500.000 USD; por encima se requiere licencia separada.
- Ofrecer el modelo a terceros como servicio de generacion musical requiere licencia separada.
- Los productos que lo usen deben mostrar "ACE Music" enlazado a https://acemusic.ai.
- La Acceptable Use Policy prohibe imitar a un cantante o artista real sin consentimiento.
- Las salidas no pueden usarse para entrenar otros modelos de IA.
- El espejo no incluye los checkpoints cuantizados del LM, el `drafter/` ni `assets/`; hay que acudir a upstream para esos recursos.
- No hay datos publicados de sesgos, tasa de alucinacion, idiomas soportados ni limites de contexto.
- Al ser un espejo no oficial, la responsabilidad del modelo y su soporte recae en ACE Music; el espejo no anade terminos ni relicencia nada.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/AEmotionStudio/ace-music-v1-flash-models
- Repositorio upstream: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- GitHub de ACE Music: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Sitio oficial: https://acemusic.ai
- GitHub de Æmotion Studio (Mæstræa): https://github.com/AEmotionStudio
