# biohub/ESMC-300M

## Resumen

ESMC-300M es un modelo de lenguaje de proteinas (protein language model) desarrollado por Biohub, basado en la arquitectura transformer y entrenado mediante modelado de lenguaje enmascarado (masked language modeling) sobre miles de millones de secuencias proteicas. Forma parte de la familia ESMC, que incluye variantes de 300M, 600M y 6B parametros; esta ficha cubre la variante pequena, con 332.997.184 parametros reales y 30 capas, pensada para inferencia local y ajuste fino.

El modelo aprende representaciones densas de secuencias de aminoacidos que pueden reutilizarse en tareas downstream como prediccion de efectos de variantes, ingenieria de proteinas, clasificacion funcional o busqueda de homologos. La familia ESMC sirve ademas como base congelada para ESMFold2.1, el modelo de prediccion de estructura proteica de Biohub, y para autoencoders dispersos (SAE) orientados a interpretabilidad.

Su relevancia actual radica en que ofrece un punto de entrada ligero (2,7 GB de repo) a un ecosistema de modelos proteicos de gran escala, con licencia MIT, integracion nativa en `transformers` y pesos en safetensors, lo que facilita su despliegue en infraestructura modesta comparado con la variante de 6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Pre-LN, rotary embeddings, SwiGLU, sin biases en lineales ni layer norms) |
| Parametros totales | 332.997.184 (variante nominal de 300M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (fase 2 de entrenamiento); 512 en fase 1 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en (la model card declara `en`; en la practica el dominio es secuencias de proteinas, no lenguaje natural) |
| Licencia | MIT (con aviso adicional en THIRD_PARTY_NOTICE.md) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMC-300M es un transformer de 30 capas con Pre-LayerNorm, embeddings rotatorios (RoPE) y activaciones SwiGLU, sin terminos de bias en capas lineales ni en layer norms. Se entrena con objetivo de masked language modeling sobre alfabeto de aminoacidos, de forma analoga a BERT pero en el dominio proteico. La model card indica que la familia se entreno a tres escalas (300M, 600M y 6B), con 1,26e22 FLOPs de entrenamiento para esta variante.

Los datos de entrenamiento provienen de UniRef, MGnify y el Joint Genome Institute (JGI), agrupados al 70% de identidad de secuencia, con 83M, 372M y 2B clusters respectivamente. El entrenamiento se realizo en dos fases: un millon de pasos iniciales con contexto de 512 y un 64% de datos metagenomicos, seguidos de 500.000 pasos con contexto de 2048 y un 37,5% de metagenomica. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de representaciones (embeddings) de proteinas por secuencia y por residuo, con acceso a estados ocultos de todas las capas mediante `output_hidden_states=True`.
- Relleno de mascaras (fill-mask) sobre secuencias de aminoacidos, util para sugerir residuos plausibles en posiciones concretas.
- Prediccion de efectos de variantes (variant effect prediction) mediante puntuaciones derivadas del modelo.
- Transfer learning: la representacion puede congelarse y usarse como extractor de features para tareas downstream.
- Ingenieria de proteinas: scoring de mutaciones y exploracion de espacios de secuencia.
- Base para modelos derivados: ESMFold2.1 (estructura) y SAE de interpretabilidad se construyen sobre la variante 6B, no sobre esta, pero comparten tokenizador y filosofia de diseno.
- Soporte de tool calling / function calling: no disponible (no es un modelo conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes LLM.
- Capacidades multilingues: no aplica; el dominio es secuencial biologico, no lenguaje natural.

## Casos de uso

- Prediccion de efectos de variantes en genomica clinica: given una proteina y una mutacion, se calcula la verosimilitud del residuo mutado frente al nativo y se usa como proxy de patogenicidad. La variante de 300M permite cribados a gran escala con coste computacional bajo.
- Ingenieria de proteinas terapeuticas: se evaluan bibliotecas de mutantes puntuales o combinatorios ordenando secuencias por su puntuacion bajo el modelo, para priorizar candidatos antes de sintesis y ensayo.
- Anotacion funcional de proteinas desconocidas: los embeddings por secuencia sirven como entrada a clasificadores ligeros (kNN, regresion logistica) para asignar familia o funcion a proteinas metagenomicas.
- Busqueda y agrupamiento de homologos: los embeddings permiten clustering de secuencias y recuperacion semantica de proteinas similares sin alineamiento multiple.
- Extraccion de features para pipelines de biologia computacional: se integra en `transformers` y se puede congelar como encoder en modelos downstream de estructura, union a ligando o estabilidad.
- Filtrado de disenos generados: en pipelines de protein design, se usa como scorer para descartar secuencias improbables antes de pasar a modelos de estructura como ESMFold2.1.
- Educacion y prototipado: al ser la variante mas ligera de la familia, permite experimentar con protein language models en una unica GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper de bioRxiv para las metricas de rendimiento de la familia ESMC.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos (332,997,184 parametros x 4 bytes), mas activaciones y cache; en la practica 2-4 GB para secuencias cortas.
- VRAM estimada en fp16/bf16: aproximadamente 0,7 GB para pesos; 1,5-3 GB con activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; A100/H100 sobredimensionadas para esta variante pero utiles para procesar lotes grandes.
- Cabe en GPU consumer: si, en RTX 3060, 4060, 4070, 4090 y equivalentes; tambien en GPUs de portatil con 6-8 GB.
- Opciones de despliegue: `transformers` (referencia), `esm` de PyPI, `transformer_engine` y `xformers` como librerias opcionales recomendadas por el autor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ESMC-300M | 333M | 2048 | MIT | Hugging Face (`biohub/ESMC-300M`) | Variante pequena de la familia ESMC |
| ESMC-600M | 600M | 2048 | MIT | Hugging Face (`biohub/ESMC-600M`) | Misma familia, 36 capas, 2,17e22 FLOPs |
| ESMC-6B | 6B | 2048 | MIT | Hugging Face (`biohub/ESMC-6B`) | 80 capas, 2,37e23 FLOPs; base de ESMFold2.1 y SAE |

Otras familias de protein language models (por ejemplo ESM-2 de Meta) no se detallan en la informacion proporcionada; no disponible para comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de dominio especifico: no es un LLM de proposito general; no responde a instrucciones en lenguaje natural ni mantiene conversaciones.
- Riesgo de sesgo hacia las familias proteicas sobrerrepresentadas en UniRef, MGnify y JGI; proteinas raras o de organismos poco muestreados pueden recibir representaciones de menor calidad.
- Riesgo de alucinacion en el sentido de asignar alta verosimilitud a secuencias plausibles pero no funcionales; los scores no equivalen a validacion experimental.
- Contexto limitado a 2048 tokens (residuos); proteinas largas requieren truncado o fragmentacion.
- Idioma declarado `en` en la model card, aunque el dominio real es secuencial biologico; no aplica soporte multilingue de lenguaje natural.
- Licencia MIT con aviso adicional en THIRD_PARTY_NOTICE.md; conviene revisar dicho aviso antes de uso comercial.
- No se documentan en la informacion disponible los terminos de uso aceptable, las limitaciones de responsabilidad ni las restricciones especificas de la licencia `other` que aparece en los tags.
- Para produccion, validar los scores del modelo contra datos experimentales antes de tomar decisiones clinicas o de ingenieria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biohub/ESMC-300M
- Variante 600M: https://huggingface.co/biohub/ESMC-600M
- Variante 6B: https://huggingface.co/biohub/ESMC-6B
- ESMFold2.1: https://huggingface.co/biohub/ESMFold2.1
- SAE sobre ESMC-6B: https://huggingface.co/biohub/ESMC-6B-sae-layer60-k64-codebook16384
- Vision general de SAE de ESMC: https://huggingface.co/biohub/ESMC-SAE-Overview
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Aviso de terceros (licencia): https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Plataforma Biohub: https://biohub.ai/
