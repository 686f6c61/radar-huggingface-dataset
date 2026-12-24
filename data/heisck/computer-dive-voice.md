# heisck/computer-dive-voice

## Resumen

`heisck/computer-dive-voice` es un paquete de pesos en formato GGUF (cuantizados) derivado de `neuphonic/neutts-mini-1`, el modelo de síntesis de voz (text-to-speech) de la empresa Neuphonic. No se trata de un modelo nuevo: el autor del repositorio, heisck, lo publica como copia sin modificar de los tres archivos que necesita el proyecto Computer Dive (descrito como un sistema que "habla" con esta voz) para funcionar con NeuTTS Mini 1 en la revisión `0d00c58515ae2063ef41a9781a64005a0bab6ed0` del modelo original.

Con unos 37 millones de parámetros en sus pesos (según los metadatos del Hub) y un tamaño de repositorio de aprox. 0,1 GB, está pensado para síntesis de voz ligera y despliegue en local. El autor advierte explícitamente de que la copia no está hecha ni respaldada por Neuphonic y que faltan la documentación original y el diccionario japonés. Su interés practico reside en ser un ejemplo de reconstrucción de voz (voice cloning/guion) empaquetada en GGUF y lista para consumirse, pero con una licencia que restringe el uso comercial por encima de un millón de dólares de facturación anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz derivado de NeuTTS Mini 1; no se detalla en la model card) |
| Parametros totales | 37.043.409 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | NeuTTS Open License 1.1 (restricción comercial; partes de Qwen3-TTS bajo Apache 2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF, DPO u otro ajuste. Los únicos datos arquitectónicos disponibles son los de la propia ficha del repositorio: pesos cuantizados en GGUF, 37 millones de parámetros y una parte del modelo procedente de Qwen3-TTS (entre ellas el codificador de voz completo) bajo licencia Apache 2.0, según `THIRD_PARTY_NOTICES.md`. El resto, incluido el sistema de voz, se distribuye bajo la NeuTTS Open License 1.1.

No se trata de un entrenamiento nuevo: es una copia literal de los archivos de `neuphonic/neutts-mini-1` en la revisión indicada, por lo que las innovaciones técnicas (si las hay) son las de NeuTTS Mini 1 y no están documentadas en este repositorio. Tampoco se ha verificado su disponibilidad en ningún pipeline ni en ninguna demo pública.

## Capacidades

- Síntesis de voz a partir de texto (pipeline declarado: text-to-speech).
- Capacidad de reconstrucción de voz (voice cloning) por estar basada en NeuTTS Mini 1; no se especifica el modo exacto de condicionamiento.
- Empaquetado en GGUF, lo que permite carga en runtimes compatibles con GGUF (llama.cpp, Ollama, etc.).
- No se documentan capacidades multilingües; de hecho, el autor advierte de que falta el diccionario japonés presente en el modelo original.
- No hay soporte de tool calling, agentes ni razonamiento: es un modelo de voz, no de lenguaje.
- No se documentan modos de pensamiento, visión ni audio de entrada.

## Casos de uso

- Integración en el proyecto Computer Dive: dar voz al asistente descrito en `https://github.com/heisck/computer-dive`, directamente con los archivos tal y como se distribuyen.
- Prototipado local de TTS ligero: con 37 millones de parámetros y 0,1 GB de pesos, cabe sobradamente en un portátil y sirve para iterar con voz generada sin depender de la nube.
- Generación de narración para demos o vídeos internos: lectura de guiones largos, con la ventaja de la licencia permisiva por debajo del umbral de facturación comercial.
- Pruebas de cuantización GGUF: al ser un repositorio derivado en GGUF, resulta adecuado para medir el impacto de distintas cuantizaciones en calidad de audio y latencia.
- Reutilización en proyectos open source personales o de investigación: redistribución permitida bajo la licencia mencionada, siempre que se mantengan las notas de terceros.
- Contexto educativo: sirve como caso de estudio para entender cómo se empaquetan los pesos de síntesis de voz en un repo GGUF y cómo se gestionan licencias mixtas (NeuTTS + Apache 2.0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 0,5 GB en inferencia por los 37 millones de parámetros y 0,1 GB de pesos; el pico real depende del runtime y del tamaño de la ventana de audio.
- Cabe en cualquier GPU consumidora, incluidas intégradas y modelos de gama baja (RTX 3050/SD, portátiles sin GPU dedicada); también funciona en CPU.
- GPUs recomendadas: no se especifican; por tamaño, no se requiere A100 ni H100, y una RTX 4090 estaría muy sobredimensionada.
- Opciones de despliegue: runtimes compatibles con GGUF (llama.cpp y Ollama figuran entre los habituales); no se documenta soporte en vLLM ni TGI porque esos runtimes se centran en modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heisck/computer-dive-voice | 37 M | no disponible | GGUF | NeuTTS Open License 1.1 + Apache 2.0 (partes) | Repo HF con 0 descargas, 0 likes |
| neuphonic/neutts-mini-1 | no disponible en la informacion proporcionada | no disponible | no disponible | NeuTTS Open License 1.1 (presumible) | Disponible en HF, modelo base |
| Otros TTS ligeros comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento publicados para este repositorio ni para su modelo base en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia restrictiva: la NeuTTS Open License 1.1 permite uso y redistribución, pero **prohíbe el uso comercial a partir de un millón de dólares de ingresos anuales**; revisar `LICENSE` y `THIRD_PARTY_NOTICES.md` antes de integrarlo en producto.
- Es una copia no oficial: el propio autor indica que no está hecha ni respaldada por Neuphonic; puede quedar desactualizada respecto al modelo original.
- Faltan artefactos del modelo original, en particular la documentación y el diccionario japonés, lo que puede degradar o romper la síntesis en japonés.
- Se desconocen sesgos de voz, idiomas realmente soportados y calidad subjetiva; no hay benchmarks ni evaluaciones disponibles.
- Riesgo de alucinaciones propio de un TTS: pronunciación incorrecta, omisiones o artefactos en textos largos o con caracteres especiales.
- La fecha de creación (2026-12-24) y el repositorio con 0 descargas y 0 likes implican que no hay evidencia de uso en producción ni de mantenimiento continuado.
- No hay información de seguridad de contenido, moderación ni filtros; el uso en aplicaciones abiertas requiere mitigaciones por cuenta propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/heisck/computer-dive-voice
- Modelo base NeuTTS Mini 1: https://huggingface.co/neuphonic/neutts-mini-1
- Proyecto Computer Dive: https://github.com/heisck/computer-dive
- Licencia en el repositorio: `LICENSE` (NeuTTS Open License 1.1)
- Licencia de terceros: `licenses/Apache-2.0.txt` y `THIRD_PARTY_NOTICES.md` dentro del repositorio
