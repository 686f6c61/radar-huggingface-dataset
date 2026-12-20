# EryriLabs/DeepSeek-R1-Distill-Llama-UK-Legislation-8B

## Resumen

DeepSeek-R1-Distill-Llama-UK-Legislation-8B es un ajuste fino (SFT) del modelo destilado de razonamiento DeepSeek-R1-Distill-Llama-8B, especializado en legislacion del Reino Unido. Lo publica EryriLabs, un proyecto personal de investigacion abierta gestionado por Dwain Barnes, y se distribuye bajo licencia Llama 3.1. El modelo parte de la version cuantizada en 4 bits de Unsloth (`unsloth/deepseek-r1-distill-llama-8b-unsloth-bnb-4bit`) y se entrena con el dataset `santoshtyss/uk_legislation` mediante las librerias Unsloth y TRL de Hugging Face.

Con 8.030.261.248 parametros y un peso de repositorio de 16,1 GB en formato safetensors, el modelo hereda la arquitectura transformer densa de Llama 3.1 y la capacidad de razonamiento en cadena de pensamiento del destilado de DeepSeek-R1. Su interes practico reside en ser un ejemplo de especializacion vertical de bajo coste: un modelo de 8B orientado a consultas sobre normativa britanica, con soporte para despliegue en `transformers` y text-generation-inference.

Se trata de un lanzamiento de hobby y research, con muy poca traccion en el Hub (15 descargas y 1 like en el momento de la ficha), por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.1, destilado de DeepSeek-R1) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base entrenada sobre cuantizacion 4-bit (bnb-4bit); pesos publicados en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre `unsloth/deepseek-r1-distill-llama-8b-unsloth-bnb-4bit`, que a su vez es una destilacion de DeepSeek-R1 sobre la arquitectura Llama 3.1 de 8B. La arquitectura subyacente es un transformer denso con atencion estandar; no se trata de un modelo MoE ni hibrido. El entrenamiento se realizo con Unsloth (que acelera el fine-tuning aproximadamente 2x) y la libreria TRL de Hugging Face, segun indica la model card.

El dataset de ajuste es `santoshtyss/uk_legislation`, orientado a legislacion del Reino Unido. No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion exacta del dataset, ni si hubo fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias del ajuste (como decodificacion especulativa o atencion lineal); el modelo hereda las capacidades de razonamiento del destilado de DeepSeek-R1, que emplea cadenas de pensamiento mediante etiquetas think.

## Capacidades

- Generacion de texto en ingles con enfasis en contenido legislativo del Reino Unido.
- Razonamiento en cadena de pensamiento heredado del destilado de DeepSeek-R1 (etiquetas think).
- Respuestas conversacionales de un solo turno o multi-turno (tag `conversational`).
- Especializacion en dominio legal britanico a partir del dataset `uk_legislation`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y text-generation-inference.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no documentadas explicitamente; el razonamiento en cadena de pensamiento es la unica indicacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Consulta de normativa britanica en ingles: el modelo puede responder preguntas sobre legislacion del Reino Unido gracias a su ajuste sobre `uk_legislation`, aunque requiere verificacion humana por el riesgo de alucinacion en dominio legal.
- Asistente de investigacion juridica exploratoria: util para generar borradores de resumenes o explicaciones de conceptos legales que luego un profesional revisa y contrasta con la fuente oficial.
- Prototipado de chatbots legales en entornos de desarrollo: su compatibilidad con `transformers` y text-generation-inference permite integrarlo rapidamente en demos y pruebas de concepto.
- Generacion de explicaciones razonadas: las etiquetas think permiten obtener respuestas con pasos intermedios, utiles para depurar el razonamiento del modelo en tareas de interpretacion normativa.
- Fine-tuning adicional o experimentacion academica: al ser un modelo de 8B bajo licencia Llama 3.1, sirve como base para investigacion sobre especializacion vertical y destilacion de razonamiento.
- Evaluacion comparativa de destilados de R1: util como caso de estudio de como un ajuste SFT de bajo coste con Unsloth modifica el comportamiento de un destilado de DeepSeek-R1.
- Despliegue en hardware de consumo: con 8B de parametros y cuantizacion adicional (no incluida en el repo), puede ejecutarse en GPUs consumer para pruebas locales, siempre con las advertencias de licencia y precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16 GB de pesos mas overhead, en torno a 18-20 GB.
- VRAM estimada con cuantizacion 8-bit: aproximadamente 8-9 GB.
- VRAM estimada con cuantizacion 4-bit: aproximadamente 5-6 GB (el modelo base ya se entreno sobre una variante bnb-4bit, pero los pesos publicados en safetensors son de precision completa).
- GPU recomendadas para fp16: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia holgada.
- GPU consumer: cabe en RTX 3090/4090 (24 GB) en fp16; en RTX 4080/3080 (16 GB) o inferiores sera necesario cuantizar a 8-bit o 4-bit.
- Opciones de despliegue: `transformers`, text-generation-inference (TGI), endpoints de Hugging Face; llama.cpp, Ollama y vLLM no estan documentados en la informacion disponible, aunque al ser arquitectura Llama son compatibles en principio con conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-UK-Legislation-8B | ~8B | No disponible | Legislacion UK (SFT) | Llama 3.1 | Hugging Face (EryriLabs) |
| DeepSeek-R1-Distill-Llama-8B | ~8B | No disponible | Razonamiento general | MIT (segun el modelo original de DeepSeek) | Hugging Face (deepseek-ai) |
| Llama 3.1 8B Instruct | ~8B | 128K (segun Llama 3.1) | Instrucciones generales | Llama 3.1 | Hugging Face (meta-llama) |
| Modelos legales UK de 7-8B | No disponible | No disponible | Legal | Variable | No disponible en la informacion |

La comparativa se limita a los modelos base conocidos; no se dispone de datos de benchmarks para establecer diferencias de rendimiento cuantitativas entre ellos.

## Limitaciones y advertencias

- Riesgo alto de alucinacion en dominio legal: la propia model card advierte que las salidas no constituyen asesoramiento legal y no deben usarse para decisiones de alto riesgo.
- Sesgos: no documentados explicitamente, pero heredados del modelo base Llama 3.1 y del dataset `uk_legislation`, cuya composicion no se detalla.
- Idioma: solo ingles; no hay soporte documentado para castellano ni otras lenguas.
- Longitud de contexto: no disponible en la informacion proporcionada; no debe asumirse la ventana de 128K de Llama 3.1 sin verificacion.
- Licencia Llama 3.1: impone restricciones de uso comercial (politica de uso aceptable de Meta) y obligaciones de atribucion; el modelo derivado debe cumplir la licencia del modelo base.
- Estado del proyecto: lanzamiento de hobby y research de EryriLabs (Dwain Barnes), sin garantias, soporte ni mantenimiento garantizado; el autor declina responsabilidad por danos derivados del uso.
- Traccion minima en el Hub (15 descargas, 1 like): no hay evidencia de validacion por la comunidad ni de evaluaciones independientes.
- Entrenado sobre una base cuantizada en 4 bits: puede haber diferencias de calidad respecto a un ajuste sobre pesos en precision completa.
- No se documentan cuantizaciones GGUF ni soporte de tool calling, agentes o vision; no asumir estas capacidades en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/DeepSeek-R1-Distill-Llama-UK-Legislation-8B
- Modelo base en Hugging Face: https://huggingface.co/unsloth/deepseek-r1-distill-llama-8b-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/santoshtyss/uk_legislation
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
- Modelo original DeepSeek-R1-Distill-Llama-8B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
