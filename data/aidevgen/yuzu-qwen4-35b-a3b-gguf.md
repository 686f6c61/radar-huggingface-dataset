# aidevgen/Yuzu-Qwen4-35B-A3B-GGUF

## Resumen

Yuzu es una cuantización GGUF en dos shards del modelo Qwen/Qwen4-35B-A3B, publicada por aidevgen el 15 de diciembre de 2026. El modelo base es un Mixture-of-Experts (MoE) de Qwen con unos 56.377 millones de parámetros totales, del que este repositorio ofrece una versión cuantizada con cuantización uniforme a Q4_K de los seis grupos de tensores densos (DeltaNet, `ssm_out`, `hc`, `attn`, `shexp` y `head`), mientras que los expertos enrutados se mantienen sin cambios respecto a la release original de Unsloth.

La particularidad de esta ficha es que se trata de una variante de investigación que falló el propio control de calidad de aidevgen: supera el umbral de pérdida KL fijado (0,1060 frente a un presupuesto de ~0,10) y no alcanza el criterio estadístico de integración (límite inferior del IC 95 % de la diferencia de precisión de -2,67 frente al requisito de ≥ -2). Se mantiene pública por transparencia investigadora, pero el propio autor desaconseja su uso en producción.

Su relevancia es doble: por un lado, documenta un resultado negativo útil sobre cuantizar uniformemente todos los grupos densos frente a proteger alguno de ellos (como hace Mango, que mantiene `hc` en Q5_K); por otro, muestra la infraestructura de despliegue local de aidevgen (motor propio, llama.cpp/ik_llama.cpp, decodificación especulativa MTP) aplicada a un MoE de Qwen4 con arquitectura experimental `qwen4exp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura `qwen4exp` (bloques DeltaNet, hyper-connections, shared expert y expertos enrutados) |
| Parametros totales | 56.376.690.560 (~56,4 B) segun metadatos del Hub |
| Parametros activos | no disponible (el sufijo "A3B" del nombre sugiere ~3 B activos, dato no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en dos shards (22,53 GB + 11,52 GB, ~34,1 GB en total); grupos densos (`dn_in`, `ssm_out`, `hc`, `attn`, `shexp`, `head`) en Q4_K; expertos enrutados sin recuantizar respecto a Unsloth |
| Idiomas soportados | en |
| Licencia | aidevgen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (compatible con llama.cpp b12969 o superior, ik_llama.cpp y aidevgen engine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con una arquitectura particularmente rica en componentes densos: proyección de entrada de DeltaNet (`dn_in`), salida de estado (`ssm_out`), mezcladores de hyper-connections (`hc`), grupos de atención (`attn`), experto compartido (`shexp`) y cabeza de salida (`head`). Sobre esos grupos densos aidevgen aplica una cuantización Q4_K uniforme en los seis, más agresiva que la de su variante Mango —que mantiene `hc` en Q5_K— y deja intactos los expertos enrutados tal como los publicó Unsloth. El resultado son dos ficheros GGUF (~34 GB en total) identificados internamente en sus notas como `R1-A`.

La cuantización se evalúa con un protocolo pre-registrado que combina un presupuesto de pérdida (KLD media frente al fichero original) y una puerta estadística (el límite inferior del intervalo de confianza al 95 % de la diferencia de precisión debe ser ≥ -2). Yuzu obtiene KLD 0,1060, misma top-token o superior en el 87,45 % de los casos y ratio de perplejidad 1,0065, por encima del presupuesto de ~0,10; y su IC 95 % baja a -2,67, por debajo del umbral. No hay información en la model card sobre dp/dataset de entrenamiento del modelo base ni sobre procesos RLHF/DPO posteriores, ya que se trata de una cuantización, no de un entrenamiento nuevo.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y código heredados del modelo base Qwen4-35B-A3B (no se documentan evaluaciones específicas en esta ficha).
- Soporte de expertos enrutados MoE: en cada token solo se activa una fracción del total de parámetros, lo que explica los ~20 tok/s en CPU reportados.
- Decodificación especulativa MTP (multi-token prediction) aprovechada por el motor de aidevgen en modo CPU.
- Modo de cuantización de memoria de chat configurable (4 bits por defecto desde la versión 1.2.5 del motor, 16 bits con `--chat-bits 16` o `-ctk f16 -ctv f16` en llama-server), con impacto en la formulación de respuestas.
- Compatibilidad con llama.cpp, ik_llama.cpp y aidevgen engine; no se documentan ni tool calling, ni agentes, ni visión, ni audio en la información disponible.

## Casos de uso

- Investigación de métodos de cuantización: la ficha sirve como referencia reproducible de un resultado negativo (fallo de puerta estadística y de presupuesto de KLD) para estudios sobre protección selectiva de grupos densos en MoE.
- Inferencia local en CPU sobre hardware de escritorio: con 34 GB de ficheros y ~20,85 tok/s en un Ryzen 9 5900X, es una opción razonable para estaciones de trabajo con mucha RAM y sin GPU dedicada.
- Evaluación comparativa de sistemas de cuantización: útil para comparar comportamiento de KL y velocidad frente a Mango, Cherry, Kiwi o Ternberry en un mismo pipeline de evaluación.
- Reproducción de benchmarks internos: el protocolo pre-registrado descrito (KLD, top-token match, ratio de PPL, IC 95 %) se puede aplicar tal cual a otras variantes cuantizadas del mismo modelo base.
- Desarrollo de motores de inferencia: el modelo se usa como caso de carga en pruebas del aidevgen engine (versión 1.2.4+) y de ik_llama.cpp con MTP.
- Educación y documentación técnica: como ejemplo didáctico de por qué una mejora aparente de velocidad (~+6,9 % frente a Mango) no justifica cruzar el presupuesto de calidad.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad en CPU | 20,85 tok/s | Ryzen 9 5900X, ik_llama.cpp + MTP 1 ahead |
| Baseline CPU contemporaneo | 19,51–19,97 tok/s | Mango; KL 0,099 |
| Ventaja frente a Mango | +6,9 % | Comparado con 19,51 tok/s |
| KLD media (held-out) | 0,1060 | Frente al fichero original; presupuesto ~0,10 |
| Coincidencia top-token | 87,45 % | Misma top-token o superior |
| Ratio de perplejidad | 1,0065 | — |
| IC 95 % inferior de delta de precision | -2,67 | Umbral pre-registrado ≥ -2 (falla) |

No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores pertenecen al control de calidad de cuantización de aidevgen.

## Requisitos de hardware

- VRAM/RAM: los dos shards suman ~34 GB en disco; la inferencia requiere espacio equivalente en RAM o VRAM según se cargue en CPU o GPU. No se da un desglose exacto de uso en memoria en la información disponible.
- Medición real en CPU: 20,85 tok/s en un Ryzen 9 5900X con ik_llama.cpp y decodificación especulativa MTP.
- GPU: la ficha no recomienda una GPU específica; el comando documentado es de CPU. Para GPU se sugiere la variante Cherry (GPU-GGUF) en lugar de este fichero.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; con ~34 GB no cabe íntegramente en tarjetas de 24 GB (RTX 4090) sin offload.
- Despliegue: llama.cpp (b12969 o superior), ik_llama.cpp, llama-server y aidevgen engine (v1.2.4+ para `--dld-profile exact_fast`, v1.2.6 recomendado).
- Ajustes de rendimiento del motor: variables `AIDEV_*` (p. ej. `AIDEV_RANGEKERN`, `AIDEV_HC_FAST`, `AIDEV_FUSED_GATE`, `AIDEV_GDN_STATE_DIRECT`, `AIDEV_SKIP_EMPTY`, `AIDEV_SMALLFOLDS`, `AIDEV_QSAHOIST`, `AIDEV_MASK_SKIP`, `AIDEV_AUTO_TOPOLOGY`, `AIDEV_SPEC_...`).
- Latencia y throughput en GPU: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Uso previsto | Estado de calidad |
|---|---|---|---|---|
| Yuzu (este) | GGUF CPU, Q4_K en los 6 grupos densos | aidevgen-community-license-1.0 | Investigación (variante fallida) | Falló puerta estadística y presupuesto KLD |
| Mango | GGUF CPU, `hc` en Q5_K | aidevgen-community-license-1.0 | Producción en CPU | Baseline aceptada (KL 0,099; 19,51–19,97 tok/s) |
| Cherry | GGUF GPU | aidevgen-community-license-1.0 | Producción en GPU | Aceptada |
| Kiwi | GGUF 1-bit | aidevgen-community-license-1.0 | Máxima compresión | No disponible su evaluación en esta ficha |
| Ternberry | GGUF ternario | aidevgen-community-license-1.0 | Compresión agresiva | No disponible su evaluación en esta ficha |
| Durian | GGUF sin censura | aidevgen-community-license-1.0 | Uso sin filtros | No disponible su evaluación en esta ficha |

Todos comparten base Qwen/Qwen4-35B-A3B (~56,4 B parámetros) y el mismo pipeline de cuantización de aidevgen; la diferencia clave entre Yuzu y Mango es el nivel de cuantización del grupo `hc`.

## Limitaciones y advertencias

- Variante fallida: el autor indica explícitamente que Yuzu no se recomienda para producción. No debe usarse en flujos de negocio ni en despliegues con usuarios finales.
- Calidad por debajo del presupuesto interno: KLD 0,1060 supera el umbral de ~0,10 y la puerta estadística de integración también falla (IC 95 % = -2,67).
- Solo inglés: el tag de idioma es `en`; no hay declaración de soporte multilingüe.
- Licencia restrictiva: aidevgen-community-license-1.0 (etiquetada `other`); su texto no se detalla en la información disponible, por lo que hay que revisar el fichero LICENSE antes de cualquier uso comercial.
- Requisito de versión del motor: los comandos emplean `--dld-profile exact_fast`, que necesita aidevgen engine v1.2.4 o superior; con motores anteriores hay que usar `exact`.
- Memoria de chat en 4 bits por defecto: desde v1.2.5, en perfiles distintos de `exact`, las respuestas pueden variar en redacción; para acercarse a un comportamiento más exacto hay que usar `--chat-bits 16` o fijar `-ctk f16 -ctv f16`.
- Riesgo de alucinación: no se documenta evaluación específica en esta ficha; al ser una cuantización agresiva de un modelo base, el comportamiento puede degradarse más que en las variantes aceptadas.
- Consumo: ~34 GB de ficheros en dos shards; no es práctico sin un equipo con memoria suficiente.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero se heredan los del modelo base Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado como `base_model` en la ficha)
- Variante Mango (CPU, baseline recomendada): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante Durian (sin censura): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Variante Ternberry (ternaria): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor aidevgen (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio de aidevgen: https://aidevgen.org
