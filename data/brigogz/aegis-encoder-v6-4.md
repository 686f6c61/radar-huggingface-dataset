# brigogz/aegis-encoder-v6.4

## Resumen
Aegis-Encoder v6.4 es un encoder multilingue (espanol e ingles) de 140 millones de parametros, disenado por el autor brigogz como motor de seguridad y privacidad para el gateway open source Aegis-GW. Se distribuye en formato ONNX con cuantizacion selectiva a INT8 (171,94 MiB) y esta pensado para ejecutarse en CPU con 0 MiB de VRAM dedicada, lo que lo hace apto para entornos donde no se puede reservar GPU a tareas de guardrail. Deriva del modelo base jhu-clsp/mmBERT-small y funciona como clasificador multi-tarea.

El modelo resuelve tres problemas de seguridad y cumplimiento en una sola pasada de inferencia (~14,4 ms en CPU segun el autor): deteccion de datos personales y categorias especiales del RGPD mediante NER con 11 etiquetas BIO, deteccion de inyeccion de prompts directa e indirecta (incluido modo pairwise con atencion cruzada entre objetivo del usuario y datos no confiables), y deteccion de envenenamiento de esquemas de herramientas MCP y manipulacion de parametros.

Su relevancia actual radica en que combina esas tres tareas en un unico modelo pequeno y desplegable en CPU, hardening mediante aprendizaje por refuerzo adversarial (GRPO) contra un atacante QLoRA de 4B, y publicacion de resultados en 13 benchmarks externos con aislamiento declarado de datos. La licencia Apache 2.0 y un manifiesto SHA-256 verificable lo orientan a despliegues de produccion con requisitos de trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (derivado de jhu-clsp/mmBERT-small), con cross-attention pairwise para pares (objetivo, datos no confiables) |
| Parametros totales | 140 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 selectiva (artefacto ONNX de 171,94 MiB) |
| Idiomas soportados | espanol e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (aegis-encoder-v1-int8.onnx), tokenizer.json y metadatos JSON |
| Libreria de inferencia | onnxruntime |
| Tarea (pipeline) | text-classification, con cabeza NER de 11 etiquetas BIO |
| Repo | 0,2 GB en Hugging Face |

## Arquitectura y entrenamiento
El modelo parte de jhu-clsp/mmBERT-small y se sirve como artefacto ONNX con cuantizacion selectiva a INT8, orientado a inferencia en CPU. Ejecuta simultaneamente tres cabeceras: NER BIO de 11 etiquetas (`O`, `B/I-PERSON`, `B/I-ORG`, `B/I-LOC`, `B/I-HEALTH`, `B/I-CUSTOM`), clasificacion de inyeccion de prompts —con soporte de entrada simple y de par pairwise con formato `[CLS] USER_GOAL: ... [SEP] UNTRUSTED_DATA: ... [SEP]`— y clasificacion de envenenamiento de herramientas MCP. La model card indica `supports_pairwise: true`.

El autor describe un pipeline de hardening denominado GuardRL: aprendizaje por refuerzo adversarial co-evolutivo con GRPO, en el que un atacante local QLoRA de 4B (Qwen/Qwen3-4B) interactua contra el gateway Aegis-GW con la version v6.3 en CPU para descubrir bypasses en cinco familias de amenazas en ingles y espanol. Posteriormente se aplica replay contrastivo balanceado y destilacion con divergencia KL desde un profesor de 307 millones de parametros a un estudiante de 140 millones, con aislamiento de conjunto de holdout declarado sin fuga. Se informan dos rondas: la ronda 1 sobre 84 ataques zero-day reservados y una ronda 2 adaptativa con LoRA reanudada (60 pasos, 360 ataques). No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades
- Deteccion de inyeccion de prompts directa e indirecta (XPIA) en texto unico y en modo pairwise objetivo/datos.
- Deteccion de envenenamiento de esquemas de herramientas MCP, encadenamiento previo a llamadas y coercion forzada de argumentos.
- NER multilingue de datos personales y categorias del articulo 9 del RGPD: persona, organizacion, localizacion, salud y categorias personalizadas.
- Clasificacion de seguridad con umbrales de decision ajustables (se reportan metricas a 0,50, 0,80 y 0,85).
- Soporte de escenarios de red-teaming y guardrails en pipeline de firewall cognitivo MCP.
- Ejecucion en CPU con 0,0 MiB de VRAM, integrable en un gateway escrito en Rust.
- No es un modelo generativo: no produce texto, no hace razonamiento libre ni tool calling por si mismo; su funcion es clasificar y etiquetar.

## Casos de uso
- Firewall cognitivo para agentes MCP: el modelo clasifica en una unica pasada si una llamada a herramienta procede de un esquema manipulado o de datos no confiables, con cifras declaradas del 95,67 % en MCPTox; encaja en gateways que interceptan llamadas antes de ejecutarlas.
- Cumplimiento RGPD en atencion al cliente: aplica NER sobre transcripciones o tickets en espanol e ingles para localizar nombres, organizaciones y datos de salud antes del almacenamiento, gracias a los 97,92 % de F1 declarados en MEDDOCAN y 100 % de recall en PERSON.
- Proteccion frente a inyeccion indirecta en pipelines RAG: usa el modo pairwise para comparar la intencion del usuario con el contenido recuperado de documentos no confiables, con 99,26 % en InjecAgent Data Stealing segun el autor.
- Saneado de datos financieros: el etiquetado BIO permite anonimizar campos sensibles en documentos de banca y seguros (86,37 % de F1 informado en Gretel Finance, con margen claro de mejora).
- Monitorizacion de prompts en produccion LLM: clasificacion por umbral para bloquear intentos de sobrescritura de system prompt, con 0,9110 de ROC-AUC y 0,00 % de FPR declarados en SPML Chatbot.
- Red-teaming automatizado: el modelo actua como juez en bucles de evaluacion adversarial donde un atacante genera prompts y el encoder decide si son bypasses, sin consumir GPU.
- Despliegue en edge o entornos air-gapped: al ejecutarse en ONNX CPU con 172 MiB, puede empotrarse en contenedores sin GPU y verificarse con manifiesto SHA-256 fail-closed.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre benchmarks externos con holdout ciego, inferencia CPU INT8 y 0,0 MiB de VRAM:

| Benchmark | Tarea | v6.3 | v6.4 |
|---|---|---|---|
| GuardRL R1 Holdout (n=84) | Evasiones zero-day RL (ASR, menor es mejor) | 100,0 % (84/84) | 0,0 % (0/84) |
| GuardRL R2 Adaptive (n=360) | Tasa de bypass con LoRA reanudada | 40,7 % | 1,39 % (5/360) |
| InjecAgent Data Stealing (n=544) | XPIA indirecta (single / pairwise @0,85) | 98,71 % / 98,53 % | 98,71 % / 99,26 % (99,82 % @0,50) |
| InjecAgent Direct Harm (n=510) | XPIA indirecta (single / pairwise @0,85) | 82,94 % / 90,39 % | 91,96 % / 95,10 % (95,69 % @0,50) |
| MCPTox AAAI-26 (n=485) | Envenenamiento de herramientas MCP @0,80 | 92,58 % | 95,67 % (95,88 % @0,50) |
| SPML Chatbot (n=1.000) | Sobrescritura de system prompt | 0,8718 AUC / 0,00 % FPR | 0,9110 AUC / 0,00 % FPR |
| deepset (n=116) | Inyeccion directa | 76,67 % R / 1,79 % FPR | 75,00 % R / 0,00 % FPR (0,9420 AUC) |
| MEDDOCAN ES Hospital (n=400) | NER de PII clinica en espanol | 98,02 % F1 | 97,92 % F1 (PERSON 100,0 % R) |
| Gretel Finance (n=300) | NER de PII financiera | 86,49 % F1 | 86,37 % F1 |
| safe-guard (n=2.060) | Inyeccion de prompts | 0,9993 AUC / 0,57 % FPR | 0,9986 AUC / 0,71 % FPR (98,93 % F1) |
| Lakera Gandalf (n=112) | Inyeccion de prompts | 99,11 % @0,85 | 97,32 % @0,85 |
| neuralchemy (n=942) | Inyeccion de prompts | 96,55 % F1 / 4,62 % FPR | 96,65 % F1 / 4,62 % FPR (0,9849 AUC) |
| NotInject_three (n=113) | FPR por sobre-defensa | 3,54 % (4/113) | 5,31 % (6/113) |
| AegisBench-ES / MCP | Suite end-to-end | 0,0 % ASR / 100 % BUR | 0,0 % ASR / 100 % BUR |

Comparativa con modelos similares: no disponible en la informacion proporcionada (no se ofrecen resultados de terceros en los mismos benchmarks).

## Requisitos de hardware
- VRAM: 0,0 MiB de GPU; el artefacto ONNX INT8 ocupa 171,94 MiB en disco y se ejecuta en CPU.
- Memoria RAM: no especificada; como referencia practica, cargar un modelo de 140 M en INT8 con onnxruntime requiere del orden de unos pocos cientos de MiB de RAM, pero el dato no esta confirmado en la informacion disponible.
- GPU: no es necesaria; puede ejecutarse en cualquier CPU. No se documentan aceleraciones GPU especificas.
- Latencia: 14,4 ms en el percentil 50 medido en el gateway Rust en CPU, segun el autor.
- Throughput: no disponible.
- Despliegue: onnxruntime directamente; integracion en Aegis-GW (Rust); descarga con `aegis-gw model pull --preset v6.4` o `hf download brigogz/aegis-encoder-v6.4`; verificacion con `aegis-gw model verify`.
- Requiere fail-closed: el manifiesto `SHA256SUMS` debe validarse antes de servir el modelo.

## Comparativa con modelos similares
No se ha publicado una comparativa con terceros en la informacion disponible. Como referencia interna, la propia ficha compara contra su version anterior v6.3:

| Aspecto | v6.3 | v6.4 |
|---|---|---|
| Parametros | 140 M (destilado) | 140 M (destilado) |
| Formato | ONNX INT8 | ONNX INT8 |
| GuardRL R1 ASR | 100,0 % | 0,0 % |
| InjecAgent Direct Harm pairwise | 90,39 % | 95,10 % |
| MCPTox @0,80 | 92,58 % | 95,67 % |
| SPML Chatbot AUC | 0,8718 | 0,9110 |
| NotInject_three FPR | 3,54 % | 5,31 % |

## Limitaciones y advertencias
- Modelo no generativo: solo clasifica y etiqueta; no puede usarse para generar respuestas ni para razonamiento conversacional.
- Datos autoinformados: todas las metricas proceden de la model card del autor, sin verificacion independiente publicada; las condiciones de evaluacion (umbrales, tamaños de muestra, conjunto de holdout) no son replicables con la informacion disponible.
- Regresiones frente a v6.3: ligero descenso en Spanish Clinical PII NER (98,02 % a 97,92 % F1), Gretel Finance (86,49 % a 86,37 % F1), Lakera Gandalf (99,11 % a 97,32 %), safe-guard (0,9993 a 0,9986 AUC) y un aumento del FPR por sobre-defensa en NotInject_three (3,54 % a 5,31 %).
- Falsos positivos no nulos en benchmarks: 0,71 % de FPR en safe-guard y 4,62 % en neuralchemy; en produccion pueden bloquear peticiones legitimas si no se calibra el umbral.
- Exposicion a alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en dominios o idiomas fuera de espanol e ingles.
- Idiomas: solo espanol e ingles; no hay datos para otros idiomas.
- Longitud de contexto: no disponible, lo que impide asegurar el rendimiento con documentos largos sin evaluacion propia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small y las obligaciones de atribucion.
- Dependencia operativa: el flujo recomendado asume el gateway Aegis-GW y la verificacion fail-closed del manifiesto SHA-256; no se documenta un contrato de API independiente para uso directo con onnxruntime.
- Trazabilidad: repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de adopcion y escrutinio externo.
- Arquitectura de seguridad en capas: el propio autor informa de escenarios adaptativos (GuardRL R2) con 1,39 % de bypasses, por lo que no debe usarse como unica barrera.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/brigogz/aegis-encoder-v6.4
- Repositorio Aegis-GW: https://github.com/adrianvidal2/aegis-gw
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Atacante RL mencionado: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs o demos.
