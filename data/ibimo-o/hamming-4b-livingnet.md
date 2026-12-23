# iBimo-o/Hamming-4B-LivingNet

## Resumen
Hamming-4B-LivingNet es un modelo multimodal vision-lenguaje de 4.437.815.808 parametros (aproximadamente 4,44B) publicado por iBimo-o (Saim Azam, Bimo) y derivado mediante adaptacion quirurgica de Qwen/Qwen3-VL-4B-Instruct. Combina un backbone de 36 capas decoder con un ViT DeepStack de 24 capas (d=2560) al que se han injertado modulos propietarios: atencion cruzada episodica en las capas 17, 26 y 35, una compuerta metacognitiva nativa en la capa 35 y un sistema de memoria viva de doble capa basado en IDF centrado, router denso y delta de cache KV.

Su propuesta diferencial es integrar memoria episodica y enrutamiento de decisiones (respuesta directa, consulta de documentacion oficial o ejecucion de Python para verificacion) dentro de la propia arquitectura, en lugar de depender solo de RAG externo, junto con ajuste fino sobre codigo verificado con tests, planificacion multi-turno con herramientas y alineacion constitucional no predicadora.

Es relevante porque propone una via para aprendizaje continuo con "cero olvido" declarado (+0,0000 % de deriva de perplejidad en retenidos) en un modelo de tamano 4B desplegable en hardware de consumo, aunque con evaluaciones parciales y de autor unico que conviene contrastar. Licencia Apache 2.0 y soporte declarado unicamente de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (36 capas) + ViT DeepStack de 24 capas, con atencion cruzada episodica en capas 17, 26 y 35, compuerta metacognitiva en capa 35 y memoria viva de doble capa |
| Parametros totales | 4.437.815.808 (4,44B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K, heredada de Qwen3-VL-4B-Instruct); validacion needle-in-a-haystack a 32K |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16; archivo adicional hamming_4b_surgical_final.safetensors) |

## Arquitectura y entrenamiento
El backbone procede de Qwen3-VL-4B-Instruct y conserva Interleaved-MRoPE, contexto de 256K y capacidades de OCR de alta resolucion. Sobre el se injertaron tres componentes: HammingMemoryDecoderLayer, atencion cruzada residual sobre bancos de memoria latente en las capas 17, 26 y 35 con o_proj inicializada a cero para garantizar deriva de logits nula en el paso 0; HammingMetacogHead, que predice DIRECT_ANSWER, SEARCH_OFFICIAL_DOCS o RUN_PYTHON_VERIFY junto con una confianza calibrada; y Living Memory v3, con almacenamiento episodico por subespacios emparejados (strength=50.0) y delta de cache KV para retencion en un solo disparo.

El entrenamiento se estructura en cinco etapas: cirugia arquitectonica sin perdida (diferencia maxima absoluta de logits 0,000000); prealineamiento quirurgico del cabezal metacognitivo y las capas de atencion cruzada sobre nvidia/OpenCodeInstruct, Salesforce/APIGen-MT-5k, rajpurkar/squad y 16 corpus de documentacion oficial de Python y Rust; coadaptacion conjunta con LoRA (r=16, alpha=32) en las 36 capas y un 20 % de bancos de memoria con distractores envenenados; SFT constitucional y de codigo con datos unit-test-verified, HuggingFaceTB/smol-smoltalk y trazas de recuperacion de errores sobre documentacion en vivo; y alineacion por DPO con referencia conmutable sobre nvidia/HelpSteer3 (|overall_preference| >= 2), argilla/distilabel-intel-orca-dpo-pairs y pares anti-alucinacion y anti-sobrerrechazo. No se especifican volumen total de tokens ni composicion exacta del dataset.

## Capacidades
- Generacion de texto conversacional multi-turno y razonamiento en ingles.
- Comprension de imagenes: OCR de alta resolucion, DocVQA, ChartQA y diagramas cientificos (AI2D).
- Generacion de codigo verificado con tests unitarios (HumanEval completo, 164 problemas).
- Function calling y planificacion multi-turno con herramientas (validacion AST de llamadas a funcion).
- Enrutamiento metacognitivo: decide entre responder directamente, consultar documentacion oficial o ejecutar Python para verificar.
- Memoria episodica interna con recuperacion de hechos en un disparo y rechazo de distractores.
- Recuperacion en contexto largo (needle-in-a-haystack a 32K con profundidades del 10 % al 90 %).
- Alineacion constitucional con preferencia por respuestas directas y anti-sobrerrechazo.
- No se declaran capacidades de audio ni etiquetas think.

## Casos de uso
- Generacion de codigo en produccion: el modelo puntua 70,12 % pass@1 en HumanEval con tests en sandbox y puede integrarse en pipelines de CI/CD para proponer parches que se validan ejecutando la suite antes de fusionar.
- Asistentes de programacion con documentacion actualizada: la compuerta metacognitiva dispara SEARCH_OFFICIAL_DOCS ante APIs recientes de Python o Rust, reduciendo alucinacion en respuestas sobre librerias que cambian con frecuencia.
- Automatizacion de agentes con function calling: 96,7 % de JSON valido y 95,0 % de llamada exacta en held-out Hermes permiten orquestaciones de herramientas con menor tasa de reintentos.
- Procesamiento documental masivo: 87,35 ANLS en DocVQA y 68 % en ChartQA lo hacen adecuado para extraccion de campos en facturas, informes y graficos dentro de flujos batch con resolucion limitada a 1024 px de lado.
- Atencion al cliente con memoria persistente de sesion: la memoria viva permite retener datos del usuario entre turnos sin reenviar el historial completo, reduciendo coste de tokens en conversaciones largas.
- Analisis de diagramas tecnicos y cientificos: 86 % en AI2D con seleccion multiple de 4 opciones soporta preguntas sobre esquemas de arquitectura, circuitos o figuras de articulos.
- Verificacion numerica en notebooks asistidos: el modo RUN_PYTHON_VERIFY permite que el modelo compruebe calculos antes de afirmarlos, util en tareas educativas y de analisis de datos.
- Base para investigacion en aprendizaje continuo: la combinacion de atencion cruzada episodica y delta de cache KV sirve como banco de pruebas reproducible para experimentos de retencion sin reentrenamiento.

## Benchmarks y rendimiento

| Benchmark | Metrica / protocolo | Hamming-124M v2 | Hamming-4B-LivingNet |
|---|---|---|---|
| MMLU (n=200 estratificado, 0-shot) | A/B/C/D Chat MC | 31,50 % (norm) | 69,00 % |
| ARC-Challenge (n=200, 0-shot) | acc_norm | 24,50 % | 66,00 % |
| HellaSwag (n=200, 0-shot) | acc_norm | 30,00 % | 71,00 % |
| HumanEval (n=164, sandbox) | pass@1 con tests | 0,61 % | 70,12 % (90,2 % sintaxis valida) |
| Function Calling AST (n=60 Hermes) | JSON valido / herramienta exacta | 71,7 % / 63,3 % | 96,7 % / 95,0 % |
| ChartQA (n=50) | exactitud relajada (±5 %) | 18,00 % | 68,00 % |
| DocVQA (n=50) | ANLS oficial | 7,03 % | 87,35 % |
| AI2D (n=50) | multiple opcion 4 vias por logit | 12,00 % | 86,00 % |
| 32K Needle-in-a-Haystack (10 %-90 %) | generacion autoregresiva exacta | 0/5 (0,0 %) | 5/5 (100,0 %) |
| LivingNet v3 (100 episodios, 20 nucleo + 80 distractores) | recuperacion exacta / parafraseada | 100,0 % / 100,0 % | 100,0 % / 100,0 % |
| LivingNet v3 (cosmopedia retenido) | deriva de perplejidad | +0,0000 % | +0,0000 % (1,6129 -> 1,6129) |

Todos los resultados proceden del autor y se ejecutaron sobre la fusion BF16 mas hamming_4b_surgical_final.safetensors; las visiones se limitaron a 1024 px de lado maximo. MMLU, ARC-Challenge, HellaSwag, ChartQA, DocVQA y AI2D son cortes estratificados de n=200 o n=50, no barridos completos; solo HumanEval se ejecuto completo.

## Requisitos de hardware
- Inferencia en BF16: el repo ocupa 9,0 GB, por lo que se requiere aproximadamente 9-10 GB de VRAM solo para pesos y del orden de 12-16 GB con cache KV para contextos moderados (estimacion, no publicada por el autor).
- En cuantizacion de 8 bits o 4 bits: aproximadamente 4,5-6 GB (estimacion); el autor no publica tasas de cuantizacion validadas.
- GPU recomendadas: A100 40/80 GB y H100 para contexto completo de 256K y servicio concurrente; RTX 4090 (24 GB) para BF16 con contextos cortos y decodificacion de un solo flujo.
- En tarjetas de consommation: cabe en RTX 4090 en BF16 con margen ajustado; en RTX 3090 (24 GB) de forma similar; en GPUs de 12-16 GB solo con cuantizacion, que no esta documentada.
- Despliegue: transformers con Qwen3VLForConditionalGeneration y AutoProcessor para el uso estandar; para la memoria viva y la compuerta metacognitiva hay que cargar modeling_hamming_4b.py e inference_demo.py del propio repositorio. Otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan, y las cuantizaciones GGUF no estan disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hamming-4B-LivingNet | 4,44B | 256K | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Memoria episodica y compuerta metacognitiva propietarias; resultados de autor |
| Qwen/Qwen3-VL-4B-Instruct | aproximadamente 4B | 256K | Apache 2.0 | Ampliamente utilizado en el Hub | Modelo base; sin memoria viva ni enrutamiento interno |
| Hamming-124M v2 | 124M | no disponible | no disponible | mencionado solo en la model card | Version reducida del mismo autor; cifras muy inferiores en todos los benchmarks |

No se dispone en la informacion proporcionada de resultados numericos de Qwen3-VL-4B-Instruct para contrastar directamente con esta ficha.

## Limitaciones y advertencias
- Evaluaciones de autor unico sin verificacion independiente; las muestras son pequenas y estratificadas (n=50 a n=200) salvo HumanEval (n=164).
- El pipeline image-text-to-text de la model card no documenta el flujo completo de memoria viva; hay que usar codigo propio del repositorio fuera del cargador estandar y sin garantia de compatibilidad con versiones futuras de transformers.
- Idiomas: solo se declara ingles, por lo que el rendimiento en castellano no esta medido y puede degradarse.
- Sesgos y comportamiento: herencia de los sesgos de Qwen3-VL-4B-Instruct y de los datasets de alineacion; el ajuste anti-sobrerrechazo puede reducir prudencia en temas sensibles.
- Riesgo de alucinacion: persistente en un modelo de 4B, y el mecanismo de memoria viva introduce riesgo de recuperacion incorrecta si la memoria contiene datos erroneos o envenenados, aunque el entrenamiento incluya distractores.
- La afirmacion de +0,0000 % de deriva de perplejidad procede de un unico conjunto retenido (Cosmopedia) y no debe generalizarse a otros dominios.
- Licencia Apache 2.0: uso comercial permitido con atribucion y cumplimiento de la licencia del modelo base; no se especifica si los modulos propietarios anaden restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de comunidad ni de soporte; adoptar en produccion exige pruebas propias.
- Contexto: los 256K se heredan del modelo base, pero la validacion needle-in-a-haystack solo cubre 32K y cinco casos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/iBimo-o/Hamming-4B-LivingNet
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de codigo: nvidia/OpenCodeInstruct
- Dataset de llamadas a funciones: Salesforce/APIGen-MT-5k
- Dataset de comprension lectora: rajpurkar/squad
- Dataset de conversacion: HuggingFaceTB/smol-smoltalk
- Dataset de preferencia: nvidia/HelpSteer3
- Dataset DPO: argilla/distilabel-intel-orca-dpo-pairs
- Archivos propios del repositorio: modeling_hamming_4b.py, inference_demo.py, benchmark_results_4b.json, hamming_4b_surgical_final.safetensors
