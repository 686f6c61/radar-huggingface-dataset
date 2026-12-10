# agentionai/Qwen4-35B-A3B-Gyro-GGUF

## Resumen

Qwen4-35B-A3B-Gyro-GGUF es una cuantizacion del modelo Qwen4-35B-A3B publicada por AgentionAI bajo licencia Apache-2.0. Se trata de una familia de pesos GGUF que emplea una tecnica de compresion propia denominada "rotor code" (de ahi el nombre Gyro) para almacenar los expertos enrutados del modelo MoE en un espacio mucho mas reducido que las cuantizaciones convencionales de 2 y 3 bits, manteniendo una divergencia KL menor respecto a la referencia de 8 bits.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.896.231.808 parametros totales, del que solo se activa una fraccion por token (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos). AgentionAI distribuye dos variantes de pesos: Gyro-L (15,73 GiB) y Gyro-M (11,36 GiB), que requieren cargar por separado una tabla n-gram de prediccion mult token (PLE) de 20,27 GiB. La relevancia actual reside en que permite ejecutar un MoE de 35B en hardware de consumo con perdida de calidad medida y documentada, algo poco habitual en cuantizaciones de tan bajo bit.

La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; los detalles de entrenamiento del modelo base no se incluyen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.896.231.808 |
| Parametros activos | aproximadamente 3B (indicado por el sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Gyro-L (rotor code, 15,73 GiB), Gyro-M (rotor code, 11,36 GiB); tabla PLE Q8_0 (20,27 GiB); variante AP-Q4_K_XL en repo hermano (23,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con tipos de tensor propios no soportados por llama.cpp upstream) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: de los 35,9 mil millones de parametros totales, solo un subconjunto reducido (del orden de 3B) se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Incluye una capa de prediccion mult token (multi-token prediction, PLE) que se emplea para decodificacion especulativa (drafting) y que AgentionAI distribuye como archivo GGUF independiente en cuantizacion Q8_0.

La innovacion de esta publicacion no esta en el entrenamiento, sino en la compresion: AgentionAI aplica un esquema propio de codificacion ("rotor code") a los pesos de los expertos enrutados, en lugar de las cuantizaciones k-quant o i-quant habituales. Segun la model card, los tipos de tensor resultantes no pueden cargarse aun en llama.cpp upstream; la alternativa compatible es el repo hermano con cuantizacion AP-Q4_K_XL. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento con modo "thinking" activado por defecto, segun la model card del modelo base.
- Generacion de codigo: la model card reporta 118 de 152 tareas de agente de codificacion superadas con Gyro-M.
- Uso de herramientas (tool calling): se miden transcripciones de llamadas a herramientas como categoria de evaluacion.
- Razonamiento multi-paso y sesiones de agente: se reportan 90 sesiones de agente sin bucles de repeticion con Gyro-M.
- Decodificacion especulativa mediante la capa de prediccion mult token incluida en los archivos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agentes de codificacion en local: con 11-17 GB de pesos y soporte de tool calling, el modelo puede ejecutar bucles de edicion de codigo, ejecucion de tests y correccion sobre una estacion de trabajo con GPU de consumo, sin depender de API externa.
- Asistente de terminal y automatizacion de tareas: las transcripciones de tool calls son una de las categorias medidas, lo que indica que el modelo esta orientado a invocar funciones y comandos de forma fiable en flujos de agente.
- Prototipado de aplicaciones conversacionales: permite desplegar un chatbot multi-turno con un MoE de 35B en un solo equipo, util para validar producto antes de pasar a infraestructura en la nube.
- Generacion de codigo en pipelines de integracion: el modelo puede integrarse en scripts de revision o generacion de parches; la variante AP-Q4_K_XL es la recomendada si se necesita compatibilidad con llama.cpp upstream.
- Evaluacion comparativa de cuantizaciones: gracias a las metricas de divergencia KL publicadas por categoria de texto, sirve como referencia para medir el impacto de la compresion en tareas propias.
- Despliegue en hardware AMD Strix Halo: AgentionAI construyo y probo los archivos en AMD Ryzen AI Max, por lo que es una opcion directa para equipos con esa plataforma y memoria unificada.
- Investigacion sobre decodificacion especulativa: la capa PLE separada permite experimentar con drafting y comparar latencia frente a generacion autoregresiva estandar.

## Benchmarks y rendimiento

Divergencia KL media de la distribucion del siguiente token respecto a la referencia de 8 bits (menor es mejor), medida por AgentionAI en el mismo build y ajustes:

| Texto | Gyro-L | unsloth UD-Q2_K_XL | unsloth UD-IQ2_M | ISTA-DASLab IQ3_S |
|---|---:|---:|---:|---:|
| Texto reservado | 0,0713 | 0,0864 | 0,1010 | 0,1045 |
| Codigo | 0,0306 | 0,0356 | 0,0410 | 0,0405 |
| Transcripciones de tool calls | 0,1813 | 0,2734 | 0,3249 | 0,3232 |
| Web | 0,0539 | 0,0715 | 0,0843 | 0,0741 |
| Fuera de dominio | 0,0644 | 0,0861 | 0,0995 | 0,0858 |
| Tamano de pesos (sin tabla n-gram) | 16,9 GB | 16,2 GB | 15,1 GB | 16,6 GB |

Gyro-L acierta el mismo token superior que la referencia el 88,4 % de las veces en texto reservado (codigo 96,8 %, tool calls 89,2 %, web 89,7 %, fuera de dominio 90,6 %). La variante AP-Q4_K_XL obtiene 0,0364 en texto reservado con 23,1 GB.

Comparativa Gyro-L frente a Gyro-M (misma medicion):

| Texto | Gyro-L (16,9 GB) | Gyro-M (12,2 GB) |
|---|---:|---:|
| Texto reservado | 0,0713 | 0,1956 |
| Codigo | 0,0306 | 0,0865 |
| Transcripciones de tool calls | 0,1813 | 0,2955 |
| Web | 0,0539 | 0,1776 |
| Fuera de dominio | 0,0644 | 0,2021 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: Gyro-L requiere unos 15,73 GiB para pesos mas 20,27 GiB de la tabla PLE Q8_0 si se carga en precision completa; Gyro-M requiere 11,36 GiB mas la misma tabla.
- La tabla PLE puede compartirse entre variantes, pero ambos archivos deben residir en la misma carpeta.
- GPU recomendadas: no especificadas en la model card; el hardware de referencia es AMD Ryzen AI Max (Strix Halo) con memoria unificada.
- Cabe en GPU de consumo con 24 GB (RTX 4090, RTX 3090) solo si la tabla PLE se cuantiza o se reduce; con la tabla Q8_0 completa el conjunto supera los 30 GB. En equipos con memoria unificada de 32 GB o mas (Strix Halo, Apple Silicon) es viable.
- Opciones de despliegue: llama.cpp upstream no soporta aun los tipos de tensor Gyro; AgentionAI remite a su repo AP-GGUF (AP-Q4_K_XL) para llama.cpp v1.1.1 o superior. Soporte en otros motores (vLLM, TGI, Ollama) en desarrollo segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Divergencia KL (texto reservado) | Licencia | Compatibilidad llama.cpp |
|---|---|---|---|---|---|
| Gyro-L (este repo) | 35,9B totales / ~3B activos | no disponible | 0,0713 | Apache-2.0 | No (tipos propios) |
| Gyro-M (este repo) | 35,9B totales / ~3B activos | no disponible | 0,1956 | Apache-2.0 | No (tipos propios) |
| AP-Q4_K_XL (repo hermano) | 35,9B totales / ~3B activos | no disponible | 0,0364 | Apache-2.0 | Si (v1.1.1+) |
| unsloth UD-Q2_K_XL | 35,9B totales / ~3B activos | no disponible | 0,0864 | Apache-2.0 | Si |
| ISTA-DASLab IQ3_S | 35,9B totales / ~3B activos | no disponible | 0,1045 | Apache-2.0 | Si |

## Limitaciones y advertencias

- Los tipos de tensor Gyro no son compatibles con llama.cpp upstream ni, por ahora, con otros motores habituales; el despliegue esta limitado al runtime propio de AgentionAI o a esperar soporte de terceros.
- La carga requiere dos archivos (pesos y tabla PLE) en la misma carpeta; olvidar la tabla impide la decodificacion especulativa y puede degradar el resultado.
- Gyro-M presenta una divergencia KL notablemente mayor (0,1956 frente a 0,0713 en texto reservado); solo es recomendable cuando la memoria es el factor limitante.
- La categoria de tool calls es la que mas se degrada con la compresion (KL de 0,1813 en Gyro-L), por lo que en agentes con muchas llamadas a funciones conviene validar el comportamiento antes de produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una cuantizacion, hereda los del modelo base Qwen4-35B-A3B.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben mantener la atribucion correspondiente.
- Proyecto mantenido por una sola persona segun la model card; el soporte y las actualizaciones pueden ser limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen4-35B-A3B-Gyro-GGUF
- Repo hermano con cuantizacion AP compatible con llama.cpp: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de AgentionAI: https://www.agention.ai/
- Patrocinio en GitHub: https://github.com/sponsors/agentionai
- Perfil en X: https://x.com/laurent_zw
- Invitacion a cafe: https://buymeacoffee.com/agentionai
- Contacto comercial: hello@agention.ai
