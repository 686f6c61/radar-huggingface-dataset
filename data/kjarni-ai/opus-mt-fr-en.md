# kjarni-ai/opus-mt-fr-en

## Resumen

opus-mt-fr-en es un modelo de traducción automática francés-inglés empaquetado por kjarni-ai para su ejecución local mediante Kjarni, una librería nativa que no requiere entorno Python, servidor ni servicio en la nube. No se trata de un modelo nuevo: los pesos de traducción son los del Helsinki-NLP/opus-mt-fr-en original, desarrollado por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki, y solo cambia el formato de distribución.

El modelo resuelve la traducción unidireccional fr→en en entornos donde no se quiere depender de infraestructura Python ni de APIs externas, ofreciendo una única librería nativa con bindings para Python, Rust, C#, C++ y Go. Con 75,19 millones de parámetros y un repositorio de 0,3 GB, está pensado para integrarse en aplicaciones de escritorio, servicios embebidos o pipelines ligeros.

Su relevancia actual reside en la portabilidad: el empaquetado convierte los dos tokenizadores SentencePiece originales en un único `tokenizer.json` y almacena los pesos en safetensors compartiendo una sola vez el embedding compartido, lo que reduce el tamaño y simplifica el despliegue. La licencia Apache 2.0 y la ausencia de dependencias pesadas lo hacen atractivo para productos que necesitan traducción local fiable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | 75.193.466 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el empaquetado no documenta cuantizaciones) |
| Idiomas soportados | fr (origen), en (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es Marian, un transformer encoder-decoder diseñado específicamente para traducción automática neuronal, tal como se describe en el paper OPUS-MT de Tiedemann y Thottingal (EAMT 2020). El modelo es unidireccional: traduce exclusivamente de francés a inglés, y para la dirección inversa existe un modelo separado (opus-mt-en-fr).

El entrenamiento y la evaluación corresponden íntegramente al modelo original de Helsinki-NLP; el repositorio de kjarni-ai no aporta información sobre el número de tokens, la composición del dataset ni si hubo ajuste por RLHF o DPO. La única modificación documentada es de empaquetado: los pesos se guardan en safetensors con el embedding compartido almacenado una sola vez, y los dos tokenizadores SentencePiece se convierten en un único `tokenizer.json`. El autor indica que, sobre 10 frases de prueba, la salida en CPU y GPU coincide palabra por palabra con transformers ejecutando el modelo original, tanto con beam search propio del modelo como con decodificación greedy.

## Capacidades

- Traducción de texto francés a inglés, en una sola dirección.
- Ejecución local sin runtime de Python, servidor ni servicio en la nube, mediante la librería nativa Kjarni.
- API disponible en Python, Rust, C#, C++ (C++23) y Go, además de interfaz de línea de comandos.
- Descarga diferida del modelo (aproximadamente 300 MB) en el primer uso.
- Decodificación con beam search propio del modelo o greedy, según la configuración.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción de documentación técnica: integrado en un pipeline de publicación que convierte documentación en francés a inglés antes de publicarla, aprovechando la ejecución local y la licencia Apache 2.0.
- Aplicaciones de escritorio multilingües: un editor o cliente de correo puede incorporar traducción fr→en embebida mediante el binding de C# o C++ sin empaquetar un intérprete de Python.
- Servicios backend en Rust o Go: microservicios que traducen contenido generado por usuarios en tiempo real usando la librería nativa, con menor huella de despliegue que una pila de transformers.
- Procesamiento por lotes de corpus: traducción masiva de textos franceses a inglés en scripts de CLI (`kjarni translate`) para preparación de datasets o análisis de contenido.
- Herramientas de soporte al cliente: traducción de mensajes entrantes en francés a inglés para que un agente o un sistema de ticketing los procese, manteniendo los datos en la infraestructura propia.
- Aplicaciones offline o con requisitos de privacidad: entornos sin conectividad o con restricciones para enviar texto a servicios cloud, donde el modelo se ejecuta íntegramente en la máquina local.
- Prototipado rápido en Python: uso del paquete `kjarni` para validar flujos de traducción sin instalar torch ni gestionar entornos virtuales complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite a la model card original de Helsinki-NLP/opus-mt-fr-en para datos de entrenamiento, benchmarks y limitaciones, pero no reproduce métricas (BLEU, COMET u otras) en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 75,19 millones de parámetros; en fp32 ocupa aproximadamente 300 MB de pesos, por lo que la VRAM necesaria es muy reducida (del orden de cientos de MB incluyendo activaciones y buffers).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; no requiere A100 ni H100. Una RTX 4090 o GPUs de gama media-baja son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: Kjarni (CLI, Python, Rust, C#, C++, Go); el modelo original es compatible con transformers y con el ecosistema Marian, aunque este empaquetado concreto está orientado a Kjarni.
- Latencia y throughput estimados: no disponibles. El autor solo documenta coincidencia de salida con transformers en 10 frases de prueba, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-fr-en | 75,19 M | no disponible | fr→en | Apache 2.0 | safetensors, Kjarni |
| Helsinki-NLP/opus-mt-fr-en | 75,19 M (mismos pesos) | no disponible | fr→en | Apache 2.0 | PyTorch/transformers |
| kjarni-ai/opus-mt-en-fr | no disponible en esta ficha | no disponible | en→fr | Apache 2.0 (según repositorio hermano) | safetensors, Kjarni |

La comparación directa con el modelo original de Helsinki-NLP es la más relevante: comparten pesos idénticos y licencia, y difieren únicamente en el empaquetado y el runtime de ejecución. No se dispone de datos de benchmarks para comparar rendimiento de traducción con otras alternativas.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de francés a inglés; para la dirección inversa hay que usar el modelo opus-mt-en-fr.
- No es un modelo nuevo: cualquier limitación del Helsinki-NLP/opus-mt-fr-en original (sesgos, calidad en dominios específicos, cobertura léxica) se hereda íntegramente.
- Riesgo de alucinación y errores de traducción en textos ambiguos, jerga, dominios muy técnicos o frases con estructura atípica, propio de los sistemas de traducción neuronal.
- Longitud de contexto no documentada en esta ficha; no se debe asumir una ventana larga para documentos extensos sin verificar el comportamiento del modelo original.
- Solo cubre el par fr-en; no ofrece capacidades multilingües adicionales.
- Requiere Kjarni 0.8.9 o posterior; el empaquetado está ligado a ese ecosistema y no se distribuye como checkpoint estándar de transformers en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el autor aclara que Kjarni y este empaquetado no están afiliados ni respaldados por la Universidad de Helsinki.
- No hay datos publicados de benchmarks ni de rendimiento en esta información; conviene evaluar la calidad en el dominio concreto antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-fr-en
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- Modelo inverso (en→fr): https://huggingface.co/kjarni-ai/opus-mt-en-fr
- Documentación de Kjarni: https://kjarni.ai
- Paper OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
- Repositorio de transformers: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
