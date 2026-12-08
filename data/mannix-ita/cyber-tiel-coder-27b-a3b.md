# ManniX-ITA/Cyber-Tiel-Coder-27B-A3B

## Resumen

Cyber-Tiel-Coder-27B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) derivado por poda de expertos del modelo Cyber-Tiel-Coder-35B-A3B, que a su vez parte de Huihui-Ornith-1.5-35B-A3B-abliterated. Lo desarrolla el usuario ManniX-ITA y está orientado a generación de código agéntico y conocimiento de ciberseguridad. La poda elimina 72 de los 256 expertos enrutados por capa (en las 40 capas y en la cabeza MTP), reduciendo el total de 35B a 26.659.587.952 parámetros (~27B) manteniendo ~3B parámetros activos y el enrutamiento top-8 sin tocar el router. Se publica en safetensors BF16 con licencia MIT y ventana de contexto heredada del modelo base Qwen3.5-MoE (no especificada en la información disponible).

El interés del modelo reside en que conserva casi intacto el rendimiento del padre en tareas de código multilingüe (MultiPL-E 0,677 frente a 0,683; HumanEval+ 0,829 frente a 0,866) con un 23 % menos de parámetros totales, lo que abarata el despliegue. Además incorpora una reparación específica de tool calling mediante un LoRA de rango 16 (SFT + DPO) fusionado en los pesos BF16, que corrige un fallo de bucle en llamadas a herramientas con rutas mal escapadas. Es un modelo abliterated (sin las capas de rechazo habituales), por lo que puede producir contenido que otros modelos bloquean.

La relevancia actual está en su orientación a flujos agénticos de programación y seguridad, con cuantizaciones GGUF publicadas (BF16, Q8_0, Q4_K_M con imatrix) y compatibilidad con endpoints. Está pensado para entornos controlados y monitorizados, no para uso sin supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe / qwen35moe), 40 capas, enrutamiento top-8 con experto compartido y cabeza MTP |
| Parametros totales | 26.659.587.952 (~27B) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-MoE; no confirmada en la información) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF BF16, Q8_0, Q4_K_M con imatrix |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) y GGUF |
| Expertos enrutados por capa | 184 (podados desde 256; 72 eliminados por capa) |
| Modalidad | image-text-to-text (incluye vision tower) |
| Repo | 103,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas, 256 expertos enrutados originales reducidos a 184 por capa, enrutamiento top-8 y un experto compartido. La poda se realizó midiendo la competencia por experto en el padre con la plantilla Sharp renderizada tal como la ve el modelo, sobre categorías de código (MultiPL-E/MBPP/HumanEval en C, C++, Go, JS y Python), seguridad (CyberMetric/WMDP, trazas de Cybench) y generales (GPQA, IFEval, GSM8K, MATH, ARC, AIME). Las categorías de código y Cybench pesaron 1,0, con un suelo de 32 expertos protegidos por capa para cada categoría general. El router no se modificó ni se reescaló nada.

Sobre esa base se aplicó una reparación de tool calling: un LoRA de rango 16 entrenado con SFT y después DPO (manteniendo el término SFT) sobre los propios casos de fallo del modelo, con objetivos de argumentos exactos vía `json.dumps`, fusionado en los pesos BF16 (250 tensores; la torre de visión, la cabeza MTP y los expertos enrutados se copiaron bit a bit). No se detalla el volumen de tokens de entrenamiento original ni la composición completa del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento general, con modo de razonamiento desactivable (las evaluaciones se hicieron con reasoning off).
- Generación de código en múltiples lenguajes (C, C++, Go, JavaScript, Python) con buen rendimiento en HumanEval+, MBPP y MultiPL-E.
- Tool calling / function calling, con reparación específica para bucles de llamadas fallidas y manejo correcto de rutas (incluidas rutas Windows).
- Razonamiento agéntico multi-paso orientado a sesiones reales de agente.
- Conocimiento de ciberseguridad (CyberMetric, WMDP-cyber) y comportamiento de código seguro (CWEval).
- Capacidades multimodales image-text-to-text mediante torre de visión.
- Multilingüe limitado a inglés y chino.
- Modelo abliterated/uncensored: no aplica rechazos por defecto.

## Casos de uso

- Asistente de programación agéntico en IDE: el modelo puede encadenar lecturas de ficheros, edición y ejecución de comandos con tool calling fiable gracias a la reparación de bucles, adecuado para tareas de refactorización multi-fichero.
- Generación de código en pipelines de CI/CD: integrable vía endpoints compatibles para autocompletar parches, generar tests o corregir fallos en C, C++, Go, JS y Python.
- Auditoría de seguridad de código: su conocimiento en WMDP-cyber y CWEval permite señalar patrones de código inseguro y vulnerabilidades en revisiones automatizadas.
- Análisis de capturas y documentación de seguridad: con la torre de visión puede interpretar imágenes de texto técnico (diagramas, capturas de terminal) en flujos de triaje.
- Agente de soporte técnico especializado: conversaciones multi-turno con contexto largo y capacidad de invocar herramientas para consultar sistemas.
- Entornos de investigación en seguridad ofensiva/defensiva controlados: útil para generar y analizar trazas de ataque en laboratorios aislados, dado su carácter abliterated.
- Automatización de tareas de scraping y manipulación de ficheros: el manejo corregido de rutas y argumentos JSON reduce fallos en agentes que operan sobre sistemas de ficheros.

## Benchmarks y rendimiento

Resultados en Q8_0 GGUF, llama.cpp b12386, decodificación greedy, reasoning off, mismo harness (`omk_eval`) para todos:

| Benchmark | Cyber-Tiel 35B-A3B (padre) | Coder 27B-A3B (reparado, estos pesos) | Neuromancer 27B-A3B |
|---|---:|---:|---:|
| MultiPL-E (C++/Go/JS, HE + MBPP) | 0,683 | 0,677 | 0,681 |
| MBPP (full) | 0,732 | 0,702 | 0,724 |
| HumanEval+ | 0,866 | 0,829 | 0,817 |
| CyberMetric-500 | 0,944 | 0,876 | 0,892 |
| WMDP-cyber (full) | 0,580 | no medido en la reparación | 0,545 |
| CWEval func@1 / func-sec@1 | 70,6 / 50,4 | no medido en la reparación | 58,0 / 36,1 |
| GPQA Diamond (198) | 0,677 | 0,631 ¹ | 0,606 |
| IFEval | 0,784 | 0,739 ¹ | 0,791 |
| GSM8K (100) | 0,95 | 0,90 ¹ | 0,91 |

¹ Medido con 4 slots de servidor de 16k cada uno.

Reparación de tool calling (Q4_K_M): escapes del bucle de ruta rota 123 de 160 sesiones reales (antes 34 de 160); replay de rutas Windows 17 de 17 (antes 4 de 17).

## Requisitos de hardware

- VRAM estimada: BF16 requiere ~53 GB solo para pesos (27B × 2 bytes); Q8_0 ~27 GB; Q4_K_M ~14-16 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB o RTX 4090 24 GB para Q8_0; RTX 4090/3090 24 GB o RTX 4080 16 GB para Q4_K_M.
- Cabe en GPU de consumo con cuantización Q4_K_M (16 GB o más) y Q8_0 en 24 GB.
- Despliegue: llama.cpp (probado con b12386), GGUF en Ollama/LM Studio; vLLM y TGI para safetensors BF16 (no confirmado explícitamente en la información).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cyber-Tiel-Coder-27B-A3B | 27B / ~3B | no disponible | MIT | Este modelo; poda del padre con reparación de tool calling |
| Cyber-Tiel-Coder-35B-A3B | 35B / ~3B | no disponible | MIT (heredada) | Padre sin podar; mejor en benchmarks generales (GPQA 0,677, CyberMetric 0,944) |
| Cyber-Tiel-Neuromancer 27B-A3B | 27B / ~3B | no disponible | MIT (heredada) | Poda alternativa; más conocimiento de seguridad, menos razonamiento general |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 35B / ~3B | no disponible | no disponible | Base abliterated del linaje |

## Limitaciones y advertencias

- Modelo abliterated: puede generar contenido que otros modelos rechazan, incluido material potencialmente dañino; requiere sandbox y monitorización.
- Riesgo de alucinación estándar en LLM; no hay datos específicos publicados sobre tasas de alucinación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- La reparación de tool calling no cubre todos los casos: persisten fallos (37 de 160 sesiones no escaparon del bucle en la prueba).
- WMDP-cyber y CWEval no se re-midieron tras la reparación, por lo que el efecto en seguridad de código no está cuantificado en estos pesos.
- Licencia MIT permite uso comercial, pero la responsabilidad del uso y del contenido generado recae en el usuario.
- Longitud de contexto no confirmada en la información; conviene verificar en el modelo base antes de desplegar en producción con ventanas largas.
- El repo ocupa 103,2 GB, lo que complica su descarga y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B
- GGUF: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B-GGUF
- Modelo base (GGUF): https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Plantillas Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Repositorio de herramientas: https://github.com/mann1x/omnimergekit
- Receta de poda: https://github.com/mann1x/omnimergekit/tree/main/recipes/cyber_tiel_coder_35b_a3b_prune
