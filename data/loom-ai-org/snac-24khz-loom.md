# loom-ai-org/snac-24khz-loom

## Resumen

SNAC 24 kHz (decoder) es un codec neuronal de audio multi-escala empaquetado en formato GGUF para el motor loom.cpp. Se trata de una exportación del checkpoint original `hubertsiuzdak/snac_24khz`, con los pesos sin modificar, que convierte secuencias de tokens de codec en forma de onda de audio. Lo desarrolla el proyecto loom-ai-org como parte de su familia de exportaciones "family 11", siendo el primer codec de la familia con codebooks a distintas tasas de frame.

El modelo resuelve la mitad de decodificación del pipeline de compresión de audio SNAC: recibe códigos discretos organizados en frames y reconstruye audio a 24 kHz. No es un modelo de lenguaje ni genera texto: es un componente de infraestructura de audio que se usa habitualmente como etapa final de modelos autorregresivos de texto-a-audio como Orpheus.

Su relevancia actual está en que permite ejecutar la decodificación de SNAC dentro del ecosistema loom.cpp con un único fichero GGUF autodescriptivo, que declara sus propios hiperparámetros (número de codebooks, tamaño de codebook, tasa de frame), su grafo y su driver, lo que simplifica el despliegue sin dependencias del framework original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal de audio multi-escala (SNAC), decoder con tres codebooks a tasas distintas |
| Parametros totales | 13.128.769 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (codec, no modelo de lenguaje); frames de 2048 muestras a 24 kHz |
| Tipos de cuantizacion | no disponible (el repo distribuye un GGUF; no se documentan variantes de cuantizacion) |
| Idiomas soportados | no disponible (codec sin vocabulario ni idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (`snac-24khz.gguf`), exportado con loom-exporter |

## Arquitectura y entrenamiento

SNAC es un codec neuronal de audio multi-escala. La innovación principal es que sus tres codebooks operan a tasas de frame diferentes mediante los `vq_strides` `[4, 2, 1]`: el codebook 0 emite un código por cada cuatro del codebook 2, de modo que la representación jerarquiza la información temporal. El decoder reconstruye 2048 muestras por frame a 24 kHz, con una tasa de 11,72 frames por segundo y una tasa de bits de 0,98 kbps. Un frame completo ocupa 7 identificadores en disposición level-major: columna 0 para el codebook 0, columnas 1-2 para los dos sub-frames del codebook 1 y columnas 3-6 para los cuatro del codebook 2.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO: esta ficha describe una exportación de un checkpoint existente, no un entrenamiento nuevo. La innovación técnica del paquete es el formato: un único GGUF autodescriptivo que embebe las topologías de grafo, el tokenizador (si lo hubiera) y el script driver, con los hiperparámetros del codec declarados en el propio fichero. La decodificación es estocástica: el decoder original añade ruido gaussiano (`randn * linear(x)`) en cuatro puntos, y el driver de loom.cpp lo genera de forma sembrada (`seed=`), con un valor por defecto fijo para que dos ejecuciones con los mismos códigos coincidan.

## Capacidades

- Decodificación de tokens de codec SNAC a forma de onda de audio a 24 kHz.
- Entrada en formato frame-major (todos los códigos del frame 0, luego el frame 1, etc.) o lista plana; rechaza listas que no sean un número entero de frames.
- Inferencia por lotes mediante `model.codes2speech.infer(codes)`.
- Streaming en vivo mediante `model.codes2speech.stream()`, con `push()` y `finish()`; la concatenación de las piezas equivale a una inferencia única sobre todos los frames.
- Decodificación estocástica reproducible con semilla configurable (`seed=`).
- Introspección de hiperparámetros declarados por el fichero: `codec.n_codebooks`, `codec.codebook_size`, `codec.frame_rate` y `sample_rate` del contrato.
- Acceso al driver embebido mediante `model.driver_source` para ajustar parámetros no expuestos por la API de alto nivel.
- No incluye la mitad de codificación (audio a códigos); no soporta tool calling, agentes ni capacidades multilingües por no ser un modelo de lenguaje.

## Casos de uso

- Síntesis de voz en pipelines TTS autorregresivos: modelos como Orpheus emiten tokens SNAC que este decoder convierte en audio a 24 kHz, actuando como etapa final del pipeline de generación de voz.
- Streaming de audio en tiempo real: la API `stream()` permite empujar frames conforme llegan del modelo generador y reproducir audio con baja latencia, adecuado para asistentes conversacionales.
- Reproducción determinista para pruebas y CI: la semilla por defecto hace que los mismos códigos produzcan siempre la misma onda, lo que permite tests de regresión de audio sin variabilidad.
- Prototipado de codecs de audio en C++/GGUF: sirve como referencia para integrar decodificación SNAC en aplicaciones nativas mediante loom.cpp sin depender de PyTorch.
- Investigación en compresión neuronal de audio: con 0,98 kbps y 11,72 frames por segundo, permite experimentar con representaciones jerárquicas de audio y evaluar la calidad de reconstrucción.
- Generación de audio condicionada por códigos en entornos embebidos o de bajos recursos: un único fichero de 0,1 GB con 13,1 millones de parámetros se despliega con una huella mínima.
- Reconstrucción de audio en herramientas de edición o postproducción que ya dispongan de tokens SNAC y necesiten renderizar la onda final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; con 13,1 millones de parámetros, el fichero GGUF ocupa aproximadamente 0,1 GB y la inferencia requiere del orden de unos pocos cientos de MB incluyendo buffers de activación (estimación, no dato oficial).
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; no requiere A100 ni H100. Funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo y también en CPU, dado el reducido tamaño del modelo.
- Opciones de despliegue: motor loom.cpp con el binding `loom-py` (`loom-py-rt` en PyPI, instalación con `pip install -U "loom-py-rt[hub]>=1.0.0"`).
- Latencia y throughput: no disponibles; no se documentan cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de bits | Licencia | Formato |
|---|---|---|---|---|---|
| SNAC 24 kHz (este) | 13,1 M | no aplica | 0,98 kbps | MIT | GGUF (loom.cpp) |
| SNAC 24 kHz original (`hubertsiuzdak/snac_24khz`) | 13,1 M | no aplica | 0,98 kbps | MIT | PyTorch (checkpoint original) |
| Otros codecs neuronales (EnCodec, DAC) | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparación más directa es con el checkpoint original de SNAC: mismos pesos y misma licencia, pero el original incluye las mitades de codificación y decodificación y requiere el framework de PyTorch, mientras que esta exportación solo incluye la decodificación y se ejecuta en loom.cpp. No se dispone de datos de benchmarks para comparar la calidad de reconstrucción frente a otros codecs.

## Limitaciones y advertencias

- Solo incluye la mitad de decodificación; la codificación (audio a códigos) no está en este paquete y requiere el checkpoint original.
- La decodificación es estocástica: el decoder añade ruido en cuatro puntos. Sin semilla fija, dos ejecuciones pueden diferir; con la semilla por defecto, son reproducibles.
- El suelo de ruido es reconstruido, no reproducido: a 0,98 kbps un siseo de fondo constante vuelve ligeramente modulado, audible como una onda lenta bajo pasajes silenciosos. Es comportamiento del modelo original, no de la exportación.
- No deshace patrones de retardo: los modelos autorregresivos suelen desplazar el stream k en k pasos; el llamador debe entregar los códigos ya alineados.
- El orden de los códigos es level-major; un modelo que emita tokens SNAC de 7 en 7 puede intercalarlos en profundidad y el reordenamiento corre a cargo del llamador.
- No es un modelo de lenguaje: no tiene vocabulario, no soporta tool calling, agentes ni capacidades multilingües, y no debe evaluarse como tal.
- Sesgos conocidos: no disponibles; al ser un codec de audio, los sesgos potenciales dependerían de los datos de entrenamiento del modelo original, no documentados aquí.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo es de artefactos de reconstrucción en el audio generado.
- Licencia MIT, heredada del modelo base, permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/snac-24khz-loom
- Modelo base: https://huggingface.co/hubertsiuzdak/snac_24khz
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Paquete loom-py-rt en PyPI: https://pypi.org/project/loom-py-rt/
- Repositorio original de SNAC: https://github.com/hubertsiuzdak/snac
