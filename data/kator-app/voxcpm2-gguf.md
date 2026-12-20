# kator-app/VoxCPM2-GGUF

## Resumen

VoxCPM2-GGUF es una conversión comunitaria a formato GGUF del modelo de síntesis de voz OpenBMB VoxCPM2, publicada por el usuario kator-app. Se trata de un único fichero GGUF de 2.637.762.784 bytes (unos 2,6 GB) pensado para inferencia local mediante VoxCPM.cpp y para su uso dentro de la aplicación Kator como motor de text-to-speech local. El modelo base tiene 2.384.184.644 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos TTS de ~2,4 mil millones de parámetros, con licencia Apache 2.0.

La conversión aplica cuantización Q8_0 al modelo de lenguaje y mantiene el AudioVAE en F16. No se realizó entrenamiento adicional: es una conversión independiente no avalada por OpenBMB. La relevancia de esta ficha radica en que permite ejecutar un TTS de tamaño medio en hardware de consumo, algo poco habitual en modelos de esta escala, y en que documenta con precisión las condiciones de uso responsable (solo voces autorizadas, divulgación de voz sintética).

Al no estar soportado por los pipelines principales de Hugging Face más allá de la etiqueta text-to-speech, la información pública disponible es limitada: no se publican idiomas soportados, benchmarks propios ni datos de entrenamiento en la model card de la conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base VoxCPM2; la conversión indica un modelo de lenguaje cuantizado Q8_0 más un AudioVAE en F16) |
| Parámetros totales | 2.384.184.644 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (modelo de lenguaje) y F16 (AudioVAE) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único `voxcpm2-Q8_0.gguf`, 2.637.762.784 bytes) |

## Arquitectura y entrenamiento

La model card de la conversión no describe la arquitectura interna del modelo base. Lo que sí indica es que la conversión separa dos componentes: un modelo de lenguaje cuantizado en Q8_0 y un AudioVAE en F16, ambos empaquetados en un único GGUF. El pipeline declarado es text-to-speech, y la librería asociada es `voxcpm`. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

Tampoco se documenta en la información disponible ninguna innovación técnica concreta (decodificación especulativa, atención lineal, arquitecturas híbridas, etc.). La conversión no realizó entrenamiento adicional ni ajuste fino: es una transformación de pesos del modelo original de OpenBMB. Para detalles de arquitectura y entrenamiento del modelo base, la model card remite a la documentación original de openbmb/VoxCPM2.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con referencia de voz autorizada.
- Clonación o condicionamiento por voz de referencia: la model card indica que Kator usa "an authorized voice reference", es decir, el modelo acepta una referencia de voz para condicionar el habla generada.
- Inferencia local mediante VoxCPM.cpp, con 10 pasos de inferencia y CFG de 2.0 como configuración recomendada por la conversión.
- Integración en la aplicación Kator (Settings → Local AI → VoxCPM2).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Síntesis de voz local en escritorio: el modelo se carga como GGUF único en Kator o en VoxCPM.cpp, permitiendo generar audio sin conexión a servicios en la nube. Es adecuado porque el tamaño del fichero (2,6 GB) cabe en equipos de consumo con GPU de gama media.
- Lectura de documentos y artículos: integrado en un lector de texto, el modelo convierte párrafos en audio para accesibilidad o consumo en movilidad, usando una voz de referencia autorizada.
- Asistentes de voz para aplicaciones propias: al ejecutarse localmente, evita enviar texto del usuario a terceros, lo que resulta útil en entornos con requisitos de privacidad.
- Generación de narración para contenidos internos: prototipado de audiolibros, guiones o materiales formativos con voces propias del usuario o con permiso explícito, verificando pronunciación y ritmo antes de publicar.
- Pruebas de integración de pipelines TTS: el formato GGUF y la librería VoxCPM.cpp facilitan experimentar con distintos pasos de inferencia y valores de CFG para medir el equilibrio calidad/latencia.
- Investigación sobre cuantización en TTS: al comparar esta conversión Q8_0 con el modelo base en precisión completa se puede evaluar el impacto de la cuantización en similitud de hablante y naturalidad, tal como advierte la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la conversión remite a la evaluación del modelo original de OpenBMB, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el fichero GGUF ocupa 2,6 GB, por lo que se necesita al menos esa cantidad de memoria más el espacio de trabajo del runtime (AudioVAE en F16 y buffers de inferencia).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: el tamaño del fichero (2,6 GB) es compatible con GPUs de consumo con 4 GB o más de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: VoxCPM.cpp (runtime de referencia de la conversión) y la aplicación Kator. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La configuración recomendada usa 10 pasos de inferencia con CFG 2.0.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La cuantización Q8_0 puede afectar a la calidad del audio generado; la model card recomienda revisar pronunciación, ritmo y similitud de hablante antes de usar el modelo.
- Es una conversión independiente no avalada por OpenBMB; los problemas de calidad deben contrastarse con el modelo base.
- Licencia Apache 2.0 sobre la conversión: cubre el modelo convertido, pero no otorga permiso para suplantar la identidad de ninguna persona.
- Uso responsable: solo deben sintetizarse voces para las que se tenga permiso explícito, y conviene divulgar que el habla es sintética cuando corresponda.
- No se incluyen voces de referencia ni grabaciones de usuarios en el repositorio.
- Idiomas soportados, longitud de contexto y sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación en el sentido de errores de pronunciación o prosodia no documentados; no hay evaluación publicada de la conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kator-app/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Model card del modelo base (versión referenciada): https://huggingface.co/openbmb/VoxCPM2/blob/7936080b41163874f38610f46f438e2c0757f9fd/README.md
- Runtime VoxCPM.cpp: https://github.com/bluryar/VoxCPM.cpp/tree/e5b89534e379c79b923c9969b79c3858d140bedb
