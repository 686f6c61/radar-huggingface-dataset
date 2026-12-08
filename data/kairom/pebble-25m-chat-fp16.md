# Kairom/Pebble-25M-Chat-FP16

## Resumen

Pebble-25M-Chat-FP16 es un espejo comunitario del modelo `bascilly-ai/Pebble-25M-Chat`, un modelo de lenguaje conversacional de tan solo 24,5 millones de parametros desarrollado originalmente por bascilly AI. Se trata de un modelo hibrido que combina capas Mamba2 con capas de atencion tradicional en una proporcion 3:1, lo que lo situa en la estirpe de arquitecturas hibridas tipo Jamba o Zamba, pero a una escala minima pensada para experimentacion y despliegue en entornos con recursos muy limitados.

El modelo esta orientado a generacion de texto en ingles y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su tamano reducido (pesos en FP16, repositorio de 0,1 GB) lo hace especialmente interesante para pruebas de concepto, investigacion sobre arquitecturas hibridas y ejecucion en CPU o GPU de gama baja.

Este repositorio concreto, publicado por Kairom, actua como archivo de evaluacion y espejo comunitario: no introduce cambios en los pesos ni en el codigo de arquitectura, que siguen siendo responsabilidad de bascilly AI. Es relevante ahora porque las arquitecturas hibridas Mamba2-atencion estan ganando traccion como alternativa eficiente a los transformers puros, y disponer de una version a escala de juguete facilita su estudio sin necesidad de infraestructura grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + atencion (proporcion 3:1) |
| Parametros totales | 24.486.710 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo de modelado custom) |

## Arquitectura y entrenamiento

La arquitectura es un hibrido que intercala bloques Mamba2 (state space model) con bloques de atencion en una proporcion 3:1, es decir, tres capas Mamba2 por cada capa de atencion. Este diseno busca combinar la eficiencia lineal en longitud de secuencia de los SSM con la capacidad de modelado de dependencias globales de la atencion. El modelo requiere codigo personalizado (`modeling_pebble.py` y `configuration_pebble.py`) para cargarse con Transformers, por lo que no es compatible con implementaciones estandar sin esos ficheros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El nombre "Chat" sugiere un ajuste para conversacion, pero la model card del espejo no detalla el proceso de fine-tuning. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o variantes de atencion lineal mas alla del propio hibrido Mamba2.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento basico y respuesta a instrucciones, limitado por su escala de 24,5M de parametros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Experimentacion con arquitecturas hibridas: sirve para estudiar el comportamiento de la mezcla 3:1 Mamba2-atencion en un entorno de recursos minimos, sin necesidad de GPU de gran capacidad.
- Pruebas de integracion con Transformers: util para validar pipelines de carga de modelos con codigo personalizado (`trust_remote_code`) antes de escalar a variantes mayores de la familia Pebble.
- Educacion e investigacion: permite a estudiantes reproducir experimentos de generacion de texto y analizar las diferencias entre capas SSM y de atencion en un modelo que cabe en cualquier portatil.
- Generacion de texto de baja exigencia: respuestas cortas, completado de frases o prototipos de chatbots en ingles donde la calidad no sea critica y el coste computacional sea prioritario.
- Benchmarking de eficiencia: comparar latencia y throughput de un hibrido Mamba2 frente a transformers pequenos equivalentes en CPU o GPU de gama baja.
- Despliegue en dispositivos edge: su tamano de 0,1 GB en FP16 permite ejecutarlo en entornos con memoria muy limitada, como Raspberry Pi o moviles, para demos de generacion de texto offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (los pesos ocupan aproximadamente 49 MB, mas overhead de activaciones y cache).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI, dado que requiere codigo de arquitectura personalizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-25M-Chat | 24,5M | no disponible | Hibrida Mamba2 + atencion (3:1) | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1B | 2048 | Transformer | Apache 2.0 | Hugging Face |
| SmolLM-135M-Instruct | 135M | 2048 | Transformer | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K | Transformer | Apache 2.0 | Hugging Face |

La comparativa es orientativa: los modelos alternativos son transformers puros de mayor tamano y con contexto documentado, mientras que Pebble-25M destaca por su arquitectura hibrida y su escala minima, no por rendimiento absoluto. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Escala muy reducida (24,5M de parametros): la calidad de generacion sera limitada y propensa a incoherencias, repeticiones y errores factuales.
- Riesgo elevado de alucinacion, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Solo soporta ingles; no se ha documentado comportamiento en otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en conversaciones largas.
- Requiere codigo personalizado (`trust_remote_code`) para cargarse, lo que implica revisar y confiar en el codigo del repositorio antes de ejecutarlo en produccion.
- Es un espejo comunitario, no el repositorio oficial: los pesos y el codigo pertenecen a bascilly AI y cualquier actualizacion o soporte debe buscarse en el repositorio original.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos conocidos ni evaluaciones de seguridad.
- No apto para produccion en aplicaciones donde se requiera precision, cobertura multilingue o contexto largo.

## Enlaces

- Repositorio del espejo: https://huggingface.co/Kairom/Pebble-25M-Chat-FP16
- Repositorio original: https://huggingface.co/bascilly-ai/Pebble-25M-Chat
