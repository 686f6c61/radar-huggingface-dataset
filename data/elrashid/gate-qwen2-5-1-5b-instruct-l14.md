# elrashid/gate-qwen2.5-1.5b-instruct-l14

## Resumen

`elrashid/gate-qwen2.5-1.5b-instruct-l14` es un modelo derivado de Qwen2.5-1.5B-Instruct publicado por el usuario elrashid en Hugging Face. Por sus etiquetas (ai-safety, guardrail, sparse-autoencoder, interpretability, prompt-classification), se trata de un clasificador o "gate" de prompts orientado a seguridad, construido sobre las activaciones de una capa concreta (l14, capa 14) del modelo base y probablemente entrenado con un autoencoder disperso para separar representaciones internas asociadas a peticiones seguras frente a no seguras.

El interés practico es que propone un mecanismo de filtrado ligero (1.5B parametros) que podria ejecutarse en hardware modesto como capa previa a un LLM mayor, en lugar de depender unicamente de clasificadores externos o de un modelo juez de gran tamano. La ficha se redacta con la informacion disponible en la model card publica; el repositorio aparece con tamano 0.0 GB y acceso restringido (gated), por lo que muchos detalles tecnicos no estan accesibles sin aceptar la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-1.5B-Instruct (capa 14 usada como punto de extraccion), con componente de autoencoder disperso segun etiquetas |
| Parametros totales | 1.5B (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32 768 tokens, pero la ficha no lo confirma para este derivado) |
| Tipos de cuantizacion | no disponible (etiqueta generica "quantization" sin detalle) |
| Idiomas soportados | no disponible |
| Licencia | research-use-access-agreement (acceso restringido, gated) |
| Formato de pesos | no disponible (repo de 0.0 GB, sin archivos publicos visibles) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros con RoPE, GQA y atencion causal estandar. Sobre esa base, el sufijo `l14` indica que el entrenamiento o la extraccion de caracteristicas se realiza en la capa 14, un punto intermedio del stack donde las representaciones suelen capturar informacion semantica de alto nivel sin haber colapsado aun en predicciones de siguiente token. La etiqueta `sparse-autoencoder` sugiere que se entreno un SAE sobre esas activaciones para obtener caracteristicas interpretables y, a partir de ellas, entrenar el clasificador "gate" de prompts.

El objetivo declarado por las etiquetas es la clasificacion de prompts con fines de guardrail (prompt-classification, guardrail, ai-safety). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de ejemplos seguros/inseguros, ni si se aplicaron tecnicas de RLHF, DPO o supervision debil. Tampoco se documenta si el modelo conserva la cabeza generativa original o si fue reemplazada por una cabeza de clasificacion binaria o multiclase.

## Capacidades

- Clasificacion de prompts orientada a seguridad (guardrail): etiquetar entradas como seguras o no seguras segun las caracteristicas aprendidas en la capa 14.
- Analisis de representaciones internas mediante autoencoder disperso (interpretabilidad de activaciones).
- Hereda del modelo base la tokenizacion Qwen2.5 y el vocabulario multilingue, aunque la ficha no confirma que el gate funcione igual en todos los idiomas del base.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en este derivado.
- No se documenta modo thinking, vision ni audio.
- No se documenta generacion de texto abierta; el uso previsto es de filtrado/clasificacion.

## Casos de uso

- Filtrado previo de prompts en un pipeline RAG o chatbot: el gate se ejecuta antes del LLM principal para descartar peticiones que coincidan con patrones de abuso, reduciendo coste y superficie de ataque.
- Moderacion en APIs publicas: como primera capa de un sistema de moderacion en dos niveles (gate ligero + revision con modelo mayor o humano) para entradas marcadas como dudosas.
- Investigacion en interpretabilidad: usar el SAE entrenado sobre la capa 14 para estudiar que caracteristicas activan los prompts maliciosos frente a los benignos.
- Evaluacion de robustez de guardrails: comparar la tasa de falsos positivos y negativos del gate contra clasificadores externos (Llama Guard, modelos de moderacion comerciales) en conjuntos de prueba propios.
- Despliegue en entornos con recursos limitados: al tener 1.5B parametros, puede ejecutarse en una GPU consumer (por ejemplo RTX 3060/4070) o incluso en CPU con cuantizacion, lo que permite integrarlo en gateways perimetrales.
- Generacion de datasets etiquetados: usar el gate para preetiquetar grandes volumenes de prompts y luego revisar manualmente solo los casos de baja confianza, acelerando la creacion de corpus de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 3 GB en FP16 para los 1.5B parametros del modelo base; aproximadamente 1-1.5 GB en cuantizacion de 4 bits (estimacion basada en el tamano del base, no confirmada en la ficha).
- GPU recomendadas: cualquier GPU con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, A10, L4) para FP16; para cuantizacion 4 bits basta con GPUs de 4 GB.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060/4070 y superiores, aunque no hay confirmacion oficial.
- Opciones de despliegue: no disponible; por herencia del base seria compatible con vLLM, llama.cpp, Ollama o TGI si los pesos se publican en formatos estandar (safetensors/GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gate-qwen2.5-1.5b-instruct-l14 | 1.5B | no disponible | Guardrail / clasificador de prompts con SAE | research-use-access-agreement | Gated en HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32 768 tokens | LLM generativo generalista | Apache 2.0 (segun el base) | Publico |
| Llama Guard 3 (8B) | 8B | 128k tokens | Clasificador de seguridad | Llama Community License | Publico con registro |
| Granite Guardian 2B | 2B | 128k tokens | Clasificador de seguridad | Apache 2.0 | Publico |

La comparativa con Llama Guard y Granite Guardian se ofrece como referencia de categoria; no se dispone de metricas del gate para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar un acuerdo de uso de investigacion, lo que limita su uso comercial directo.
- Licencia `research-use-access-agreement`: no es una licencia open source estandar; conviene revisar los terminos antes de cualquier despliegue en produccion.
- Repositorio de 0.0 GB: no hay pesos publicos visibles, por lo que no se puede verificar el contenido real ni reproducir resultados.
- No hay informacion sobre sesgos, tasa de alucinacion (en caso de que conserve la cabeza generativa) ni cobertura idiomatica.
- Al ser un derivado de Qwen2.5-1.5B, hereda los sesgos y limitaciones del modelo base, amplificados potencialmente por el ajuste especifico hacia clasificacion de seguridad.
- Un gate binario puede producir falsos positivos sistematicos en dominios legitimos (por ejemplo, seguridad ofensiva, investigacion medica o legal) si el dataset de entrenamiento no cubre esos casos.
- No se documenta si el modelo es robusto frente a ataques adversariales (jailbreaks con codificacion, cambio de idioma, role-play), lo que es critico en un guardrail de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/gate-qwen2.5-1.5b-instruct-l14
- DOI asociado: https://doi.org/10.57967/hf/9430
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
