# mouthful/japanese-hubert-base-phoneme-ctc-v4-onnx-fp16

## Resumen

`mouthful/japanese-hubert-base-phoneme-ctc-v4-onnx-fp16` es una exportación a ONNX con pesos en precisión FP16 del reconocedor fonémico japonés `prj-beatrice/japanese-hubert-base-phoneme-ctc-v4`, a su vez construido sobre el encoder `rinna/japanese-hubert-base`. El modelo toma una forma de onda de audio a 16 kHz y devuelve logits por fotograma (uno cada 20 ms) que, tras aplicar decodificación CTC, se traducen en secuencias de fonemas del japonés.

El autor de la exportación es el usuario `mouthful`, que lo prepara para el juego de pronunciación Mouthful en teléfonos móviles. La relevancia de esta versión concreta es de despliegue: al estar en ONNX y en FP16, el modelo puede ejecutarse en runtimes ligeros (ONNX Runtime, dispositivos móviles, CPU sin GPU) con un peso de repositorio de aproximadamente 0,2 GB, lo que lo hace apto para inferencia en el borde.

No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de formato y precisión: la arquitectura, los datos de entrenamiento y las capacidades son las del modelo original de `prj-beatrice`, del que esta ficha hereda toda la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT base (transformer encoder auto-supervisado para habla), cabeza CTC para reconocimiento de fonemas |
| Parametros totales | no disponible (el modelo base es HuBERT base, del orden de 95 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: forma de onda a 16 kHz; salida: un fotograma cada 20 ms) |
| Tipos de cuantizacion | FP16 (pesos en float16); el original en PyTorch no especifica otras |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), acompañado de `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un reconocedor fonémico CTC basado en HuBERT. HuBERT es un encoder tipo transformer preentrenado de forma auto-supervisada sobre audio de habla mediante objetivos de predicción de unidades ocultas (clustering de características acústicas). Sobre ese encoder, el modelo original de `prj-beatrice` añade una cabeza de clasificación con pérdida Connectionist Temporal Classification (CTC), que permite alinear secuencias de audio de longitud variable con secuencias de fonemas sin necesidad de alineamientos forzados por fotograma.

La entrada es un tensor `input_values` float32 de forma (1, muestras) a 16 kHz, normalizado a media cero y varianza unidad. La salida es un tensor `logits` float32 de forma (1, fotogramas, vocabulario), con un fotograma cada 20 ms. El `pad_token_id` definido en `config.json` actúa como token blank de CTC, y `vocab.json` mapea los identificadores de token a fonemas.

Esta versión concreta no introduce cambios de arquitectura ni reentrenamiento: solo convierte el modelo de PyTorch a ONNX y almacena los pesos en float16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó algún tipo de ajuste fino adicional (RLHF/DPO no aplica a un modelo de reconocimiento de habla).

## Capacidades

- Reconocimiento de fonemas del japonés a partir de audio a 16 kHz, con resolución temporal de 20 ms por fotograma.
- Decodificación CTC (greedy o beam search) para obtener la secuencia de fonemas a partir de los logits.
- Inferencia en el borde: el formato ONNX FP16 permite ejecución en CPU, dispositivos móviles y runtimes ligeros sin necesidad de GPU.
- Integración sencilla en pipelines de audio: entrada de forma de onda normalizada, salida de logits por fotograma.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio generativo).
- Capacidad multilingüe limitada al japonés; no se declaran otros idiomas.

## Casos de uso

- Juegos de pronunciación y aprendizaje de idiomas: el modelo evalúa la pronunciación del usuario comparando la secuencia de fonemas reconocida con la esperada, como en el juego Mouthful para el que se exportó esta versión. La resolución de 20 ms por fotograma permite detectar errores de articulación localizados.
- Aplicaciones móviles offline de reconocimiento fonémico: al estar en ONNX FP16 y ocupar unos 0,2 GB, puede empaquetarse en una app Android o iOS y ejecutarse sin conexión mediante ONNX Runtime Mobile.
- Evaluación automática de acento y fluidez: en herramientas de práctica de japonés, los logits CTC permiten calcular puntuaciones de alineamiento entre la producción del hablante y una transcripción fonémica de referencia.
- Sistemas de subtitulado fonético y transcripción asistida: como paso previo a un modelo de lenguaje para transcripción de audio japonés, el reconocedor fonémico aporta una representación intermedia robusta frente a variaciones acústicas.
- Investigación en fonética computacional: extracción de secuencias fonémicas de corpus de audio japonés para análisis de variación dialectal o estudio de coarticulación, con la ventaja de ejecutarse en CPU.
- Pipelines de verificación de pronunciación en atención al cliente o educación: integración en servidores sin GPU para validar pronunciaciones de nombres o términos japoneses en procesos automatizados.
- Prototipado rápido en el navegador: ONNX Runtime Web permite ejecutar el modelo en el cliente para demos interactivas de reconocimiento fonémico sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta exportación no incluye métricas (como PER, WER o exactitud fonémica) ni comparaciones con otros modelos; remite a la model card del modelo original `prj-beatrice/japanese-hubert-base-phoneme-ctc-v4` para detalles, que no se han proporcionado en esta búsqueda.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos FP16 y un repositorio de 0,2 GB, la huella en memoria es del orden de unos cientos de MB, apta para CPU.
- GPU recomendadas: no se especifican; al ser un modelo pequeño en ONNX FP16, cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) o incluso CPU moderna es suficiente.
- Cabe en GPU consumer: sí, con amplio margen; también en dispositivos móviles y CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, Java, JavaScript/Web, Mobile), y conversión adicional a otros formatos si se requiere (por ejemplo, a GGUF mediante herramientas externas, no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada; la resolución de salida es de un fotograma cada 20 ms, lo que fija la granularidad temporal de la salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| mouthful/japanese-hubert-base-phoneme-ctc-v4-onnx-fp16 | no disponible (HuBERT base) | Audio 16 kHz, salida cada 20 ms | Reconocimiento de fonemas japonés | Apache-2.0 | ONNX FP16 |
| prj-beatrice/japanese-hubert-base-phoneme-ctc-v4 | no disponible (HuBERT base) | Audio 16 kHz | Reconocimiento de fonemas japonés | Apache-2.0 | PyTorch |
| rinna/japanese-hubert-base | no disponible (HuBERT base) | Audio 16 kHz | Encoder auto-supervisado de habla japonés | no disponible en esta busqueda | PyTorch |

La comparativa se limita a los modelos de la misma familia citados en la model card; no se dispone de datos de rendimiento ni de otros reconocedores fonémicos japoneses comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo reconoce fonemas del japonés; no es multilingüe ni soporta otros idiomas.
- Es un reconocedor fonémico, no un sistema de transcripción ortográfica: la salida son fonemas, no texto en kanji/kana, y requiere un paso de decodificación CTC y, si se desea texto, un mapeo posterior.
- No se han publicado métricas de precisión (PER/WER) en la información disponible, por lo que el rendimiento real en producción es desconocido y debe validarse con datos propios.
- La conversión a FP16 puede introducir pequeñas diferencias numéricas respecto al modelo original en PyTorch; no se documenta una evaluación de dicha degradación.
- Riesgo de errores en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento del modelo original; no se detalla la composición del dataset.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos; el crédito del modelo corresponde a los autores originales (`prj-beatrice` y `rinna`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una exportación reciente y poco validada por la comunidad.
- No se especifica el `pipeline` en los metadatos de Hugging Face, por lo que algunas herramientas automáticas pueden no reconocerlo directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mouthful/japanese-hubert-base-phoneme-ctc-v4-onnx-fp16
- Modelo base: https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v4
- Encoder subyacente: https://huggingface.co/rinna/japanese-hubert-base
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
