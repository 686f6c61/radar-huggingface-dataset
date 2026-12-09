# adelwolf5/comprendre-facilement-v1-q4f16_1-MLC

## Resumen

Comprendre Facilement V1 es un ajuste fino mediante LoRA del modelo google/gemma-4-E2B-it, empaquetado en formato MLC (q4f16_1) para su ejecucion en el navegador a traves de WebLLM y WebGPU. Lo desarrolla el usuario adelwolf5 y esta disenado para una unica aplicacion: ayudar a personas con dificultades de comprension lectora a entender mensajes en frances, verificar si han comprendido correctamente un texto y corregir la ortografia y la gramatica sin alterar el significado.

El modelo resuelve un problema de accesibilidad cognitiva: transformar mensajes complejos (por ejemplo, comunicaciones administrativas o sanitarias) en un lenguaje frances muy simple, y ofrecer un mecanismo de comprobacion de comprension ("Ai-je bien compris ?"). Se distribuye con licencia Apache 2.0, heredada del modelo base, y su tamano de repositorio es de 2,8 GB, coherente con una cuantizacion de 4 bits del modelo Gemma 4 E2B.

La relevancia actual radica en su enfoque de despliegue: al estar compilado para MLC-LLM y WebLLM, el modelo puede ejecutarse integramente en el navegador del usuario mediante WebGPU, sin necesidad de servidores ni envio de datos a la nube, lo que resulta especialmente adecuado para un caso de uso sensible como la comprension de informacion sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E2B-it) con adaptador LoRA de rango 16 y alpha 32 |
| Parametros totales | no disponible (modelo base E2B; el repositorio ocupa 2,8 GB en q4f16_1) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (4 bits de pesos, activaciones en fp16), formato MLC |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC-LLM (compilado para WebLLM/WebGPU) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo instruct de la familia Gemma 4 con etiqueta E2B, sobre el que se aplica un ajuste fino con LoRA de rango 16 y alpha 32 durante 3,0 epocas. Segun la model card, el entrenamiento se realizo sin cuantizacion (LoRA sobre pesos completos) y posteriormente el resultado se compilo al formato q4f16_1 de MLC-LLM para su ejecucion en WebGPU. El dataset de ajuste consta de 2300 ejemplos ficticios, sin conversaciones privadas ni nombres reales, orientados a tres tareas concretas: explicacion simplificada de mensajes, comprobacion de comprension y correccion ortografica y gramatical.

La perdida final de validacion reportada es de 0,044075317680835724. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas adicionales como RLHF o DPO mas alla del ajuste supervisado con LoRA. El modelo se distribuye como una biblioteca precompilada que funciona con la libreria `gemma-4-E2B-it-q4f16_1` de WebLLM.

## Capacidades

- Generacion de texto en frances orientada a la simplificacion de mensajes complejos a un lenguaje muy simple.
- Verificacion de comprension: compara lo que el usuario ha entendido con el mensaje original ("Ai-je bien compris ?").
- Correccion ortografica y gramatical sin modificar el significado del mensaje.
- Salida estructurada en el formato JSON de la aplicacion "Comprendre Facilement".
- Ejecucion local en el navegador mediante WebLLM y WebGPU, sin backend servidor.
- Capacidades multilingues limitadas al frances segun la model card.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Accesibilidad cognitiva en comunicaciones administrativas: el modelo recibe un texto oficial complejo y devuelve una explicacion en frances muy simple, adecuada para personas con dificultades de lectura.
- Comprension de informacion sanitaria: un paciente pega las instrucciones de un prospecto o una receta y el modelo las reformula en lenguaje llano, con la advertencia de que no sustituye al medico o farmaceutico.
- Verificacion de comprension en entornos educativos: el usuario escribe con sus palabras lo que ha entendido y el modelo compara ambas versiones y senala discrepancias.
- Correccion de mensajes antes de enviarlos: el modelo corrige ortografia y gramatica manteniendo el sentido, util para personas que redactan con dificultad.
- Despliegue en navegador sin servidor: al ejecutarse con WebLLM sobre WebGPU, permite integrar el asistente en una web estatica sin costes de inferencia en la nube ni transferencia de datos personales.
- Prototipado de asistentes de lectura facil: sirve como base para aplicaciones de lectura facil en frances, dado su ajuste especifico al formato JSON de la aplicacion original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion del ajuste LoRA (0,044075317680835724), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,8 GB en q4f16_1; se requiere una GPU con soporte de WebGPU y memoria suficiente para cargar el modelo en el navegador (orientativamente 3-4 GB de memoria de GPU).
- GPU recomendadas: cualquier GPU integrada o dedicada con WebGPU habilitado (Chrome/Edge recientes); en escritorio, tarjetas tipo RTX 3060 o superiores ofrecen margen amplio.
- Cabe en GPU de consumo: si, al tratarse de una cuantizacion de 4 bits de un modelo E2B.
- Opciones de despliegue: WebLLM (navegador, WebGPU) y MLC-LLM; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Comprendre Facilement V1 (este modelo) | Base E2B + LoRA r16 | no disponible | Apache 2.0 | WebLLM/MLC en navegador | Ajustado a lectura facil en frances |
| google/gemma-4-E2B-it | E2B | no disponible | Gemma (terminos propios) | Multiples runtimes | Modelo base generalista sin ajuste de accesibilidad |
| Alternativas de lectura facil en frances | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- Modelo pequeno: la propia model card advierte que puede equivocarse; no debe usarse para decisiones importantes sin verificacion humana.
- Ambito restringido: esta ajustado a tres tareas concretas y a un formato JSON especifico; su rendimiento fuera de ese dominio no esta documentado.
- Idioma unico: solo frances; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Informacion sanitaria: el modelo no sustituye a un medico o farmaceutico, tal como indica el autor.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de este tamano, especialmente al simplificar textos con terminologia tecnica.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Gemma 4 E2B, de los que depende.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adelwolf5/comprendre-facilement-v1-q4f16_1-MLC
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- WebLLM: https://github.com/mlc-ai/web-llm
- MLC-LLM: https://github.com/mlc-ai/mlc-llm
