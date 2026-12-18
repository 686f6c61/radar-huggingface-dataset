# EvaryxTechnologies/Evaryx-Vortex-Coder-7B

## Resumen

Evaryx-Vortex-Coder-7B es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B-Instruct, publicado por EvaryxTechnologies bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto especializado en codigo, derivado de la version cuantizada en 4 bits de Unsloth del modelo base de Alibaba, y entrenado mediante las librerias Unsloth y TRL de Hugging Face, lo que segun la model card permitio un entrenamiento "2x mas rapido".

El modelo cuenta con 7.615.616.512 parametros (aproximadamente 7,6 mil millones) y una arquitectura transformer de tipo Qwen2, con pesos en formato safetensors y un tamano de repositorio de 15,2 GB. Esta etiquetado unicamente para el idioma ingles y su pipeline es text-generation, siendo compatible con transformers y text-generation-inference.

Su relevancia es limitada en el ecosistema actual: se trata de un modelo con 0 descargas y 0 likes en el Hub, sin resultados de benchmarks publicados ni documentacion tecnica detallada mas alla de la plantilla generica de Unsloth. Resulta util como ejemplo de fine-tuning ligero sobre Qwen2.5-Coder, pero no hay evidencia publicada de que supere al modelo base del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base de partida era bnb-4bit; los pesos publicados son safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 15,2 GB |
| Modelo base | unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen2.5-Coder-7B-Instruct de Alibaba: un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, disenado originalmente para tareas de generacion de codigo. El ajuste fino se realizo sobre la version cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit), utilizando las librerias Unsloth y TRL de Hugging Face, que segun la model card aceleraron el entrenamiento 2x.

No se dispone de informacion sobre el dataset de entrenamiento utilizado en el ajuste fino, el numero de tokens, la composicion de los datos, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio proceso de entrenamiento acelerado con Unsloth. La model card es la plantilla generica que Unsloth genera automaticamente al subir un modelo ajustado.

## Capacidades

- Generacion de texto y codigo en ingles, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento y resolucion de problemas de programacion (capacidad esperada por herencia del base, no verificada con benchmarks publicados para este ajuste).
- Conversacion multi-turno (etiqueta "conversational" en el Hub).
- Compatible con text-generation-inference y transformers.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponibles o no documentadas para este ajuste especifico.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse en extensiones tipo Continue o similar para autocompletar y explicar codigo en ingles, aprovechando su herencia de Qwen2.5-Coder.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba en el mismo lenguaje, util en pipelines de integracion continua.
- Documentacion tecnica automatica: generacion de docstrings y comentarios a partir de funciones, en proyectos cuyo idioma de trabajo sea el ingles.
- Chatbot de soporte para desarrolladores: conversaciones multi-turno sobre APIs y errores de compilacion, siempre en ingles.
- Refactorizacion asistida: sugerencias de reescritura de funciones y deteccion de patrones repetitivos en bases de codigo.
- Prototipado rapido de scripts: generacion de scripts de utilidad (bash, Python) para tareas de automatizacion sencillas.
- Evaluacion comparativa de fine-tunings: como caso de estudio para investigadores que quieran reproducir el flujo Unsloth + TRL sobre Qwen2.5-Coder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 15-16 GB para los 7,6 B de parametros mas overhead de activaciones y KV cache.
- VRAM estimada con cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 5-6 GB, aunque los pesos publicados no estan cuantizados y habria que cuantizarlos localmente.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para fp16; RTX 3090/4080 16 GB o superiores para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o superiores.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp u Ollama tras convertir a GGUF, y servidores compatibles con la API de OpenAI (el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evaryx-Vortex-Coder-7B | 7,6 B | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 128 K (segun documentacion de Qwen) | Si, en la model card de Qwen | Apache 2.0 | Hugging Face, ampliamente usado |
| DeepSeek-Coder-6.7B-Instruct | 6,7 B | 16 K (segun documentacion de DeepSeek) | Si, en la model card de DeepSeek | Licencia propia con restricciones | Hugging Face |
| CodeLlama-7B-Instruct | 6,7 B | 16 K (segun documentacion de Meta) | Si, en la model card de Meta | Licencia Llama 2 | Hugging Face |

El modelo de Evaryx no aporta datos publicados que permitan compararlo en rendimiento con estas alternativas; su unica diferencia documentada respecto al base es el ajuste fino con Unsloth, sin detalle del dataset.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia de que el ajuste fino mejore (o degrade) el rendimiento del Qwen2.5-Coder-7B-Instruct original.
- Solo ingles: la model card declara unicamente el idioma ingles, por lo que no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion en codigo: como cualquier modelo de 7 B, puede generar APIs inexistentes o fragmentos que compilan pero son incorrectos; requiere revision humana en produccion.
- Dataset de entrenamiento no documentado: se desconoce la composicion de los datos del ajuste fino, lo que dificulta evaluar sesgos y riesgos de contaminacion.
- Contexto no especificado: no hay informacion sobre la ventana de contexto efectiva del ajuste, aunque el modelo base de Qwen2.5-Coder soporta ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5-Coder conviene conservar los avisos de atribucion correspondientes.
- Modelo con 0 descargas y 0 likes: no hay comunidad ni soporte documentado; el mantenimiento futuro es incierto.
- El tag de cuantizacion bnb-4bit corresponde al modelo base de partida, no necesariamente a los pesos publicados; verificar el formato real antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
