# ITLL/Falcon3-10B-Instruct

## Resumen

Falcon3-10B-Instruct es un modelo de lenguaje causal decoder-only de 10.305 millones de parametros (10,3B) desarrollado por el Technology Innovation Institute (TII) de Abu Dabi. Se trata de la variante ajustada por instrucciones de la familia Falcon3, publicada en diciembre de 2024 y disponible en el Hub bajo el identificador `tiiuae/Falcon3-10B-Instruct`. El repositorio aqui referenciado, `ITLL/Falcon3-10B-Instruct`, es una copia espejo del modelo original sin descargas ni interacciones registradas en el momento de redactar esta ficha.

El modelo parte de Falcon3-10B-Base, obtenido mediante depth up-scaling a partir de Falcon3-7B-Base y entrenado con 2 billones de tokens (web, codigo, STEM, datos de alta calidad y multilingues) sobre 1.024 GPU H100. Posteriormente se ajusto con 1,2 millones de muestras de STEM, conversacion, codigo, seguridad y llamadas a funciones. Soporta cuatro idiomas (ingles, frances, espanol y portugues) y una ventana de contexto de 32.000 tokens.

Su relevancia practica radica en que ofrece un equilibrio poco habitual entre tamano (10B, desplegable en una sola GPU de 80 GB o en configuraciones cuantizadas de consumo), contexto largo (32K) y soporte nativo de function calling, lo que lo hace candidato para pipelines de agentes y atencion al cliente en produccion. La licencia Falcon-LLM 2.0 impone condiciones especificas para uso comercial que conviene revisar antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (12 cabezas de query, 4 de key-value), head dim 256, SwiGLU y RMSNorm |
| Parametros totales | 10.305.653.760 (10,3B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | no disponible en la model card; el formato safetensors admite conversion a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | Ingles, frances, espanol, portugues |
| Licencia | Falcon-LLM License 2.0 (TII) |
| Formato de pesos | safetensors (transformers) |

Otros datos tecnicos: 40 bloques decoder, valor RoPE de 1.000.042 para soporte de contexto largo, vocabulario de 131.072 tokens.

## Arquitectura y entrenamiento

Falcon3-10B-Instruct emplea una arquitectura transformer causal decoder-only clasica con 40 bloques, atencion de consultas agrupadas (GQA) con 12 cabezas de query y 4 de key-value, y una dimension de cabeza ampliada a 256. Incorpora SwiGLU en las capas feed-forward y RMSNorm, y utiliza un valor RoPE elevado (1.000.042) para extender la coherencia en contextos largos hasta 32K tokens. El vocabulario es de 131.072 entradas.

El preentrenamiento se realizo mediante depth up-scaling desde Falcon3-7B-Base, anadiendo profundidad y entrenando con 2 billones de tokens que combinan datos web, codigo, STEM, material de alta calidad y contenido multilingue, usando 1.024 chips H100. El ajuste por instrucciones posterior empleo 1,2 millones de muestras de STEM, conversacional, codigo, seguridad y function calling. La model card no detalla si se aplicaron tecnicas de RLHF o DPO especificas, ni la composicion exacta del dataset de postentrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`) y rol de sistema configurable.
- Razonamiento y comprension del lenguaje: evaluado en BBH, MuSR y MMLU-PRO.
- Razonamiento matematico: evaluado en MATH Lvl 5.
- Generacion de codigo: entrenado explicitamente con datos de codigo en preentrenamiento y postentrenamiento.
- Seguimiento de instrucciones: evaluado en IFEval con 78,17 de strict accuracy.
- Soporte de function calling / tool calling: incluido en el dataset de postentrenamiento (1,2 millones de muestras con datos de function call).
- Capacidades multilingues en cuatro idiomas: ingles, frances, espanol y portugues.
- Contexto largo de hasta 32K tokens para documentos extensos y conversaciones prolongadas.
- No se menciona soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: con 32K tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentacion de soporte inyectada, en espanol o portugues ademas de ingles y frances.
- Generacion de codigo en produccion: el modelo se entreno con datos de codigo y function calling, por lo que puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests invocando herramientas externas mediante tool calling.
- Agentes multi-paso: el soporte de function calling permite construir agentes que encadenen llamadas a APIs (busqueda, calculo, bases de datos) con el modelo como planificador.
- Analisis de documentos largos: contratos, informes o articulos de hasta 32K tokens pueden procesarse en una sola pasada para resumen, extraccion de entidades o preguntas y respuestas sobre el contenido.
- Asistencia educativa en STEM: con datos de matematicas y ciencia en el postentrenamiento, es adecuado para tutoria paso a paso en asignaturas tecnicas, aunque con verificacion humana en calculos criticos.
- Traduccion y localizacion EN/FR/ES/PT: el soporte nativo de los cuatro idiomas permite usarlo en flujos de traduccion interna o generacion de contenido regionalizado sin modelos auxiliares.
- Prototipado rapido en entornos con una sola GPU: al ser un denso de 10B, cabe en una A100 80GB en BF16 y en GPUs de consumo con cuantizacion, lo que facilita iteracion en equipos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (Open LLM Leaderboard, no verificados de forma independiente):

| Benchmark | Configuracion | Metrica | Valor |
|---|---|---|---|
| IFEval | 0-shot | strict accuracy | 78,17 |
| BBH | 3-shot | acc_norm | 44,82 |
| MATH Lvl 5 | 4-shot | exact match | 25,91 |
| GPQA | 0-shot | acc_norm | 10,51 |
| MuSR | 0-shot | acc_norm | 13,61 |
| MMLU-PRO | 5-shot | accuracy | 38,10 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 20,6 GB de pesos, mas overhead de activaciones y cache KV; en la practica unos 24-28 GB para contexto moderado.
- VRAM en cuantizacion de 8 bits: en torno a 11-12 GB; en 4 bits: en torno a 6-7 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16 con contexto largo; L40S o RTX 6000 Ada para despliegues de una sola tarjeta.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto limitado o en cuantizacion 8/4 bits; en RTX 3090/4080 con cuantizacion 4 bits.
- Opciones de despliegue: transformers (referencia en la model card), vLLM, TGI (el repo incluye el tag `text-generation-inference`), llama.cpp/Ollama previa conversion a GGUF, y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del backend y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Falcon3-10B-Instruct | 10,3B | 32K | Falcon-LLM 2.0 | 4 idiomas, function calling, benchmarks en tabla anterior |
| Falcon3-7B-Instruct | 7B | 32K | Falcon-LLM 2.0 | Version menor de la misma familia; menos capacidad pero menor huella de VRAM |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Mayor contexto; benchmarks no comparados en la informacion disponible |
| Mistral 7B Instruct | 7,3B | 32K | Apache 2.0 | Licencia permisiva; sin datos comparativos en la informacion disponible |

No se dispone de comparaciones de rendimiento directas entre estos modelos en la informacion proporcionada; la tabla recoge solo caracteristicas estructurales.

## Limitaciones y advertencias

- Los benchmarks de la model card estan declarados por el autor y marcados como no verificados; deben tomarse como orientativos.
- Riesgo de alucinacion inherente a los modelos de 10B: en tareas de razonamiento complejo (GPQA 10,51; MuSR 13,61) el rendimiento es bajo y no es recomendable para dominios de alta precision sin verificacion.
- Cobertura linguistica limitada a cuatro idiomas; el rendimiento fuera de EN/FR/ES/PT no esta documentado.
- La licencia Falcon-LLM 2.0 no es de codigo abierto permisivo: impone condiciones de uso comercial, atribucion y posibles restricciones adicionales que deben revisarse en los terminos de TII antes de desplegar en produccion.
- El repositorio `ITLL/Falcon3-10B-Instruct` es una copia espejo sin traccion en el Hub; para produccion conviene referenciar el original `tiiuae/Falcon3-10B-Instruct`.
- No se documenta en la informacion disponible el modo thinking, soporte de vision ni tecnicas de decodificacion especulativa.
- El contexto de 32K, aunque amplio, es inferior al de alternativas como Llama 3.1 (128K); para documentos muy largos puede requerir fragmentacion.
- No hay informacion sobre sesgos especificos ni sobre el proceso de alineacion de seguridad mas alla de la mencion a datos de safety en el postentrenamiento.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ITLL/Falcon3-10B-Instruct
- Modelo original: https://huggingface.co/tiiuae/Falcon3-10B-Instruct
- Modelo base: https://huggingface.co/tiiuae/Falcon3-10B-Base
- Terminos de licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Technology Innovation Institute: https://www.tii.ae
- Open LLM Leaderboard (resultados referenciados): https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
