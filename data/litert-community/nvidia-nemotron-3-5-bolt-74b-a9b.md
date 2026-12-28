# litert-community/NVIDIA-Nemotron-3.5-Bolt-74B-A9B

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B en formato LiteRT-LM es una version cuantizada a int4 mixto del modelo vision-language Nemotron 3.5 Bolt 74B-A9B de NVIDIA, publicada por la comunidad litert-community para ejecutarse con LiteRT-LM, el runtime de Google para modelos de lenguaje en dispositivos locales. El modelo combina comprension de texto e imagen (pipeline image-text-to-text) con un modo de razonamiento previo ("thinking") que puede activarse o desactivarse mediante conmutador.

El archivo ocupa 44,4 GB y esta pensado para la GPU de Mac con chip de Apple, con una ventana de contexto recortada a 4.096 tokens (frente a los 256K del modelo original de NVIDIA). La relevancia actual reside en que permite ejecutar localmente en un equipo de sobremesa un modelo de 74.000 millones de parametros con 9.000 millones activos y capacidad multimodal, sin depender de la nube, aunque con un contexto muy limitado que restringe su uso a consultas cortas.

La ficha refleja exclusivamente la informacion disponible en la model card y los metadatos de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-language con arquitectura de mezcla de expertos (MoE, segun el sufijo A9B del nombre); detalles internos no disponibles |
| Parametros totales | 74B (segun nombre del modelo) |
| Parametros activos | 9B (segun sufijo A9B del nombre) |
| Longitud de contexto | 4.096 tokens en esta variante LiteRT-LM (el original de NVIDIA admite hasta 256K) |
| Tipos de cuantizacion | int4 mixto (archivo `nemotron35_bolt_74b_a9b_mixed_int4_ekv4096_mac_gpu.litertlm`) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | .litertlm (formato de LiteRT-LM); modelo base en BF16: nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 |
| Libreria / runtime | litert-lm (LiteRT-LM 0.21.0 o superior) |
| Ventana de razonamiento | thinking activable/desactivable; presupuesto recomendado de 1.024 tokens en el ejemplo de la model card |
| Plataformas probadas | macOS con Apple silicon (GPU), version 0.21.0 del runtime |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un modelo vision-language de NVIDIA con arquitectura de mezcla de expertos (MoE), inferida del nombre 74B-A9B (74.000 millones de parametros totales, 9.000 millones activos por token). Esta publicacion es una cuantizacion a int4 mixto del modelo base BF16 de NVIDIA, convertida al formato .litertlm para el runtime LiteRT-LM de Google. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica principal de esta variante es la integracion de un modo de razonamiento ("thinking") controlable mediante conmutador, que emite el razonamiento por un canal separado ("thought") antes de la respuesta final. El modelo incorpora un codificador de imagen (vision) que en el ejemplo oficial se ejecuta en CPU mientras el resto del modelo corre en GPU, dado que el runtime no soporta algunas operaciones del codificador visual en GPU. El contexto efectivo se recorta a 4.096 tokens compartidos entre pregunta, imagen, razonamiento y respuesta.

## Capacidades

- Generacion de texto multimodal: procesa entradas de texto e imagen (pipeline image-text-to-text).
- Razonamiento previo ("thinking mode") activable o desactivable; el razonamiento se emite por un canal separado y puede limitarse con un presupuesto de tokens.
- Comprension de imagenes en formato JPEG y PNG.
- Capacidad multilingue declarada en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Soporte de conversaciones multi-turno mediante el objeto de conversacion de LiteRT-LM.
- El modo de razonamiento permite abordar tareas aritmeticas y de logica sencilla paso a paso (ejemplo verificado en la model card con un calculo de duracion de viaje).
- Soporte de audio: no (declarado explicitamente como false en el manifiesto).
- Tool calling / function calling y uso de agentes: no confirmados en la informacion disponible; la model card indica que en el Mac de 64 GB no se probaron chats ni herramientas.

## Casos de uso

- Consultas visuales de un solo turno en local: analisis de capturas, bocetos o fotografias acompanadas de una pregunta concreta, ejecutado integramente en un Mac con Apple silicon sin enviar datos a la nube.
- Asistente offline para tareas cortas de calculo o logica: el modo de razonamiento con presupuesto de 1.024 tokens permite resolver problemas aritmeticos y de planificacion sencilla (el ejemplo oficial resuelve un calculo de horas de viaje).
- Prototipado de aplicaciones LiteRT-LM: sirve como referencia para desarrolladores que integren el runtime de Google en aplicaciones de escritorio con modelos multimodales de gran tamano.
- Evaluacion de cuantizacion int4 en modelos MoE: permite comparar la calidad de una cuantizacion mixta int4 frente al modelo BF16 original en tareas de vision y lenguaje.
- Clasificacion y descripcion de imagenes en entornos con requisitos de privacidad: al ejecutarse en el dispositivo, evita el envio de imagenes sensibles a servicios externos.
- Demostraciones y pruebas de concepto en ferias o entornos sin conectividad: el modelo funciona con un archivo local descargado de 44,4 GB y sin dependencia de API remota.
- Traduccion o generacion de texto breve multilingue: con soporte declarado para seis idiomas, puede emplearse en tareas de generacion corta, siempre respetando el limite de 4.096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de velocidad de inferencia y consumo de memoria medidos por el autor en dos equipos:

| Equipo | Tokens por segundo | Memoria maxima (sin imagen) | Memoria maxima (con imagen) | Contexto de prompt |
|---|---|---|---|---|
| Apple M5 Max (64 GB) | 45,7 | 41,9 GB | 45,3 GB | 1.024 tokens |
| Apple M4 Max (128 GB) | 38,1 | 42,1 GB | 47,7 GB | 1.024 tokens |

Ambas mediciones se realizaron con LiteRT-LM 0.21.0 en GPU, con el codificador de imagen en CPU.

## Requisitos de hardware

- VRAM / memoria unificada estimada: alrededor de 42 GB sin imagen y hasta 47,7 GB con imagen, segun mediciones del autor.
- GPU recomendadas (plataformas probadas): Apple M5 Max con 64 GB y Apple M4 Max con 128 GB, ambas en macOS con backend GPU de LiteRT-LM.
- Equipos no probados: Mac con menos de 64 GB, Linux y Windows no fueron probados por el autor.
- Opciones de despliegue: runtime LiteRT-LM (version 0.21.0 o superior) mediante el paquete `litert-lm` de Python (3.11+). No hay indicacion de soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 45,7 tokens/s en M5 Max (64 GB) y 38,1 tokens/s en M4 Max (128 GB), con prompt de 1.024 tokens; la velocidad sigue en ajuste segun el autor.
- Nota de configuracion: el ejemplo oficial desactiva la cache de GPU (`cache_dir=":nocache"`) porque reutilizar programas GPU compilados de arranques anteriores puede producir respuestas incorrectas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B (esta variante LiteRT-LM, int4) | 74B totales / 9B activos | 4.096 tokens | openmdw-1.1 | Hugging Face, litert-community |
| NVIDIA Nemotron 3.5 Bolt 74B-A9B BF16 (modelo base) | 74B totales / 9B activos | hasta 256K | no disponible | Hugging Face, nvidia |
| Alternativas cuantizadas para Apple silicon de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base BF16 de NVIDIA, que ofrece un contexto mucho mayor (hasta 256K frente a 4.096 tokens) a cambio de un peso en memoria significativamente superior y de no estar empaquetado para LiteRT-LM.

## Limitaciones y advertencias

- Contexto muy reducido: los 4.096 tokens se comparten entre pregunta, imagen, razonamiento y respuesta, lo que invalida tareas de muchos pasos; el autor recomienda usar este archivo solo para preguntas cortas.
- Rango de plataformas limitado: solo se ha verificado en macOS con Apple silicon (M5 Max de 64 GB y M4 Max de 128 GB) con LiteRT-LM 0.21.0; Linux, Windows y Mac con menos de 64 GB no se han probado.
- Uso de memoria elevado: cerca de 42 GB sin imagen y hasta 47,7 GB con imagen, lo que impide ejecutarlo junto a otras aplicaciones que consuman mucha memoria en un equipo de 64 GB.
- Estabilidad del runtime: el autor advierte de que reutilizar la cache de GPU puede producir respuestas erroneas, por lo que recomienda desactivarla; la velocidad de inferencia sigue en ajuste.
- Razonamiento acotado: LiteRT-LM no informa cuando se recorta el razonamiento, y el recuento de tokens del ejemplo puede quedarse corto en unos pocos tokens.
- Baja adopcion: 1.415 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion comunitaria.
- Licencia: openmdw-1.1 (etiquetada como "other" en Hugging Face); no se han detallado en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el texto completo de la licencia.
- Sesgos y alucinaciones: no se ha publicado informacion especifica sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Capacidades no verificadas: tool calling, uso como agente y conversaciones con herramientas no se probaron en el equipo de 64 GB.
- Soporte de audio: no incluye entrada de audio (declarado como false).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Bolt-74B-A9B
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
