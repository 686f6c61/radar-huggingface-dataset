# lastremix/GLM-5.3-Flash-binarius-1x5090

## Resumen

GLM-5.3-Flash-binarius-1x5090 es un paquete cuantizado y empaquetado del modelo zai-org/GLM-5.3-Flash (una arquitectura MoE de 321 000 millones de parametros totales) preparado por el usuario lastremix para el motor de inferencia binarius. Su proposito es ejecutar el modelo completo en una unica GPU NVIDIA RTX 5090 de 32 GB, manteniendo los expertos en memoria del sistema y dejando a la GPU el trabajo de computo.

El paquete ocupa 85,99 GB (80,1 GiB) y se distribuye en un unico archivo `.binarius` dividido en tres partes, con soporte de hasta 262 144 tokens de contexto. La razon de ser de esta edicion es hacer accesible un modelo de escala frontier a hardware de consumo: en las mediciones del autor sobre una RTX 5090 se obtienen 10,2 tokens/s en generacion y 475 tokens/s en lectura de prompt, con 71,3 GiB de RAM del sistema dedicados a los expertos.

Es relevante ahora porque demuestra que un MoE de 321B puede servirse en una sola GPU consumer con un motor especializado, a costa de latencias de arranque altas (97 s de carga mas unos 2 minutos para la primera peticion) y de un requisito de memoria del sistema considerable. El paquete conserva la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), modelo base GLM-5.3-Flash |
| Parametros totales | 321 000 millones (321B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262 144 tokens |
| Tipos de cuantizacion | empaquetado propietario `.binarius` (compresion del autor, esquema exacto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.binarius` (un archivo en 3 partes), exclusivo del motor binarius |

## Arquitectura y entrenamiento

El modelo subyacente es GLM-5.3-Flash de Z.ai, un transformer con arquitectura de mezcla de expertos (MoE) de 321B de parametros totales. Esta edicion no entrena ni modifica los pesos: es una compresion y reempaquetado para el motor binarius, que separa el computo en GPU (atencion y capas densas) de los expertos, que residen en RAM del sistema y se leen desde disco en la primera peticion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card del paquete no documenta innovaciones tecnicas del modelo original; si documenta el mecanismo del motor: razonamiento activado por defecto, desactivable por peticion mediante `enable_thinking: false`, con la traza de razonamiento devuelta en el campo `reasoning_content` de la API compatible con OpenAI.

## Capacidades

- Generacion de texto con modo de razonamiento activado por defecto (etiquetas think internas) y modo directo sin razonamiento.
- Razonamiento multi-paso y respuesta a preguntas aritmeticas sencillas (el ejemplo de la model card es 17 x 23).
- Contexto largo verificado: el autor reporta encontrar una "aguja" oculta a 125 103 y a 254 710 tokens con el servidor arrancado a 131 072 y 262 144 tokens respectivamente.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), lo que facilita integracion con clientes existentes.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso encadenado: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; la etiqueta de pipeline es text-generation.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 262 144 tokens de contexto el modelo puede cargar repositorios completos o varios archivos de gran tamano y responder consultas sobre ellos sin salir de la maquina, usando la API compatible con OpenAI desde un IDE o un cliente CLI.
- Analisis de documentacion extensa: el autor mide la perplejidad sobre 9 005 tokens de texto de documentacion con ventanas de 512 tokens (16,44), lo que indica que el modelo es utilizable para resumir y consultar manuales tecnicos largos en local.
- Prototipado de agentes con razonamiento explicito: al devolver la traza en `reasoning_content`, permite auditar el proceso de razonamiento en pipelines de investigacion antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: investigadores que quieran medir el impacto de la compresion binarius frente al modelo base pueden usar el paquete como referencia reproducible con `binarius-perplexity`.
- Servicio de chat interno con privacidad de datos: al ejecutarse integramente en una sola maquina con GPU consumer, evita enviar prompts a APIs externas, adecuado para entornos con requisitos de confidencialidad.
- Inferencia de bajo coste en laboratorio: una unica RTX 5090 mas RAM del sistema (al menos 71,3 GiB libres) sustituye a un nodo multi-GPU para experimentos de prompting y evaluacion cualitativa, aceptando el coste de arranque de unos 97 s mas la carga inicial de expertos.
- Pruebas de contexto largo: el soporte verificado hasta 254 710 tokens permite experimentar con tareas de recuperacion de informacion en documentos muy extensos sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones propias de inferencia en una RTX 5090 (diciembre de 2026):

| Metrica | Valor |
|---|---|
| Velocidad de escritura, en caliente, `--max-context 4096` | 10,2 tokens/s |
| Velocidad de escritura, en caliente, contexto largo (131 072 y 262 144) | 9,2 a 10,6 tokens/s |
| Tiempo hasta el primer token, en caliente, `--max-context 4096` | 1,5 s |
| Velocidad de lectura de prompt, en caliente, contexto largo | 475 tokens/s |
| Perplejidad | 16,44 (9 005 tokens de documentacion, ventanas de 512 tokens) |
| Memoria del sistema para expertos | 71,3 GiB |
| Memoria de GPU a 262 144 tokens de contexto | aprox. 29 GB |
| Tiempo de arranque | 97 s de carga; primera peticion unos 2 minutos adicionales leyendo expertos de disco |

## Requisitos de hardware

- VRAM: aproximadamente 29 GB en la GPU a 262 144 tokens de contexto; el paquete completo pesa 85,99 GB (80,1 GiB) pero los expertos (71,3 GiB) residen en RAM del sistema.
- GPU objetivo: 1 x NVIDIA RTX 5090 (32 GB). El motor tambien compila para RTX PRO 6000 (existe una edicion especifica de 124,9 GB) y para GB10 (DGX Spark), aunque esta ultima no se ha probado segun el autor.
- RAM del sistema: al menos 71,3 GiB libres para los expertos; el autor recomienda planificar ese margen.
- Cabe en GPU consumer: si, en RTX 5090, con el modelo dividido entre GPU y RAM del sistema.
- Despliegue: motor binarius (`binarius-serve`, servidor compatible con OpenAI) compilado desde github.com/binarius-ai/binarius en Linux con CUDA 13. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.binarius`.
- Latencia y throughput: 10,2 tokens/s de generacion y 1,5 s hasta el primer token en caliente con contexto de 4096; 475 tokens/s de lectura de prompt en contexto largo; arranque de 97 s mas unos 2 minutos para la primera peticion.
- Almacenamiento: descarga de 85,99 GB en tres partes que deben conservar su nombre en una misma carpeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-binarius-1x5090 | 321B MoE (total) | 262 144 | `.binarius` / binarius | MIT | Abierta, sin registro |
| GLM-5.3-Flash-binarius-RTX-PRO-6000 | 321B MoE (total) | no disponible | `.binarius` / binarius | MIT | Abierta; paquete de 124,9 GB |
| zai-org/GLM-5.3-Flash (base) | 321B MoE (total) | no disponible | pesos originales | MIT | Abierta en Hugging Face |
| binarius Pro (multi-GPU) | 321B MoE (total) | hasta 1M tokens | `.binarius` / binarius | MIT (modelo) | Acceso por solicitud a contact@binarius.ai |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que las respuestas pueden ser erroneas y deben verificarse antes de confiar en ellas; riesgo de alucinacion no cuantificado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; la model card no documenta cobertura linguistica.
- El formato `.binarius` es propietario y solo funciona con el motor binarius (AGPLv3); no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Requiere Linux, CUDA 13 y una GPU de la familia RTX 5090 o RTX PRO 6000; el soporte para DGX Spark (GB10) esta compilado pero no probado.
- El arranque es lento (97 s mas aproximadamente 2 minutos para la primera peticion) y la generacion se limita a unos 10 tokens/s, insuficiente para cargas interactivas de alta demanda.
- Consumo de RAM del sistema de 71,3 GiB para los expertos; en maquinas con menos memoria libre el modelo no cargara.
- La licencia MIT del modelo base se mantiene, pero el motor binarius es AGPLv3, lo que impone obligaciones de copyleft si se distribuye el servicio.
- El paquete se ofrece "tal cual", sin garantia; la model card no documenta parametros activos ni detalles del esquema de compresion, lo que dificulta reproducir o auditar la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lastremix/GLM-5.3-Flash-binarius-1x5090
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Edicion para RTX PRO 6000: https://huggingface.co/lastremix/GLM-5.3-Flash-binarius-RTX-PRO-6000
- Motor binarius (repositorio): https://github.com/binarius-ai/binarius
- Web del motor: https://binarius.ai
- Web del autor: https://lastremix.com
- Boletín del autor: https://lastremix.substack.com/subscribe
- Contacto para binarius Pro: contact@binarius.ai
