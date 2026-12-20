# EryriLabs/DeepSeek-R1-Distill-Llama-UK-Legislation-8B-GGUF

## Resumen

DeepSeek-R1-Distill-Llama-UK-Legislation-8B-GGUF es un ajuste fino (SFT) del modelo destilado de razonamiento DeepSeek-R1 sobre Llama 3.1 8B, especializado en legislación del Reino Unido y publicado por EryriLabs (Dwain Barnes) como proyecto personal de investigación y hobby. El modelo parte de `unsloth/deepseek-r1-distill-llama-8b-unsloth-bnb-4bit` y se entrenó con la librería Unsloth y TRL sobre el dataset `santoshtyss/uk_legislation`.

Con 8.030.261.312 parámetros y licencia Llama 3.1, está orientado a generación de texto en inglés dentro del dominio legal británico, conservando las capacidades de razonamiento paso a paso heredadas de DeepSeek-R1. Se distribuye principalmente en formato GGUF (con variantes autoquant) para inferencia local, lo que lo hace relevante para desarrolladores que quieren explorar asistentes legales especializados en hardware de consumo.

El repositorio ocupa 49,1 GB e incluye múltiples cuantizaciones GGUF, además de ser compatible con text-generation-inference y endpoints conversacionales. Es un modelo de nicho, con 704 descargas y 1 like en el momento de la consulta, sin benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, ajustado sobre DeepSeek-R1-Distill-Llama-8B) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.1 soporta hasta 128K tokens, pero el autor no lo especifica) |
| Tipos de cuantizacion | GGUF con variantes autoquant (el repo incluye multiples ficheros GGUF; no se detallan los niveles exactos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 |
| Formato de pesos | GGUF (tambien etiquetado como transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste supervisado (SFT) de `unsloth/deepseek-r1-distill-llama-8b-unsloth-bnb-4bit`, que a su vez es una destilación de DeepSeek-R1 sobre la arquitectura Llama 3.1 de 8B parámetros. La arquitectura subyacente es un transformer decoder-only denso con atención estándar (no MoE, no SSM), con 8.030.261.312 parámetros totales. Al derivar de DeepSeek-R1-Distill, el modelo conserva el estilo de razonamiento paso a paso mediante etiquetas think en la generación.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica el autor, con una aceleración declarada de 2x respecto a un entrenamiento convencional. El dataset utilizado es `santoshtyss/uk_legislation`, orientado a texto legislativo del Reino Unido. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo fases adicionales de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá del ajuste fino y la cuantización GGUF/autoquant.

## Capacidades

- Generación de texto en inglés con foco en dominio legal británico (legislación del Reino Unido).
- Razonamiento paso a paso heredado de DeepSeek-R1 (etiquetas think en la salida).
- Comprensión y generación de contenido jurídico en inglés, orientado a consultas sobre normativa del Reino Unido.
- Formato conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de cuantización GGUF para ejecución local.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente de consulta legislativa en inglés: el modelo puede responder preguntas sobre normativa británica basándose en el dataset de legislación del Reino Unido con el que fue ajustado, útil para prototipos de búsqueda legal asistida.
- Prototipado de chatbots legales de nicho: gracias a su formato conversacional y a las etiquetas think, permite construir demos de asistencia jurídica en inglés para validación interna.
- Investigación académica sobre ajuste fino en dominio legal: sirve como caso de estudio de SFT con Unsloth y TRL sobre un dataset legislativo concreto.
- Generación de borradores explicativos de normativa: puede redactar resúmenes o explicaciones en inglés de textos legales, siempre con revisión humana obligatoria.
- Evaluación de cuantizaciones GGUF en hardware de consumo: al distribuirse en múltiples GGUF autoquant, es útil para comparar calidad y rendimiento en GPUs consumer.
- Despliegue local con fines educativos: su tamaño de 8B y formato GGUF permiten ejecutarlo en estaciones de trabajo para experimentación sin depender de la nube.
- Base para ajustes posteriores: al estar bajo licencia Llama 3.1 y en formato transformers/GGUF, puede reutilizarse como punto de partida para otros dominios legales o de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 8B en GGUF, las cuantizaciones de 4 bits suelen requerir en torno a 5-6 GB de VRAM, las de 8 bits unos 8-9 GB y FP16 unos 16 GB, aunque el autor no publica cifras concretas.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs consumer como RTX 3060 12GB, RTX 4070, RTX 4090 y en GPUs de datacenter como A100 o H100 para las variantes de mayor precisión.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más usando cuantizaciones GGUF de baja precisión, aunque no se documenta oficialmente.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama (a partir de GGUF), text-generation-inference (etiqueta `text-generation-inference`), transformers; vLLM no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-UK-Legislation-8B-GGUF | 8,03B | No disponible | Legal UK + razonamiento | Llama 3.1 | GGUF en Hugging Face |
| DeepSeek-R1-Distill-Llama-8B (base) | ~8B | No disponible en esta ficha | Razonamiento general | MIT (según el modelo original) | Hugging Face |
| Llama 3.1 8B Instruct | 8,03B | 128K (según documentación de Meta) | Propósito general | Llama 3.1 | Hugging Face |

No se dispone de benchmarks comparativos publicados por el autor para establecer diferencias de rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- El autor declara explícitamente que es un proyecto personal de hobby e investigación, distribuido "AS IS" y sin garantías de ningún tipo.
- Riesgo de alucinación: el propio autor advierte que los modelos de lenguaje pueden generar salidas inexactas, incompletas o sesgadas.
- No debe usarse como asesoramiento legal, médico, financiero ni para decisiones de alto riesgo; los outputs requieren verificación humana.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- El dataset de entrenamiento es específico de legislación del Reino Unido, por lo que el conocimiento fuera de ese dominio será limitado.
- Restricciones de licencia: hereda la licencia Llama 3.1, que impone condiciones de uso comercial y de atribución que deben cumplirse.
- El repositorio ocupa 49,1 GB, lo que puede suponer un coste de almacenamiento y descarga considerable.
- No se documentan niveles exactos de cuantización ni requisitos de hardware oficiales.
- El autor no asume responsabilidad por inestabilidad del sistema, fallos de memoria, pérdida de datos o conflictos de software derivados del uso del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/DeepSeek-R1-Distill-Llama-UK-Legislation-8B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/deepseek-r1-distill-llama-8b-unsloth-bnb-4bit
- Dataset utilizado: https://huggingface.co/datasets/santoshtyss/uk_legislation
- Unsloth (repositorio): https://github.com/unslothai/unsloth
