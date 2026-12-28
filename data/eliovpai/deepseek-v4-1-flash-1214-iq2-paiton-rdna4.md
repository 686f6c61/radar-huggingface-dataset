# EliovpAI/DeepSeek-V4.1-Flash-1214-IQ2-Paiton-RDNA4

## Resumen

DeepSeek-V4.1-Flash-1214-IQ2-Paiton-RDNA4 es una cuantización de precisión mixta (2 y 3 bits) del modelo DeepSeek-V4.1-Flash-1214, un transformer de mezcla de expertos (MoE) desarrollado por DeepSeek. La publicación corre a cargo de EliovpAI, que la distribuye en el formato propietario del motor Paiton, diseñado específicamente para ejecutar el modelo en un PC con dos GPU AMD Radeon AI PRO R9700 (32 GB cada una) y una gran cantidad de memoria RAM del sistema.

El paquete reduce los pesos enrutados del modelo original, que se distribuye en 4 bits (MXFP4), a una media de 2,63 bits por peso de experto (incluidos los factores de escala): 14 de las 40 capas quedan íntegramente en 3 bits y las 26 restantes en 2 bits con la proyección descendente en 3 bits. El resultado son unos 432 GB de pesos que solo puede cargar el motor Paiton (no son ficheros safetensors ni GGUF), con decodificación de aproximadamente 81-84 tok/s en una máquina con 256 GB de RAM.

Su relevancia es práctica: permite ejecutar un modelo MoE de gran tamaño de DeepSeek en hardware AMD de consumo profesional y con ROCm, algo que hasta ahora dependía de GPUs de centro de datos. Es una versión solo de texto: el modelo original también acepta imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de borrador (draft layers) y decodificación especulativa verificada |
| Parametros totales | No disponible |
| Parametros activos | No disponible (la model card afirma que hay expertos enrutados y compartidos, sin indicar cifras) |
| Longitud de contexto | No disponible (se mencionan pruebas entre 16K y 64K tokens) |
| Tipos de cuantizacion | 2 y 3 bits en formato propietario Paiton (media de 2,63 bits por peso de experto con factores de escala); expertos compartidos en FP8 (E4M3) sin cambios; cabeza de salida en 8 bits; tablas Engram en E4M3 originales |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Formato propietario del motor Paiton (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Se trata de un transformer de mezcla de expertos (MoE) con expertos enrutados por capa y expertos compartidos. El modelo original de DeepSeek se distribuye con pesos de expertos enrutados en 4 bits (MXFP4), expertos compartidos en FP8 (E4M3), cabeza de salida en BF16 y tablas Engram en E4M3. La cuantización de EliovpAI modifica los expertos enrutados: 14 capas (10, 11, 24-31 y 36-39) pasan íntegramente a 3 bits, mientras que las otras 26 quedan en 2 bits con la proyección descendente en 3 bits. Los expertos compartidos y las tablas Engram conservan los bytes originales sin cambios; la cabeza de salida baja de BF16 a 8 bits.

El modelo incorpora capas de borrador para decodificación especulativa: de los 384 expertos enrutados de las capas de borrador se emplean 192, y el modelo principal verifica cada token propuesto. Durante la inferencia, el servidor omite la ejecución de un experto residente en RAM si el peso de enrutamiento es inferior a 0,155. En prompts de más de 8.192 tokens, las capas 21 a 39 computan únicamente los últimos 8.192 tokens y leen el resto del contexto desde lo almacenado por las capas inferiores. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en modo chat y completado, con soporte de etiquetas think (modo de razonamiento) en el modelo original.
- Razonamiento, conocimiento general, matemáticas de enunciados y escritura de código, evaluados mediante MMLU-Pro, GSM8K y HumanEval+.
- Seguimiento de instrucciones evaluado con IFEval.
- Manejo de prompts largos, con pruebas de 16K a 64K tokens y una política de recorte de cálculo por capas a partir de 8.192 tokens.
- Tool calling parcial: se aceptan `tool_choice: "required"` y funciones con nombre, pero se comportan como `"auto"`, por lo que una llamada no está garantizada.
- API compatible con OpenAI en el puerto 8000 mediante el plugin paiton-vllm-plugin.
- Solo texto: no se ha publicado capacidad de visión en esta versión, aunque el modelo original sí acepta imágenes.

## Casos de uso

- Asistente de chat local en workstation AMD: el modelo puede atender conversaciones multi-turno en un PC con dos Radeon AI PRO R9700 y 256 GB de RAM, con decodificación de unos 81-84 tok/s, lo que permite uso interactivo sin depender de servicios en la nube.
- Generación de código en entornos con requisitos de confidencialidad: con 90,9 % en HumanEval+, es adecuado para autocompletar o revisar código dentro de una red interna, siempre que la licencia MIT del paquete y la del modelo base sean aceptables para el uso previsto.
- Razonamiento matemático y resolución de problemas de palabras: con 94,6 % en GSM8K, sirve para prototipos internos de agentes que resuelven problemas numéricos paso a paso.
- Evaluación de flujos de instrucciones: con 87,6 % en IFEval, puede integrarse en pruebas de sistemas de prompt engineering para comprobar el cumplimiento de instrucciones complejas antes de desplegar en producción.
- Investigación sobre cuantización extrema de MoE: el paquete permite estudiar la pérdida de calidad entre 2 y 3 bits comparando KL y tasas de acierto del modelo original frente a la versión cuantizada.
- Procesado de documentos largos: los prompts de 16K a 64K tokens, con un 85,0 % de acierto medido en 60 preguntas, permiten resumir o responder preguntas sobre contratos, informes técnicos o expedientes extensos que no caben en modelos con ventanas cortas.
- Servidor de pruebas interno: la API compatible con OpenAI en el puerto 8000 permite integrar el modelo en aplicaciones existentes sin cambios de cliente, siempre que el servidor se publique solo en redes de confianza y se valide la salida de herramientas.

## Benchmarks y rendimiento

| Prueba | Preguntas | Original, dos pasadas | Esta versión (build anterior) |
|---|---|---|---|
| HumanEval+ (código) | 164 | 89,6 / 90,2 % | 90,9 % |
| GSM8K (problemas de matemáticas) | 1.319 | 93,9 / 94,3 % | 94,6 % |
| MMLU-Pro (conocimiento) | 1.400 | 82,4 / 83,1 % | 81,1 % |
| IFEval (seguimiento de instrucciones) | 541 | 88,7 / 87,2 % | 87,6 % |
| Contexto largo, 16K-64K tokens | 60 | 86,7 / 86,7 % | 85,0 % |
| KL, prompts de chat (menor es mejor) | 58 | 0 | 0,0731 |
| KL, prompts largos (menor es mejor) | 119 | 0 | 0,0867 |

En el total de 3.484 preguntas, la versión cuantizada obtuvo un 87,8 % de aciertos frente al 88,1 % de la primera pasada del original y el 88,4 % de la segunda, sin diferencia clara global. En MMLU-Pro la pérdida sí es probablemente real: 1,3 puntos menos frente a la primera pasada y 1,9 frente a la segunda. Las pruebas se realizaron a temperatura 0 y sin modo de razonamiento.

Velocidades de decodificación medidas por el autor con el build r3 en dos R9700S (versión de servidor de la R9700):

| RAM | Decodificación |
|---|---|
| 256 GB | 81-84,1 tok/s |
| 192 GB | 75,6 tok/s |
| 128 GB | 62,1 tok/s |
| 96 GB | 44,3 tok/s |
| 64 GB | 32,3 tok/s |

## Requisitos de hardware

- GPU: dos AMD Radeon AI PRO R9700 (32 GB cada una) o sus equivalentes de servidor R9700S, conectadas por PCIe Gen4 x16 o superior.
- VRAM: 64 GB repartidos entre las dos GPU; los expertos que no caben se ejecutan en CPU desde RAM y, si tampoco caben en RAM, se leen del disco.
- RAM del sistema: 256 GB para velocidad completa; arranca desde 64 GB, pero con rendimiento muy reducido. Linux debe reportar al menos 60 GB libres, lo que puede impedir el arranque en equipos con gráficos integrados que reserven varios GB.
- Almacenamiento: unos 400 GB en NVMe; el script `models/DeepSeek-V4.1-Flash-1214/run-ds41.sh` descarga el repositorio y verifica `SHA256SUMS`.
- CPU y sistema: procesador con AVX2, Linux con el driver amdgpu y Docker.
- Despliegue: exclusivamente con la imagen del motor Paiton a través del plugin `paiton-vllm-plugin` (rama `deepseek-v41-flash-1214-rdna4-rocm10-vllm029-20261228-r3`), que levanta un servidor compatible con OpenAI en el puerto 8000. No son compatibles vLLM estándar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación entre 32,3 y 84,1 tok/s según la RAM disponible; el servidor atiende una petición a la vez y relee el prompt completo en cada petición y turno de chat. La model card remite al README del plugin para tiempos con prompts largos.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Contexto | Rendimiento | Licencia | Despliegue |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 original | 4 bits MXFP4 para expertos, FP8 para compartidos, BF16 en cabeza | No disponible | 88,1-88,4 % en el conjunto de 3.484 preguntasCitado por la model card: 89,6/90,2 % en HumanEval+, 93,9/94,3 % en GSM8K, 82,4/83,1 % en MMLU-Pro | No indicada en la información | Servidor de inferencia open source en dos MI355X |
| DeepSeek-V4.1-Flash-1214-IQ2-Paiton-RDNA4 (este paquete) | 2 y 3 bits Paiton, media 2,63 bits/expert | No disponible (pruebas 16K-64K) | 87,8 % global; 90,9 % HumanEval+, 94,6 % GSM8K, 81,1 % MMLU-Pro, 87,6 % IFEval | MIT en el paquete | Solo motor Paiton en dos R9700 |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es la del paquete frente a su modelo base; no se han aportado datos de otros modelos de la misma categoría ni de cuantizaciones GGUF o safetensors equivalentes.

## Limitaciones y advertencias

- Solo funciona con la imagen del motor Paiton; los pesos no se pueden cargar en vLLM estándar, llama.cpp, Ollama ni TGI.
- La pérdida de calidad es pequeña en conjunto, pero MMLU-Pro cae 1,3-1,9 puntos, lo que apunta a una pérdida real en conocimiento.
- La política de contexto largo no es exactamente equivalente al cálculo completo: en prompts de más de 8.192 tokens, las capas 21-39 solo computan los últimos 8.192 tokens, y la KL medida no incluye ese comportamiento.
- El servidor atiende una petición a la vez, relee el prompt entero en cada turno y no tiene clave de acceso; `--host 0.0.0.0` solo debe usarse en redes de confianza.
- Las marcas de control del modelo presentes en texto del usuario se interpretan como reales; no debe actuarse sobre textos de terceros sin comprobación.
- No se soporta JSON estructurado (`response_format`, `structured_outputs`); debe pedirse JSON sin formato en el propio prompt.
- `tool_choice: "required"` y la función con nombre se comportan como `"auto"`: la llamada no está garantizada y puede invocarse otra herramienta; hay que validar `tool_calls` en el cliente.
- `bad_words` y `prompt_logprobs` no tienen efecto; la semilla no garantiza reproducibilidad; `/v1/completions` con `echo` y `logprobs` devuelve HTTP 500.
- Los expertos con peso de enrutamiento inferior a 0,155 que residen en RAM se omiten, lo que introduce aproximaciones adicionales.
- Idiomas soportados no disponibles en los metadatos; no hay evaluación multilingüe publicada para este paquete.
- La licencia MIT del paquete no exime de comprobar las condiciones del modelo base de DeepSeek para uso comercial.
- La versión es solo de texto: no procesa imágenes aunque el modelo original sí lo haga.
- El tamaño del repositorio (432,4 GB) exige una NVMe rápida; con unidades más lentas el rendimiento cae respecto a las cifras publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EliovpAI/DeepSeek-V4.1-Flash-1214-IQ2-Paiton-RDNA4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- README del modelo en el plugin: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/deepseek-v41-flash-1214-rdna4-rocm10-vllm029-20261228-r3/models/DeepSeek-V4.1-Flash-1214
