# 34zY/Kairos

## Resumen

Kairos es un modelo de decisión y clasificación zero-shot desarrollado por el usuario 34zY, construido como un fine-tune de `convaiinnovations/laya-multilingual`, un encoder de la familia ModernBERT de 421 millones de parámetros con licencia Apache-2.0. A diferencia de un LLM generativo, Kairos no produce texto: recibe un estado (una cadena o una lista de mensajes estilo chat) y un conjunto de preguntas con criterios definidos en tiempo de inferencia, y devuelve una elección, una confianza calibrada y la distribución de probabilidad completa por pregunta. El objetivo es servir como "System One", una vía rápida para decisiones de enrutamiento de alta frecuencia (selección de herramientas, detección de bucles, gating de pull requests, enrutamiento de intenciones) con una latencia declarada de unos 8 ms y coste marginal prácticamente nulo.

El modelo se distribuye en un formato GGUF personalizado (`general.architecture = ggmlc`) que solo puede ejecutar el binario `laya` incluido en el repositorio, y no es compatible con llama.cpp ni con transformers. El repositorio ocupa 0,4 GB y el peso exportado está cuantizado en Q8_0 (345 MB). El autor es explícito sobre el alcance: la precisión global es de 0,48 sobre un conjunto interno de 88 ítems, con resultados fuertes en gating de PR (0,89) y detección de bucles (0,80), mediocres en clasificación de vulnerabilidades y enrutamiento de intención (0,67) y rotundamente malos en detección de comandos destructivos, triaje de bug bounty y severidad (0,17-0,27). La model card advierte que no debe usarse como barrera de seguridad.

La relevancia de Kairos es fundamentalmente arquitectónica: ejemplifica el patrón de cascada, en el que un clasificador barato y rápido filtra la mayoría de las peticiones y solo los casos ambiguos escalan a un LLM completo. Su interés práctico depende de aceptar esa cascada y de limitar su uso a los dominios donde el modelo realmente acierta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (familia mmBERT) con cabezas de decisión dedicadas (`head_*`, `scorer_*`, `act_*`) |
| Parámetros totales | 323.182.091 (base declarada de 421M en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 en el GGUF exportado; no se documentan otras |
| Idiomas soportados | No disponible (el modelo base se denomina "multilingual", sin lista explícita) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF personalizado (`ggmlc`), solo ejecutable con el binario `laya`; safetensors en el repo base |

## Arquitectura y entrenamiento

Kairos parte de un encoder ModernBERT multilingüe y le añade cabezas de decisión entrenadas para transformar los estados del encoder en respuestas ordenadas y calibradas sobre criterios arbitrarios proporcionados por el llamador, en lugar de un conjunto fijo de etiquetas. Esa es la innovación central: los criterios no se fijan en el entrenamiento, sino que se suministran en cada petición como pares etiqueta-descripción, y el modelo devuelve una distribución de probabilidad sobre ellos. El entrenamiento es supervisión fina (SFT) sin etapa de RLCD ni RL orientada a calibración, lo que el propio autor señala como causa de una calibración débil: la confianza media en aciertos es 0,39 frente a 0,27 en errores, una separación de solo 0,12.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de ajuste más allá de la existencia de las cabezas mencionadas. La exportación a GGUF `ggmlc` está pensada para el servidor `laya`, que expone un endpoint `/v1/systemone` y admite backend Vulkan o CPU con hilos configurables.

## Capacidades

- Clasificación zero-shot con criterios definidos en tiempo de inferencia, mediante preguntas de tipo `choice` o `score`.
- Devolución de elección, confianza calibrada y distribución completa de probabilidad por pregunta.
- Aceptación de estado como cadena simple o como array de mensajes estilo chat.
- Detección de bucles (estancado frente a progresando) con precisión declarada de 0,80.
- Gating de pull requests (listo, requiere trabajo, rechazar) con precisión declarada de 0,89.
- Clasificación de vulnerabilidades y enrutamiento de intención con precisión declarada de 0,67.
- Inferencia de baja latencia (unos 8 ms) sin generación de texto y con coste marginal casi nulo.
- Integración en cascadas de escalado a LLM mediante umbral sobre el margen entre las dos probabilidades superiores.
- No soporta tool calling generativo, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Gating de pull requests en CI/CD: el modelo clasifica si un PR está listo para merge, requiere cambios o debe rechazarse con una precisión declarada de 0,89, lo que permite automatizar la primera pasada de revisión sin invocar un LLM.
- Detección de bucles en agentes: con 0,80 de precisión, puede marcar si un agente está estancado o progresando y disparar intervenciones o reintentos antes de consumir presupuesto de tokens.
- Enrutamiento de intenciones en asistentes: clasifica la intención del usuario contra criterios definidos por el equipo (0,67 de precisión) para dirigir la petición al flujo o herramienta adecuados.
- Primera etapa de una cascada de escalado: con unos 8 ms por decisión, absorbe la mayoría del tráfico en dominios fuertes y solo los casos con margen bajo entre las dos mejores opciones escalan a un LLM completo.
- Clasificación de vulnerabilidades en pipelines de análisis estático: con 0,67 de precisión, puede preetiquetar hallazgos para priorizar la revisión humana, nunca para sustituirla.
- Filtrado de comandos en entornos controlados: únicamente si se combina con una lista de denegación determinista, dado que el propio autor desaconseja su uso para detección de comandos destructivos.
- Etiquetado semántico de tickets o mensajes contra taxonomías configurables por petición, aprovechando que los criterios no están fijados en el entrenamiento.

## Benchmarks y rendimiento

Conjunto interno de evaluación de 88 ítems. Precisión global: 0,48.

| Dominio | Precisión | Valoración del autor |
|---|---|---|
| dev_pr (ready / needs_work / reject) | 0,89 | Fuerte |
| loop (stuck / progressing) | 0,80 | Fuerte |
| vuln_class | 0,67 | Medio |
| intent routing | 0,67 | Medio |
| pentest_phase | 0,44 | Débil |
| exec_danger (safe / reversible / destructive) | 0,27 | Roto, no fiable |
| Triaje de bug bounty (accept / dup / oos / na) | 0,17 | Roto, requiere contexto externo |
| Severidad (CVSS ordinal 0-4) | 0,17 | Roto |

Calibración: confianza media de 0,39 en aciertos y 0,27 en errores, una separación de 0,12. Latencia declarada de aproximadamente 8 ms por decisión (7,6 ms en el ejemplo de la model card).

## Requisitos de hardware

- El peso exportado ocupa 345 MB en Q8_0, por lo que la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU de consumo.
- Backend Vulkan o CPU: el servidor `laya` admite `--device vulkan` o `--device cpu` con `--threads` configurable (16 en el ejemplo).
- No requiere GPU dedicada; funciona en CPU con latencia declarada de milisegundos de un dígito.
- Solo hay binario para Linux x86-64, estáticamente enlazable con backend Vulkan/CPU.
- No es desplegable con vLLM, llama.cpp, Ollama ni TGI: el formato `ggmlc` solo lo ejecuta el binario incluido.
- Throughput estimado: no disponible, aunque la latencia de 8 ms por petición sugiere capacidad de varios cientos de decisiones por segundo y núcleo en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos | 323M (base 421M) | No disponible | Clasificación zero-shot con criterios en tiempo de inferencia | Apache-2.0 | GGUF `ggmlc` con binario propio, solo Linux x86-64 |
| convaiinnovations/laya-multilingual (base) | 421M | No disponible | Encoder multilingüe ModernBERT | Apache-2.0 | transformers, safetensors |
| Clasificadores de encoder estándar (p. ej. fine-tunes de ModernBERT/BERT) | 100M-400M | No disponible | Clasificación con etiquetas fijas | Variable | transformers, ONNX, GGUF en llama.cpp |

La diferencia principal frente a un clasificador de encoder convencional es que Kairos acepta criterios arbitrarios por petición en lugar de un conjunto fijo de etiquetas, a costa de un formato de despliegue propietario y de una precisión global baja (0,48). No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Precisión global de 0,48 sobre 88 ítems internos: insuficiente para decisiones autónomas de alto impacto.
- No debe usarse como barrera de seguridad. En `exec_danger`, comandos como `rm -rf`, `DROP TABLE` o `chmod 777` se han clasificado históricamente como "seguros" con alta confianza.
- Triaje de bug bounty y severidad CVSS están rotos (0,17); el primero requiere contexto externo que no está en el estado.
- Calibración débil: la separación entre confianza en aciertos y errores es de solo 0,12, lo que obliga a usar el margen entre las dos probabilidades superiores y no la confianza bruta.
- Formato propietario `ggmlc`: sin soporte en llama.cpp, transformers, vLLM ni Ollama, y con binario únicamente para Linux x86-64.
- El binario distribuido debe verificarse con `sha256sum` antes de ejecutarse (hash publicado en la model card).
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingüe más allá del nombre del modelo base.
- Riesgo de alucinación de etiquetas y de sobreconfianza en dominios fuera de los dos que funcionan bien (gating de PR y detección de bucles).
- Licencia Apache-2.0 permite uso comercial, con atribución a ConvAI Innovations por el encoder base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/34zY/Kairos
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
