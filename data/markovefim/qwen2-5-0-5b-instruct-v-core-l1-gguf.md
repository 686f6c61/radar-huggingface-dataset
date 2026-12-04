# MarkovEfim/Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF es una compilación cuantizada en formato GGUF del modelo Qwen/Qwen2.5-0.5B-Instruct, generada por el autor independiente MarkovEfim mediante su herramienta V-CORE (L1)-Certified v3.0.0. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetación del modelo base de Alibaba con una técnica de cuantización propia denominada "L1 median quantization", respaldada por 21 módulos formalmente verificados en Lean 4. El objetivo declarado es ofrecer una compresión superior a la cuantización estándar manteniendo una fidelidad de logits medible y verificable formalmente.

El modelo base es un transformer decoder-only de 0,5 mil millones de parámetros (630.167.424 reales según safetensors) con capacidad de instrucción, parte de la familia Qwen2.5. La compilación publicada ocupa 717,79 MB en formato GGUF con mezcla de cuantización Q4_0 y F16, frente a los 942,32 MB del original en FP16, lo que supone una compresión de 2,08x en el artefacto empaquetado (453,75 MB). La relevancia de esta ficha radica en que documenta una propuesta de cuantización alternativa con métricas de fidelidad explícitas, un nicho poco habitual en el ecosistema GGUF dominado por las cuantizaciones K-quants de llama.cpp.

El interés técnico principal es la trazabilidad: el autor publica error L1 relativo (10,76%), similitud coseno de logits sobre el vocabulario completo (0,9542) y degradación de perplejidad (de 15,315 a 22,396). Estos datos permiten evaluar el coste real de la compresión con más detalle que la mayoría de builds GGUF comunitarias. Sin embargo, conviene subrayar que el modelo hereda todas las capacidades y limitaciones del Qwen2.5-0.5B-Instruct original, y que la cuantización introduce una pérdida de calidad no trivial en tareas sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 630.167.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_0 + F16 (mezcla); tecnica propietaria "L1 median quantization" de V-CORE |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe el empaquetado V-CORE de 453,75 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atención causal estándar, entrenado por Alibaba sobre un corpus multilingüe y posteriormente ajustado por instrucciones. Esta ficha no aporta detalles adicionales sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card oficial de Qwen2.5.

La innovación de esta publicación no está en el entrenamiento sino en el proceso de cuantización. V-CORE (L1)-Certified v3.0.0 aplica una proyección basada en minimización del error L1 con mediana, respaldada por 21 módulos verificados formalmente en Lean 4 (repositorio l1-projection-complexity-lean4). El pipeline es "data-free", es decir, no requiere un corpus de calibración para calcular los parámetros de cuantización, lo que simplifica la reproducibilidad. El resultado se empaqueta como GGUF con una combinación de tensores Q4_0 y F16, presumiblemente reservando F16 para capas sensibles. El autor reporta una compresión de 2,08x sobre FP16 en el artefacto empaquetado y una similitud coseno de logits de 0,9542 sobre las 151.936 entradas del vocabulario.

## Capacidades

- Generación de texto e instrucciones en el mismo rango que el Qwen2.5-0.5B-Instruct original, con la degradación esperada por la cuantización Q4_0.
- Razonamiento básico y respuesta a preguntas simples, limitado por el tamaño de 0,5B parámetros.
- Generación de código y matemáticas elementales, aunque con fiabilidad reducida en comparación con modelos de mayor tamaño.
- Soporte de conversación multi-turno mediante plantilla de chat de Qwen2.5 (heredada del base).
- Capacidad multilingüe heredada del modelo base, aunque los idiomas concretos no se detallan en esta ficha.
- No se documenta soporte específico de tool calling, function calling, agentes ni modos de razonamiento extendido en esta compilación.
- No se documenta visión, audio ni otras modalidades.

## Casos de uso

- Despliegue en dispositivos de muy bajos recursos: con 717,79 MB en GGUF y cuantización Q4_0, el modelo cabe en Raspberry Pi 5 con 8 GB de RAM o en móviles de gama media mediante llama.cpp, útil para asistentes offline de texto.
- Prototipado rápido de pipelines de chat: permite levantar un endpoint compatible con la API de OpenAI usando llama.cpp server u Ollama para validar flujos de conversación antes de migrar a modelos mayores.
- Generación de texto auxiliar en herramientas de línea de comandos: tareas de resumen corto, reescritura o clasificación simple donde el coste por inferencia en CPU es determinante.
- Educación e investigación sobre cuantización: el paquete incluye métricas de fidelidad (error L1, similitud coseno, perplejidad) que lo convierten en un caso de estudio reproducible para comparar técnicas de cuantización frente a K-quants de llama.cpp.
- Filtrado y etiquetado de datos a gran escala: al ser pequeño y rápido en CPU, puede procesar lotes masivos de texto para tareas de clasificación o extracción simple donde la precisión no sea crítica.
- Testing de infraestructura de inferencia: sirve como modelo "canario" para validar despliegues de llama.cpp, Ollama o servidores compatibles antes de cargar modelos de mayor tamaño en producción.

## Benchmarks y rendimiento

| Metrica | FP16 (original) | V-CORE L1 (esta build) |
|---|---|---|
| Tamano del artefacto | 942,32 MB | 717,79 MB (GGUF) / 453,75 MB (empaquetado) |
| Compresion | 1,00x | 2,08x (empaquetado) |
| Error L1 relativo | 0% (referencia) | 10,76% |
| Similitud coseno de logits (151.936 vocab) | 1,0000 | 0,9542 |
| Perplejidad | 15,315 | 22,396 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son métricas internas de fidelidad de cuantización, no de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,0 GB en Q4_0, suficiente para GPUs integradas o dedicadas de gama baja.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre (GTX 1050, GTX 1650, RTX 3050, iGPU modernas). En GPU de gama alta el cuello de botella será el ancho de banda, no la memoria.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090) y en GPUs de portátil.
- Ejecutable en CPU pura: el tamaño de 717,79 MB permite inferencia en CPU con llama.cpp a velocidades razonables (decenas de tokens por segundo en CPUs modernas de escritorio).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI, que requieren formatos safetensors.
- Latencia y throughput: no se publican cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Fidelidad publicada |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF (esta ficha) | 630 M | no disponible | Q4_0 + F16 (V-CORE) | Apache 2.0 | Similitud coseno 0,9542; perplejidad 22,396 |
| Qwen2.5-0.5B-Instruct (GGUF oficial Q4_K_M) | 630 M | 32.768 | Q4_K_M | Apache 2.0 | No publica métricas de fidelidad por build |
| Llama 3.2 1B Instruct (GGUF Q4_K_M) | 1,24 B | 131.072 | Q4_K_M | Llama 3.2 Community License | No publica métricas de fidelidad por build |
| SmolLM2-360M-Instruct (GGUF Q4_K_M) | 362 M | 8.192 | Q4_K_M | Apache 2.0 | No publica métricas de fidelidad por build |

La comparativa directa más justa es contra la build GGUF oficial de Qwen2.5-0.5B-Instruct con Q4_K_M, que suele rondar los 400 MB y ofrece una fidelidad típicamente superior a Q4_0 en perplejidad. Esta build V-CORE, con 717,79 MB, es más pesada que un Q4_K_M estándar y su perplejidad (22,396) es notablemente peor que la del FP16 (15,315), aunque el autor argumenta que la verificación formal compensa esa pérdida. No se dispone de datos para comparar throughput ni latencia.

## Limitaciones y advertencias

- Degradación de calidad medible: la perplejidad sube de 15,315 a 22,396 (+46%) y el error L1 relativo es del 10,76%, lo que se traducirá en más errores en tareas de razonamiento, matemáticas y código que el modelo base.
- Tamaño muy reducido (0,5B parámetros): alucinaciones frecuentes, razonamiento limitado y baja fiabilidad en tareas de múltiples pasos, independientemente de la cuantización.
- Sesgos heredados del Qwen2.5-0.5B-Instruct original, no evaluados ni mitigados en esta compilación.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento en castellano antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del artefacto cuantizado; la responsabilidad de validación recae en el usuario.
- La técnica V-CORE y su verificación en Lean 4 están respaldadas por repositorios del propio autor; no se ha validado de forma independiente la equivalencia entre la verificación formal y el comportamiento empírico del modelo.
- El modelo no incluye salvaguardas adicionales más allá de las del base; no debe usarse como filtro de seguridad ni en aplicaciones críticas sin supervisión humana.
- La fecha de creación (2026-11-25) y la baja adopción (324 descargas, 2 likes) sugieren que se trata de una publicación reciente y poco contrastada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarkovEfim/Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio V-CORE (L1)-Certified v3.0.0: https://github.com/fomamarkov-creator/vcore-l1-certified
- Repositorio Lean 4 de verificación formal: https://github.com/fomamarkov-creator/l1-projection-complexity-lean4
