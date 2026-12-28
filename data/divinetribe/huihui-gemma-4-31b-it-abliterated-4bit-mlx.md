# divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx

## Resumen

Huihui-gemma-4-31B-it-abliterated-4bit-mlx es una conversion cuantizada a 4 bits en formato MLX del modelo huihui-ai/Huihui-gemma-4-31B-it-abliterated, a su vez derivado de google/gemma-4-31b-it. La publica el usuario divinetribe en Hugging Face y su proposito es permitir ejecutar en local un modelo de 31.000 millones de parametros sobre Apple Silicon, sin GPU dedicada, sin conexion a la nube y sin claves de API.

El valor diferencial frente al modelo original es doble. Por un lado, el proceso de abliteracion aplicado por huihui-ai ortogonaliza la direccion de rechazo en los pesos, de forma que el modelo responde a instrucciones que un modelo instruct estandar declinaria. Por otro, la conversion de divinetribe reduce el peso a 17,3 GB en disco repartidos en cuatro shards, lo que lo hace viable en un Mac con 32 GB de RAM unificada. El modelo esta registrado con la libreria mlx-lm y se distribuye bajo licencia Apache 2.0.

Con 2.009 descargas registradas y una actualizacion reciente en diciembre de 2026, esta pensado para desarrolladores que quieren un modelo grande, sin filtros de rechazo y ejecutable en portatiles Apple, integrable en herramientas como LM Studio o en el proyecto Claude Code Local del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4) |
| Parametros totales | 31B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afina (affine), group size 64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (4 shards, 17,3 GB) |

## Arquitectura y entrenamiento

La arquitectura base es Gemma 4, un transformer denso de 31.000 millones de parametros desarrollado por Google. Sobre ese modelo instruct se aplico un proceso de abliteracion por parte de huihui-ai, que consiste en identificar la direccion de representacion asociada al comportamiento de rechazo y ortogonalizarla en los pesos, de modo que el modelo deja de rehusar peticiones mientras mantiene la coherencia en tareas ordinarias. No se documentan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La conversion a MLX la realiza divinetribe mediante mlx_lm.convert con cuantizacion afina de 4 bits y tamano de grupo 64. El resultado son pesos en safetensors optimizados para el framework MLX de Apple, ejecutables en la CPU y GPU integradas de los chips M1, M2, M3, M4 y M5. No hay version GGUF ni soporte para llama.cpp en este repositorio; el autor remite a MLX como unico backend de esta publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Q&A general y explicaciones tecnicas (el ejemplo de la model card es explicar el entrelazamiento cuantico a un nino de 12 anos).
- Razonamiento de proposito general heredado del Gemma 4 Instruct original.
- Respuestas a instrucciones sin rechazos por contenido, gracias a la abliteracion.
- Uso en modo agente dentro del proyecto Claude Code Local del autor, a traves de un servidor local compatible con la API de Anthropic.
- Carga en LM Studio y en cualquier herramienta compatible con modelos MLX.
- No se documenta soporte de tool calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Agentes de codigo en local sobre Apple Silicon: integrado en Claude Code Local, el modelo actua como motor de un servidor MLX local compatible con la API de Anthropic, de modo que el desarrollador puede ejecutar tareas de edicion y generacion de codigo sin salir del portatil.
- Trabajo con contenido sensible sin censura de rechazo: el abliterado evita los rechazos automaticos sobre temas como ciberseguridad, redaccion de ficcion con contenido adulto o analisis juridico controvertido, manteniendo la coherencia en tareas generales.
- Confidencialidad y cumplimiento: al ejecutarse 100% en dispositivo y sin claves de API, permite procesar documentos internos o datos personales sin enviarlos a terceros.
- Prototipado y evaluacion de modelos grandes: con 31B de parametros y cuantizacion de 4 bits, permite estudiar el comportamiento de un modelo de esa escala en un Mac de 32 GB sin comprar hardware dedicado.
- Educacion y divulgacion tecnica: el ejemplo oficial de la model card (explicar fisica cuantica a un nino) ilustra el uso como asistente de estudio y generacion de material didactico en ingles.
- Investigacion en seguridad de IA: el modelo sirve como referencia para estudiar el efecto de la abliteracion sobre el comportamiento, la negativa y la coherencia de un modelo instruct.
- Despliegue off-line en portatiles: util en entornos sin conectividad, como trabajo de campo, auditorias o laboratorios aislados, donde no hay acceso a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM unificada recomendada: 32 GB para un Mac con el modelo completo cargado en memoria; el autor indica que con 24 GB pueden funcionar contextos cortos.
- Tamano en disco: 17,3 GB en cuatro shards.
- Chips compatibles: Apple M1, M2, M3, M4 y M5, segun la model card.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon.
- Librerias y despliegue: mlx-lm (linea de comandos y Python) y LM Studio; no soporta llama.cpp, vLLM ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx | 31B | No disponible | MLX 4-bit safetensors | Apache 2.0 | Version MLX cuantizada para Apple Silicon |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated | 31B | No disponible | Pesos originales del modelo abliterado | No disponible en esta ficha | Modelo base del que se hace la cuantizacion; requiere conversion o backend alternativo |
| google/gemma-4-31b-it | 31B | No disponible | Pesos oficiales de Google | No disponible en esta ficha | Modelo instruct original, con comportamiento de rechazo estandar |

## Limitaciones y advertencias

- El modelo es "uncensored" por diseno: responde a instrucciones que el modelo instruct original declinaria. El responsable del uso es el usuario, tal como advierte el autor.
- La abliteracion puede degradar la coherencia en tareas que dependian de la direccion de rechazo (por ejemplo, matices de seguridad o cautela), aunque el autor afirma que el comportamiento general se mantiene.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No es un modelo MoE y no se ha publicado la longitud de contexto, por lo que el tamano efectivo de la ventana depende de la implementacion de mlx-lm y de la RAM disponible.
- El formato MLX limita el despliegue a Apple Silicon; no puede ejecutarse en servidores Linux con GPU o CPU sin una nueva conversion.
- La licencia declarada es Apache 2.0, pero el modelo base de Google y el modelo abliterado pueden tener condiciones adicionales; conviene revisar la model card de google/gemma-4-31b-it y de huihui-ai antes de un uso comercial.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados en esta ficha que lo cuantifiquen.
- Cuantizacion a 4 bits: se espera cierta perdida de precision frente al modelo original, no medida en la informacion disponible.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx
- Modelo base abliterado (huihui-ai): https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- GitHub del autor: https://github.com/nicedreamzapp
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Sponsors del autor: https://github.com/sponsors/nicedreamzapp
