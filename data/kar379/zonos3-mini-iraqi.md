# kar379/zonos3-mini-iraqi

## Resumen

ZONOS3-Mini Iraqi (kar379/zonos3-mini-iraqi) es un ajuste fino del modelo de síntesis de voz Zyphra/ZONOS3-Mini orientado a árabe dialectal iraquí, en concreto la variante bagdadí. Lo publica el usuario kar379 en Hugging Face con licencia Apache-2.0 y pipeline text-to-speech, y su peso procede de un entrenamiento sobre unos 50 minutos de audio iraquí (301 clips de un único hablante masculino) más 450 clips de árabe estándar del mismo hablante, procedentes del Iraqi Dialect TTS Corpus.

El modelo resuelve un problema concreto de cobertura: la mayoría de sistemas TTS árabes están entrenados en árabe moderno estándar, mientras que el dialecto iraquí presenta vocabulario, fonética y grafías propias (چ, گ, پ). El ajuste busca acercar la voz, el acento y el ritmo al hablante iraquí real respecto al modelo base.

Se trata de una versión temprana (se retuvo el paso 300 de entrenamiento) optimizada para la voz masculina incluida. El repositorio ocupa 0,9 GB e incluye pesos en formato Transformers, un backbone GGUF para el servidor C++ de Zyphra y ficheros WebGPU para ejecución en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ZONOS3-Mini de Zyphra; pesos Transformers y backbone GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (backbone-iraqi.gguf); cuantizaciones adicionales no disponibles |
| Idiomas soportados | ar (árabe), acm (árabe iraquí bagdadí) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors/Transformers en la raíz del repo, GGUF (gguf/backbone-iraqi.gguf), ficheros WebGPU en web/, embedding de voz en voices/iraqi.npy e iraqi-voice.npy |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de ZONOS3-Mini en la información disponible más allá de que es un modelo de síntesis de voz de Zyphra distribuido con pesos Transformers y con un servidor C++ propio basado en ggml/GGUF. El ajuste afecta a todos los pesos excepto los bancos de expertos (expert banks) y el encoder de hablante, lo que indica que el modelo base incorpora mecanismos tipo banco de expertos y un encoder de hablante separado para condicionamiento de voz.

El entrenamiento se realizó con AdamW a tasa 2e-5, batch de 4, sobre un Apple M4 Pro, y se conservó el paso 300 porque el modelo sobreajusta a partir de ahí. Los datos proceden del Iraqi Dialect TTS Corpus (Hayder Kharrufa, Adam Taha y Mohammed Baraq, doi:10.5281/zenodo.11170567, licencia CC BY 4.0): 301 clips iraquíes y 450 clips de árabe estándar del mismo hablante masculino. El preprocesado incluyó recorte de finales, mezcla a mono y reescritura fonética de los clips iraquíes en ortografía iraquí común mediante un modelo de IA (Claude), sin revisión posterior por parte de un hablante nativo. No se indica uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe iraquí bagdadí y en árabe estándar, con la voz masculina incluida en el repositorio.
- Condicionamiento por embedding de hablante: la API admite `speaker_mode: "embedding"` y la CLI acepta `--speaker-embedding iraqi-voice.npy`.
- Control de semilla para reproducibilidad de la generación.
- Ejecución en navegador mediante WebGPU con los ficheros de `web/` (descarga de 920 MB).
- Servidor local con API compatible con OpenAI (`/v1/audio/speech`, `/v2/speakers`) mediante `zonos3-server`.
- Interfaz de línea de comandos mediante `zonos3-cli`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento, ya que es un modelo exclusivamente text-to-speech.

## Casos de uso

- Doblaje y localización de contenido al dialecto iraquí: el modelo genera voz en árabe bagdadí a partir de texto escrito con grafías iraquíes (چ, گ, پ), útil para vídeos, subtítulos o audiolibros dirigidos a audiencia iraquí donde el árabe estándar suena artificial.
- Prototipado de asistentes de voz regionales: mediante el servidor `zonos3-server` con endpoint compatible con OpenAI se puede sustituir un TTS genérico en una aplicación conversacional y evaluar la naturalidad del acento con el embedding de voz incluido.
- Generación de avisos y locuciones para servicios públicos o comerciales en Irak: mensajes de atención telefónica, anuncios o notificaciones que requieren pronunciación dialectal, ejecutables en local sin depender de servicios en la nube.
- Investigación en TTS dialectal: el repositorio documenta la metodología (paso 300, AdamW 2e-5, datos del Iraqi Dialect TTS Corpus) y sirve como punto de partida reproducible para experimentar con otros dialectos iraquíes o con más hablantes.
- Evaluación comparativa frente al modelo base: el autor incluye 24 frases fuera de entrenamiento con 3 semillas por modelo y métricas de similitud de hablante, duración y tasa de error de caracteres, lo que permite medir el efecto del ajuste antes de desplegarlo.
- Uso en navegador para demos interactivas: los ficheros WebGPU permiten ofrecer una demo de TTS iraquí en una página web sin servidor, ejecutando la inferencia en la GPU del usuario.
- Integración en pipelines de accesibilidad: lectura en voz alta de textos en árabe iraquí dentro de aplicaciones de lectura o asistencia, siempre indicando que la voz es sintética.

## Benchmarks y rendimiento

El autor publica una evaluación con 24 frases excluidas del entrenamiento, 3 semillas por modelo (72 clips por modelo) y el mismo embedding de hablante para ambos:

| Métrica | Grabaciones reales | ZONOS3-Mini | Este modelo |
|---|---|---|---|
| Similitud con el hablante real (coseno, misma frase) | no disponible | 0.722 | 0.739 |
| Duración frente a la grabación real | 1.00 | 1.15 | 1.05 |
| Tasa de error de caracteres (Whisper large-v3-turbo) | 0.110 | 0.118 | 0.126 |
| Pérdida en conjunto held-out | no disponible | 6.65 | 5.87 |

El autor advierte de que la diferencia en tasa de error está dentro del ruido (intervalo de confianza al 95 % de la variación: -0.013 a 0.028), por lo que el modelo no es más inteligible que el base, y de que el conjunto held-out se usó para elegir el paso de entrenamiento, por lo que las cifras son ligeramente optimistas. Ningún oyente nativo ha valorado todavía el acento.

## Requisitos de hardware

- El repositorio ocupa 0,9 GB; la demo en navegador declara una descarga de 920 MB.
- La inferencia en servidor se realiza con `zonos3-server` (C++, ggml) usando `gguf/backbone-iraqi.gguf` y `gguf/zac-keep2.gguf` (este último descargado de Zyphra/ZONOS3-Mini).
- La inferencia en navegador requiere WebGPU (funciona en GPUs de consumo compatibles con WebGPU, según la model card).
- El ajuste fino se realizó en un Apple M4 Pro, por lo que el entrenamiento cabe en hardware de consumo.
- No se especifican VRAM exacta, GPU recomendadas, latencia ni throughput en la información disponible.
- Opciones de despliegue documentadas: servidor C++ de Zyphra con API compatible con OpenAI, CLI `zonos3-cli`, pesos Transformers con la librería `transformers` y ficheros WebGPU para navegador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Resultado en la evaluación del autor |
|---|---|---|---|---|---|
| kar379/zonos3-mini-iraqi | no disponible | no disponible | Apache-2.0 | Hugging Face, GGUF, WebGPU | 0.739 similitud, 1.05 duración, 0.126 CER, pérdida 5.87 |
| Zyphra/ZONOS3-Mini (modelo base) | no disponible | no disponible | Apache-2.0 | Hugging Face, servidor C++ ggml | 0.722 similitud, 1.15 duración, 0.118 CER, pérdida 6.65 |
| Otros TTS para árabe estándar o dialectal | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente a ZONOS3-Mini: el ajuste mejora similitud de hablante, duración y pérdida, pero no la inteligibilidad medida por CER.

## Limitaciones y advertencias

- Un único hablante masculino: otras voces se benefician menos del ajuste.
- No cubre otros dialectos iraquíes (Moslawi, del sur) ni otras variedades de árabe.
- La inteligibilidad no mejora respecto al modelo base; la diferencia de CER está dentro del ruido estadístico.
- El conjunto de evaluación se usó para elegir el paso de entrenamiento, por lo que las métricas publicadas son optimistas.
- Ningún hablante nativo ha valorado el acento todavía; las transcripciones fonéticas se reescribieron con un modelo de IA (Claude) sin revisión nativa.
- Versión temprana: el modelo sobreajusta después del paso 300.
- Voz sintética: debe indicarse al usarla y no presentarla como palabras de una persona real.
- Requiere escribir las grafías iraquíes چ, گ, پ donde correspondan (por ejemplo, چان, گاعد) para obtener una pronunciación adecuada.
- Licencia Apache-2.0 con pesos modificados de Zyphra; es obligado acreditar a los autores del corpus (Hayder Kharrufa, Adam Taha y Mohammed Baraq, CC BY 4.0).
- No se dispone de datos sobre sesgos, latencia en producción ni comportamiento fuera de las condiciones de entrenamiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kar379/zonos3-mini-iraqi
- Demo en navegador (WebGPU): https://huggingface.co/spaces/kar379/zonos3-mini-iraqi
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Repositorio del servidor C++ y CLI de Zyphra: https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml
- Iraqi Dialect TTS Corpus: https://github.com/hayderkharrufa/iraqi-dialect-tts-corpus
- DOI del corpus: https://doi.org/10.5281/zenodo.11170567
