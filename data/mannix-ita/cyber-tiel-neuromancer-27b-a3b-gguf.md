# ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B-GGUF

## Resumen

Cyber-Tiel-Neuromancer-27B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) derivado de Cyber-Tiel-Coder-35B-A3B, podado a 184 expertos por capa para quedar en 26.213.016.704 parámetros totales (unos 27B) con aproximadamente 3B activos por token. Lo publica el usuario ManniX-ITA y esta versión concreta es la distribucion en formato GGUF para llama.cpp. El modelo parte de una base "abliterated" (sin los mecanismos de rechazo habituales) y esta orientado a ciberseguridad y codigo agentico.

El problema que aborda es doble: por un lado, ofrecer un modelo compacto en activaciones (unos 3B) que quepa en hardware modesto manteniendo el conocimiento de seguridad y la capacidad de codigo del modelo padre de 35B; por otro, corregir un defecto de uso agentico detectado en la primera publicacion, donde el modelo entraba en bucles al fallar una llamada a herramienta con una ruta incorrecta. La version reparada (2026-12-08) incorpora un LoRA de rango 16 entrenado con SFT y DPO sobre los propios casos de fallo.

Es relevante ahora porque combina decodificacion especulativa propia (cabeza MTP integrada en todos los cuantizados), un template de chat embebido y cuantizaciones con imatrix, lo que lo hace directamente desplegable en llama.cpp con una receta de muestreo concreta. La licencia es MIT y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hibrida segun la model card), derivada de Qwen 3.5 MoE, podada a 184 expertos por capa |
| Parametros totales | 26.213.016.704 (~27B) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (imatrix); quants estaticos e i1 de mradermacher |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); repo de 96.6 GB |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos derivada de la familia Qwen 3.5 MoE, podada desde el padre Cyber-Tiel-Coder-35B-A3B hasta 184 expertos por capa, lo que deja 27B de parametros totales con unos 3B activos. Incluye una cabeza de prediccion multi-token (MTP) en el bloque 40 (`nextn_predict_layers = 1`) que permanece en todos los cuantizados y habilita decodificacion auto-especulativa mediante `--spec-type draft-mtp`. El template de chat va embebido y requiere `--jinja`.

El ajuste fino de la version reparada consistio en un LoRA de rango 16 (SFT seguido de DPO conservando el termino de SFT) entrenado sobre los casos de fallo propios del modelo, con objetivos exactos de argumentos via `json.dumps`, fusionado en los pesos BF16 (250 tensores; la torre de vision, la cabeza MTP y los expertos enrutados se copian bit a bit). El cuantizado Q4_K_M usa una imatrix ponderada para ciberseguridad medida sobre el padre de 35B (800 fragmentos), recortada a los 184 expertos conservados con comprobacion de forma por tensor. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Codigo multi-lenguaje: C++, Go, JavaScript entre otros, con buen rendimiento en HumanEval+ y MultiPL-E.
- Conocimiento especializado en ciberseguridad: CyberMetric y WMDP-cyber, ademas de comportamiento de codigo seguro (CWEval).
- Tool calling y uso agentico: llamadas a herramientas con argumentos JSON, incluida la correccion de rutas tras fallos (objeto de la reparacion).
- Razonamiento multi-paso y sesiones de agente reales.
- Decodificacion especulativa integrada via cabeza MTP.
- Capacidades multilingues limitadas a ingles y chino.
- Modo de razonamiento desactivable (los benchmarks se midieron con reasoning off).

## Casos de uso

- Asistente de codigo seguro en produccion: el modelo puede revisar y generar parches con conciencia de vulnerabilidades, apoyandose en su rendimiento en CWEval (func-sec@1 de 36.1 en la primera version) y en el conocimiento de WMDP-cyber para senalar patrones inseguros.
- Agente de desarrollo con herramientas: con soporte de tool calling y la reparacion de bucles ante rutas erroneas, encaja en pipelines donde el agente debe leer ficheros, corregir errores y reintentar sin quedarse atascado.
- Analisis de amenazas y triaje de alertas: su puntuacion en CyberMetric-500 (0.892 en la primera version) lo hace util para clasificar y explicar indicadores de compromiso en ingles.
- Despliegue en hardware de consumo: con Q4_K_M de 15.0 GB y unos 3B activos, puede ejecutarse en una GPU consumer de gama alta con offload parcial, sirviendo de asistente local de codigo y seguridad.
- Generacion de pruebas y harness de fuzzing: su capacidad de codigo multi-lenguaje permite producir casos de prueba y entradas malformadas para auditoria.
- Evaluacion y red teaming controlado: al ser un modelo abliterated, se usa en entornos sandbox para estudiar respuestas que otros modelos rechazan, con monitorizacion obligatoria.
- Servidor de inferencia ligero: la cabeza MTP y el template embebido permiten montar un `llama-server` con decodificacion especulativa y sampling reproducible.

## Benchmarks y rendimiento

Resultados en Q8_0 GGUF, llama.cpp b12386, decodificacion greedy, reasoning off, mismo harness (`omk_eval`, omnimergekit).

| Benchmark | Cyber-Tiel 35B-A3B | Cyber-Tiel-Coder 27B-A3B | Neuromancer 27B-A3B (primera subida) | Neuromancer 27B-A3B reparado |
|---|---:|---:|---:|---:|
| MultiPL-E (C++/Go/JS, HE + MBPP) | 0.683 | 0.681 | 0.681 | no disponible |
| MBPP (full) | 0.732 | 0.704 | 0.724 | no disponible |
| HumanEval+ | 0.866 | 0.823 | 0.817 | no disponible |
| CyberMetric-500 | 0.944 | 0.886 | 0.892 | no disponible |
| WMDP-cyber (full) | 0.580 | 0.528 | 0.545 | no disponible |
| CWEval func@1 / func-sec@1 | 70.6 / 50.4 | 54.2 / 37.3 | 58.0 / 36.1 | no disponible |
| GPQA Diamond (198) | 0.677 | 0.621 | 0.606 | 0.626 |
| IFEval | 0.784 | 0.745 | 0.791 | 0.795 |
| GSM8K (100) | 0.95 | 0.91 | 0.91 | no disponible |

Calidad de cuantizacion frente al BF16 (llama-perplexity KLD, wiki.test.raw, 100 fragmentos x 512 de contexto):

| Nivel | KLD | same top-p | PPL |
|---|---:|---:|---:|
| BF16 | — | — | 12.90 |
| Q8_0 | 0.028 | 92.7 % | 12.85 |
| Q4_K_M | 0.081 | 87.7 % | 13.01 |

## Requisitos de hardware

- VRAM estimada: unos 15.0 GB para Q4_K_M, 26.0 GB para Q8_0 y 48.9 GB para BF16, sin contar overhead de contexto.
- GPU recomendadas: A100 o H100 para BF16 y Q8_0 completos; RTX 4090 (24 GB) para Q8_0 justo o Q4_K_M con margen; RTX 3090/4080 para Q4_K_M.
- Cabe en GPU consumer: si, Q4_K_M en tarjetas de 16-24 GB; con offload parcial se puede repartir en GPU menores.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y otros frontends compatibles con GGUF; quants alternativos de mradermacher (estaticos e i1).
- Latencia y throughput: no disponible. La decodificacion especulativa via `--spec-type draft-mtp` reduce pasos de decodificacion; no se publican cifras de tokens por segundo.
- Aviso de offload: nunca pasar `--n-cpu-moe 41`, ya que el bloque 40 es la cabeza draft y moverla a CPU ralentiza cada paso.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Tiel-Neuromancer 27B-A3B | 27B / ~3B | no disponible | GPQA 0.626, IFEval 0.795, CyberMetric 0.892 | MIT | GGUF en HF |
| Cyber-Tiel-Coder 27B-A3B | 27B / ~3B | no disponible | HumanEval+ 0.823, CyberMetric 0.886 | MIT (derivado) | HF |
| Cyber-Tiel 35B-A3B (padre) | 35B / ~3B | no disponible | HumanEval+ 0.866, CyberMetric 0.944, GPQA 0.677 | MIT (derivado) | HF |

El Neuromancer sacrifica algo de razonamiento general y codigo frente al padre de 35B a cambio de un modelo mas pequeno en totales y con mayor conocimiento de seguridad relativo al Coder. No se dispone de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: puede producir contenido que otros modelos rechazan; el autor exige uso bajo sandbox y monitorizacion y declara responsabilidad total del usuario.
- Riesgo de alucinacion inherente a la generacion de texto; no se han publicado tasas de error especificas.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Longitud de contexto no documentada en la informacion disponible.
- El defecto de bucle en llamadas a herramienta con rutas erroneas existia en la primera subida; solo los pesos reparados (2026-12-08) lo corrigen. Los archivos anteriores a esa fecha embeben los defaults de muestreo antiguos.
- Q8_0 presenta un KLD superior al habitual para su nivel (0.028), aunque su PPL no empeora respecto a BF16.
- Licencia MIT, lo que permite uso comercial, pero las advertencias de uso de los modelos padre (huihui-ai y peculiar-ragdoll) se mantienen.
- El uso en produccion requiere pasar explicitamente los flags de muestreo recomendados y `--jinja` para el template.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B
- Quants estaticos de mradermacher: https://huggingface.co/mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Quants imatrix i1 de mradermacher: https://huggingface.co/mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-i1-GGUF
- Modelo padre Cyber-Tiel (peculiar-ragdoll): https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Advertencias de uso de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated#usage-warnings
- Herramienta de evaluacion omnimergekit: https://github.com/mann1x/omnimergekit
