# dewper/dee-coder-1

## Resumen

Dee Coder 1 es un adaptador LoRA publicado por el usuario dewper sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. Su objetivo es ofrecer un asistente de programacion en bahasa Indonesia (indonesio) con un estilo de respuesta breve y directo, pensado para la plataforma DeeGateway. No es un modelo completo: se distribuye como pesos PEFT (adapter LoRA) que deben cargarse sobre el modelo base de Qwen.

El entrenamiento se realizo con QLoRA de 4 bits (NF4), rango LoRA 16 y alpha 32, sobre un conjunto de 2.265 filas de instrucciones de codigo (Magicoder OSS-Instruct filtrado mas 85 ejemplos en indonesio centrados en JavaScript). Se hicieron 2 epocas (270 pasos) con una perdida final de 0,44, en una Tesla T4 de Google Colab gratuita.

Es relevante porque ejemplifica el caso de adaptadores comunitarios de bajo coste para nichos linguisticos concretos, pero tambien por sus propias advertencias: la evaluacion manual del autor sobre 8 prompts indica que el adaptador solo supera al modelo base en estilo (3 de 8) y pierde en correccion y completitud (5 de 8), con riesgo de generar codigo no ejecutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre transformer Qwen2.5-Coder-7B-Instruct |
| Parametros totales | No disponible (adapter LoRA r=16, alpha=32 sobre base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; cuantizacion de inferencia no especificada |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter PEFT/LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros orientado a codigo. El adaptador se entrena con QLoRA 4-bit (NF4), con rango r=16 y alpha=32, lo que permite ajustar el modelo en hardware de consumo (en este caso una Tesla T4 de Colab).

El dataset de entrenamiento consta de 2.265 filas de instrucciones de codigo: una porcion filtrada de Magicoder OSS-Instruct mas 85 ejemplos en indonesio centrados en JavaScript. El entrenamiento duro 2 epocas (270 pasos) y alcanzo una perdida final de 0,44. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal es de bajo coste y enfoque linguistico: adaptar un modelo de codigo grande a un idioma con pocos recursos mediante un adaptador pequeno.

## Capacidades

- Generacion de codigo y asistencia de programacion, principalmente en JavaScript segun la composicion del dataset.
- Respuestas en indonesio con estilo breve y directo, segun el objetivo declarado del adaptador.
- Soporte de ingles heredado del modelo base.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso especifico del adaptador.
- No se documentan capacidades de vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada a indonesio e ingles.

## Casos de uso

- Asistente de programacion en indonesio para desarrolladores: el adaptador responde en indonesio de forma concisa, util para equipos que trabajan con JavaScript y prefieren respuestas directas.
- Generacion de snippets de JavaScript en contextos educativos: los 85 ejemplos en indonesio centrados en JavaScript lo hacen adecuado para explicaciones breves y ejemplos basicos, siempre con revision humana.
- Prototipado rapido de chatbots de codigo en DeeGateway: al ser un adaptador ligero (0,1 GB) sobre Qwen2.5-Coder-7B-Instruct, se puede desplegar junto al modelo base en infraestructura modesta.
- Traduccion y adaptacion de explicaciones tecnicas al indonesio: el modelo puede reformular conceptos de programacion en ese idioma con estilo directo.
- Experimentacion academica con QLoRA en idiomas de bajos recursos: sirve como referencia reproducible de un fine-tuning de 270 pasos en una T4.
- Filtrado y generacion de ejemplos de codigo para datasets en indonesio: puede producir borradores que luego se revisan y corrigen manualmente.
- Complemento de autocompletado en editores para usuarios indonesios: integrable via transformers y PEFT, aunque requiere validacion de ejecucion del codigo generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion es manual: 8 prompts de codigo en indonesio comparando el adaptador con el modelo base, con 3 victorias del adaptador en estilo breve-directo y 5 victorias del modelo base en correccion y completitud.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador LoRA sobre un modelo base de 7B, la inferencia requiere cargar el modelo base. En fp16, aproximadamente 14-16 GB de VRAM; en cuantizacion 4-bit, alrededor de 5-6 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 o RTX 3090 para uso individual en fp16 o cuantizado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion o en GPUs de 8-12 GB con cuantizacion agresiva del modelo base.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor); el modelo base admite vLLM, llama.cpp, Ollama y TGI, pero el adaptador LoRA debe fusionarse o cargarse como adapter segun el soporte de cada framework.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dee Coder 1 (adapter) | LoRA r=16 sobre 7B | No disponible | Evaluacion manual: 3/8 estilo, 5/8 correccion frente al base | Apache 2.0 | Hugging Face (13 descargas) |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible en la informacion | Modelo base de referencia; supera al adaptador en correccion y completitud | Apache 2.0 | Hugging Face |
| Adaptadores LoRA comunitarios para codigo en idiomas locales | Variable | Variable | No disponible | Variable | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte de que el adaptador puede generar codigo no ejecutable y errores factuales; es obligatorio revisar el codigo antes de usarlo.
- En la evaluacion manual pierde frente al modelo base en 5 de 8 prompts en correccion y completitud.
- El dataset es pequeno (2.265 filas, solo 85 en indonesio), lo que limita la generalizacion y aumenta el riesgo de alucinacion.
- La cobertura linguistica se limita a indonesio e ingles; no hay soporte documentado de otros idiomas.
- Parte de los datos de entrenamiento proviene de Magicoder OSS-Instruct (MIT), generado por un modelo cerrado; el autor recomienda revisar las politicas del proveedor para uso comercial.
- El adaptador requiere el modelo base Qwen2.5-Coder-7B-Instruct; no es un modelo autonomo.
- Con solo 13 descargas y 0 likes, no hay validacion comunitaria ni mantenimiento demostrado.
- No se documentan sesgos especificos, pero el sesgo del modelo base y del dataset filtrado no ha sido analizado.

## Enlaces

- Hugging Face: https://huggingface.co/dewper/dee-coder-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Magicoder OSS-Instruct (dataset citado): no disponible en los enlaces proporcionados
- Paper o blog del autor: no disponible
- Repositorio o demo: no disponible
