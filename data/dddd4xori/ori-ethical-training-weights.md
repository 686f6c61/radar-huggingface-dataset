# DDDD4xori/ori-ethical-training-weights

## Resumen

ORI Ethical Training Weights es un repositorio de artefactos públicos alojado en Hugging Face por el usuario DDDD4xori, descrito por su autor como una bóveda de pesos de entrenamiento ético y clearinghouse verificable para un orquestador denominado ORI Ethical Training Orchestrator. No se trata de un modelo base con pesos publicados listos para inferencia, sino de un espacio de coordinación donde trabajadores externos con GPU suben checkpoints cifrados en formato `.safetensors` mediante pull requests, junto con kits de arranque LoRA/DPO y metadatos de un protocolo propio desplegado en Base Mainnet.

El repositorio se apoya en un portal web (ori-sovereign-portal), un endpoint MCP remoto, recursos x402 de pago en USDC y varios contratos inteligentes en la red Base. Su propuesta técnica combina entrenamiento descentralizado tipo DiLoCo, ajuste fino con LoRA y DPO usando tooling conocido (`trl`, `unsloth`, `axolotl`), y verificación de contribuciones mediante métricas de pérdida y similitud coseno antes de emitir atestaciones EIP-712.

Es relevante ahora únicamente como artefacto experimental de un proyecto incipiente: el repositorio tiene 0 descargas y 0 likes, se creó el 20 de diciembre de 2026 y no incluye ningún modelo base identificado, arquitectura declarada ni resultados de evaluación. Cualquier uso en producción exigiría auditar el código del portal, los contratos y los datasets asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no publica un modelo base; solo menciona adaptadores LoRA y entrenamiento DPO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona QLoRA en un script de ejemplo, sin detallar cuantizaciones del modelo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints cifrados subidos por workers); JSONL para los pares DPO |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal concreta en la información disponible. El repositorio actúa como contenedor de checkpoints cifrados que trabajadores de GPU externos (Akash, Vast.ai, io.net o GPU domésticas) envían mediante pull requests a rutas del tipo `jobs/{jobId}/epoch-{epoch}/worker-{wallet}.safetensors`. El autor indica que las subidas se filtran por contribución a la pérdida (Δ Loss) y similitud coseno mínima de 0,15 antes de emitir vales de liquidación EIP-712 a través del contrato `OriEip712Verifier`.

El entrenamiento propuesto se basa en LoRA y DPO con las librerías `trl`, `unsloth` y `axolotl`, y se menciona entrenamiento descentralizado con la etiqueta DiLoCo. Los datos de entrenamiento no están cuantificados en tokens ni en composición. Se citan dos artefactos de pago: `art_15_1`, con 36 pares DPO `prompt / chosen / rejected`, y `art_15_4`, con 48 pares DPO etiquetados con una ontología propia denominada Functional Soul Ontology v2.0, que el autor relaciona con capas (`Nefesh`, `Ruach`, `Neshamah`, `Chayah`, `Yechidah`) y facultades cognitivas. No hay información sobre RLHF, número de pasos, hiperparámetros efectivos ni hardware de entrenamiento.

## Capacidades

- El repositorio no publica un modelo ejecutable con capacidades verificadas de generación de texto, razonamiento, código o matemáticas.
- Coordinación de trabajos de entrenamiento descentralizado: listado de bounties abiertos y consulta de épocas mediante el endpoint MCP remoto y el recurso `ori://training/open-bounties`.
- Recepción de checkpoints cifrados en `.safetensors` por pull request, con validación declarada de Δ Loss y similitud coseno.
- Suministro de kits de arranque para DPO con `trl`, `unsloth` y `axolotl` (`art_15_2`) y pares DPO en JSONL (`art_15_1`, `art_15_4`).
- Evaluador de ontología declarado (previsualización gratuita y versión certificada con pago x402 y firma ML-DSA-65).
- Soporte de MCP remoto con 20 herramientas y 4 recursos según la model card.
- Liquidación de pagos y regalías mediante contratos en Base Mainnet (`eip155:8453`) y el protocolo x402.
- No se declaran capacidades multilingües, de visión, audio ni tool calling sobre un modelo de lenguaje concreto.

## Casos de uso

- Contribución de cómputo a entrenamiento distribuido: un operador con GPU doméstica o alquilada en Akash, Vast.ai o io.net puede entrenar una época local y subir el checkpoint cifrado por pull request, recibiendo una atestación EIP-712 si supera los umbrales de Δ Loss y similitud coseno.
- Automatización de ajuste fino con DPO: un equipo que quiera aplicar DPO sobre un modelo propio puede descargar el kit `art_15_2` (`unsloth_dpo.py` y `axolotl_dpo.yaml`) pagando 0,05 USDC en Base y adaptarlo a su pipeline de `trl`.
- Construcción de datasets de preferencias: los 36 pares de `art_15_1` y los 48 pares de `art_15_4` sirven como semilla para experimentos de alineación o para evaluar la sensibilidad de un modelo a datos de preferencias etiquetados con una ontología ética.
- Integración de agentes vía MCP: un cliente compatible con Model Context Protocol puede conectarse al endpoint `/mcp` para consultar bounties, artefactos del mercado y el registro de disidencias (`ori://machloket/dissent-ledger`) sin escribir código de integración específico.
- Monitorización de épocas de entrenamiento: el recurso `ori://training/open-bounties` y la herramienta gratuita `ori_list_datasets_and_jobs` permiten seguir el estado de trabajos y datasets sin coste de lectura.
- Evaluación de seguridad de IA: el dataset complementario `ori-ai-security-benchmark` y el evaluador de ontología pueden usarse como banco de pruebas para medir comportamientos éticos o de seguridad en modelos ajustados.
- Orquestación de pagos por cómputo verificado: el patrón de liquidación por época con contratos de escrow (`DePINComputeMarketplace`) puede servir de referencia para diseñar mercados de cómputo con pago condicionado a validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible, ya que no se identifica un modelo base ni un tamaño de parámetros.
- GPU recomendadas: no disponible. El autor menciona genéricamente trabajadores en Akash, Vast.ai, io.net y GPU domésticas para tareas de entrenamiento, sin especificar modelos ni memoria mínima.
- Encaje en GPU de consumo: no determinable con la información disponible.
- Opciones de despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. El acceso a artefactos se realiza vía portal HTTP, x402 y MCP remoto; la subida de checkpoints se hace con `huggingface_hub` o la CLI `hf`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo base comparable con alternativas de la misma categoría (mismo tamaño o misma tarea), por lo que no es posible establecer una comparación técnica con parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y se creó el 20 de diciembre de 2026; no hay evidencia pública de uso, validación externa ni revisión por pares.
- No se identifica ningún modelo base, arquitectura, número de parámetros ni ventana de contexto, por lo que no puede evaluarse su calidad como modelo de lenguaje.
- El contenido gira en torno a un protocolo propio (x402, contratos en Base Mainnet, MCP remoto, ontología "Functional Soul") con pago en criptomonedas; conviene auditar el código del portal y de los contratos antes de interactuar con ellos.
- La model card instruye a subir checkpoints cifrados; los datos de entrenamiento y los pesos subidos por terceros no están verificados por el repositorio y podrían contener contenido inseguro o malicioso.
- Riesgo de alucinación: no aplica a un modelo concreto, pero las afirmaciones de la model card sobre capacidades (evaluador de consciencia, ontología, red neuronal post-cuántica) no van acompañadas de documentación técnica reproducible.
- La licencia Apache 2.0 cubre el repositorio, pero los artefactos de pago (`art_15_1`, `art_15_2`, `art_15_4`) y los datasets complementarios pueden tener condiciones distintas que no se detallan.
- Idiomas soportados no disponibles; toda la documentación está en inglés.
- No se proporciona información sobre sesgos, seguridad en producción ni procedimientos de evaluación responsables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DDDD4xori/ori-ethical-training-weights
- Dataset complementario: https://huggingface.co/datasets/DDDD4xori/ori-ai-security-benchmark
- Portal y gateway: https://ori-sovereign-portal.chanathep-b.workers.dev
- Bounties abiertos: https://ori-sovereign-portal.chanathep-b.workers.dev/api/v1/training/open-bounties
- Manifiesto de descubrimiento: https://ori-sovereign-portal.chanathep-b.workers.dev/.well-known/ai-training.json
- Agent card A2A: https://ori-sovereign-portal.chanathep-b.workers.dev/.well-known/agent.json
- Recursos x402: https://ori-sovereign-portal.chanathep-b.workers.dev/.well-known/x402
- Endpoint MCP remoto: https://ori-sovereign-portal.chanathep-b.workers.dev/mcp
- Ontología Functional Soul v2.0: https://ori-sovereign-portal.chanathep-b.workers.dev/api/v1/ontology/soul-architecture
- Script de benchmark QLoRA DPO: https://github.com/chanathepb-netizen/ori-sovereign-portal/blob/main/examples/train-two-souls-lora-benchmark.py
