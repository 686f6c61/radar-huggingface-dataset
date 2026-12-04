# BaireDon/plamo-3-translate-31b-QB-Mix-GGUF

## Resumen

PLaMo 3 Translate 31B · QB-Mix GGUF es una cuantización de precisión mixta del modelo de traducción pfnet/plamo-3-translate-31b, desarrollada por Preferred Networks (PFN) y cuantizada de forma no oficial por el usuario BaireDon mediante su motor propio QuantBase. El modelo base es un transformer denso de 31.757 millones de parámetros especializado en traducción entre japonés, inglés, coreano y ruso, y esta versión GGUF lo comprime de 63,52 GB (BF16) a 20,17 GB manteniendo una fidelidad superior a la cuantización oficial Q4_K_M.

La relevancia de esta ficha reside en su enfoque de cuantización: en lugar de aplicar la regla fija de llama.cpp (Q4_K con Q6_K en la mitad de las capas por posición), QB-Mix mide la sensibilidad real de cada capa y asigna tipos Q3_K, Q4_K, Q5_K y Q6_K según la pérdida observada. El resultado es un archivo solo 0,64 GB mayor que el Q4_K_M oficial pero con una divergencia KL (KLD) de 0,148 frente a 0,302 del oficial, y una tasa de coincidencia top-1 del 89,9% frente al 86,3%.

Es un modelo de nicho: traducción multilingüe de alta calidad en el eje ja/en/ko/ru, con licencia comunitaria que exige registro para uso comercial. No está pensado para generación general ni para razonamiento, sino para pipelines de traducción donde la fidelidad al modelo original importa más que el tamaño del archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base PLaMo 3 Translate 31B) |
| Parametros totales | 31.757.456.384 (~31,8 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | GGUF K-quant mixto por tensor: Q3_K, Q4_K, Q5_K, Q6_K; embedding/output en Q6_K |
| Idiomas soportados | Japones (ja), ingles (en), coreano (ko), ruso (ru) |
| Licencia | PLaMo Community License (uso personal y no comercial libre; comercial con registro) |
| Formato de pesos | GGUF (archivo unico `plamo-3-translate-31b-QB-Mix.gguf`, 20,17 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 31,8 mil millones de parámetros con 64 capas, según se deduce del recuento de tensores de la model card (64 tensores de atención QKV, 64 de salida de atención, 64 de FFN gate/up y 64 de FFN down). El modelo base fue desarrollado por Preferred Networks y está especializado en traducción; la model card de esta cuantización no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO, por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica de esta ficha no está en el entrenamiento sino en la cuantización. QuantBase ejecuta el modelo capa por capa y mide cuánto cambia la salida final al cuantizar cada capa de atención y MLP a Q3_K, Q4_K, Q5_K o Q6_K, y elige la mezcla por capa que menos pierde para un presupuesto de tamaño dado. La matriz de importancia (imatrix) se recogió sobre prompts de traducción en formato PFML de PLaMo, en el dominio de mensajería coreano-ruso, separada del texto de evaluación. Cada tensor se cuantizó con las funciones propias de llama.cpp, y los metadatos, tokenizer y pesos de normalización se tomaron sin cambios del GGUF oficial. El embedding de tokens está atado a la cabeza de salida (tied embeddings), por lo que se midió a Q6_K sin pérdida apreciable en KLD ni en coincidencia top-k, y el presupuesto extra de 0,62 GB se destinó a las capas más sensibles.

## Capacidades

- Traducción multilingüe entre japonés, inglés, coreano y ruso, en el formato de prompt PFML propio de PLaMo.
- Traducción de mensajería conversacional (el dominio de calibración y evaluación es mensajería coreano-rusa).
- Conversación multi-turno mediante plantilla de chat (`chat_template.jinja` del GGUF oficial).
- Inferencia compatible con llama.cpp con soporte de arquitectura `plamo3`.
- No se documentan en la información proporcionada capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües limitadas a los cuatro idiomas declarados; no se garantiza comportamiento en otros idiomas.

## Casos de uso

- Traducción de mensajería en tiempo real: el modelo está calibrado y evaluado sobre mensajería coreano-rusa, por lo que encaja en chats de soporte o comunidades donde se mezclan ko y ru, con la ventaja de un GGUF de 20 GB desplegable en una sola GPU.
- Localización de documentación técnica ja↔en: el par japonés-inglés es uno de los ejes principales del modelo; se usaría en pipelines por lotes que traducen manuales y notas de versión manteniendo terminología consistente.
- Subtitulado y transcripción traducida: integrado tras un ASR, el modelo traduce segmentos cortos en los cuatro idiomas soportados; su ventana de contexto (no confirmada, pero operativa al menos a 8192 tokens en el ejemplo) permite agrupar bloques de diálogo.
- Atención al cliente multilingüe en Asia Oriental: para empresas que atienden en japonés, coreano y ruso, el modelo traduce los mensajes entrantes al inglés para agentes humanos, reduciendo el coste frente a APIs propietarias.
- Investigación en cuantización: QB-Mix sirve como caso de estudio reproducible de cuantización guiada por sensibilidad con imatrix, útil para quienes comparan estrategias de compresión en modelos de traducción.
- Despliegue en hardware de gama alta de consumo: con 20,17 GB y `-ngl 99`, cabe en GPUs con 24 GB de VRAM (RTX 3090/4090) para traducción por lotes offline sin depender de la nube.
- Traducción de contenido generado por usuarios en foros y redes: el modelo maneja registro coloquial en el dominio de mensajería, adecuado para moderación y traducción de comentarios en comunidades ja/ko/ru.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización frente al modelo original en BF16, medidas sobre 32 secuencias × 1.024 tokens de traducción de mensajería coreano-rusa en formato PLaMo (32.736 tokens evaluados), con los GGUF desconvolucionados y ejecutados en el mismo forward de Transformers:

| Metrica | Original (BF16) | Q4_K_M oficial | QB-Mix |
|---|---:|---:|---:|
| Tamano GGUF | 63,52 GB | 19,53 GB | 20,17 GB |
| Bits por peso en capas lineales | 16 | 4,89 | 5,05 |
| KLD vs original (menor es mejor) | 0 | 0,302 | 0,148 |
| Coincidencia top-1 | 100% | 86,3% | 89,9% |
| Coincidencia top-5 | 100% | 84,7% | 88,3% |
| Coincidencia top-10 | 100% | 85,2% | 88,7% |

No se han publicado en la información proporcionada resultados de benchmarks de calidad de traducción (BLEU, COMET, MMLU, HumanEval u otros); las métricas anteriores miden fidelidad distribucional respecto al original, no calidad absoluta de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20,2 GB para el archivo completo en GPU con todas las capas descargadas (`-ngl 99`); con offload parcial a CPU, el requisito de VRAM baja a costa de latencia.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para throughput alto; RTX 3090/4090 (24 GB) para uso individual.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con 24 GB o más; no cabe en GPUs de 16 GB sin offload parcial.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con build que soporte la arquitectura `plamo3`; también vía Ollama o interfaces compatibles con GGUF, siempre que la versión incluya soporte `plamo3`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| **QB-Mix (esta ficha)** | 31,8 B | No disponible | GGUF, 20,17 GB | PLaMo Community | KLD 0,148, top-1 89,9% |
| Q4_K_M oficial de PLaMo 3 Translate 31B | 31,8 B | No disponible | GGUF, 19,53 GB | PLaMo Community | KLD 0,302, top-1 86,3% |
| PLaMo 3 Translate 31B original (BF16) | 31,8 B | No disponible | Safetensors, 63,52 GB | PLaMo Community | Referencia de fidelidad |
| Otros modelos de traducción ja/en/ko/ru de ~30 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

La comparación directa solo es posible frente a las variantes del mismo modelo base; no se han identificado en la información proporcionada alternativas de otros desarrolladores con parámetros, contexto y licencia comparables.

## Limitaciones y advertencias

- Es una cuantización no oficial: no está afiliada ni respaldada por Preferred Networks, y el autor no ofrece garantías sobre el archivo.
- La licencia PLaMo Community exige registro o acuerdo separado con Preferred Networks para uso comercial, con condiciones que dependen de los ingresos; no es una licencia permisiva tipo Apache o MIT.
- La calibración de la imatrix y la evaluación se hicieron sobre mensajería coreano-rusa; las ganancias frente al Q4_K_M oficial pueden reducirse en textos de dominio muy distinto (jurídico, técnico, literario).
- Riesgo de alucinación y de errores de traducción inherente al modelo base, no caracterizado en la información proporcionada; no se documentan tasas de error por par de idiomas.
- Solo cubre ja, en, ko y ru; no se garantiza calidad en otros idiomas ni en código o matemáticas.
- La longitud de contexto real no está confirmada en la ficha; el ejemplo de uso fija 8192 tokens, pero no se documenta el máximo del modelo base.
- Requiere un build de llama.cpp con soporte `plamo3`; versiones sin ese soporte fallarán al cargar el archivo.
- No se documentan sesgos específicos del modelo ni evaluaciones de seguridad; al ser un derivado del base, hereda los sesgos de este, no cuantificados aquí.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/BaireDon/plamo-3-translate-31b-QB-Mix-GGUF
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-31b
- GGUF oficial Q4_K_M: https://huggingface.co/pfnet/plamo-3-translate-31b-GGUF
- Licencia PLaMo Community (ingles): https://plamo.preferredai.jp/info/plamo-community-license-en
- Licencia PLaMo Community (japones): https://plamo.preferredai.jp/info/plamo-community-license-ja
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
