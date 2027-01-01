# mradermacher/lexi-1.6B-GGUF

## Resumen

Lexi 1.6B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo base Reallexi-llc/lexi-1.6B, publicada por mradermacher. El modelo original es un transformer de 1.637.309.952 parametros (aproximadamente 1,64 mil millones) orientado a conversacion y generado en ingles, con licencia no disponible en los metadatos.

La relevancia de esta publicacion reside en que ofrece 12 variantes de cuantizacion desde Q2_K (0,8 GB) hasta f16 (3,4 GB), lo que permite ejecutar el modelo en GPU de consumo, CPU y dispositivos con poca memoria mediante llama.cpp y Ollama. Al tratarse de una cuantizacion estatica del modelo base, no altera la arquitectura ni el entrenamiento, solo reduce la precision de los pesos.

No se dispone de informacion publica en la model card sobre arquitectura interna, longitud de contexto, datos de entrenamiento o resultados de benchmarks; las secciones siguientes marcan explicitamente esos datos como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida del pipeline transformers y del formato GGUF; detalles internos no disponibles) |
| Parametros totales | 1.637.309.952 (aproximadamente 1,64B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base Reallexi-llc/lexi-1.6B es un transformer de aproximadamente 1,64 mil millones de parametros segun los metadatos del Hub. La model card de la cuantizacion no documenta el numero de capas, dimensiones ocultas, atencion (MHA/GQA/MQA), funcion de activacion ni mecanismos especiales. Tampoco se indica si el modelo base emplea tecnicas como decodificacion especulativa o atencion lineal.

No hay informacion publica sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La unica informacion disponible sobre el proceso es la relativa a la cuantizacion: se han generado cuantizaciones estaticas con `quantize_version: 2` y `output_tensor_quantised: 1`, partiendo de la conversion desde el formato Hugging Face (`convert_type: hf`). Existe ademas un repositorio independiente de cuantizaciones con imatrix (weighted) en mradermacher/lexi-1.6B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational` en los metadatos).
- Compatibilidad con endpoints y API estilo OpenAI (`endpoints_compatible`).
- Ejecucion local via llama.cpp, Ollama o cualquier runtime compatible con GGUF.
- No hay informacion disponible sobre razonamiento avanzado, generacion de codigo, matematicas, vision, audio, tool calling ni uso de agentes.
- No hay informacion disponible sobre capacidades multilingues distintas del ingles.
- No hay informacion disponible sobre modos de razonamiento explicito ni etiquetas think.

## Casos de uso

- Chatbot local en ingles para prototipos: el modelo puede desplegarse en un portatil o estacion de trabajo con GPU de consumo usando Q4_K_M (1,1 GB), adecuado para pruebas de concepto de asistentes conversacionales sin dependencia de la nube.
- Servicio conversacional en CPU: con Q2_K o Q3_K_S (0,8-0,9 GB) puede ejecutarse en servidores sin GPU, util para entornos de desarrollo, demos internas o validacion de flujos de conversacion.
- Evaluacion comparativa de cuantizaciones: al ofrecer 12 variantes desde 2 a 16 bits, el repositorio permite medir la degradacion de calidad y latencia entre cuantizaciones para elegir el compromiso optimo en produccion.
- Integracion en aplicaciones de escritorio offline: el tamano reducido (1,1 GB en Q4_K_M) permite empaquetar el modelo junto a una aplicacion nativa en ingles para asistencia local sin conexion.
- Filtrado y clasificacion ligera en pipelines: un modelo conversacional de 1,6B puede usarse para reescritura, resumen corto o clasificacion de mensajes en ingles con baja latencia en GPU de gama media.
- Investigacion sobre cuantizacion de modelos pequenos: el repositorio sirve como material reproducible para estudiar el efecto de Q2_K a Q8_0 en un modelo de 1,6B con paridad de parametros.
- Backend compatible con API OpenAI en tests de integracion: al marcarse como `endpoints_compatible`, puede sustituir a un endpoint remoto en pruebas automatizadas de conectividad y formato de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q2_K aproximadamente 0,8 GB; Q4_K_M aproximadamente 1,1 GB; Q8_0 aproximadamente 1,8 GB; f16 aproximadamente 3,4 GB de pesos, mas overhead de contexto KV (no cuantificado en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores permiten Q8_0 o f16 con margen amplio para contexto. En A100 y H100 el modelo es muy pequeno y quedaria limitado por overhead, no por capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas para Q4_K_M y hasta 8 GB para f16.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando GGUF), servidores compatibles con API OpenAI habilitados por `endpoints_compatible`, y potencialmente TGI/vLLM si se convierte desde el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos suficientes en la informacion disponible para comparar Lexi 1.6B con alternativas concretas en parametros, contexto, benchmarks o licencia. Como referencia estructural, los modelos de la misma categoria (1-2B, ingles, GGUF) suelen incluir variantes como Llama, Qwen o Gemma en ese rango, pero no se dispone de sus cifras ni de las de Lexi 1.6B para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lexi 1.6B (base) | 1,64B | No disponible | No disponible | Hugging Face |
| Alternativas 1-2B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el modelo permite uso comercial; debe verificarse en el repositorio del modelo base Reallexi-llc/lexi-1.6B antes de desplegarlo en produccion.
- Solo ingles: los metadatos y la model card indican `language: en`; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion ni la fidelidad factual.
- Cuantizaciones Q2_K y Q3_K_S: el propio autor advierte que Q3_K_M tiene "lower quality" y que Q2_K es la variante mas agresiva; para produccion se recomienda Q4_K_M o superior.
- f16 marcado como "overkill" por el autor: no aporta beneficio practico frente a Q8_0 en un modelo de este tamano.
- Contexto no documentado: sin longitud de contexto conocida, no es seguro asumir ventanas largas para conversaciones multi-turno extensas.
- Sin datos de entrenamiento ni alineacion: no se puede evaluar si el modelo ha recibido RLHF/DPO, lo que afecta a la previsibilidad de su comportamiento conversacional.
- Dependencia del modelo base: cualquier limitacion del modelo Reallexi-llc/lexi-1.6B se hereda en estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/lexi-1.6B-GGUF
- Modelo base: https://huggingface.co/Reallexi-llc/lexi-1.6B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/lexi-1.6B-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#lexi-1.6B-GGUF
- Guia de uso de GGUF referenciada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor: https://www.nethype.de/
