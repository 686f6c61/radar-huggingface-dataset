# MobiusDevelopment/Whisper-Small-CT2

## Resumen

Whisper-Small-CT2 es una conversión al formato CTranslate2 del modelo de reconocimiento automático del habla (ASR) whisper-small de OpenAI, publicada por el usuario MobiusDevelopment. No se trata de un modelo entrenado desde cero ni de un fine-tuning propio: la model card indica explícitamente que los ficheros son idénticos a los de Systran/faster-whisper-small en el commit 536b0662742c02347bc0e980a01041f333bce120. Es, por tanto, un espejo del artefacto ya optimizado para faster-whisper.

El interés práctico reside en el formato: CTranslate2 permite ejecutar el modelo con cuantización int8 y planificación eficiente en CPU, lo que reduce los requisitos de memoria y acelera la inferencia frente a la implementación original en PyTorch. whisper-small es la variante intermedia de la familia Whisper, con unos 244 millones de parámetros, y ofrece un equilibrio razonable entre precisión de transcripción y coste computacional.

La relevancia de esta ficha es limitada como modelo "nuevo": no aporta pesos inéditos ni mejoras de entrenamiento. Su utilidad es la de un contenedor listo para desplegar con faster-whisper en entornos sin GPU o con GPU modesta, con licencia MIT heredada de OpenAI. El repositorio ocupa 0,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), convertido a CTranslate2 |
| Parametros totales | Aproximadamente 244 millones (whisper-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (caracteristica de Whisper) |
| Tipos de cuantizacion | int8 (mencionada en el ejemplo de uso); otras variantes de CTranslate2 no documentadas en la model card |
| Idiomas soportados | No disponible en la model card (whisper-small original soporta multitud de idiomas, pero no se detalla aqui) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin y ficheros asociados); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder entrenado por OpenAI para transcripcion y traduccion de voz a texto, con una entrada de audio convertida a espectrograma log-Mel y una ventana fija de 30 segundos. whisper-small cuenta con aproximadamente 244 millones de parametros y 12 capas en encoder y decoder, con 12 cabezas de atencion y una dimension de modelo de 768.

Esta publicacion no incluye entrenamiento ni ajuste adicional: es una conversion de pesos al formato CTranslate2 realizada sobre el artefacto de Systran/faster-whisper-small. CTranslate2 aplica optimizaciones de inferencia como la cuantizacion int8, la fusion de operaciones y la gestion eficiente de memoria, orientadas a despliegue en CPU y GPU. No se documentan en la model card datos sobre tokens de entrenamiento, composicion del dataset, RLHF ni innovaciones propias.

## Capacidades

- Transcripcion automatica del habla a texto (ASR) sobre audio en multiples idiomas, segun las capacidades heredadas de whisper-small.
- Traduccion de voz a texto en ingles desde otros idiomas (capacidad nativa de Whisper, no detallada en esta model card).
- Deteccion de idioma y marcas temporales por segmento mediante la API de faster-whisper.
- Ejecucion en CPU con cuantizacion int8, segun el ejemplo de uso de la model card.
- Integracion con la libreria faster-whisper mediante `WhisperModel` y `transcribe`.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento, ya que es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio en texto con marcas temporales por segmento, adecuado para generar actas automaticas en entornos de oficina sin GPU dedicada gracias a la cuantizacion int8.
- Subtitulado de video: la salida por segmentos con timestamps permite generar ficheros de subtitulos (SRT/VTT) para contenido grabado, con coste bajo al ejecutarse en CPU.
- Procesamiento por lotes de archivos de audio: al ser un artefacto CTranslate2, se puede integrar en pipelines que transcriben grandes volumenes de grabaciones de forma secuencial o paralela en servidores sin acelerador.
- Asistentes de voz en aplicaciones de escritorio: la ejecucion en CPU con int8 facilita empaquetar transcripcion local en herramientas de escritorio o aplicaciones de notas, sin depender de servicios en la nube.
- Indexacion y busqueda de contenido audiovisual: transcribir podcasts o archivos de audio para alimentar un indice de busqueda de texto, aprovechando la salida segmentada.
- Prototipado y evaluacion de sistemas ASR: al ser un espejo de faster-whisper-small, sirve como referencia para comparar latencia y precision frente a variantes mayores (medium, large) en un mismo entorno de despliegue.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en entornos donde no se dispone de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion int8 el modelo ocupa del orden de cientos de MB, por lo que cabe en GPU de gama baja y en CPU.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU con al menos 2-4 GB de memoria libre deberia poder ejecutarlo en int8, aunque no hay datos confirmados.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060 o superiores, aunque el fabricante no lo documenta.
- Opciones de despliegue: faster-whisper (documentado), CTranslate2 de forma directa; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| MobiusDevelopment/Whisper-Small-CT2 | ~244 M | CTranslate2 | MIT | Hugging Face (espejo) |
| Systran/faster-whisper-small | ~244 M | CTranslate2 | MIT | Hugging Face (origen de los ficheros) |
| openai/whisper-small | ~244 M | PyTorch (safetensors) | MIT | Hugging Face |
| openai/whisper-medium | ~769 M | PyTorch (safetensors) | MIT | Hugging Face |

La comparativa se limita a variantes del mismo modelo o de la misma familia, ya que no se dispone de datos de rendimiento para contrastar con alternativas de otros autores. La diferencia clave frente a openai/whisper-small es el formato CTranslate2, orientado a inferencia optimizada; frente a whisper-medium, el menor tamano implica menor coste pero, previsiblemente, menor precision, extremo no cuantificado en la informacion disponible.

## Limitaciones y advertencias

- No aporta mejoras sobre whisper-small original: es una conversion de formato, con ficheros identicos a Systran/faster-whisper-small.
- Riesgo de alucinacion conocido en modelos Whisper, especialmente en audio con ruido, silencios largos o habla poco clara; no se documenta mitigacion especifica.
- Sesgos heredados del entrenamiento de OpenAI, no evaluados en esta publicacion.
- La model card no detalla los idiomas soportados; la cobertura multilingue depende de whisper-small y no esta verificada aqui.
- Limite de ventana de 30 segundos por segmento, inherente a Whisper; audios mas largos requieren segmentacion.
- Licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base de OpenAI.
- Sin descargas ni validacion de la comunidad en el momento de la consulta; el repositorio es un espejo sin mantenimiento documentado.
- No hay datos publicados de latencia, throughput ni benchmarks para este artefacto concreto.

## Enlaces

- Hugging Face: https://huggingface.co/MobiusDevelopment/Whisper-Small-CT2
- Modelo base: https://huggingface.co/openai/whisper-small
- Origen de los ficheros: https://huggingface.co/Systran/faster-whisper-small
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
