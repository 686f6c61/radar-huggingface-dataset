# inclusionAI/UniMerge-Qwen3.5-2B-General-10in1

## Resumen

UniMerge-Qwen3.5-2B-General-10in1 es un modelo multimodal de 2.274.069.824 parametros desarrollado por inclusionAI, resultado de fusionar mediante la tecnica CADS-Flow diez especialistas open source (cinco LLM y cinco MLLM) todos ellos afinados a partir del mismo checkpoint base, Qwen/Qwen3.5-2B. El modelo resultante se distribuye en bfloat16 y funciona por tanto con arquitectura, tokenizador y contexto del Qwen3.5-2B original, aceptando entrada de tipo image-text-to-text a traves de la libreria transformers.

El objetivo practico es consolidar en un unico modelo pequeno capacidades que normalmente estarian repartidas entre checkpoints separados: razonamiento matematico (GSM8K, MATH-500), generacion de codigo (HumanEval+, LiveCodeBench), SQL, OCR multilingue, parsing de documentos y grounding de interfaces graficas. Frente al checkpoint base, el autor reporta mejoras declaradas de hasta +59,06 puntos en GSM8K (20,70 -> 79,76), +53,80 en MATH-500 (12,00 -> 65,80) y +36,35 en MMLU (33,47 -> 69,82).

Su relevancia actual reside en que demuestra que una fusion por CADS-Flow sin reentrenamiento ni sobrecoste de inferencia puede elevar de forma sustancial un modelo de 2B, con licencia Apache 2.0 y pesos safetensors compatibles con transformers, lo que lo hace desplegable en GPU de consumo. El repositorio ocupa 4,6 GB y los idiomas declarados en la model card son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo fusionado sobre el checkpoint Qwen/Qwen3.5-2B; la model card no detalla si es transformer denso, MoE o hibrido) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona evaluaciones en regimen 16K thinking en MATH-500, GPQA-Diamond y LiveCodeBench) |
| Tipos de cuantizacion | No se distribuyen cuantizaciones oficiales en el repositorio; los pesos se publican en bfloat16 y pueden cuantizarse con herramientas estandar de transformers/vLLM (tipos concretos no disponibles) |
| Idiomas soportados | Ingles (en) y chino (zh) declarados en la model card; se reportan ademas resultados en benchmarks de OCR en tailandes y turco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: se obtiene por fusion de pesos de diez especialistas independientes, cinco de texto y cinco multimodales, todos derivados de Qwen/Qwen3.5-2B. Los especialistas LLM son empero-ai/Qwen3.8-2B-Distill (matematicas y razonamiento), allenai/tmax-2b (codigo), AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B (SQL y codigo), occ-ai/Qwen3.5-2B-Unloop (razonamiento general) y trl-lab/qwen3.5-2b-grpo-sqale (codigo e instrucciones). Los especialistas MLLM son tencent/WePocketModel1.0-2B (GUI grounding y OCR), typhoon-ai/typhoon-ocr2-2b (OCR tailandes y de documentos), AminiTech/Soma-1X-lite (OCR de documentos), infly/Infinity-Parser2-Flash (parsing de documentos) y moganai/MoganOCR-TR (OCR en turco).

La tecnica empleada es CADS-Flow, descrita en el paper arXiv:2612.38977, un metodo de model merging que el autor enuncia como libre de reentrenamiento y de sobrecoste en inferencia. La model card reporta metricas de retencion y absorcion: retencion del 104,91% en el conjunto Common-8 general (60,80 -> 62,22, +1,42) y absorcion global del 93,39% en los benchmarks de especialista (94,76% en LLM general y 90,64% en MLLM general). No se ofrece informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si los especialistas usaron RLHF o DPO; tampoco sobre innovaciones de decodificacion o atencion. El toolkit de fusion esta publicado en GitHub bajo inclusionAI/Uni-merge.

## Capacidades

- Generacion de texto y razonamiento general, con soporte de modo de pensamiento ("thinking mode") segun el regimen de evaluacion a 16K indicado en la model card.
- Razonamiento matematico: resolucion de problemas de competicion y algebra (resultados declarados en GSM8K y MATH-500).
- Generacion de codigo y razonamiento sobre codigo (HumanEval+, LiveCodeBench).
- Generacion de SQL dentro del bloque de codigo y datos.
- Seguimiento de instrucciones en contexto conversacional.
- Vision-lenguaje: entrada de imagen y texto (pipeline image-text-to-text) con compresion visual de escenas (MMMU, MMBench-EN) y deteccion de alucinaciones visuales (HallusionBench).
- OCR y parsing de documentos, incluidos alfabetos no latinos evaluados en tailandes y turco.
- GUI grounding: localizacion de elementos de interfaz a partir de capturas (evaluado en ScreenSpot-Pro).
- Capacidades multilingues limitadas a ingles y chino de forma declarada; el autor publica ademas benchmarks de OCR en tailandes y turco, sin garantia explicita de soporte general en esos idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles de forma explicita en la informacion proporcionada, mas alla de las aptitudes de GUI grounding y razonamiento encadenado.

## Casos de uso

- Atencion al cliente automatizada: al tratarse de un modelo multimodal con conversacion multi-turno (tag "conversational"), puede gestionar dialogos que combinan texto e imagenes, por ejemplo capturas de factura o de error enviadas por el usuario. La ventana de contexto exacta no esta publicada, por lo que conviene validarla antes de disenar flujos de historial largo.
- Extraccion estructurada de documentos: los especialistas fusionados cubren olmOCR-Bench y parsing de documentos, por lo que el modelo puede convertir facturas, formularios y PDF escaneados en texto o campos estructurados, con soporte adicional de OCR tailandes y turco para documentos internacionales.
- Grounding de interfaces para automatizacion de escritorio y RPA: la capacidad heredada de WePocketModel1.0-2B permite localizar botones y campos a partir de capturas de pantalla (ScreenSpot-Pro), util en agentes de navegador o pipelines de pruebas de UI.
- Asistencia a programadores con generacion de SQL: el modelo puede traducir preguntas en lenguaje natural a consultas SQL y explicar el esquema, con un coste de 2,27B parametros que permite ejecucion local en portatiles con GPU.
- Tutoria de matematicas y resolucion de problemas: los saltos reportados en GSM8K (+59,06) y MATH-500 (+53,80) frente al base lo hacen adecuado para asistencia educativa paso a paso en modo thinking, verificando siempre el resultado.
- Modulo de vision-lenguaje en pipelines edge: por su tamano y licencia Apache 2.0 puede desplegarse en servidores modestos para tareas de descripcion de imagenes, VQA y control de calidad visual, sin depender de APIs externas.
- Generacion de codigo en entornos cerrados: con pesos safetensors y licencia permisiva, el modelo puede integrarse en entornos on-premise para autocompletado y revision de codigo en repositorios internos, evitando enviar codigo propietario a terceros.

## Benchmarks y rendimiento

Resultados declarados en la model card, comparados con el checkpoint base Qwen/Qwen3.5-2B.

| Benchmark | Base | UniMerge | Delta vs Base |
|---|---:|---:|---:|
| MMMU | 36,00 | 48,56 | +12,56 |
| BBH | 37,78 | 42,96 | +5,18 |
| MMBench-EN | 82,30 | 85,80 | +3,50 |
| C-Eval | 54,09 | 57,21 | +3,12 |
| HallusionBench | 68,03 | 69,72 | +1,69 |
| ARC-Challenge | 80,46 | 81,57 | +1,11 |
| Common-8 Improved Avg (6 benchmarks) | 59,78 | 64,30 | +4,53 |
| GSM8K | 20,70 | 79,76 | +59,06 |
| MMLU | 33,47 | 69,82 | +36,35 |
| ThaiOCRBench | 28,33 | 49,73 | +21,40 |
| TurkishOCR-Bench | 79,37 | 93,37 | +14,00 |
| olmOCR-Bench | 46,96 | 49,15 | +2,19 |
| MATH-500 | 12,00 | 65,80 | +53,80 |
| GPQA-Diamond | 4,55 | 38,89 | +34,34 |
| LiveCodeBench | 1,71 | 15,43 | +13,72 |
| Specialist Improved Avg (8 benchmarks) | 28,39 | 57,74 | +29,36 |

Notas de retencion y absorcion declaradas: retencion Common-8 del 104,91% (60,80 -> 62,22, +1,42); absorcion de LLM general del 94,76%; absorcion de MLLM general del 90,64%; absorcion global de especialistas del 93,39%. Las tablas de especialistas citan tambien HumanEval+ y IFEval como benchmarks de evaluacion de los especialistas de codigo, pero no se publican las puntuaciones concretas en la informacion disponible. No hay evaluaciones con una configuracion de cuantizacion distinta de bfloat16.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 4,5 GB solo para pesos (2.274.069.824 parametros x 2 bytes), mas memoria para el procesador multimodal (torch_dtype=torch.bfloat16, device_map="auto" segun la model card); en la practica se recomienda reservar entre 6 y 8 GB incluyendo cache de atencion y las imagenes de entrada.
- VRAM en cuantizacion de 8 bits: del orden de 2,3 GB de pesos, mas overhead; en 4 bits, del orden de 1,2 GB de pesos. No se publican cuantizaciones oficiales ni mediciones de calidad asociadas.
- GPU recomendadas: A100 y H100 para lotes grandes y despliegue de produccion; RTX 4090 o RTX 3090 para uso interactivo con margen amplio.
- GPU de consumo: el modelo cabe con holgura en tarjetas de 8 GB como RTX 3070/4060 y, en bfloat16 con margen ajustado, en tarjetas de 6-8 GB; en 4 bits podria ejecutarse en GPUs de 4 GB o incluso en CPU, si bien no hay datos oficiales que lo verifiquen.
- Opciones de despliegue: transformers (AutoModelForImageTextToText y AutoProcessor, tal como indica la model card), vLLM y llama.cpp/Ollama mediante conversion a GGUF, TGI. La model card solo documenta el ejemplo con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-2B-General-10in1 | 2,274B | No disponible | GSM8K 79,76; MMLU 69,82; MATH-500 65,80; MMMU 48,56 | Apache 2.0 | Hugging Face, endpoints_compatible |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | GSM8K 20,70; MMLU 33,47; MATH-500 12,00; MMMU 36,00 | No disponible | Hugging Face |
| Variantes de la familia UniMerge | 0,8B / 2B / 4B / 9B | No disponible | No se publican cifras por tamano en la informacion disponible | Apache 2.0 | Hugging Face (coleccion inclusionAI/uni-merge) |
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | 2B | No disponible | No se publican cifras en la informacion disponible | No disponible | Hugging Face |

La comparativa con alternativas externas de la misma categoria (modelos multimodales de ~2B como las familias Gemma, Llama o Phi en sus variantes locales) no se incluye porque no hay datos de dichos modelos en la informacion proporcionada. La comparativa disponible se limita, por tanto, al checkpoint base y a las variantes propias de la serie UniMerge.

## Limitaciones y advertencias

- Sesgos: no se documenta ningun analisis de sesgos; al ser una fusion de diez especialistas, los sesgos individuales de los modelos originales pueden persistir o combinarse de forma no controlada.
- Alucinacion: el autor reporta una mejora de +1,69 en HallusionBench, pero el valor absoluto (69,72) indica que sigue habiendo margen de error en tareas visuales propensas a alucinacion. No hay datos sobre tasa de alucinacion en tareas de texto general.
- Contexto: la longitud de contexto no esta declarada en la informacion proporcionada; las referencias a "16K Thinking" deben interpretarse como regimen de evaluacion, no como garantia de ventana de contexto maxima.
- Idiomas: solo ingles y chino estan declarados como idiomas soportados. Los benchmarks de OCR tailandes y turco no implican capacidad general de texto en esos idiomas, solo en la tarea de reconocimiento documental evaluada.
- Benchmarking: todas las cifras provienen de la model card del autor y no han sido verificadas por terceros. Las medias de "Common-8 Improved Avg" y "Specialist Improved Avg" se calculan sobre subconjuntos de benchmarks (6 y 8 respectivamente), por lo que no deben compararse directamente con agregados de otros modelos.
- Licencia: Apache 2.0 permite uso comercial; conviene revisar igualmente las licencias de los diez especialistas fusionados, que no se detallan en la informacion proporcionada.
- Produccion: no constan cuantizaciones oficiales, herramientas de despliegue probadas distintas de transformers, ni mediciones de latencia o throughput. El hecho de que el modelo no haya sido reentrenado implica que no existe adaptacion especifica a instrucciones nuevas ajenas a los especialistas originales.
- Formato multimodial: los repositorios especialistas de OCR y parsing estan orientados a documentos; no se garantiza un rendimiento equivalente en imagenes naturales genericas ni en video.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-General-10in1
- Pagina del proyecto Uni-merge: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub de Uni-merge: https://github.com/inclusionAI/Uni-merge
- Paper arXiv:2612.38977: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion UniMerge en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Especialistas fusionados: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill, https://huggingface.co/allenai/tmax-2b, https://huggingface.co/AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B, https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop, https://huggingface.co/trl-lab/qwen3.5-2b-grpo-sqale, https://huggingface.co/tencent/WePocketModel1.0-2B, https://huggingface.co/typhoon-ai/typhoon-ocr2-2b, https://huggingface.co/AminiTech/Soma-1X-lite, https://huggingface.co/infly/Infinity-Parser2-Flash, https://huggingface.co/moganai/MoganOCR-TR
- Contacto del autor: mailto:yanhong.sjtu@gmail.com
