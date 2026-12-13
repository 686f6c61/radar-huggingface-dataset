# Logitpulse/LogitPulse-DrugSafety-2.5B

## Resumen

LogitPulse-DrugSafety-2.5B es un modelo de lenguaje decoder-only de 2.463B parámetros entrenado desde cero (sin modelo base) por Logitpulse (atribuido a Han Muyang) para una tarea muy concreta: recibir el nombre de un fármaco (por ejemplo `ibuprofen` o `Advil`) o una fórmula química (por ejemplo `H2O` o `C6H6`) y devolver un resumen estructurado de usos, advertencias, contraindicaciones, interacciones y datos de peligrosidad GHS. Se distribuye como checkpoint fusionado en el formato R-Build v4.2, con pesos en safetensors que cargan con `transformers` estándar como `LlamaForCausalLM`.

El modelo emplea una arquitectura estilo Llama (RMSNorm, SwiGLU, RoPE) de 30 capas, dimensión oculta 2560, FFN 6912 y 20 cabezas de atención (20 KV heads), con una ventana de contexto de solo 2048 tokens y un tokenizador BPE byte-level de 32.768 tokens. El entrenamiento fue extremadamente corto: 0.540B tokens en 1030 pasos sobre 8x H100, con un presupuesto aproximado de 17 dólares. El propio autor lo describe como prototipo de investigación y advierte que con frecuencia produce hechos incorrectos.

Su relevancia es doble. Por un lado, es un ejemplo de modelo de dominio muy especializado (farmacología y toxicología) construido con recursos mínimos. Por otro, incorpora módulos R-Build v4.2 (panel crítico, memoria de pesos rápidos delta-rule y cabeza de acción CUA) que están inicializados pero no entrenados, por lo que no afectan a la salida de texto. La licencia LogitPulse 1.1 impone restricciones territoriales severas (prohíbe su uso en EE. UU., Centroamérica, Sudamérica y Rusia) y lo limita a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, SwiGLU, RoPE); carga como `LlamaForCausalLM` |
| Parametros totales | 2.463B base entrenados + 167.8M de módulos R-Build (no entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | LogitPulse License 1.1 (`other`), restringida a investigación y con limitaciones territoriales |
| Formato de pesos | safetensors (shards `model-0000N-of-0000M.safetensors` + `model-rbuild.safetensors`) |

Datos adicionales de arquitectura: 30 capas, hidden 2560, FFN 6912, 20 cabezas de atención con 20 KV heads, tokenizador BPE byte-level de 32.768 tokens con dígitos separados. Tamaño del repositorio: 5.6 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama entrenado desde cero, sin destilación ni fine-tuning sobre un base previo. Sobre el checkpoint base se añaden los módulos R-Build v4.2 del repositorio `hanmuyang1-collab/rbuild-engine@v4`: un panel crítico, memoria de pesos rápidos con regla delta y una cabeza de acción CUA, con 167.8M parámetros en 19 tensores almacenados en `model-rbuild.safetensors` bajo el prefijo `rbuild.`. Estos módulos están recién inicializados y sin entrenar: no modifican la salida de texto y `transformers` los reporta como claves inesperadas al cargar, lo cual es esperado. El informe de conversión indica que la compuerta de release pasó (logits del base y del modelo envuelto son bit-idénticos) y que los tensores R-Build recargan exactamente.

El entrenamiento se ejecutó en 8x NVIDIA H100 SXM5 (spot, Spheron) durante unos 37 minutos, con un coste de aproximadamente 16,89 dólares, procesando 0.540B tokens en 1030 pasos de 524.288 tokens con secuencia de 2048. Se usó AdamW con LR pico 3e-4, 100 pasos de warmup, schedule WSD (constante y decaimiento lineal en el último 20% del tiempo), FSDP2, autocast en bf16 y `torch.compile`. La mezcla de datos evolucionó entre la fase estable y la de decaimiento: FineWeb-Edu del 35% al 15%, abstracts de farmacología y toxicología de PubMed del 20% al 10%, texto de etiquetas openFDA constante al 15%, Q&A de análisis de fármacos del 10% al 25% y Q&A químico (PubChem GHS) del 20% al 35%. La pérdida de entrenamiento bajó de 10.927 en el paso 1 a 0.866 en el paso 1030. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto conversacional con formato de chat mediante plantilla (`<|user|>`, `<|assistant|>`, `<|end|>`).
- Análisis estructurado de fármacos: usos, advertencias, contraindicaciones e interacciones a partir de nombre genérico o de marca.
- Análisis de compuestos químicos con información de peligrosidad GHS a partir de fórmula o nombre.
- Capacidad multilingüe limitada al inglés; no se documentan otros idiomas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Los módulos R-Build (panel crítico, memoria de pesos rápidos, cabeza CUA) están presentes pero no entrenados y no aportan capacidades efectivas.

## Casos de uso

- Prototipado de interfaces de consulta farmacológica: el modelo puede generar un borrador de resumen etiqueta-style para un fármaco concreto, útil como punto de partida en demos internas siempre que un farmacéutico valide cada dato contra la etiqueta oficial (DailyMed/FDA).
- Investigación sobre modelos de dominio con presupuesto mínimo: sirve como caso de estudio reproducible de entrenamiento from-scratch de 2.5B parámetros en menos de una hora de GPU, útil para experimentos académicos sobre mezclas de datos y schedules WSD.
- Evaluación de formatos de salida estructurada: el modelo produce respuestas con secciones de usos, advertencias y contraindicaciones, lo que permite probar parsers y pipelines de extracción de información sobre texto generado.
- Docencia y divulgación: ejemplo didáctico de por qué un modelo de 2.5B con 0.54B tokens no generaliza y alucina, útil en cursos de evaluación de LLM y de seguridad en IA médica.
- Pruebas de robustez y detección de alucinaciones: el fallo documentado en compuestos simples (H2O devuelve una etiqueta de insulina, etanol devuelve oleato de etanolamina) lo convierte en un banco de pruebas para sistemas de verificación factual.
- Integración experimental en pipelines de TGI o endpoints compatibles: al cargar con `transformers` y exponer plantilla de chat, puede desplegarse en entornos de investigación para medir latencia y throughput de un modelo de este tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta una evaluación interna con Token F1 sobre filas de validación reservadas de los conjuntos de análisis, con decodificación greedy y máximo 256 tokens nuevos, y advierte explícitamente que esas cifras sobreestiman la calidad porque muchos fármacos aparecen en entrenamiento bajo otras formulaciones.

| Metrica | Valor |
|---|---|
| Token F1 (validación interna) | no disponible numéricamente en la información proporcionada |
| Perdida de entrenamiento final (paso 1030) | 0.866 |
| Perdida de entrenamiento inicial (paso 1) | 10.927 |

Cualitativamente, el autor indica que fármacos comunes (ibuprofeno, warfarina, metformina, lisinopril, aspirina) producen resúmenes plausibles copiados de una etiqueta FDA, mientras que compuestos simples fallan con frecuencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5 GB solo para pesos (2.463B parámetros x 2 bytes), más overhead de activaciones y caché KV; en la práctica unos 6-8 GB en bf16.
- En cuantización de 8 bits cabría en torno a 2.5-3 GB; en 4 bits alrededor de 1.5-2 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100, H100 o L40S para servir en producción de investigación; también funciona en RTX 4090 y RTX 3090 en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantización, aunque no se distribuyen pesos cuantizados.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`; TGI (el modelo incluye el tag `text-generation-inference`); para vLLM es necesario servir una vista sin `model-rbuild.safetensors` y con las entradas `rbuild.*` eliminadas del `weight_map` del índice.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa fiable. Como referencia cualitativa de categoría (modelos pequeños de dominio médico/farmacológico), podrían considerarse alternativas como BioMistral-7B o Meditron, pero no se dispone de sus cifras en esta ficha para comparar parámetros, contexto, rendimiento y licencia de forma verificable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LogitPulse-DrugSafety-2.5B | 2.463B | 2048 | LogitPulse 1.1 (research-only, restricción territorial) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que es un prototipo de investigación y no constituye consejo médico; no debe usarse para dosificación, prescripción, control de intoxicaciones, manipulación de químicos ni ninguna decisión de seguridad.
- Alucinación frecuente y documentada: el modelo afirma hechos erróneos (clase farmacológica incorrecta, advertencias inventadas, códigos de peligrosidad GHS equivocados). Ejemplos: `H2O` devuelve una etiqueta de insulina, `ethanol` devuelve oleato de etanolamina, `methanol` devuelve etanol con fórmula incorrecta.
- Entrenamiento muy por debajo de lo necesario para su tamaño: 0.540B tokens para 2.463B parámetros, con un presupuesto de unos 17 dólares; la pérdida final de 0.866 refleja sobreajuste a formato más que generalización.
- La evaluación interna sobreestima la calidad porque muchos fármacos y compuestos aparecen en entrenamiento bajo otras formulaciones (nombre genérico, marca, fórmula).
- Contexto muy limitado: 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no hay soporte documentado de otros idiomas.
- Restricción territorial de la licencia LogitPulse 1.1, sección 3: no se conceden derechos y el modelo no debe usarse, desplegarse ni ponerse a disposición de personas en Estados Unidos y sus territorios, Centroamérica, Sudamérica ni la Federación Rusa.
- Licencia `other` con nombre `logitpulse`: es necesario revisar el texto completo antes de cualquier uso, incluido el académico, y no se garantiza uso comercial.
- Los módulos R-Build están sin entrenar; no deben interpretarse como funcionalidad operativa. Para vLLM hay que eliminar sus tensores del índice.
- No hay datos publicados de sesgos, robustez frente a prompts adversariales ni comportamiento fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Logitpulse/LogitPulse-DrugSafety-2.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/Logitpulse/LogitPulse-DrugSafety-Data
- Dataset PubMed: https://huggingface.co/datasets/MedRAG/pubmed
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia LogitPulse: https://huggingface.co/Logitpulse/logitpulse-license/blob/main/LICENSE.md
- Repositorio R-Build Engine v4: https://github.com/hanmuyang1-collab/rbuild-engine/tree/v4
