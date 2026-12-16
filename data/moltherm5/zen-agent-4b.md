# moltherm5/zen-agent-4b

## Resumen

Zen Agent 4b es un modelo de lenguaje de 4.000 millones de parametros (4.022.468.096 segun los metadatos del Hub) obtenido mediante fine-tuning de Qwen3-4B-Instruct-2507, un modelo denso de la familia Qwen3 desarrollada por Alibaba Cloud. El modelo lo publica el usuario moltherm5 en Hugging Face y la model card atribuye el desarrollo a Hanzo AI y a la Zoo Labs Foundation. Su proposito declarado es ofrecer un modelo compacto con capacidades reforzadas de function calling y tool use, orientado a cargas de trabajo agenticas.

El modelo hereda la arquitectura densa de Qwen3 con una ventana de contexto declarada de 256K tokens y se distribuye bajo licencia Apache 2.0, la misma del modelo base. Segun la model card, el fine-tuning combina entrenamiento de identidad ("Hanzo identity"), datos agenticos y un proceso de abliteration. El repositorio ocupa 22,5 GB e incluye pesos en safetensors y GGUF, lo que permite tanto inferencia con transformers como despliegue en entornos con llama.cpp.

Su relevancia practica radica en el formato: un modelo de 4B con contexto muy largo y soporte de tool calling puede ejecutarse en GPUs de consumo y en servidores modestos, lo que lo hace candidato para agentes locales, automatizacion de flujos y prototipado rapido sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 densa (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (segun la model card) |
| Tipos de cuantizacion | No disponible en detalle; el repo incluye pesos GGUF, lo que implica cuantizaciones compatibles con llama.cpp (los niveles concretos no se especifican) |
| Idiomas soportados | Ingles (tag `en` en el Hub y en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Libreria | transformers |
| Tamano del repositorio | 22,5 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Instruct-2507: un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. No hay mezcla de expertos ni componentes SSM; toda la capacidad del modelo se activa en cada token generado. La model card declara una ventana de contexto de 256K tokens, coherente con la familia Qwen3, aunque no se detalla la estrategia de extension de contexto empleada en el fine-tuning.

El entrenamiento descrito por el autor parte del checkpoint instruct de Qwen3-4B-Instruct-2507 y aplica tres componentes: entrenamiento de identidad para alinear el modelo con la marca Hanzo, fine-tuning sobre datos agenticos orientados a function calling y tool use, y abliteration, una tecnica que elimina direcciones de activacion asociadas a rechazos para reducir las negativas del modelo. No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros del fine-tuning. Tampoco se documenta si se aplico decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con `apply_chat_template`.
- Function calling y tool use, segun la model card, con entrenamiento especifico sobre datos agenticos.
- Razonamiento multi-paso y uso en flujos de agentes, derivado del entrenamiento agentico declarado.
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidad de seguir instrucciones heredada de Qwen3-4B-Instruct-2507.
- Comportamiento menos restrictivo en rechazos gracias al proceso de abliteration declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Agentes locales de automatizacion: el modelo puede orquestar llamadas a herramientas (APIs, bases de datos, scripts) en un entorno de escritorio o servidor pequeno gracias a sus 4B de parametros y al soporte de function calling, sin necesidad de GPU de datacenter.
- Atencion al cliente automatizada: con 256K tokens de contexto puede mantener conversaciones multi-turno largas con historial extenso y documentacion de producto inyectada en el prompt.
- Asistentes de codigo integrados en IDE: el modelo cabe en GPUs de consumo y puede generar y revisar codigo con llamadas a herramientas de compilacion o test dentro de un pipeline de CI/CD.
- Procesamiento de documentos extensos: resumen, extraccion de entidades y preguntas y respuestas sobre contratos, informes o expedientes que superen ampliamente el contexto de modelos de 8K o 32K.
- Backend de agentes en produccion con la API de Hanzo: la model card documenta un endpoint compatible con `/v1/chat/completions`, util para prototipar rapidamente sin infraestructura propia.
- Clasificacion y enrutamiento de intenciones en pipelines RAG: el modelo puede decidir que herramienta o fuente consultar antes de responder, aprovechando el entrenamiento en tool use.
- Despliegue en edge o entornos air-gapped: al distribuirse en GGUF y con licencia Apache 2.0, puede ejecutarse con llama.cpp en equipos sin conexion y sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB solo para pesos, mas overhead de KV cache; con contexto de 256K el KV cache puede crecer de forma significativa y requerir decenas de GB adicionales.
- Cuantizacion en 8 bits: alrededor de 4-5 GB de pesos.
- Cuantizacion en 4 bits (GGUF Q4): alrededor de 2,5-3 GB de pesos, viable en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 256K; RTX 4090 (24 GB) para contexto medio-alto en FP16; RTX 3090, RTX 4080 o incluso GPUs de 8-12 GB con cuantizacion 4 bits para contexto moderado.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas (GGUF) y con contextos reducidos.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference` en el Hub), llama.cpp y Ollama mediante los GGUF del repositorio, y la API gestionada de Hanzo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zen Agent 4b | 4B (denso) | 256K | Apache 2.0 | Fine-tuning de Qwen3-4B-Instruct-2507 con datos agenticos y abliteration |
| Qwen3-4B-Instruct-2507 | 4B (denso) | 256K (familia Qwen3) | Apache 2.0 | Modelo base; sin entrenamiento agentico especifico declarado |
| Llama 3.2 3B Instruct | 3B (denso) | 128K | Llama 3.2 Community License | Alternativa de tamano similar con restricciones de licencia para uso comercial a gran escala |
| Phi-3.5-mini | 3,8B (denso) | 128K | MIT | Alternativa compacta con contexto menor |

La comparativa se basa en datos publicos de cada modelo; no hay benchmarks del Zen Agent 4b que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente en ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al de modelos multilingues.
- El proceso de abliteration reduce los rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o inseguro en produccion; requiere filtros adicionales.
- No se publican benchmarks ni evaluaciones independientes; el rendimiento real en function calling y tareas agenticas no esta verificado.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y el autor (moltherm5) no es la organizacion Hanzo; conviene verificar la procedencia y la integridad de los pesos antes de usarlo en produccion.
- La ventana de 256K tokens implica un coste de KV cache elevado; en GPUs de consumo el contexto efectivo sera mucho menor.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3-4B-Instruct-2507 impone sus propios terminos heredados; conviene revisar la licencia del modelo base antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- La model card no documenta la composicion del dataset de fine-tuning, lo que dificulta evaluar sesgos introducidos durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/moltherm5/zen-agent-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Consola de API de Hanzo: https://console.hanzo.ai
