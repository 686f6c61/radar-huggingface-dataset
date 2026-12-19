# Magma-Studios/VERO-Coder

## Resumen

VERO-Coder es un modelo de generacion de codigo de 7,62B parametros publicado por Magma Studios (Angelo Fontela) como primer miembro de la familia VERO AI. Se trata de un fine-tune mediante QLoRA 4-bit sobre la base abierta Qwen2.5-Coder-7B-Instruct, con pesos fusionados en bf16 y distribucion en formato safetensors estandar. El objetivo declarado es escribir, explicar y corregir codigo en Python, JavaScript, TypeScript, HTML, CSS y SQL, con respuestas breves y ejemplos ejecutables.

El ajuste se realizo sobre un dataset propio de 1.989 conversaciones curadas que combina problemas de codigo verificables de Magicoder OSS-Instruct, tareas web de Evol-CodeAlpaca, 65 instrucciones en espanol redactadas por el autor y ejemplos de identidad. El entrenamiento completo consumio 533 pasos y 1,06 millones de tokens en una unica Tesla T4 de Colab, con una perdida final de 0,119.

Su relevancia es limitada pero concreta: demuestra un flujo de fine-tuning reproducible con hardware de consumo para adaptar un modelo de codigo solido a un dominio linguistico y de estilo especifico (espanol, respuestas concisas), y se expone mediante un Space de Hugging Face con selector de modelos. No se han publicado benchmarks propios, por lo que su evaluacion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7,62B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la arquitectura base; en el Space se usa con ventanas de 1.024 tokens de salida |
| Tipos de cuantizacion | bf16 (pesos fusionados); soporte de carga en 4-bit NF4 via bitsandbytes |
| Idiomas soportados | en, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 4 shards, 14,51 GB) + adaptador LoRA de 323 MB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 decoder-only de la base Qwen2.5-Coder-7B-Instruct, con 7,62B parametros y ventana de contexto de 32.768 tokens. El ajuste se aplico con QLoRA en 4 bits, con LoRA de rango 32, alpha 64 y dropout 0,05, sobre todas las proyecciones de atencion (q, k, v, o) y de la MLP (gate, up, down). Los pesos resultantes se fusionaron en bf16 para su publicacion como safetensors estandar.

El dataset de entrenamiento, MagmaStudios/VERO-Coder-Dataset, contiene 1.989 conversaciones curadas con cuatro componentes: problemas de Python y TypeScript con solucion verificable derivados de Magicoder OSS-Instruct, filtrados por longitud, duplicados y respuestas de relleno; tareas de HTML, CSS y JavaScript de Evol-CodeAlpaca, restringidas a ejemplos con bloque de codigo del lenguaje correcto; 65 instrucciones en espanol escritas por el autor para forzar respuestas en espanol; y ejemplos de identidad para que el modelo se reconozca como VERO-Coder de Magma Studios. El entrenamiento duro 533 pasos, con maxlen 1024, grad accum 4 y learning rate 1,5e-4, durante 85,2 minutos en una Tesla T4. Se planificaron 2 epocas pero se detuvo a 1,07 pasadas por presupuesto, tras ver 1,06M tokens, con perdida final de 0,119 y media movil de 0,213. No se documento uso de RLHF ni DPO.

## Capacidades

- Generacion de codigo en Python, JavaScript, TypeScript, HTML, CSS y SQL.
- Explicacion de codigo y correccion de errores a partir del mensaje de error proporcionado por el usuario.
- Generacion de ejemplos ejecutables y respuestas concisas orientadas a la accion.
- Conversacion multi-turno con plantilla de chat (apply_chat_template).
- Soporte de espanol e ingles, con respuesta en espanol cuando se le habla en espanol.
- Identidad propia: se reconoce como VERO-Coder de Magma Studios.
- No ejecuta codigo; no dispone de tool calling, function calling ni capacidades de vision o audio documentadas.

## Casos de uso

- Asistente de programacion en el editor: el modelo puede integrarse como backend de un plugin que reciba el fragmento de codigo y una instruccion en espanol, devolviendo una funcion o parche con explicacion breve, gracias a su entrenamiento especifico en respuestas concisas y en espanol.
- Generacion de componentes web: para tareas de HTML, CSS y JavaScript (paginas y manejo de eventos), el ajuste con Evol-CodeAlpaca permite pedir un componente concreto y obtener un bloque de codigo del lenguaje correcto.
- Correccion de errores en pipelines de desarrollo: el modelo acepta el traceback exacto y propone una correccion; es adecuado para iteraciones rapidas en local porque el modelo cabe en GPU de consumo en cuantizacion 4-bit.
- Consultas SQL asistidas: generacion y explicacion de consultas SQL a partir de descripciones en lenguaje natural, util en herramientas internas de analisis de datos.
- Prototipado docente en espanol: al responder en espanol cuando se le pregunta en espanol, sirve para explicar conceptos de Python o TypeScript a estudiantes hispanohablantes con ejemplos ejecutables.
- Integracion via API en el Space VERO-3.0-Models: el endpoint POST /api/chat con model "VERO-Coder" permite incorporar el modelo a un chatbot o demo sin desplegar infraestructura propia, a temperatura 0,3.
- Generacion de scripts de automatizacion: tareas de scripting en Python o JavaScript de corta extension, donde el limite de 1.024 tokens de salida del Space es suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha medido HumanEval ni otros benchmarks en este modelo y que solo publicara cifras propias con protocolo exacto.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 15-16 GB para pesos (14,51 GB en safetensors) mas overhead de activaciones y cache KV; en la practica requiere GPUs de 24 GB o mas para contexto largo.
- VRAM estimada en 4-bit NF4: alrededor de 5-6 GB de pesos, viable en GPUs de 8-12 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3060 12 GB, RTX 4060 Ti 16 GB o Tesla T4 16 GB para 4-bit.
- Cabe en GPU de consumo: si, en cuantizacion 4-bit en tarjetas de 8-12 GB; en bf16 requiere 24 GB.
- Opciones de despliegue: transformers (con bitsandbytes para 4-bit), text-generation-inference (el repo incluye la etiqueta text-generation-inference y endpoints_compatible), y el Space MagmaStudios/VERO-3.0-Models via API HTTP. No se documenta soporte de GGUF ni Ollama.
- Latencia y throughput: no disponibles; el autor solo indica que en el Space la primera respuesta tarda unos segundos mas mientras carga el modelo, al compartir GPU con otros modelos VERO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VERO-Coder | 7,62B | 32.768 | Apache-2.0 | Fine-tune QLoRA de Qwen2.5-Coder-7B-Instruct; sin benchmarks publicados |
| Qwen2.5-Coder-7B-Instruct | 7,62B | 32.768 | Apache-2.0 | Base del anterior; benchmarks publicados por Qwen |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (2,4B activos, MoE) | 128K | Licencia propia de DeepSeek | Mayor contexto y rendimiento en codigo, mas pesado |
| CodeLlama-7B-Instruct | 7B | 16K | Licencia propia de Meta | Alternativa 7B con contexto menor |

La comparativa se limita a datos de arquitectura, contexto y licencia; no hay cifras de rendimiento de VERO-Coder para contrastar. Frente a su base, VERO-Coder anade respuestas en espanol e identidad propia, a costa de un ajuste muy corto (1,06M tokens) que puede degradar capacidades generales de la base.

## Limitaciones y advertencias

- No ejecuta codigo: cualquier respuesta que dependa del entorno del usuario, de datos concretos o de versiones especificas puede ser incorrecta.
- Riesgo de alucinacion de APIs: como todo modelo de codigo, puede inventar funciones o metodos inexistentes y generar codigo inseguro; es obligatorio revisar antes de produccion.
- Entrenamiento muy corto (533 pasos, 1,06M tokens, 1,07 pasadas): el ajuste puede haber desplazado ligeramente el comportamiento de la base Qwen2.5-Coder-7B-Instruct, especialmente fuera del dominio de los seis lenguajes cubiertos.
- Cobertura linguistica limitada a en y es; el espanol se reforzo con solo 65 instrucciones, por lo que la calidad en espanol fuera de tareas de codigo no esta garantizada.
- Ventana de salida reducida a 1.024 tokens en el Space, lo que limita respuestas largas en ese despliegue.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejoria frente a la base.
- Licencia Apache-2.0 en los pesos, pero los datos derivados de Magicoder OSS-Instruct y Evol-CodeAlpaca conservan sus licencias originales; conviene revisar la tarjeta del dataset antes de uso comercial.
- El modelo comparte GPU en el Space con otros modelos VERO, lo que anade latencia en la primera peticion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Magma-Studios/VERO-Coder
- Dataset: https://huggingface.co/datasets/MagmaStudios/VERO-Coder-Dataset
- Space de inferencia: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Magicoder OSS-Instruct (origen de datos): no disponible en la informacion proporcionada
- Evol-CodeAlpaca (origen de datos): no disponible en la informacion proporcionada
