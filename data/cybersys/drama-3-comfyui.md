# CyberSys/Drama-3-ComfyUI

## Resumen

Drama-3-ComfyUI es un paquete de pesos cuantizados del modelo de síntesis de voz Drama 3 de Fish Audio, empaquetado por CyberSys para su uso con los nodos nativos de ComfyUI del proyecto ComfyUI-Drama3. Drama 3 es un modelo de text-to-speech de 35.000 millones de parámetros que clona una voz a partir de unos pocos segundos de audio, reproduce diálogos con hasta 16 hablantes distintos y sigue indicaciones escénicas escritas en el propio texto, como `[sighs]` o `[deadpan]`. El repositorio redistribuye los pesos oficiales de Fish Audio en archivos únicos con distintos esquemas de cuantización de los expertos enrutados, que representan el 90 % del modelo, de modo que pueda ejecutarse en tarjetas NVIDIA desde 8 GB de VRAM.

La relevancia de esta ficha radica en que el modelo base es un TTS de gran escala con capacidades de clonación zero-shot y dirección expresiva, y este repositorio baja el umbral de hardware hasta GPU de consumo mediante cuantizaciones W4A8, W6A8 e INT8, además de una variante FP8. El paquete incluye un codec separado de 1,6 GB y está actualizado a los pesos de Fish Audio del 29 de octubre de 2026.

La licencia no es abierta: se distribuye bajo la Fish Audio Community License, con implicaciones que conviene revisar antes de cualquier uso comercial. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y su tamaño total es de 270,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); los expertos enrutados representan el 90 % del modelo; codec de audio separado |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 experts + BF16, INT8 experts + BF16, W6A8 experts + BF16, W4A8 experts + BF16 |
| Idiomas soportados | no disponible |
| Licencia | fish-audio-community-license (license: other) |
| Formato de pesos | safetensors (archivos únicos; codec en `drama3_codec.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Drama 3 es un sistema de síntesis de voz de 35B parámetros con una arquitectura de mezcla de expertos en la que los expertos enrutados concentran el 90 % de los pesos. Esta distribución es la que permite que las cuantizaciones de este repositorio actúen selectivamente sobre los expertos y mantengan el resto en BF16. El pipeline incorpora un codec de audio independiente (`drama3_codec.safetensors`, 1,6 GB) que convierte entre audio y representaciones latentes; el codec no cambia entre las distintas versiones de pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del paquete cuantizado no detalla el proceso de entrenamiento del modelo original. La innovación técnica destacable es la dirección expresiva mediante etiquetas insertadas en el texto, como `[sighs]`, `[pause]`, `[chuckles]` o `[deadpan]`, junto con el marcado de hablantes `<|speaker:0|>`, `<|speaker:1|>`, etc., que permite guiones multi-hablante en una sola pasada. Las cuantizaciones INT8, W6A8 y W4A8 se han ajustado sobre el propio habla del modelo, según el autor.

## Capacidades

- Síntesis de voz a partir de texto con control de expresividad mediante indicaciones escénicas escritas en el propio guion.
- Clonación de voz zero-shot a partir de unos pocos segundos de audio de referencia.
- Diálogos con hasta 16 hablantes distintos en una misma generación, usando etiquetas de hablante.
- Generación de voces inventadas por el propio modelo, además de voces clonadas.
- Reproducción de diálogo multi-turno con cambios de tono, pausas y emociones indicadas en el texto.
- Integración con ComfyUI mediante nodos nativos del proyecto ComfyUI-Drama3.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada más allá de la referencia de clonación, ni multilingüismo explícito.

## Casos de uso

- Producción de audiolibros y ficción sonora: el modelo permite asignar una voz clonada distinta a cada personaje y dirigir la interpretación con etiquetas como `[sighs]` o `[triumphant]`, generando escenas completas en una sola pasada con hasta 16 hablantes.
- Doblaje y localización de contenido: la clonación desde pocos segundos de audio permite replicar la voz de un narrador original y regenerar líneas con distinta entonación sin regrabar.
- Creación de pódcasts sintéticos: el ejemplo de la model card con dos voces conversando (`<|speaker:0|>` y `<|speaker:1|>`) muestra la viabilidad de generar episodios de diálogo con cambios de registro cómicos o dramáticos.
- Prototipado de asistentes de voz en local: al ejecutarse en GPU desde 8 GB con la variante W4A8, permite iterar sobre guiones y voces en una estación de trabajo sin depender de servicios en la nube.
- Generación de voces para videojuegos y animación: la dirección expresiva por etiquetas y la clonación permiten producir variantes de una misma línea con matices distintos para sistemas de diálogo ramificado.
- Accesibilidad y lectura en voz alta: la síntesis multi-hablante con control de pausas y énfasis sirve para convertir documentos largos o materiales educativos en audio narrado con voces diferenciadas por sección.
- Previsualización rápida en pipelines de ComfyUI: al estar empaquetado para nodos nativos, se integra en flujos de generación audiovisual donde el audio se produce junto con imagen o vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de síntesis de voz. El autor sí publica métricas internas de velocidad y calidad de generación sobre 120 tomas de prueba:

| Metrica | FP8 (24 GB) | INT8 (12 GB) | W4A8 (8 GB) |
|---|---|---|---|
| Velocidad (segundos de habla por segundo, RTX 4090, expertos en RAM del sistema) | 2,7x | 1,5x | 1,0x (tiempo real) |
| Tomas completas de 120 (ambas releases, mismas semillas) | 108 frente a 69 en la release anterior | no disponible | completa tantas tomas como FP8 |
| Tomas que quedaron en silencio | de 48 a 1 | no disponible | no disponible |

| Metrica adicional | Valor |
|---|---|
| Historia de dos voces de diez minutos | de 225 s a 111 s |
| Tamaño FP8 experts + BF16 | 38,6 GB (RAM del sistema ~48 GB) |
| Tamaño INT8 experts + BF16 | 38,7 GB (RAM del sistema ~48 GB) |
| Tamaño W6A8 experts + BF16 | 32,7 GB (RAM del sistema ~40 GB) |
| Tamaño W4A8 experts + BF16 | 24,6 GB (RAM del sistema ~32 GB) |
| Codec | 1,6 GB |

## Requisitos de hardware

- VRAM estimada: el modelo completo no cabe en GPU de consumo; los expertos pueden residir en RAM del sistema y el resto en VRAM. El autor reporta funcionamiento en tarjetas desde 8 GB.
- GPU recomendadas: RTX 4090 (24 GB) para la variante FP8 a 2,7x tiempo real; tarjetas de 12 GB para INT8 a 1,5x; tarjetas de 8 GB para W4A8 a 1,0x (tiempo real).
- RAM del sistema: ~48 GB para FP8 e INT8, ~40 GB para W6A8 y ~32 GB para W4A8.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con la variante W4A8, siempre que se disponga de la RAM del sistema indicada.
- Opciones de despliegue: nodos nativos de ComfyUI del proyecto ComfyUI-Drama3. No se documentan otros runners (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: 2,7x, 1,5x y 1,0x segundos de habla por segundo en 24, 12 y 8 GB respectivamente, medidos en una RTX 4090 con los expertos en RAM del sistema. Las cifras de 12 y 8 GB se obtuvieron con el resto de la tarjeta ocupada por otro proceso.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base es Drama 3 de Fish Audio, y este repositorio es una redistribución cuantizada del mismo; no se han facilitado resultados frente a otros sistemas TTS como XTTS, Bark, Tortoise o modelos comerciales, por lo que la comparativa se marca como no disponible.

## Limitaciones y advertencias

- La licencia Fish Audio Community License no es de código abierto; es imprescindible revisar sus términos antes de cualquier uso comercial o redistribución.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni validación independiente.
- El tamaño del repo es de 270,6 GB, lo que implica una descarga considerable aunque solo se necesite uno de los archivos de modelo.
- Requiere actualizar primero los nodos de ComfyUI-Drama3: los nodos antiguos rechazan estos archivos con el error `unexpected ['line_head.weight']`.
- Las cifras de velocidad en 12 y 8 GB se midieron con parte de la tarjeta ocupada por otro proceso, por lo que pueden no ser representativas de un sistema dedicado.
- No se documentan los idiomas soportados ni el comportamiento multilingüe; la model card solo incluye ejemplos en inglés.
- Riesgo de alucinación y de artefactos en la síntesis: la propia model card reporta tomas incompletas y tomas en silencio, aunque reducidas en la última release.
- La clonación de voz plantea riesgos de suplantación y uso indebido; conviene aplicar controles de consentimiento y verificación en cualquier despliegue real.
- No se dispone de información sobre sesgos del modelo, longitud de contexto ni parámetros activos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CyberSys/Drama-3-ComfyUI
- Modelo base Drama 3 de Fish Audio: https://huggingface.co/fishaudio/drama-3
- Repositorio de nodos ComfyUI-Drama3: https://github.com/PedroMarinhoDev/ComfyUI-Drama3
- Página de demostración: https://pedromarinhodev.github.io/ComfyUI-Drama3/
- Archivos de la primera release: https://huggingface.co/PedroMarinhoDev/Drama-3-ComfyUI/tree/main/v1
- Corpus VCTK (CSTR, Universidad de Edimburgo, 2019): https://datashare.ed.ac.uk/handle/10283/3443
- Película de dominio público "Our Food and Our Health" (1948): https://archive.org/details/gov.dod.dimoc.29761
