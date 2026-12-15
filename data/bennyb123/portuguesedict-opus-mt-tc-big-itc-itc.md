# BennyB123/portuguesedict-opus-mt-tc-big-itc-itc

## Resumen

`BennyB123/portuguesedict-opus-mt-tc-big-itc-itc` es una conversión a ONNX cuantizada a 8 bits del modelo de traducción neuronal `Helsinki-NLP/opus-mt-tc-big-itc-itc`, desarrollado por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT (Tiedemann y Thottingal, 2020). Está empaquetado para su uso con `transformers.js`, lo que permite ejecutar traducción automática directamente en el navegador o en entornos JavaScript sin servidor.

El modelo realiza traducción directa entre lenguas itálicas (románicas) —portugués, español, italiano, francés, catalán, gallego y rumano— sin pasar por el inglés como lengua pivote. En concreto, el autor lo emplea en PortugueseDict para traducir entre portugués y español seleccionando la lengua destino mediante el token `>>por<<` o `>>spa<<`.

Su relevancia radica en que ofrece traducción de calidad OPUS-MT en un paquete ligero (0,3 GB) ejecutable en cliente, con licencia CC BY 4.0, aunque con la particularidad técnica de que el decodificador carece de caché key/value y requiere un bucle greedy manual en lugar de `generate()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, familia OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ONNX cuantizado) |
| Idiomas soportados | pt, es, it, fr, ca, gl, ro |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (cuantizado, para transformers.js) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder diseñado para traducción automática neuronal, en la variante "tc-big" de OPUS-MT, que corresponde a los modelos de mayor tamaño de la familia. La conversión a ONNX fue realizada por OpenVoiceOS y posteriormente cuantizada a 8 bits, sin modificar los pesos más allá de la conversión de formato y la cuantización.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo original pertenece al proyecto OPUS-MT de la Universidad de Helsinki, que entrena modelos de traducción sobre corpus paralelos del proyecto OPUS. Una innovación práctica relevante de esta conversión es la ausencia de caché key/value en el decodificador, lo que obliga a implementar un bucle greedy que reinyecta toda la salida en cada paso en lugar de usar `generate()`.

## Capacidades

- Traducción automática directa entre lenguas románicas: portugués, español, italiano, francés, catalán, gallego y rumano.
- Selección de lengua destino mediante tokens especiales (`>>por<<` para portugués, `>>spa<<` para español).
- Traducción sin pivote inglés, lo que reduce la pérdida de fidelidad en pares como portugués-español.
- Ejecución en navegador y en entornos JavaScript mediante `transformers.js` con pesos ONNX cuantizados.
- Generación de texto secuencial mediante bucle greedy manual (sin `generate()` por ausencia de caché KV).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción portugués-español en aplicaciones web cliente: el modelo puede integrarse en una aplicación de diccionario o traductor que se ejecute íntegramente en el navegador gracias al paquete ONNX de 0,3 GB y a `transformers.js`, sin necesidad de backend.
- Diccionarios y glosarios bilingües: el autor lo usa en PortugueseDict para resolver traducciones directas entre portugués y español, evitando el pivote inglés y mejorando la precisión en términos y frases.
- Traducción de documentación técnica multilingüe: permite traducir contenidos entre cualquiera de los siete idiomas románicos soportados mediante el token de lengua destino correspondiente.
- Localización de interfaces y textos cortos: adecuado para traducir cadenas de UI, etiquetas y mensajes en aplicaciones que necesiten varios idiomas románicos con un único modelo ligero.
- Procesamiento por lotes en entornos sin GPU: al ser ONNX cuantizado a 8 bits, puede ejecutarse en CPU en servidores modestos o en dispositivos edge para tareas de traducción offline.
- Prototipado e investigación en PLN: útil como línea base reproducible para experimentos de traducción entre lenguas románicas con licencia permisiva CC BY 4.0.
- Traducción en extensiones de navegador: el tamaño reducido y la ejecución en cliente permiten ofrecer traducción bajo demanda sin enviar texto a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,3 GB en disco con cuantización de 8 bits, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible. Al ser un modelo ONNX cuantizado de 0,3 GB, es viable en CPU y en GPU consumer, aunque no se documentan modelos concretos.
- Cabe en GPU consumer: sí, presumiblemente en cualquier GPU con al menos ~1 GB de memoria libre, dado el tamaño del paquete; no se especifica modelo concreto.
- Opciones de despliegue: `transformers.js` (biblioteca indicada), con pesos ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El decodificador sin caché KV implica un coste mayor por token al reinyectar toda la salida en cada paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BennyB123/portuguesedict-opus-mt-tc-big-itc-itc | no disponible | no disponible | pt, es, it, fr, ca, gl, ro | CC BY 4.0 | ONNX cuantizado 8 bits |
| Helsinki-NLP/opus-mt-tc-big-itc-itc | no disponible | no disponible | pt, es, it, fr, ca, gl, ro | CC BY 4.0 | PyTorch/safetensors (original) |
| Helsinki-NLP/opus-mt-romance | no disponible | no disponible | lenguas románicas | CC BY 4.0 | PyTorch |

La diferencia principal frente al modelo original de Helsinki-NLP es el formato: esta versión está convertida a ONNX y cuantizada a 8 bits para `transformers.js`, mientras que el original se distribuye para PyTorch. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El decodificador no tiene caché key/value, por lo que no funciona con `generate()` de la librería y requiere un bucle greedy manual; esto complica la integración y aumenta la latencia.
- No se documentan sesgos conocidos ni evaluación de sesgos; al ser un modelo de traducción entrenado sobre corpus OPUS, puede heredar sesgos de esos datos.
- Riesgo de alucinación y errores de traducción inherente a los modelos NMT, especialmente en dominios especializados o textos largos; no hay datos de evaluación publicados.
- La longitud de contexto no está especificada, lo que limita saber el tamaño máximo de segmento recomendado.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar al autor original (Universidad de Helsinki) y respetar los términos de atribución.
- El modelo está orientado a traducción entre lenguas románicas; no se documenta soporte para otros idiomas fuera de los siete listados.
- Al ser una cuantización de 8 bits, puede existir una ligera pérdida de calidad frente al modelo original en PyTorch, aunque no se cuantifica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BennyB123/portuguesedict-opus-mt-tc-big-itc-itc
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-itc
- Proyecto OPUS-MT (Universidad de Helsinki): https://github.com/Helsinki-NLP/OPUS-MT
- Referencia OPUS-MT (Tiedemann y Thottingal, 2020): https://aclanthology.org/2020.wmt-1.99/
