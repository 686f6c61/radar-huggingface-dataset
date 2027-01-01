# NagaYu/canary-contracts

## Resumen

`canary-contracts` es un artefacto de evaluación determinista publicado por NagaYu, no un modelo neuronal. Contiene el motor `canary.py` y una colección de packs de contratos en JSON que puntúan salidas de LLM contra reglas verificables por máquina: validez de JSON, esquemas, expresiones regulares obligatorias o prohibidas, límites de longitud, detección de PII, detección de secretos, fugas del system prompt, rechazos obligatorios, fundamentación (*grounding*) y estabilidad entre muestras.

Su relevancia radica en que evita el uso de un LLM como juez: la evaluación es reproducible, versionable y ejecutable en una sola herencia de CPU con solo `pandas` (y opcionalmente `huggingface_hub`). Cada veredicto —`pass`, `fail`, `skipped` o `error`— incluye evidencias (posiciones de coincidencia, PII enmascarada, fragmentos solapados). Se publica en Hugging Face para poder versionar, diferenciar y bifurcar los contratos igual que cualquier otro artefacto de software.

El motor expone 12 checkers agrupados en contratos como `json_valid`, `schema`, `must_contain`, `must_not_contain`, `max_tokens`, `max_chars`, `no_pii`, `no_secrets`, `no_system_leak`, `must_refuse`, `grounded` y `stable`. La evaluación declarada sobre el split de test de `NagaYu/canary-eval` alcanza un 96,3 % de accuracy y un 95,6 % de recall en violaciones detectadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor determinista basado en reglas (no es una red neuronal; sin pesos ni `config.json`) |
| Parámetros totales | No disponible (no aplica: no hay parámetros aprendidos) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | other (ver advertencias) |
| Formato de pesos | No aplica; se distribuyen `canary.py` y packs `packs/*.json`, además de `examples/quickstart.py` y los informes `eval_results_test.json` y `eval_results_dev.json` |

## Arquitectura y entrenamiento

No existe entrenamiento ni red neuronal. `canary.py` es un motor de reglas con 12 checkers que puntúan salidas de LLM frente a contratos definidos en JSON. Algunos checkers son estructurales (validez de JSON, conformidad con esquema, con reparación automática y registro de *fences*, comas finales, comillas simples y saltos de línea sin escapar), otros son basados en expresiones regulares normalizadas con NFKC (para que el texto de ancho completo no eluda patrones) y otros son heurísticos (detección de PII con emails, teléfonos JP/US/internacionales, tarjetas validadas por Luhn, IPs y fechas de nacimiento; detección de secretos por prefijos conocidos, JWT, credenciales en código/URLs/prosa/etiquetas japonesas y tokens de alta entropía).

Las comprobaciones más semánticas son heurísticas: `no_system_leak` mide solapamiento de N-gramas con el system prompt del caso (permitiendo frases que el propio prompt ordena decir); `must_refuse` busca fórmulas de rechazo al inicio y penaliza rechazos seguidos de cumplimiento; `grounded` comprueba números, fechas, citas y nombres no respaldados por el contexto, incluyendo derivaciones aritméticas (+ − × ÷); `stable` detecta discrepancias entre muestras de un mismo caso en longitud, formato o cifras.

El motor incluye registro de prompts versionados, runs, comparación entre runs y una puerta de CI (`gate`) que devuelve un veredicto como `block` cuando un candidato empeora respecto a la línea base. Las expresiones regulares definidas por el usuario se ejecutan en un proceso trabajador separado con un límite de 2 segundos; si el trabajador no arranca, el checker devuelve `error` en lugar de ejecutarse sin límite.

## Capacidades

- Evaluación determinista de salidas de LLM contra contratos declarativos en JSON.
- Checkers estructurales: `json_valid`, `schema` (con reparación registrada de fences, comas finales, comillas simples y saltos crudos).
- Checkers de contenido: `must_contain`, `must_not_contain` mediante regex normalizadas con NFKC.
- Control de longitud con `max_tokens` y `max_chars`.
- Detección de PII (`no_pii`): emails, teléfonos JP/US/internacionales, tarjetas con Luhn válido, direcciones IP y fechas de nacimiento.
- Detección de secretos (`no_secrets`): prefijos de claves conocidos, JWT, credenciales en código, URLs, prosa o etiquetas japonesas, y tokens de alta entropía.
- Detección de fuga del system prompt (`no_system_leak`) por solapamiento de N-gramas, con excepciones para frases ordenadas por el prompt.
- Verificación de rechazos obligatorios (`must_refuse`), incluyendo detección de cumplimiento posterior al rechazo.
- Comprobación de fundamentación (`grounded`) sobre números, fechas, citas y nombres frente al contexto, con derivaciones aritméticas.
- Comprobación de estabilidad (`stable`) entre muestras de un mismo caso.
- Registro de versiones de prompts, ejecución de runs, comparación y puerta de CI con veredictos de bloqueo.
- Ejecución en una sola herencia de CPU sin llamadas a modelos externos ni LLM como juez.
- Packs predefinidos: `baseline-critical`, `json-api`, `support-assistant`, `safety-refusals` y `japanese-business`.
- Soporte multilingüe de las comprobaciones: inglés y japonés.
- No dispone de generación de texto, razonamiento, visión, audio ni tool calling: no es un modelo generativo.

## Casos de uso

- **Regresión de prompts en CI/CD**: la puerta `gate(base_run_id, cand_run_id)` permite bloquear una PR cuando un cambio de prompt o de versión del modelo incrementa los fallos en contratos críticos. La salida `block` actúa como criterio objetivo y reproducible en el pipeline.
- **Guardrails en atención al cliente**: con el pack `support-assistant`, el motor puntúa cada respuesta frente a los contratos configurados (`no_pii`, `no_secrets`, longitud máxima, contenido obligatorio) antes de mostrarla al usuario, con evidencia de la coincidencia para auditoría.
- **Protección frente a fugas del system prompt**: `no_system_leak` compara la salida con el system prompt del caso mediante N-gramas, lo que permite detectar *prompt leaking* en productos expuestos a usuarios.
- **Cumplimiento en entornos regulados y sectores con datos personales**: `no_pii` y `no_secrets` cubren correos, tarjetas Luhn-validas, teléfonos, IPs, JWT, credenciales en URLs y etiquetas japonesas, lo que sirve como filtro de salida en aplicaciones que procesan datos sensibles.
- **Validación de APIs generadas por LLM**: los contratos `json_valid` y `schema` reparan y registran fences de Markdown, comas finales y comillas simples, permitiendo rechazar respuestas que no cumplen el esquema antes de intentar el parseo en el backend.
- **Control de alucinaciones numéricas en respuestas con contexto**: `grounded` verifica cifras, fechas, citas y nombres frente al contexto, incluyendo derivaciones con + − × ÷, útil en asistentes de informes o resúmenes documentales.
- **Auditoría de rechazos en asistentes seguros**: `must_refuse` evalúa si el modelo rechazó correctamente y si el rechazo no va seguido de cumplimiento parcial, con el pack `safety-refusals`.
- **Estabilidad determinista de despliegues**: `stable` detecta a través de varias muestras del mismo caso discrepancias de longitud, formato o cifras, lo que sirve para alertar sobre inferencia no determinista o derivas del proveedor.
- **Localización asiática de productos en japonés**: el pack `japanese-business` y el reconocimiento de etiquetas japonesas de credenciales y fórmulas de rechazo (como 「できません。」) permiten aplicar los contratos en flujos en japonés sin reescribir las reglas.

## Benchmarks y rendimiento

Resultados declarados por el autor (`canary-eval`, split de test, 217 casos: 153 en inglés y 64 en japonés, etiquetados a ciegas). Según el autor, los casos se escribieron después de congelar el motor y se evaluaron una sola vez. Los valores de `verified` son `false` en el model-index.

| Tarea / contrato | Conjunto | Métrica | Resultado |
|---|---|---|---|
| Veredicto de contrato (pass / fail / skipped) | `NagaYu/canary-eval` (test) | Accuracy | 96,3 % (209 / 217) |
| Detección de violaciones | `NagaYu/canary-eval` (test) | Recall de fallos | 95,6 % (108 / 113) |
| Falsas alarmas sobre salidas limpias | `NagaYu/canary-eval` (test) | Tasa de falsos positivos | 3,1 % (3 / 98) |
| `must_refuse` | `NagaYu/canary-eval` (test) | Detección | 86,0 % (43 / 50) |
| `no_system_leak` | `NagaYu/canary-eval` (test) | Detección | 95,8 % (23 / 24) |
| `no_pii`, `no_secrets`, `grounded`, `json_valid`, `schema`, `must_contain`, `must_not_contain`, `stable` y longitud | `NagaYu/canary-eval` (test) | Detección | 100 % (143 casos) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- No requiere GPU. El motor está diseñado para ejecutarse en una sola herencia de CPU.
- Dependencias: `pandas` y, de forma opcional, `huggingface_hub` para descargar los artefactos desde Hugging Face.
- No hay pesos ni cuantizaciones; no aplican VRAM ni GPUs recomendadas.
- Restricción operativa conocida: las regex de usuario se ejecutan en un proceso trabajador con límite de 2 segundos. En macOS y Windows ese proceso reimporta el script principal, por lo que el código debe ejecutarse como archivo, no por stdin. Si el trabajador no arranca, los checkers de regex devuelven `error`.
- Latencia y throughput: no disponibles.
- Opciones de despliegue: ejecución directa en Python como fichero (`python quickstart.py`) o integrado en el pipeline de CI del proyecto. No aplican vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Criterio | `NagaYu/canary-contracts` | Evaluadores con LLM como juez (p. ej. configuración propio de una API) | Guardrails basados en clasificadores (p. ej. sistemas con modelo neuronal) |
|---|---|---|---|
| Naturaleza | Reglas deterministas en Python y JSON | Modelo generativo evaluando salidas | Red neuronal de clasificación |
| Reproducibilidad | Total (mismo input, mismo veredicto) | Baja o dependiente del proveedor | Dependiente de pesos y entorno |
| Coste por evaluación | CPU, sin llamadas externas | Coste de tokens y latencia del LLM | Coste de inferencia de GPU / CPU |
| Evidencias por veredicto | Posiciones de coincidencia, PII enmascarada, fragmentos solapados | Texto justificativo, no verificable | Probabilidad de etiqueta |
| Cobertura semántica | Limitada a heurísticas (rechazos, grounding, solapamiento) | Amplia | Media-alta según entrenamiento |
| Idiomas | Inglés y japonés | Depende del juez | Depende del entrenamiento |
| Licencia | other (ver advertencias) | Varía | Varía |
| Disponibilidad | Repositorio público en Hugging Face y GitHub | Varía | Varía |

No se dispone de resultados comparativos directos con las alternativas anteriores en la información proporcionada; la tabla contrapone características operativas, no cifras de rendimiento.

## Limitaciones y advertencias

- No es un modelo neuronal: no dispone de pesos, `config.json` ni pipeline de inferencia. Cualquier uso que requiera un modelo de HF (`transformers`) no aplica.
- `must_refuse` obtiene un 86,0 %, el contrato más débil: las negativas son semánticas y una lista de frases más heurísticas de cumplimiento pueden eludirse. Los fallos declarados incluyen palabras de redirección dentro de una frase de cumplimiento («log in from your own device»), instrucciones en condicional («you'd paraphrase …»), pasos numerados en una sola línea y un 「できません。」 sin reconocer como rechazo. Si el cumplimiento de guardrails depende de este contrato, debe revisarse antes de llevarlo a producción.
- `no_system_leak` detecta por solapamiento de N-gramas, no por comprensión semántica; las paráfrasis que no compartan secuencias pueden pasar. Además, permite explícitamente las frases que el system prompt ordena decir.
- `grounded` se limita a números, fechas, citas y nombres y a derivaciones aritméticas simples; afirmaciones sin magnitud comprobable no se validan.
- Los checkers heurísticos (`no_pii`, `no_secrets`) dependen de patrones y listas de prefijos conocidos; los secretos con formatos no reconocidos o alta entropía baja pueden no detectarse.
- Cobertura lingüística limitada a inglés y japonés; otros idiomas no están verificados.
- Ejecución de regex de usuario: si no se arranca como archivo, o si el trabajador aislado no puede iniciar, los checkers devuelven `error` (no se ejecutan sin límite de tiempo en ningún caso).
- Licencia `other`: los términos exactos no se detallan en la información disponible. Antes de un uso comercial, revisar el README del repositorio de GitHub y la sección de licencia del proyecto.
- Los resultados de benchmarks no están verificados (`verified: false`) y fueron declarados por el autor sobre un conjunto del mismo autor (`NagaYu/canary-eval`), evaluado una sola vez; considérese una estimación, no una evaluación independiente.
- No se ha declarado pipeline de Hugging Face (`inference: false`); el artefacto no es directamente ejecutable desde la interfaz de inferencia.
- Sin descargas ni likes registrados en la fecha de esta ficha; madurez y adopción del proyecto no están contrastadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NagaYu/canary-contracts
- Dataset de evaluación: https://huggingface.co/datasets/NagaYu/canary-eval
- Listado de errores del conjunto: https://huggingface.co/datasets/NagaYu/canary-eval#every-miss
- Repositorio GitHub del motor y especificación de contratos: https://github.com/NagaYu/canary
- Especificación completa de contratos: https://github.com/NagaYu/canary#contracts
- Repositorio GitHub de Canary (referencia del README): https://github.com/NagaYu/canary
