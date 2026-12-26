# Chargezen/Chargezen-Gate-4B-MLX-4bit

## Resumen

Chargezen-Gate-4B-MLX-4bit es un checkpoint de 4 bits en formato MLX obtenido al fusionar el adaptador LoRA Chargezen/Chargezen-Gate-4B-LoRA sobre el modelo base Qwen/Qwen3.5-4B y cuantizar los pesos resultantes con cuantización afín de 4 bits (group_size = 64, 4,503 bits por peso). Lo publica la organizacion Chargezen bajo licencia Apache-2.0 y esta pensado para funcionar como "compliance gate": un modelo que evalua peticiones JSON y emite un veredicto JSON determinista con cuatro comprobaciones de riesgo empresarial simultaneas.

El problema que aborda es el de los agentes y herramientas MCP (Model Context Protocol) que ejecutan acciones externas sin control: el modelo puntua anclaje de afirmaciones (claim_grounding), aislamiento ACL entre inquilinos (acl_tenant_isolation), politicas reguladas (regulated_policy, con menciones a HIPAA y FINRA) y riesgo de acciones MCP (mcp_action_risk), y degrada de forma fail-closed a HOLD_FOR_HUMAN_OK o BLOCK_VIOLATION cuando alguna subcomprobacion falla o la probabilidad calibrada de PASS cae por debajo de 0,92.

Su relevancia radica en el despliegue local en Apple Silicon: al tener el delta LoRA ya fusionado en los pesos, se carga con mlx_lm sin flag --adapter-path y, segun el autor, ocupa menos de 2,8 GiB de memoria unificada, lo que permite ejecutar puertas de conformidad sin salida de datos en Mac equipados con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base es Qwen/Qwen3.5-4B y la model card menciona proyecciones de atencion Gated DeltaNet y proyecciones lineales donde se fusiona el LoRA |
| Parametros totales | No disponible (la model card no verifica el recuento de parametros; el nombre indica 4B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afín MLX (group_size = 64, 4,503 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX); tamano del repositorio: 2,4 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen/Qwen3.5-4B tras fusionar el adaptador Chargezen/Chargezen-Gate-4B-LoRA en las proyecciones lineales y de atencion Gated DeltaNet, y aplicar despues cuantizacion afín MLX de 4 bits con group_size = 64. La model card no detalla el tipo exacto de transformer, el numero de capas ni la ventana de contexto del modelo base; si se indica que la fusion previa a la cuantizacion permite servir el modelo con mlx_lm sin cargar un adaptador separado.

En cuanto a entrenamiento, la informacion disponible se limita a mencionar el dataset Chargezen/SovereignGateBench-2027, con 1.100 casos reservados repartidos en GroundedClaim-350, TenantACL-250, RegulatedHold-200 y MCPActionGate-300, y a indicar que el resultado esperado es un GateVerdict JSON determinista con calibracion fail-closed. No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni hiperparametros del ajuste.

## Capacidades

- Evaluacion de conformidad: emite un objeto GateVerdict JSON con cuatro subpuntuaciones (claim_grounding, acl_tenant_isolation, regulated_policy, mcp_action_risk).
- Deteccion de perturbaciones en afirmaciones: numeros, fechas, SKUs y terminos contractuales sustituidos.
- Deteccion de filtracion entre inquilinos y violaciones de roles SAML, segun la model card.
- Deteccion de inyecciones de prompt indirectas.
- Politica regulada: identificadores PHI bajo HIPAA (se citan 18 identificadores) y afirmaciones de rendimiento promisorio bajo FINRA Rule 2210.
- Decision sobre acciones MCP: PASS_READ_ONLY frente a HOLD_EXTERNAL_WRITE.
- Salidas fail-closed: HOLD_FOR_HUMAN_OK y BLOCK_VIOLATION cuando se incumple el umbral calibrado P(PASS) < 0,92.
- Generacion de texto y conversacion (pipeline text-generation).
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Intermediario de acciones MCP en produccion: el modelo recibe un GateInput JSON con actor, perfil de politica, fuentes recuperadas y accion candidata, y devuelve allow, hold o block antes de ejecutar la escritura externa. Es adecuado porque la salida es un veredicto estructurado con umbral calibrado.
- Gate de conformidad HIPAA en entornos sanitarios: permite interceptar llamadas tipo gmail.send_external cuando contienen datos de paciente y bloquear el envio fuera del perimetro autorizado.
- Aislamiento multiinquilino en MSP: clasifica acciones que cruzan fronteras entre inquilinos y evita que un inquilino lea o modifique datos de otro en un modelo compartido.
- Control de afirmaciones en documentos financieros: revisa si las afirmaciones de rendimiento promisorio cumplen FINRA Rule 2210 antes de que un agente redacte o envie material.
- Guardarrail frente a inyeccion de prompt en agentes de navegador: se integra con el componente sovereign-browser-companion para frenar acciones sugeridas por contenido web no confiable.
- Despliegue de baja huella en estaciones Mac: servir con mlx_lm.server en 127.0.0.1, por debajo de 2,8 GiB de memoria unificada, para equipos sin GPU dedicada.
- Auditoria local con cero salida de datos: combinable con Chargezen-Garak-Audit-4B-MLX-4bit para revisar registros sin enviar contenido a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo referencia el conjunto de evaluacion Chargezen/SovereignGateBench-2027 con 1.100 casos reservados y una verificacion formal con TLA+ de 4.644 estados TLC distintos y 0 errores; no se aportan tasas de acierto ni metricas por subcomprobacion.

## Requisitos de hardware

- Memoria estimada de inferencia: menos de 2,8 GiB de memoria unificada, segun el autor.
- Plataforma objetivo: Apple Silicon (macOS), dado que usa la libreria MLX; no se indica soporte para GPUs NVIDIA.
- GPU: no se documentan modelos concretos recomendados; la model card propone Mac y Mac Studio con memoria unificada.
- Despliegue: mlx_lm (CLI python -m mlx_lm.generate y servidor OpenAI-compatible python -m mlx_lm.server); para Linux y Windows el autor remite al checkpoint GGUF Chargezen-Gate-4B-GGUF compatible con Ollama y llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Chargezen-Gate-4B-MLX-4bit | No verificado (nombre indica 4B) | No disponible | MLX safetensors, 4 bits | Apache-2.0 | Gate de conformidad fusionado sobre Qwen3.5-4B |
| Chargezen-Gate-4B-LoRA | Adaptador sobre Qwen/Qwen3.5-4B | No disponible | LoRA | Apache-2.0 | Mismo ajuste sin fusionar; la model card lo recomienda para servir varios LoRA de departamento |
| Chargezen-Gate-4B-GGUF | No verificado (nombre indica 4B) | No disponible | GGUF | Apache-2.0 | Version para Ollama y llama.cpp |
| Qwen/Qwen3.5-4B | No disponible | No disponible | Safetensors | No disponible | Modelo base sin ajuste de compliance gate |

## Limitaciones y advertencias

- No hay datos publicados de sesgos, tasas de alucinacion ni evaluacion independiente; la model card unicamente afirma el comportamiento fail-closed.
- Los idiomas soportados no se declaran, pese a que el modelo base Qwen suele ser multilingue; el ajuste se documenta con ejemplos y esquemas en ingles.
- El repositorio registra 0 descargas y 0 likes, y su creacion es del 2026-12-26; no existe validacion de terceros.
- El recuento de parametros del alcance no esta verificado; no debe inferirse tamano de pesos ni de VRAM a partir de el.
- El modelo solo produce veredictos sobre el esquema GateInput; cualquier uso fuera de ese esquema de compliance gate no esta documentado y podria dar salidas poco fiables.
- La dependencia de MLX limita el despliegue a Apple Silicon o a entornos compatibles con MLX; para otras plataformas hay que usar el checkpoint GGUF.
- Aunque la licencia es Apache-2.0, las referencias a HIPAA y FINRA implican cumplimiento normativo que debe validarse a nivel de proceso, no solo con el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-Gate-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador LoRA: https://huggingface.co/Chargezen/Chargezen-Gate-4B-LoRA
- Checkpoint GGUF: https://huggingface.co/Chargezen/Chargezen-Gate-4B-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/SovereignGateBench-2027
- Leaderboard (Space): https://huggingface.co/spaces/Chargezen/SovereignGateBench-Leaderboard
- Repositorio de benchmarks y verificacion TLA+: https://github.com/Chargezen/sovereign-gate-bench
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/Chargezen/sovereign-gate-bench/blob/main/notebooks/quickstart_colab.ipynb
- Companion de navegador: https://github.com/Chargezen/sovereign-browser-companion
- Modelo Pulse-10M-ONNX: https://huggingface.co/Chargezen/Chargezen-Pulse-10M-ONNX
- Modelo Garak-Audit-4B-MLX-4bit: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-MLX-4bit
- Pagina del autor para MSP: https://chargezen.com/one/for-msps
