# biohub/ESMC-6B

## Resumen

ESMC-6B es un modelo de lenguaje de proteinas (protein language model) desarrollado por Biohub (Chan Zuckerberg Initiative). Se trata de un transformer encoder de 6.352 millones de parametros, 80 capas y 2,37e23 FLOPs de entrenamiento, entrenado sobre miles de millones de secuencias proteicas procedentes de UniRef, MGnify y el Joint Genome Institute. Su objetivo es aprender las "reglas" de la biologia de proteinas para generar representaciones (embeddings) utiles en ingenieria de proteinas terapeuticas, prediccion de efectos de variantes y analisis funcional.

El modelo se distribuye como un masked language model (fill-mask) especializado en secuencias de aminoacidos, no como un modelo generativo de texto general. Es la pieza central del ecosistema ESM de Biohub: sobre ESMC-6B congelado se entrena ESMFold2.1 para prediccion de estructura proteica, y existe un autoencoder disperso (SAE) asociado para interpretabilidad de caracteristicas. Biohub libera ademas variantes mas pequenas (300M y 600M) para inferencia local y fine-tuning.

La relevancia actual radica en que ESMC-6B es uno de los mayores modelos de proteinas publicamente disponibles, con licencia MIT, y sirve como base (frozen backbone) para tareas downstream de estructura y diseno. Su contexto de entrenamiento alcanza 2048 tokens (residuos), suficiente para la mayoria de proteinas de interes terapeutico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Pre-LN, rotary embeddings, SwiGLU, sin biases en lineales ni layer norms) |
| Parametros totales | 6.352.005.184 (6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (residuos) en la fase final de entrenamiento; 512 en la fase inicial |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (etiqueta de la model card); en la practica opera sobre secuencias de aminoacidos, no sobre lenguaje natural |
| Licencia | MIT (con aviso adicional en THIRD_PARTY_NOTICE.md, etiqueta license: other) |
| Formato de pesos | safetensors |
| Capas | 80 |
| FLOPs de entrenamiento | 2,37e23 |
| Tamano del repo | 50,8 GB |

## Arquitectura y entrenamiento

ESMC-6B es un transformer encoder con Pre-LN, rotary embeddings y activaciones SwiGLU, sin biases en capas lineales ni en layer normalization. El modelo se entreno en dos etapas: los primeros 1.000.000 de pasos con contexto de 512 y un 64% de datos metagenomicos; los ultimos 500.000 pasos con contexto ampliado a 2048 y reduccion del metagenoma al 37,5%. Los datos provienen de UniRef, MGnify y JGI, agrupados al 70% de identidad de secuencia, con 83M, 372M y 2B clusters respectivamente.

La innovacion principal es el escalado a 6B parametros sobre datos proteicos masivos, lo que permite usar el modelo como backbone congelado para ESMFold2.1 (prediccion de estructura) y como sustrato para un autoencoder disperso (SAE) que produce descripciones de caracteristicas interpretables por agentes. No se documenta en la informacion disponible el uso de RLHF o DPO; el paradigma es masked language modeling con transfer learning.

## Capacidades

- Generacion de embeddings de proteinas (representaciones por residuo y por secuencia).
- Masked language modeling sobre secuencias de aminoacidos (prediccion de residuos enmascarados).
- Extraccion de hidden states de las 80 capas mediante `output_hidden_states=True`.
- Base congelada para prediccion de estructura via ESMFold2.1.
- Soporte de variant effect prediction (etiqueta de la model card).
- Ingenieria de proteinas y diseno terapeutico (etiqueta de la model card).
- Interpretabilidad mediante SAE (`ESMC-6B-sae-layer60-k64-codebook16384`).
- No soporta tool calling, function calling, agentes conversacionales ni vision/audio.
- Capacidades multilingues de lenguaje natural: no aplica; opera sobre el alfabeto de aminoacidos.

## Casos de uso

- Prediccion de estructura proteica: usar ESMC-6B como backbone congelado junto a ESMFold2.1 para obtener estructuras 3D de proteinas con alta precision y velocidad, adecuado por el entrenamiento conjunto documentado.
- Prediccion de efectos de variantes: generar embeddings de secuencias wild-type y mutantes y comparar representaciones para priorizar variantes en estudios geneticos, aprovechando la capacidad de masked language modeling.
- Ingenieria de proteinas terapeuticas: fine-tuning o probing sobre las representaciones de ESMC-6B para optimizar estabilidad, afinidad o expresabilidad de candidatos terapeuticos.
- Anotacion funcional de metagenomas: procesar secuencias de MGnify o JGI para obtener embeddings y agrupar proteinas por funcion, dado el entrenamiento sobre 2B clusters de JGI.
- Interpretabilidad de caracteristicas: usar el SAE asociado en la capa 60 para obtener descripciones legibles por humanos de las representaciones internas y auditar sesgos o artefactos.
- Busqueda y clustering de proteinas a escala: emplear los embeddings como espacio latente para deduplicacion, agrupamiento o recuperacion de homologos remotos.
- Destilacion a variantes pequenas: usar ESMC-6B como profesor para entrenar o validar las variantes 300M/600M en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados del paper de ESMC y ESMFold2 (bioRxiv) sin incluirlos en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 25-26 GB solo para pesos; en bf16, aproximadamente 13 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia comoda en bf16 con secuencias de 2048; A10G o L4 para secuencias cortas.
- Cabe en GPU consumer: si, en bf16 en RTX 4090 (24 GB) para secuencias moderadas; en fp32 no cabe en consumer.
- Opciones de despliegue: `transformers` con `device_map="auto"`, `esm` de PyPI, `transformer_engine` y `xformers` como librerias opcionales recomendadas; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ESMC-6B | 6B | 2048 | MIT | Hugging Face |
| ESMC-600M | 600M | no disponible | MIT | Hugging Face |
| ESMC-300M | 300M | no disponible | MIT | Hugging Face |
| ESMFold2.1 | no disponible | no disponible | no disponible | Hugging Face (backbone ESMC-6B) |

No se dispone en la informacion proporcionada de datos de benchmarks ni de modelos competidores externos (por ejemplo, ESM-2) para una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo especializado en proteinas: no es un LLM de texto general y no debe usarse para tareas de lenguaje natural.
- Riesgo de alucinacion en el sentido de predicciones de residuos o variantes no validadas experimentalmente; requiere validacion wet-lab.
- Sesgos derivados del dataset (UniRef, MGnify, JGI): posible infrarrepresentacion de familias proteicas raras o de organismos poco secuenciados.
- Contexto maximo de 2048 residuos: proteinas mas largas requieren truncado o segmentacion.
- Licencia MIT pero con aviso adicional en THIRD_PARTY_NOTICE.md; revisar antes de uso comercial.
- Requiere GPU y entorno PyTorch con soporte CUDA; no hay versiones cuantizadas oficiales documentadas.
- El modelo devuelve solo la ultima capa por defecto; para todas las capas hay que activar `output_hidden_states=True`, lo que incrementa el uso de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biohub/ESMC-6B
- Variante 600M: https://huggingface.co/biohub/ESMC-600M
- Variante 300M: https://huggingface.co/biohub/ESMC-300M
- ESMFold2.1: https://huggingface.co/biohub/ESMFold2.1
- SAE de ESMC-6B: https://huggingface.co/biohub/ESMC-6B-sae-layer60-k64-codebook16384
- Overview de SAEs: https://huggingface.co/biohub/ESMC-SAE-Overview
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Repositorio ESM en GitHub: https://github.com/Biohub/esm
- Aviso de terceros: https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Biohub Platform: https://biohub.ai/
