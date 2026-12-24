# jonnygravity/qwen3-tts-12hz-0.6b-base-mlx-8bit-voice

## Resumen

`jonnygravity/qwen3-tts-12hz-0.6b-base-mlx-8bit-voice` es una copia reducida del modelo de sintesis de voz Qwen3-TTS 12Hz 0.6B Base de Alibaba Cloud (equipo Qwen), convertido a formato MLX por `mlx-community` (version cuantizada a 8 bits) y posteriormente recortado por el usuario jonnygravity. En concreto, se han eliminado los dos codificadores que permiten derivar una voz a partir de una grabacion: el codificador de hablante (`speaker_encoder.*`, 76 tensores) y el codificador de habla (`encoder.*` del tokenizador de voz, 225 tensores). Los 1.171 tensores restantes son identicos byte a byte a los del modelo MLX de 8 bits original.

El resultado es un modelo de texto a voz (pipeline `text-to-speech`) que solo puede sintetizar con voces previamente codificadas mediante el modelo completo: necesita los codigos de habla, el texto de referencia y el vector de hablante ya calculados. No es una publicacion de Qwen ni cuenta con su aval. La utilidad practica es reducir el tamano de descarga de 1,99 GB a 1,75 GB en entornos Apple Silicon que solo realizan inferencia con voces ya registradas.

Segun la model card, el modelo soporta diez idiomas (ingles, chino, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano) y se distribuye bajo licencia Apache 2.0. El nombre del repositorio indica un modelo base de 0,6B parametros y una tasa de cuadros de 12 Hz, si bien estos extremos provienen del nombre del modelo y no de una ficha tecnica de parametros verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sintesis de voz Qwen3-TTS, 12 Hz, en formato MLX; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 0,6B segun el nombre del modelo; recuento de parametros sin verificar |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato MLX) |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); `model.safetensors` de 1.286.743.176 bytes y `speech_tokenizer/model.safetensors` de 457.324.612 bytes |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion ni esquema de decodificacion acustica). Lo que si se documenta es que se trata de una conversion a MLX del modelo `mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit` (revision `50f45ef0047cde7e84c2ef04326acb8ada2436a7`), que a su vez deriva de `Qwen/Qwen3-TTS-12Hz-0.6B-Base`. La unica modificacion respecto al modelo MLX de 8 bits es la eliminacion de 301 tensores: 76 del codificador de hablante (`speaker_encoder.*`) y 225 del codificador de habla (`encoder.*`). El resto, 1.171 tensores, se mantiene sin cambios.

No hay datos sobre volumen de entrenamiento, composicion del dataset, ni fases de ajuste (RLHF, DPO u otras). Tampoco se describe ninguna innovacion tecnica en la model card. La unica verificacion de calidad reportada por el autor es una comparacion del modelo completo de 8 bits frente a esta copia con tres frases en ingles, la misma voz codificada y la misma semilla: se obtuvo la misma longitud y las mismas muestras de 16 bits, salvo 11 de 428.160 muestras que difieren en un paso por redondeo. Solo se comprobo el ingles.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto y de una voz previamente codificada (codigos de habla, texto de referencia y vector de hablante).
- Soporte de diez idiomas segun los metadatos: ingles, chino, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.
- Inferencia en Apple Silicon mediante la libreria MLX, con pesos cuantizados a 8 bits.
- Capacidad de clonacion de voz a partir de una grabacion: no disponible en esta copia, al haberse eliminado el codificador de hablante y el codificador de habla.
- Tool calling, function calling, razonamiento multi-paso y modo thinking: no disponibles (no es un modelo de lenguaje generativo de proposito general).
- Vision y audio como entrada: no disponibles.

## Casos de uso

- Sintesis de voz con voces de marca predefinidas: si la organizacion ya tiene voces codificadas con el modelo completo, esta copia permite generar locuciones en produccion con una descarga un 12 % menor y sin necesidad de mantener los codificadores en el dispositivo.
- Aplicaciones de escritorio o movil en Apple Silicon: al cargarse en MLX con pesos de 8 bits, puede integrarse en apps nativas de macOS que generen avisos, notificaciones o narraciones sin depender de servicios en la nube.
- Generacion de audiolibros y narraciones largas: las voces se codifican una sola vez con el modelo completo y se reutilizan en lotes, evitando recalcular la voz en cada pasada.
- Accesibilidad y lectura de textos: integracion en lectores de pantalla o herramientas que conviertan articulos, correos o documentacion a audio en varios idiomas.
- Prototipado de asistentes de voz: permite iterar rapidamente en el pipeline de TTS en local (sin GPU NVIDIA) una vez que las voces de referencia estan codificadas.
- Contenido educativo y multimedia: generacion de pistas de voz para videos explicativos, cursos o podcasts a partir de guiones, con una latencia baja al ejecutarse en local.
- Pruebas A/B de voces: comparar distintas voces ya codificadas en el mismo texto para decidir cual encaja mejor, sin repetir la fase de codificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida de rendimiento reportada es la comprobacion de equivalencia numerica: tres frases en ingles, misma voz codificada y misma semilla, con la misma longitud de salida y las mismas muestras de 16 bits salvo 11 de 428.160 con diferencia de un paso por redondeo.

## Requisitos de hardware

- Tamanos de archivo: `model.safetensors` de 1.286.743.176 bytes y `speech_tokenizer/model.safetensors` de 457.324.612 bytes; el repositorio completo ocupa 1,7 GB.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Segun el tamano del repositorio (1,7 GB), la carga completa en memoria requiere del orden de 2 GB, incluido el overhead de la libreria MLX.
- GPU recomendadas: no especificadas. El formato MLX esta orientado a Apple Silicon (chips serie M).
- Compatibilidad con GPU de consumo: no disponible para GPUs NVIDIA/AMD, al ser un formato MLX. No se documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: libreria MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Los cargadores que esperan el modelo completo pueden rechazar estos archivos, ya que deben omitir los dos codificadores ausentes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `jonnygravity/qwen3-tts-12hz-0.6b-base-mlx-8bit-voice` | 0,6B segun nombre (sin verificar) | no disponible | safetensors MLX 8-bit | Apache 2.0 | Sin codificadores de voz; 1,75 GB |
| `mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit` | 0,6B segun nombre (sin verificar) | no disponible | safetensors MLX 8-bit | Apache 2.0 | Modelo completo; 1,99 GB; permite codificar voces |
| `Qwen/Qwen3-TTS-12Hz-0.6B-Base` | 0,6B segun nombre (sin verificar) | no disponible | no disponible | Apache 2.0 | Modelo original de Qwen |

No se dispone de datos de rendimiento comparativo entre estas variantes; la unica diferencia documentada es la ausencia de los dos codificadores en la copia de jonnygravity y la equivalencia numerica en ingles verificada frente al modelo MLX de 8 bits.

## Limitaciones y advertencias

- No puede generar una voz a partir de una grabacion: requiere codigos de habla, texto de referencia y vector de hablante previamente codificados con el modelo completo.
- No es una publicacion de Qwen ni cuenta con su aval.
- Compatibilidad de cargadores: `config.json` y `speech_tokenizer/config.json` no se han modificado y siguen describiendo los codificadores ausentes, por lo que los cargadores estandar pueden fallar o rechazar los archivos.
- La verificacion de equivalencia numerica se ha realizado unicamente en ingles; el comportamiento en los demas idiomas no esta comprobado.
- Sesgos conocidos: no disponible (no se documenta analisis de sesgos).
- Riesgo de alucinacion en el sentido de contenido inventado: no aplica a un modelo de TTS, pero si puede producir errores de pronunciacion, prosodia o prosodia incorrecta, no cuantificados.
- Restricciones de licencia: Apache 2.0. La model card incluye la advertencia de no usar el habla generada para suplantar a personas ni para enganar, y de indicar que el audio ha sido generado por IA.
- Uso en produccion: el modelo maneja datos de voz y vectores de hablante, que pueden ser datos personales o biometricos; no se documenta ninguna medida de proteccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonnygravity/qwen3-tts-12hz-0.6b-base-mlx-8bit-voice
- Modelo base MLX 8-bit: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Revision del modelo base: `50f45ef0047cde7e84c2ef04326acb8ada2436a7`
