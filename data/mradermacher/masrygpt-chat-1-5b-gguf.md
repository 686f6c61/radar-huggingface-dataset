# mradermacher/MasryGPT-Chat-1.5B-GGUF

## Resumen

MasryGPT-Chat-1.5B-GGUF es la versión cuantizada en formato GGUF del modelo MasryGPT-Chat-1.5B, un modelo conversacional de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) afinado para el dialecto árabe egipcio (masri). Lo desarrolla originalmente Islam-ALnashar y la cuantización la mantiene mradermacher, un conocido publicador de quants estáticos e imatrix en Hugging Face. El modelo parte de una base Qwen2/Qwen2.5, según indican las etiquetas de la model card, y se ha instruido mediante SFT con QLoRA, PEFT/LoRA y Unsloth.

El problema que resuelve es concreto: la mayoría de los modelos multilingües tratan el árabe como un bloque homogéneo y rinden mal en registro coloquial egipcio, que difiere notablemente del árabe estándar moderno (MSA) en léxico, morfología y pragmática conversacional. MasryGPT-Chat se orienta a chat e instrucciones en ese dialecto, con soporte declarado también para inglés.

Esta ficha cubre la variante GGUF, pensada para inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.). El repositorio ocupa 14,2 GB porque incluye todas las cuantizaciones, desde Q2_K (0,8 GB) hasta f16 (3,2 GB). La licencia es Apache 2.0, lo que facilita su uso comercial. No se han publicado en la información disponible datos de contexto, benchmarks ni composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), familia Qwen2/Qwen2.5 según etiquetas |
| Parametros totales | 1.543.714.304 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | Árabe (incluido dialecto egipcio) e inglés, según etiquetas de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quants estáticos); el modelo base en safetensors/PyTorch |
| Metodo de ajuste | SFT con QLoRA, PEFT/LoRA, Unsloth |
| Modelo base | Islam-ALnashar/MasryGPT-Chat-1.5B |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Qwen2/Qwen2.5, con 1,54 mil millones de parámetros. El modelo original se afinó mediante supervisión fina (SFT) usando QLoRA sobre PEFT/LoRA, con la librería Unsloth para optimizar el entrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO posteriores al SFT.

La variante de este repositorio es una cuantización estática generada por mradermacher con convert_type hf y quantize_version 2, orientada a llama.cpp. Existe además un repositorio paralelo con cuants ponderados/imatrix (i1) para quienes priorizan calidad por tamaño. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional e instrucciones en árabe egipcio coloquial (masri) y en árabe en general.
- Soporte de inglés según las etiquetas del modelo.
- Diálogo multi-turno orientado a chat.
- Respuesta a instrucciones (instruction-tuned mediante SFT).
- Formato GGUF listo para inferencia local con llama.cpp y frontends compatibles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Chatbots de atención al cliente para el mercado egipcio: el modelo puede mantener conversaciones multi-turno en dialecto local, lo que reduce la fricción frente a asistentes que solo responden en árabe estándar.
- Asistentes conversacionales embebidos en aplicaciones móviles: con cuantizaciones de 1,0-1,1 GB (Q4_K_S/Q4_K_M) cabe en dispositivos con poca memoria y permite inferencia offline.
- Prototipado rápido de producto conversacional: el tamaño de 1,5B y la licencia Apache 2.0 permiten iterar y desplegar sin coste de licencia.
- Generación de contenido y respuestas en redes sociales para audiencias egipcias, donde el registro coloquial es la norma.
- Traducción informal árabe egipcio-inglés en contextos de soporte o documentación ligera, aprovechando el bilingüismo declarado.
- Fines educativos y de investigación sobre dialectología árabe y ajuste fino de modelos pequeños en variedades dialectales.
- Base para fine-tuning adicional en dominios específicos (e-commerce, turismo, telecomunicaciones) con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M, 1,2 GB con Q5_K_M, 1,7 GB con Q8_0 y 3,2 GB con f16 (más overhead de contexto y caché KV).
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 12 GB, RTX 4060, RTX 4090, e incluso GPUs con 4-6 GB de VRAM usando cuants Q4 o Q5.
- Ejecutable en CPU sin GPU, dado el reducido tamaño del modelo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier frontend compatible con GGUF. Para el modelo base en safetensors, transformers con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Formato |
|---|---|---|---|---|---|
| MasryGPT-Chat-1.5B-GGUF | 1,54B | No disponible | Árabe egipcio, inglés | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible | Multilingüe general | Apache 2.0 | safetensors, GGUF (terceros) |
| Modelos dialectales árabes de 1-2B | No disponible | No disponible | Árabe/dialectos | Variable | Variable |

La comparación cuantitativa de rendimiento no está disponible porque no se han publicado benchmarks de MasryGPT-Chat-1.5B en la información consultada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos pequeños de 1,5B; conviene validar respuestas factuales en producción.
- Sesgos no documentados: la model card no describe la composición del dataset ni posibles sesgos de género, religión o registro.
- Cobertura lingüística limitada: el foco es el dialecto egipcio; el rendimiento en otros dialectos árabes (golfo, magrebí, levantino) o en árabe estándar formal no está verificado.
- Longitud de contexto no especificada; no asumir ventanas largas sin verificar en el modelo base.
- Sin soporte documentado de tool calling ni agentes; no apto para pipelines que requieran function calling sin evaluación previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio incluye múltiples archivos; es necesario descargar solo el cuant elegido para no consumir los 14,2 GB completos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MasryGPT-Chat-1.5B-GGUF
- Modelo base: https://huggingface.co/Islam-ALnashar/MasryGPT-Chat-1.5B
- Cuants imatrix/ponderados: https://huggingface.co/mradermacher/MasryGPT-Chat-1.5B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#MasryGPT-Chat-1.5B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
