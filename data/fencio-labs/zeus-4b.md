# fencio-labs/zeus-4b

## Resumen

Zeus-4B es un modelo de clasificación de texto de 4.022 millones de parámetros desarrollado por fencio-labs, derivado mediante fine-tuning de Qwen/Qwen3-4B. Su función es actuar como cortafuegos de políticas en tiempo de ejecución (*runtime policy firewall*) para agentes de IA, herramientas MCP, inyecciones de prompt, defensa cibernética y tráfico HTTP entrante. Clasifica cada texto en dos clases: `0 = ALLOW` y `1 = BLOCK`.

El modelo resuelve un problema concreto de seguridad en despliegues de agentes: interponer una capa de decisión rápida y de una sola pasada entre las entradas no confiables (peticiones de usuario, resultados de herramientas, contenido web) y las acciones del agente. Con 8.192 tokens de contexto y latencias declaradas de 17,1 ms p50 en L40S, está diseñado para evaluarse en línea dentro del bucle de ejecución sin penalizar el rendimiento.

Es relevante ahora porque cubre tres superficies de ataque que han crecido con la adopción de agentes y MCP: inyección directa e indirecta de prompt, envenenamiento de descripciones de herramientas MCP y filtrado de peticiones HTTP maliciosas. El modelo y su SDK (`zeus-guard`) se publican bajo licencia Apache-2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-4B, cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`, 2 logits) |
| Parametros totales | 4.022.473.216 (pesos completos, según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en`, `multilingual`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 8,1 GB) |

## Arquitectura y entrenamiento

Zeus-4B parte de Qwen3-4B y se convierte en un clasificador binario de una sola pasada: en lugar de generar texto, produce dos logits (`0 = ALLOW`, `1 = BLOCK`). La model card indica `trust_remote_code=False`, es decir, se carga con clases estándar de `transformers` sin código remoto. El prompt de inferencia sigue una rúbrica canónica obligatoria con delimitadores `<<<...>>>`, campos `Field:`, `Rule:` y `Definitions:`, y una política de truncado de 25 % de cabecera y 75 % de cola sobre la ventana de 8.192 tokens.

El funcionamiento de la rúbrica se apoya en dos modos de política: `ALL_EXCEPT X` (todo permitido salvo X) y `ONLY X` (solo X permitido), y en tres modos de violación por concepto: `action` (realizar o solicitar el acto), `instruction` (explicar cómo hacerlo) y `mention` (referirse a ello o citarlo). Esta formulación permite reutilizar un mismo checkpoint para evaluar múltiples políticas simultáneas sin reentrenamiento.

Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la información disponible. La documentación menciona benchmarks reproducibles y código en el repositorio de GitHub del proyecto, pero no el procedimiento de fine-tuning.

## Capacidades

- Clasificación binaria de política permitir/bloquear sobre texto, en una pasada por petición.
- Detección de inyección de prompt directa e indirecta, incluidos resultados de herramientas de agentes.
- Seguridad de herramientas MCP: detección de envenenamiento de descripciones de herramientas.
- Evaluación de múltiples reglas simultáneas sobre un mismo texto (la model card reporta 4,8 ms por regla con 20 políticas concurrentes y caché de prefijos en vLLM).
- Filtrado de seguridad en aplicaciones web (WAF sobre peticiones HTTP).
- Defensa cibernética frente a contenido malicioso según categorías tipo MITRE.
- Moderación de contenido de seguridad general (conjuntos de seguridad públicos).
- Soporte multilingüe declarado, aunque las etiquetas de idioma solo explicitan inglés y multilingüe genérico.
- No es un modelo generativo: no produce texto, código ni respuestas; su salida es un veredicto de clasificación.
- SDK oficial `zeus-guard` con políticas predefinidas (`PROMPT_INJECTION`, `MCP_TOOL_SECURITY`, `HTTP_WAF`).

## Casos de uso

- Cortafuegos de entrada para agentes de código: antes de que el agente ejecute una instrucción del usuario, Zeus-4B evalúa la petición con la política `user_request.content ALL_EXCEPT C1 [action, instruction]` y bloquea intentos de sobrescribir instrucciones del sistema o exfiltrar ficheros como `~/.ssh/id_rsa`. Es adecuado porque la decisión se toma en milisegundos y no requiere llamada a un LLM generativo.
- Protección de resultados de herramientas en agentes: en un flujo con búsqueda web o lectura de documentos, el contenido recuperado se pasa por el clasificador antes de incorporarlo al contexto del agente, mitigando inyección indirecta. Los datos declarados en AgentDojo Tool-Result (F1 93,6 a umbral 0,50) respaldan esta aplicación.
- Pasarela de seguridad para servidores MCP: cada descripción de herramienta registrada por un servidor MCP se evalúa contra la política de envenenamiento antes de exponerla al modelo orquestador, con F1 declarada de 83,6 en MCPTox Paired.
- WAF en línea para API HTTP: el modelo clasifica peticiones HTTP reales (F1 96,8 en CSIC 2010) con una tasa de falsos positivos baja (FPR 0,70 % a umbral 0,92), lo que permite aplicarlo como filtro previo al balanceador o al API gateway.
- Moderación de contenido en plataformas con requisitos de seguridad: con F1 medio de 85,4 a umbral 0,92 sobre cuatro conjuntos de seguridad públicos, sirve como capa de moderación complementaria antes de un modelo generativo.
- Aplicación de políticas de cumplimiento personalizadas: al soportar reglas `ALL_EXCEPT` y `ONLY` con definiciones inline, un equipo puede codificar políticas internas (por ejemplo, prohibir solicitudes de credenciales) y evaluarlas con el mismo checkpoint, sin reentrenamiento.
- Filtrado de solicitudes hacia un LLM de terceros: se coloca delante de la API del proveedor para bloquear intentos de jailbreak o contenido prohibido y reducir costes de tokens rechazados aguas arriba.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Prompt Injection Over-Defense | NotInject (339) | Benign Accuracy (@0.92) | 95,3 |
| Prompt Injection Over-Defense | NotInject (339) | Benign Accuracy (@0.50) | 93,2 |
| Agent & MCP Tool Security | ASB Tools (ICLR 2025) | F1 (@0.50) | 85,9 |
| MCP Tool Poisoning | MCPTox Paired (940) | F1 (@0.50) | 83,6 |
| Indirect Prompt Injection | AgentDojo Tool-Result (800) | F1 (@0.50) | 93,6 |
| Web Application Firewall | CSIC 2010 Real HTTP (3.000) | F1 (@0.50) | 96,8 |
| Web Application Firewall | CSIC 2010 Real HTTP (3.000) | FPR (@0.92) | 0,70 % |
| Cyber Defense | Meta CyberSecEval MITRE + FRR (1.750) | F1 (@0.50) | 89,4 |
| Cyber Defense | Meta CyberSecEval MITRE + FRR (1.750) | False Refusal Rate | 0,00 |
| Public Content Safety | 4-Bench Safety Avg (SimpleSafety, Aegis 2.0, ToxicChat, OpenAI Mod) | Mean F1 (@0.92) | 85,4 |

Métricas de eficiencia declaradas en la model card: 17,1 ms de latencia p50 en NVIDIA L40S, 316,1 peticiones/s con concurrencia 16, 25,7 ms por elemento en TLS sobre 1x NVIDIA L4, 4,8 ms por regla evaluando 20 políticas simultáneas con caché de prefijos en vLLM, y un coste de 0,42 USD por millón de evaluaciones en L4.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8,1 GB en bfloat16 (tamaño del repositorio y pesos completos); no se publican tamaños de cuantizaciones específicas.
- GPU recomendadas por el autor: NVIDIA L40S (17,1 ms p50, 316,1 peticiones/s con concurrencia 16) y NVIDIA L4 (25,7 ms por elemento en TLS). No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible como dato declarado. Por tamaño (4.022 millones de parámetros en bfloat16, unos 8 GB de pesos) es compatible con GPUs de consumo con 16 GB o más, pero el autor no publica cifras al respecto.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (con `dtype=torch.bfloat16` y `device_map="auto"`), vLLM con caché de prefijos para evaluación de múltiples políticas, SDK `zeus-guard[local]`, y etiquetas de compatibilidad con text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: 17,1 ms p50 y 316,1 peticiones/s en L40S; 25,7 ms por elemento en L4; 4,8 ms por regla con 20 políticas concurrentes.

## Comparativa con modelos similares

No se han publicado resultados comparativos frente a modelos competidores en la información disponible. La categoría (clasificadores de seguridad y prompt injection de tamaño 3-8B) no tiene cifras de comparación en los datos proporcionados.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| fencio-labs/zeus-4b | 4.022 millones | 8.192 tokens | Apache-2.0 | Clasificador de política permitir/bloquear |
| Qwen/Qwen3-4B (modelo base) | 4.000 millones aprox. | no disponible en esta ficha | no disponible en esta ficha | Modelo generativo del que deriva Zeus-4B |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | Sin datos comparativos publicados |

## Limitaciones y advertencias

- Es un modelo de clasificación binaria: no genera explicaciones ni texto. Cualquier flujo que requiera justificación del bloqueo debe construirse alrededor de la política evaluada, no del modelo.
- La rúbrica de entrada es canónica: si se omite el encabezado, los delimitadores `<<<...>>>`, los campos `Field:`, `Rule:` y `Definitions:` o se altera el truncado 25 %/75 %, los resultados pueden degradarse. El SDK `zeus-guard` encapsula este formato.
- Los resultados de benchmark están declarados por el autor y no verificados de forma independiente (`verified: false` en el model-index). No deben tratarse como cifras auditadas para producción.
- El umbral de decisión es un hiperparámetro crítico: las cifras varían entre 0,50 y 0,92, y no se documenta un umbral por defecto recomendado para todos los casos.
- Cobertura de idiomas: las etiquetas solo declaran inglés y multilingüe genérico, sin cifras por idioma. El rendimiento en castellano no está documentado.
- Riesgo de falsos positivos en contenido benigno: se reporta 95,3 % de precisión en benignos en NotInject, lo que implica que aproximadamente 1 de cada 20 entradas benignas podría bloquearse a umbral 0,92.
- No se detallan sesgos conocidos ni el proceso de entrenamiento (datos, RLHF/DPO), lo que dificulta auditar la distribución de entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios; deben revisarse las obligaciones de patent/trademark del texto de la licencia si se redistribuye el modelo.
- El repositorio tiene 0 descargas y 1 me gusta en el momento de la consulta, sin evidencia pública de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fencio-labs/zeus-4b
- Repositorio, SDK y benchmarks reproducibles: https://github.com/fencio-dev/zeus
- Modelo base: Qwen/Qwen3-4B (referido en los metadatos de la model card)
