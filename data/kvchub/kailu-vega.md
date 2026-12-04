# KvcHub/KaiLu-Vega

## Resumen

KaiLu-Vega es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por KvcHub, publicado en Hugging Face bajo una licencia propia denominada kailu-vega-license y con acceso restringido (gated). Con 517.687.472 parametros totales segun los pesos en safetensors, se posiciona en la categoria de small language models, un segmento orientado a despliegues con recursos limitados donde la eficiencia prima sobre la escala bruta.

El modelo se distribuye en formato transformers y safetensors, con una variante adicional en GGUF para inferencia en CPU o GPU de consumo, y emplea la arquitectura lfm2_moe, una variante MoE derivada de la familia LFM2. Su pipeline declarado es text-generation y esta especializado en conversacion y tool calling, lo que lo orienta a tareas de agentes y automatizacion con llamadas a funciones.

La relevancia actual de KaiLu-Vega reside en su proposito de ofrecer capacidades de razonamiento y function calling en un modelo de poco mas de 500 millones de parametros, entrenado sobre un corpus que combina datos web educativos, matematicas, codigo y datasets especificos de function calling. Su publicacion es muy reciente (noviembre de 2026) y el numero de descargas es todavia muy bajo, por lo que su validacion practica en produccion esta por consolidar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2_moe (mezcla de expertos, familia LFM2) |
| Parametros totales | 517.687.472 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible (niveles concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | kailu-vega-license (acceso restringido, requiere aceptacion) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

KaiLu-Vega emplea una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como lfm2_moe, lo que sugiere una base derivada de la familia LFM2 de Liquid AI adaptada a un esquema disperso. El dato disponible confirma 517.687.472 parametros totales, aunque no se especifica cuantos expertos contiene la red ni cuantos parametros se activan por token, por lo que el ratio de activacion efectivo no puede determinarse con la informacion proporcionada.

El entrenamiento se apoya en una composicion de datasets publica y verificable: HuggingFaceFW/fineweb-edu para texto web educativo, HuggingFaceTB/smollm-corpus y HuggingFaceTB/smol-smoltalk para conversacion, HuggingFaceTB/finemath para matematicas, ademas de glaiveai/glaive-function-calling-v2, NousResearch/hermes-function-calling-v1 y Salesforce/xlam-function-calling-60k para tool calling. La parte de codigo se cubre con m-a-p/CodeFeedback-Filtered-Instruction, ise-uiuc/Magicoder-OSS-Instruct-75K y bigcode/self-oss-instruct-sc2-exec-filter-50k. No se detalla el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en dialogos multi-turno.
- Tool calling y function calling, respaldado por tres datasets especificos durante el entrenamiento (glaive, hermes y xlam).
- Razonamiento matematico basico, derivado del uso de finemath en el corpus.
- Generacion y asistencia de codigo, con datos de instruccion de Magicoder y CodeFeedback.
- Capacidad de agente y razonamiento multi-paso, orientada a flujos con llamadas a herramientas.
- Soporte de cuantizacion GGUF para despliegue ligero.
- Capacidades multilingues limitadas: solo se declara ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional ligero: el modelo puede gestionar dialogos multi-turno en ingles con un coste de inferencia bajo, adecuado para integraciones en aplicaciones moviles o de escritorio donde no cabe un modelo de mayor tamano.
- Automatizacion de function calling en backends: gracias al entrenamiento con datasets de tool calling, puede encargarse de mapear peticiones de usuario a llamadas de API estructuradas en servicios de soporte o gestion.
- Enrutamiento de intenciones en agentes: por su tamano reducido, es viable como primer eslabon de un pipeline multi-agente que decida que herramienta invocar antes de delegar en un modelo mayor.
- Generacion de codigo asistida en entornos con recursos limitados: puede integrarse en editores o scripts de CI/CD para sugerencias de codigo y explicaciones, con la ventaja de su reducido footprint.
- Prototipado rapido de asistentes con tool calling: al estar disponible en GGUF, permite levantar demos locales en portatiles sin GPU dedicada durante la fase de validacion.
- Filtrado y clasificacion de conversaciones: su naturaleza conversacional permite usarlo como clasificador de intenciones o extractor de entidades en flujos de atencion al cliente.
- Educacion y tutoria automatizada en ingles: con datos de matematicas y codigo, puede apoyar ejercicios guiados en plataformas de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB solo para pesos (517 millones de parametros), mas overhead de activaciones y cache KV.
- En cuantizacion GGUF de 8 bits, el modelo ronda los 550-600 MB; en 4 bits, alrededor de 300-350 MB.
- Cabe en GPU de consumo muy basicas (GTX 1650, RTX 3050) e incluso en CPU con llama.cpp u Ollama.
- GPU recomendadas para throughput alto: RTX 4090, L4, A10G o A100 si se sirven varias instancias en paralelo.
- Opciones de despliegue: transformers, llama.cpp, Ollama (a partir del GGUF) y potencialmente vLLM o TGI si la arquitectura lfm2_moe esta soportada por el runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KaiLu-Vega | 517,7 M (MoE) | no disponible | kailu-vega-license (gated) | Hugging Face, acceso restringido |
| SmolLM2-360M | 360 M | 8.192 tokens (referencia publica) | Apache 2.0 | Hugging Face, abierto |
| Qwen2.5-0.5B | 494 M | 32.768 tokens (referencia publica) | Apache 2.0 | Hugging Face, abierto |
| Liquid LFM2 (familia base) | variable | no disponible | variable | Hugging Face |

La comparativa se limita a parametros y disponibilidad, ya que no hay benchmarks publicados de KaiLu-Vega que permitan contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el uso en castellano no esta garantizado.
- Acceso restringido: requiere aceptar la licencia kailu-vega-license en Hugging Face, lo que puede limitar su adopcion en produccion y su redistribucion.
- Licencia no estandar (no es Apache 2.0 ni MIT), por lo que deben revisarse las condiciones de uso comercial antes de integrarlo.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en matematicas y codigo fuera de distribucion.
- Numero de descargas y likes muy bajo (2 y 0 respectivamente), sin evidencia de validacion por parte de la comunidad.
- No se especifican la longitud de contexto, el numero de parametros activos ni los detalles de entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- Posible dependencia del soporte de la arquitectura lfm2_moe en los runtimes de inferencia; conviene verificar compatibilidad con vLLM o TGI antes de desplegar.
- Al ser un modelo MoE de pequeno tamano, el rendimiento por token puede ser inferior al de modelos densos equivalentes en tareas complejas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/KvcHub/KaiLu-Vega
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
