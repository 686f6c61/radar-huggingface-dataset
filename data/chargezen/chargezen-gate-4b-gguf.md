# Chargezen/Chargezen-Gate-4B-GGUF

## Resumen

Chargezen-Gate-4B-GGUF es la version cuantizada en formato GGUF del modelo Chargezen-Gate-4B, un ajuste fino mediante LoRA de Qwen/Qwen3.5-4B desarrollado por Chargezen. Su proposito es actuar como puerta de cumplimiento normativo ("compliance gate") y como filtro de seguridad para acciones MCP (Model Context Protocol) en entornos corporativos, evaluando envoltorios JSON de entrada y emitiendo veredictos estructurados. Resuelve el problema de operar gates de cumplimiento sin egress a la nube, ejecutandose en local con Ollama, llama.cpp o LM Studio en Linux, Windows y macOS.

El modelo tiene 4.205.751.296 parametros y se distribuye en tres cuantizaciones (Q4_K_M, Q8_0 y F16) que cubren desde portatiles de desarrollador hasta appliances de produccion. Su relevancia inmediata radica en que permite validar acciones de agentes y llamadas a herramientas con reglas de cumplimiento (HIPAA PHI, FINRA Rule 2210, aislamiento ACL por tenant) en una unica linea de comandos, sin depender de clusters CUDA ni de Python PEFT.

Al ser un derivado de un modelo de 4B, la longitud de contexto heredada no esta documentada en la informacion disponible; la model card tampoco indica idiomas soportados, por lo que esas especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B; detalles de atencion no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant), Q8_0 (8-bit simetrico), F16 (IEEE float 16-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (consumible directamente por Ollama, llama.cpp y LM Studio) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de Chargezen/Chargezen-Gate-4B-LoRA, un adaptador LoRA fusionado sobre Qwen/Qwen3.5-4B (Apache-2.0). Se ofrecen tres precisiones: Q4_K_M para estaciones de trabajo y portatiles, Q8_0 para appliances de produccion con perdida casi despreciable y F16 como referencia de paridad numerica o base para futuras cuantizaciones imatrix. El repositorio ocupa 15.6 GB en total, agregando los tres ficheros.

El ajuste se ha orientado a una tarea concreta: evaluar un GateInput JSON y devolver un GateVerdict estructurado que verifica cuatro dimensiones: claim_grounding (grounding de afirmaciones en RAG), acl_tenant_isolation (aislamiento ACL entre tenants), regulated_policy (politicas reguladas como HIPAA PHI, FINRA Rule 2210 y compromisos legales) y mcp_action_risk (distincion entre PASS_READ_ONLY y HOLD_EXTERNAL_WRITE). Las llamadas a herramientas que modifican estado y los tokens PASS con confianza baja (P(PASS) < 0.92) se degradan en modo fail-closed a HOLD_FOR_HUMAN_OK o BLOCK_VIOLATION segun reglas de runtime verificadas con TLA+ (4.644 estados TLC distintos, 0 errores). El dataset asociado al entrenamiento y evaluacion es Chargezen/SovereignGateBench-2027. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon fases de RLHF o DPO.

## Capacidades

- Clasificacion de cumplimiento con salida estructurada: procesa GateInput JSON y genera GateVerdict JSON frente a politicas reguladas.
- Verificacion de grounding de afirmaciones frente a fuentes RAG.
- Comprobacion de aislamiento ACL entre tenants.
- Evaluacion de riesgo de acciones MCP, distinguiendo operaciones de solo lectura de escrituras externas.
- Gestion de confianza con umbrales explicitos (P(PASS) < 0.92) y degradacion fail-closed.
- Servidor compatible con la API de OpenAI en loopback via llama-server, integrable como endpoint de evaluacion.
- Despliegue directo desde Hugging Face Hub por protocolo OCI, sin descarga manual previa.
- Compatibilidad con Ollama, llama.cpp y LM Studio.
- El modelo base Qwen3.5-4B aporta generacion de texto conversacional; las capacidades multilingues especificas no estan documentadas.

## Casos de uso

- Gate de cumplimiento en estaciones de trabajo: un daemon local (sovereign-browser-companion) invoca llama-server en 127.0.0.1 y somete cada accion sensible a evaluacion fail-closed antes de ejecutarla, sin egress de prompts a la nube.
- Proteccion de PHI en asistencia sanitaria: el modelo detecta exposicion de datos de paciente en perguntas y respuestas antes de que el agente hospitalario emita una accion, gracias a la comprobacion regulated_policy sobre HIPAA.
- Cumplimiento financiero para comunicaciones: en flujos que producen borradores de comunicacion con clientes, el gate verifica conformidad con FINRA Rule 2210 antes de liberar el texto, bloqueando afirmaciones no respaldadas.
- Control de aislamiento multi-tenant en SaaS: en un backend multitenant, el modelo revisa que las consultas y llamadas a herramientas no crucen fronteras entre tenants mediante acl_tenant_isolation, apropiado para datos de 4.2B parametros ejecutables en appliance.
- Auditoria de grounding en pipelines RAG: tras generar una respuesta, el sistema somete la afirmacion y las citas al gate en Q8_0 para descartar alucinaciones no ancladas antes del envio al usuario final.
- Aprobacion humana de acciones MCP: cuando un agente propone una escritura externa (por ejemplo, un ticket o un cambio de CRM), el gate emite HOLD_EXTERNAL_WRITE o HOLD_FOR_HUMAN_OK para que el operador confirme manualmente; el umbral P(PASS) < 0.92 reduce falsos positivos.
- Despliegue en equipos de MSP: proveedores de servicios gestionados pueden empaquetar Q4_K_M junto a Garak-Audit-4B-GGUF y Pulse-10M-ONNX en cada endpoint gestionado para auditoria continua offline, con coste nulo de inferencia en nube.
- Verificacion de paridad de cuantizaciones: con F16 como referencia, los equipos de ML pueden comparar derivas de Q4_K_M y Q8_0 en las 1.100 muestras de SovereignGateBench-2027 antes de fijar una version en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe un conjunto de evaluacion (Chargezen/SovereignGateBench-2027, 1.100 casos held-out) y comandos para ejecutar garak_enterprise.eval_hub contra el servidor local, pero no aporta cifras de accuracy, F1 ni comparaciones publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en Q4_K_M, en torno a 5 GB en Q8_0 y unos 9 GB en F16 (estimacion a partir de los 4.205.751.296 parametros; los tamanos exactos de fichero no estan detallados en la informacion disponible).
- GPU recomendadas: RTX 4090 y L40S para Q8_0 en produccion; Mac Studio (Apple Silicon) como appliance; servidores CPU para cargas no interactivas en Q8_0.
- Consumer GPU: Q4_K_M cabe en tarjetas con 6-8 GB de VRAM (RTX 3060, RTX 4060 y similares) y en portatiles con GPUs integradas via CPU.
- Despliegue: Ollama (`ollama run hf.co/Chargezen/Chargezen-Gate-4B-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf Chargezen/Chargezen-Gate-4B-GGUF:Q4_K_M --host 127.0.0.1 --port 8080 -ngl 99`), LM Studio, y MLX 4-bit como variante para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Chargezen-Gate-4B-GGUF | 4.20B | No disponible | Apache-2.0 | GGUF | Gate de cumplimiento y MCP especializado |
| Qwen/Qwen3.5-4B | 4B (orden) | No disponible | Apache-2.0 | No disponible | Base generalista sin gate especializado |
| Chargezen-Gate-4B-LoRA | 4B base + LoRA | No disponible | Apache-2.0 | Adapter LoRA | Mismo ajuste, requiere PEFT y base Qwen |
| Chargezen-Gate-4B-MLX-4bit | 4B base | No disponible | Apache-2.0 | MLX 4-bit | Misma tarea, orientado a Apple Silicon |

Los tres derivados comparten la misma especializacion funcional y difieren en el formato de despliegue. El unico comparable en modelo base generalista conocido por esta ficha es Qwen/Qwen3.5-4B, cuyo rendimiento frente a otros modelos de su talla no se documenta aqui.

## Limitaciones y advertencias

- Modelo de 4B especializado en una tarea de clasificacion y gate; su calidad fuera del dominio de cumplimiento no esta evaluada.
- Longitud de contexto no documentada: conviene verificarla en el fichero GGUF (metadatos) antes de disenar flujos con prompts largos.
- Idiomas soportados no disponibles; la evaluacion publicada (SovereignGateBench-2027) esta orientada a politicas anglosajonas (HIPAA, FINRA), por lo que la cobertura normativa europea o espanola no esta acreditada.
- La degradacion fail-closed es una salvaguarda, pero cualquier fallo del propio gate (por ejemplo, salida JSON mal formada) debe manejarse en el orquestador; el umbral P(PASS) < 0.92 solo se aplica cuando el modelo emite probabilidades, algo dependiente del servidor de inferencia.
- Riesgo de alucinacion inherente al modelo base; el gate ayuda a contenerlo, pero no suma garantias fuera de su dominio.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales detectadas en la informacion disponible; las politicas reguladas que valida el modelo son responsabilidad del operador.
- Las reglas TLA+ descritas forman parte del runtime en github.com/Chargezen/sovereign-gate-bench; no estan embebidas en los pesos y deben integrarse en el sistema que consume el veredicto.
- Licencia de los datos de entrenamiento (SovereignGateBench-2027) no esta detallada en la ficha; verificar antes de redistribuir su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-Gate-4B-GGUF
- LoRA companion: https://huggingface.co/Chargezen/Chargezen-Gate-4B-LoRA
- MLX 4-bit companion: https://huggingface.co/Chargezen/Chargezen-Gate-4B-MLX-4bit
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/SovereignGateBench-2027
- Space con leaderboard: https://huggingface.co/spaces/Chargezen/SovereignGateBench-Leaderboard
- Repositorio sovereign-gate-bench: https://github.com/Chargezen/sovereign-gate-bench
- Notebook de inicio rapido: https://colab.research.google.com/github/Chargezen/sovereign-gate-bench/blob/main/notebooks/quickstart_colab.ipynb
- Garak Audit companion: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-GGUF
- Pulse 10M ONNX: https://huggingface.co/Chargezen/Chargezen-Pulse-10M-ONNX
- Repositorio chargezen-pulse-onnx: https://github.com/Chargezen/chargezen-pulse-onnx
- Companion de navegador: https://github.com/Chargezen/sovereign-browser-companion
- Pagina comercial para MSP: https://chargezen.com/one/for-msps
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
