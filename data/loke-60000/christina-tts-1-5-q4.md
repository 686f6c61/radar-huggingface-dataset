# Loke-60000/christina-TTS-1.5-q4

## Resumen

Christina TTS 1.5 Q4 GGUF es una compilacion cuantizada a 4 bits (Q4_0) del modelo de sintesis de voz Christina TTS 1.5, publicado por el usuario Loke-60000. Se trata de un modelo text-to-speech basado en la arquitectura Qwen3-TTS, disenado para ejecutarse en CPU sin dependencias de Python, PyTorch ni GPU, mediante el motor qwen3-tts.cpp. El modelo pesa aproximadamente 1,4 GB en el repositorio y cuenta con unos 905,8 millones de parametros totales segun los metadatos del Hub.

Su relevancia radica en que permite sintetizar voz personalizada (la voz "Christina") en siete idiomas (ingles, japones, frances, espanol, ruso, aleman y chino) en equipos de escritorio convencionales, a velocidad aproximadamente en tiempo real. Cada idioma dispone de un fichero de embeddings de hablante precalculado (.spk), lo que simplifica el despliegue y elimina la necesidad de clonacion de voz en tiempo de inferencia.

El autor advierte de que el modelo ha quedado desactualizado para japones e ingles, al haber sido sustituido por Christina TTS II (preview); Christina TTS 1.5 sigue siendo la opcion recomendada para frances, espanol, ruso, aleman y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo talker + tokenizador/decodificador de voz) |
| Parametros totales | 905.788.672 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (talker); F16 (tokenizador) |
| Idiomas soportados | en, ja, fr, es, ru, de, zh |
| Licencia | no disponible (el autor indica uso libre con atribucion) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-TTS, compuesta por un modelo "talker" (cuantizado a Q4_0, ~1,0 GB) que genera tokens de habla, y un tokenizador/decodificador de voz en F16 que convierte dichos tokens en audio. La voz se controla mediante embeddings de hablante precalculados (ficheros `.spk`), uno por idioma, lo que permite cambiar de voz e idioma sin reentrenar ni clonar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que la voz es una recreacion de fan elaborada con datos sinteticos y reales, y que la actriz de voz original no es Asami Imai ni ninguna actriz oficial; la persona que presto su voz desea permanecer en el anonimato. No se compartiran los datos de entrenamiento.

## Capacidades

- Sintesis de voz (text-to-speech) en siete idiomas: ingles, japones, frances, espanol, ruso, aleman y chino.
- Voz personalizada "Christina" mediante embeddings de hablante precalculados (`.spk`), uno por idioma.
- Inferencia en CPU sin Python, sin PyTorch y sin GPU, a velocidad aproximadamente en tiempo real en un CPU de escritorio moderno.
- Control de generacion mediante parametros de muestreo: temperatura, top-k, top-p y penalizacion de repeticion.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision o audio de entrada; es exclusivamente un modelo de sintesis de voz.

## Casos de uso

- Narracion de contenido en espanol: el modelo permite generar locuciones de voz "Christina" en espanol usando `christina-es.spk`, util para audiolibros, videos divulgativos o podcasts automatizados sin infraestructura GPU.
- Doblaje y localizacion multilingue: al disponer de embeddings por idioma (fr, es, ru, de, zh, en, ja), se puede producir una misma voz en varios idiomas para doblaje de contenidos formativos o corporativos.
- Asistentes de voz en entornos sin GPU: su ejecucion en CPU con qwen3-tts.cpp lo hace adecuado para kioscos, Raspberry Pi de gama alta o servidores sin acelerador, donde se requiere sintesis local y sin dependencias de Python.
- Prototipado rapido de interfaces de voz: desarrolladores que quieran validar una experiencia conversacional pueden integrar el CLI de qwen3-tts.cpp en scripts y obtener audio en segundos sin montar un stack de PyTorch.
- Accesibilidad: generacion de avisos hablados en varios idiomas para aplicaciones de lectura de pantalla o sistemas de megafonia, con control de parametros de muestreo para ajustar la naturalidad.
- Generacion de audio para videojuegos o mods: la voz personalizada y el bajo coste de inferencia permiten generar lineas de dialogo en lote para personajes no jugables en proyectos independientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para inferencia exclusiva en CPU.
- GPU recomendadas: no aplica para esta compilacion; para inferencia en GPU se recomienda el modelo completo en precision completa (Loke-60000/christina-TTS-1.5).
- Cabe en cualquier CPU de escritorio moderna; no requiere GPU de consumo.
- Opciones de despliegue: motor qwen3-tts.cpp (CLI `qwen3-tts-cli`), compilado con CMake.
- Latencia y throughput estimados: velocidad aproximadamente en tiempo real en un CPU de escritorio moderno, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Christina TTS 1.5 Q4 GGUF | ~905,8 M | no disponible | en, ja, fr, es, ru, de, zh | no disponible (uso libre con atribucion) | GGUF | CPU-only, voz personalizada |
| Christina TTS 1.5 (completo) | no disponible | no disponible | en, ja, fr, es, ru, de, zh | no disponible | no disponible | Precision completa, Python/Transformers, GPU |
| Christina TTS II (preview) | no disponible | no disponible | ja, en (segun la model card) | no disponible | no disponible | Sustituye a 1.5 en japones e ingles |

## Limitaciones y advertencias

- Modelo desactualizado para japones e ingles; el autor recomienda usar Christina TTS II (preview) en esos idiomas.
- La voz es una recreacion de fan y no corresponde a ninguna actriz de voz oficial; su uso comercial puede conllevar riesgos legales o de imagen.
- La licencia no esta especificada de forma formal; el autor indica uso libre con atribucion, pero no se detallan restricciones legales.
- No se comparten los datos de entrenamiento, lo que limita la auditabilidad del modelo.
- Al ser un modelo de sintesis de voz, no ofrece razonamiento, tool calling ni comprension de audio; su unico dominio es TTS.
- La calidad de la sintesis puede variar segun el idioma y el ajuste de los parametros de muestreo (temperatura, top-k, top-p, penalizacion de repeticion).
- El acceso al repositorio requiere autorizacion segun la model card ("needs access"), lo que puede limitar su disponibilidad inmediata.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Loke-60000/christina-TTS-1.5-q4
- Modelo base: https://huggingface.co/Loke-60000/christina-TTS-1.5
- Christina TTS II (preview): https://huggingface.co/Loke-60000/christina-TTS-II-preview
- Motor de inferencia qwen3-tts.cpp: https://github.com/predict-woo/qwen3-tts.cpp
