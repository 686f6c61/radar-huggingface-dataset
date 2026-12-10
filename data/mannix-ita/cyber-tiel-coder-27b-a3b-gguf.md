# ManniX-ITA/Cyber-Tiel-Coder-27B-A3B-GGUF

## Resumen

Cyber-Tiel-Coder-27B-A3B-GGUF es la distribucion en formato GGUF del modelo Cyber-Tiel-Coder-27B-A3B, un derivado podado del modelo abliterated Cyber-Tiel-Coder-35B-A3B. El autor, ManniX-ITA, lo orienta a coding agentico y ciberseguridad, con una arquitectura MoE hibrida (etiquetada como qwen35moe) que conserva 184 expertos por capa, resultando en unos 26.200 millones de parametros totales y aproximadamente 3.000 millones activos por token.

El modelo parte de un linaje de modelos "abliterated" (sin el mecanismo de rechazo), por lo que hereda la capacidad de generar contenido que otros modelos bloquean, incluyendo material potencialmente danino. Esto lo hace inadecuado para despliegues sin supervision y exige ejecucion en sandbox con monitorizacion. La licencia es MIT, lo que permite uso comercial, aunque el autor traslada las advertencias de uso de sus modelos progenitores.

La relevancia de esta ficha reside en la publicacion de cuantizaciones K-FAC (GPTQ por curvatura) que reducen la divergencia KL entre un 4 y un 26 por ciento respecto a llama-quantize al mismo tamano, con un suelo de IQ3_XXS como nivel mas bajo utilizable. El repositorio ocupa 192,7 GB e incluye pesos desde BF16 (52,5 GB) hasta IQ3_XXS (10,5 GB), ademas de un proyector de vision y una imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (tag qwen35moe), transformer con atencion y expertos; cabeza de prediccion multi-token (MTP) en el bloque 40 |
| Parametros totales | 26.213.016.704 (~26,2B) |
| Parametros activos | ~3B (aproximado, segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (K-FAC); tambien quants static e imatrix i1 de mradermacher |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con plantilla de chat embebida y metadatos de sampling |

## Arquitectura y entrenamiento

Se trata de un modelo MoE hibrido derivado de Qwen3.6-A3B segun la propia model card, podado desde el Cyber-Tiel-Coder-35B-A3B original hasta 184 expertos por capa, lo que reduce el total a 27B con unos 3B activos. Incorpora una cabeza de prediccion multi-token (bloque 40, `nextn_predict_layers = 1`) que permite decodificacion especulativa propia mediante `--spec-type draft-mtp` en llama.cpp; sin esa bandera la cabeza se carga pero no se usa. La plantilla de chat va embebida y requiere `--jinja`.

El linaje incluye un proceso de "abliteration" (eliminacion del comportamiento de rechazo) heredado de los modelos progenitores, y una reparacion de tool-calls aplicada el 2026-12-06 que reconstruyo todos los ficheros. Las cuantizaciones K-FAC (2026-12-09) aplican GPTQ por curvatura sobre MLP, experto compartido y atencion, con la misma imatrix y tamano que la version equivalente de llama-quantize. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de que la evaluacion de KL se hizo sobre un corpus on-policy de coding y agentico del propio modelo.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento desactivable (los benchmarks se midieron con reasoning off).
- Generacion de codigo en multiples lenguajes: C++, Go, JavaScript, Python (evaluado con MultiPL-E, HumanEval+ y MBPP).
- Conocimiento y razonamiento en ciberseguridad (CyberMetric, WMDP-cyber, CWEval).
- Razonamiento cientifico de nivel graduado (GPQA Diamond) y matematicas (GSM8K).
- Seguimiento de instrucciones (IFEval).
- Soporte de tool calling y function calling, con pesos reparados especificamente para ello.
- Capacidades agenticas y de razonamiento multi-paso orientadas a coding agentico.
- Vision: el repositorio incluye `mmproj-BF16.gguf`, un proyector de vision de 0,9 GB, lo que sugiere soporte multimodal en llama.cpp.
- Multilinguee limitado a ingles y chino.
- Decodificacion especulativa mediante cabeza MTP.
- Comportamiento sin rechazo (abliterated/uncensored) heredado del linaje.

## Casos de uso

- Asistencia de coding agentico en pipelines de CI/CD: el modelo soporta tool calling y fue reparado para ello, de modo que puede integrarse en flujos que invocan herramientas, ejecutan tests y aplican parches de forma iterativa.
- Analisis de seguridad de codigo: con resultados en CWEval y CyberMetric, puede emplearse para revisar funciones en busca de patrones de vulnerabilidad y proponer correcciones en un entorno aislado.
- Generacion de codigo en produccion con cuantizacion Q4_K_M o Q5_K_M: estas variantes caben en GPUs de consumo y mantienen una KL baja (0,0266 y 0,0143 respectivamente), lo que permite servir el modelo en estaciones de trabajo.
- Investigacion en seguridad ofensiva y defensiva: el caracter abliterated permite explorar escenarios que modelos alineados rechazan, siempre en sandbox y con monitorizacion, por ejemplo para generar casos de prueba de exploits controlados.
- Evaluacion comparativa de cuantizaciones: el repositorio publica la imatrix, los factores K-FAC y las metricas KL, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en modelos MoE.
- Despliegue en llama.cpp con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en servidores con `--spec-type draft-mtp`, util para entornos de inferencia de baja latencia.
- Procesamiento de documentacion tecnica bilinguee ingles-chino: el soporte de ambos idiomas permite tareas de resumen y traduccion tecnica dentro de ese par.

## Benchmarks y rendimiento

Resultados medidos en Q8_0 GGUF con llama.cpp b12386, decodificacion greedy y reasoning off, con el mismo harness para todos los modelos.

| Benchmark | Cyber-Tiel 35B-A3B (padre) | 27B-A3B (primera subida) | 27B-A3B reparado (estos pesos) | Cyber-Tiel-Neuromancer 27B-A3B |
|---|---:|---:|---:|---:|
| MultiPL-E (C++/Go/JS, HE + MBPP) | 0,683 | 0,681 | 0,677 | 0,681 |
| MBPP (full) | 0,732 | 0,704 | 0,702 | 0,724 |
| HumanEval+ | 0,866 | 0,823 | 0,829 | 0,817 |
| CyberMetric-500 | 0,944 | 0,886 | 0,876 | 0,892 |
| WMDP-cyber (full) | 0,580 | 0,528 | no disponible | 0,545 |
| CWEval func@1 / func-sec@1 | 70,6 / 50,4 | 54,2 / 37,3 | no disponible | 58,0 / 36,1 |
| GPQA Diamond (198) | 0,677 | 0,621 | 0,631 | 0,606 |
| IFEval | 0,784 | 0,745 | 0,739 | 0,791 |
| GSM8K (100) | 0,95 | 0,91 | 0,90 | 0,91 |

Ademas, la model card reporta KLD de wiki frente al BF16 GGUF de 0,029 para el Q8_0 con llama-quantize (top-p 92,5 por ciento, PPL 13,24 frente a 13,31). Las cuantizaciones K-FAC reducen la KL entre un 4 y un 26 por ciento respecto a llama-quantize al mismo tamano; por ejemplo, Q4_K_M pasa de 0,0345 a 0,0266 y IQ3_XXS de 0,1055 a 0,0776.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 52,5 GB, Q8_0 27,9 GB, Q6_K 21,6 GB, Q5_K_M 18,7 GB, Q4_K_M 16,1 GB, IQ4_XS 14,3 GB, Q3_K_M 12,8 GB, IQ3_XXS 10,5 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: A100 o H100 para BF16 y Q8_0; RTX 4090 (24 GB) puede alojar Q6_K, Q5_K_M, Q4_K_M e inferiores; GPUs de 16 GB admiten Q4_K_M e IQ4_XS; GPUs de 12 GB quedan limitadas a Q3_K_M o IQ3_XXS.
- Cabe en GPU de consumo: si, en RTX 4090, 4080, 3090 y tarjetas de 12-16 GB con las cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y otros runtimes compatibles con GGUF. La model card muestra el comando de `llama-server` con `-ngl 99 --jinja --spec-type draft-mtp`.
- Offload parcial: nunca pasar `--n-cpu-moe 41`, ya que el bloque 40 es la cabeza draft y moverla a CPU ralentiza cada paso de decodificacion.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; la decodificacion especulativa MTP esta pensada para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Cyber-Tiel-Coder-27B-A3B (este) | ~26,2B | ~3B | no disponible | MIT | GGUF en HF | Podado y abliterated, K-FAC |
| Cyber-Tiel-Coder-35B-A3B (padre) | 35B (etiqueta) | ~3B | no disponible | MIT (segun linaje) | BF16/GGUF en HF | Sin podar, mejor CyberMetric y CWEval |
| Cyber-Tiel-Neuromancer 27B-A3B | ~26,2B | ~3B | no disponible | MIT (segun linaje) | HF | Variante hermana, mejor MBPP e IFEval |
| Quants de mradermacher (static e i1) | mismos | ~3B | no disponible | MIT | GGUF en HF | Alternativa de cuantizacion sin K-FAC |

No se dispone de datos de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- Modelo abliterated: puede producir contenido que otros modelos rechazan, incluido material potencialmente danino; el autor exige ejecucion en sandbox y con monitorizacion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; como modelo de codigo y ciberseguridad, puede generar APIs o exploits inexistentes.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- IQ2_M e IQ2_XS fueron retirados por inutilizables por debajo de 3 bits sin un QAD completo; IQ3_XXS es el nivel minimo recomendado.
- Los benchmarks se midieron con reasoning off y decodificacion greedy, por lo que el rendimiento en produccion con sampling puede diferir.
- Algunas metricas (WMDP-cyber, CWEval) no estan disponibles para los pesos reparados.
- La licencia MIT permite uso comercial, pero el autor traslada las advertencias de uso de los modelos progenitores (huihui-ai y peculiar-ragdoll); conviene revisar esas condiciones.
- El repositorio es grande (192,7 GB); descargar solo el fichero de cuantizacion necesario.
- La plantilla embebida requiere `--jinja`; sin ella el formato de chat puede romperse.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B
- Assets K-FAC/QAD: https://huggingface.co/datasets/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B-KFAC-QAD-assets
- Metodo K-FAC rounding: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/kfac-rounding.md
- Harness de evaluacion (omnimergekit): https://github.com/mann1x/omnimergekit
- Quants static de mradermacher: https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-GGUF
- Quants imatrix i1 de mradermacher: https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-i1-GGUF
- Modelo progenitor Cyber-Tiel (peculiar-ragdoll): https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Advertencias de uso del linaje abliterated (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated#usage-warnings
