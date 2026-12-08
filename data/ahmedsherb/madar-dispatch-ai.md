# AhmedSherb/Madar-Dispatch-AI

## Resumen

Madar-Dispatch-AI es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario AhmedSherb y publicado en Hugging Face. Se trata de un modelo de lenguaje de pequeno tamano (0,5 mil millones de parametros) orientado a la generacion de texto, entrenado mediante la libreria Unsloth y TRL de Hugging Face sobre la version cuantizada a 4 bits del modelo base de Qwen.

El modelo parte de la familia Qwen2.5, una arquitectura transformer decoder-only desarrollada por Alibaba. El ajuste fino se realizo sobre la variante Instruct del modelo de 0,5B, lo que implica que hereda las capacidades conversacionales basicas del modelo original, aunque el autor no documenta el dataset de entrenamiento ni el objetivo especifico del ajuste (el nombre "Dispatch" sugiere un posible uso en despacho o enrutamiento, pero no se confirma en la model card).

La relevancia de este modelo es limitada: se trata de un ajuste fino de tipo comunitario, sin benchmarks publicados, sin documentacion tecnica detallada y sin metricas de rendimiento. Su interes principal radica en ser un ejemplo de fine-tuning eficiente con Unsloth sobre un modelo base pequeno y de licencia Apache 2.0, lo que facilita su reproduccion y despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 0,5 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta hasta 32 768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | El modelo base se entreno sobre una version bnb-4bit; no se documentan otras cuantizaciones publicadas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atencion por ventanas deslizantes y mecanismos de atencion estandar. El ajuste fino se realizo sobre la version `unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit`, es decir, una variante del modelo Instruct de 0,5B cuantizada a 4 bits con bitsandbytes y optimizada para entrenamiento con Unsloth. El autor indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth y TRL, pero no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

No se documentan innovaciones tecnicas propias del ajuste. La unica innovacion destacable es el uso de Unsloth para acelerar el fine-tuning de un modelo pequeno, lo que reduce los requisitos de memoria y tiempo de entrenamiento. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones conversacionales.
- Generacion de codigo y matematicas simples, limitada por el tamano del modelo (0,5B).
- Soporte de tool calling y function calling: no confirmado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no se verifica en este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card (el modelo base soporta mas idiomas, pero este ajuste declara solo `en`).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo puede generar respuestas multi-turno basicas gracias a su herencia del modelo Instruct, adecuado para demos y pruebas de concepto en entornos con recursos limitados.
- Clasificacion y enrutamiento de texto (dispatch): dado el nombre del modelo, podria usarse para tareas de despacho o enrutamiento de consultas, aunque no hay documentacion que lo confirme; se recomienda validar empiricamente.
- Generacion de texto en aplicaciones de bajo coste: al ser un modelo de 0,5B, puede desplegarse en CPU o GPU consumer para tareas de generacion de texto simple, como resumenes cortos o respuestas predefinidas.
- Fine-tuning adicional: al estar bajo licencia Apache 2.0 y en formato safetensors, puede servir como punto de partida para ajustes posteriores en dominios especificos.
- Educacion y experimentacion: util para aprender sobre fine-tuning con Unsloth y TRL, ya que el repositorio es pequeno y el modelo base es accesible.
- Integracion en pipelines de TGI: la etiqueta `text-generation-inference` sugiere compatibilidad con Text Generation Inference, lo que permite desplegarlo como servicio de generacion de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,5B, en cuantizacion 4-bit ocupa aproximadamente 0,3-0,5 GB; en fp16, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers, Text Generation Inference (TGI), llama.cpp (si se convierte a GGUF), Ollama (previa conversion), vLLM (compatible con Qwen2).
- Latencia y throughput estimados: no disponibles; al ser un modelo pequeno, se espera baja latencia y alto throughput en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Madar-Dispatch-AI | 0,5B | no disponible | Apache 2.0 | Hugging Face | Ajuste fino comunitario sin benchmarks |
| Qwen2.5-0.5B-Instruct | 0,5B | 32 768 tokens | Apache 2.0 | Hugging Face | Modelo base, con documentacion y benchmarks oficiales |
| TinyLlama-1.1B-Chat | 1,1B | 2 048 tokens | Apache 2.0 | Hugging Face | Mayor tamano, pero contexto mas corto |
| SmolLM-135M-Instruct | 0,135B | 2 048 tokens | Apache 2.0 | Hugging Face | Mucho mas pequeno, menor capacidad |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar del modelo base Qwen2.5, puede presentar sesgos similares a los de la familia Qwen.
- Riesgo de alucinacion: alto, especialmente por el reducido tamano del modelo (0,5B) y la falta de evaluacion especifica.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no se confirma en esta ficha (el modelo base soporta 32 768 tokens, pero el ajuste no lo documenta).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento (no documentados).
- Caveats para produccion: ausencia de benchmarks, de documentacion del dataset y de evaluacion de calidad; no se recomienda su uso en produccion sin una validacion exhaustiva. El repositorio tiene 0 descargas y 0 likes, lo que indica falta de validacion por la comunidad.

## Enlaces

- [Hugging Face: AhmedSherb/Madar-Dispatch-AI](https://huggingface.co/AhmedSherb/Madar-Dispatch-AI)
- [Modelo base: unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit](https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit)
- [Unsloth (GitHub)](https://github.com/unslothai/unsloth)
- [TRL (Hugging Face)](https://github.com/huggingface/trl)
