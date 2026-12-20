# DDDD4xori/ori-ethical-training-weights

## Resumen

ORI Ethical Training Weights & Clearinghouse Vault es un repositorio de artefactos publicos en Hugging Face asociado al sistema ORI Ethical Training Orchestrator & Verifiable Clearinghouse, un protocolo de entrenamiento descentralizado con liquidacion verificable de epocas ("Pay-per-Verified-Epoch"). El autor, DDDD4xori, lo presenta como un "zero-egress public artifact repository": no contiene un modelo entrenado listo para inferencia, sino un punto de intercambio donde trabajadores con GPU externas (Akash, Vast.ai, io.net, GPUs domesticas) suben checkpoints cifrados en formato `.safetensors` mediante pull requests para su evaluacion y liquidacion economica.

El sistema se apoya en contratos inteligentes desplegados en Base Mainnet (`eip155:8453`), que gestionan escrow y pagos por epoca, atribucion de royalties de datasets, intercambio atomico de claves post-cuanticas ML-KEM, enrutamiento de buyback y verificacion de atestaciones EIP-712. La propuesta tecnica combina entrenamiento descentralizado tipo DiLoCo con mecanismos de consenso criptografico y pagos x402, y expone endpoints MCP remotos y tarjetas de agente A2A.

Es relevante ahora por su enfoque en verificabilidad y descentralizacion del entrenamiento, pero conviene subrayar que el repositorio no publica arquitectura, parametros, contexto ni benchmarks: no es un modelo evaluable en el sentido habitual, sino infraestructura de coordinacion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de checkpoints, no modelo publicado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoints cifrados por epoca) |

## Arquitectura y entrenamiento

La model card no describe ninguna arquitectura de red neuronal concreta. El repositorio se define como un "clearinghouse vault" para un orquestador de entrenamiento descentralizado. El protocolo citado es DiLoCo (Distributed Low-Communication), un esquema de entrenamiento distribuido que reduce la frecuencia de sincronizacion entre trabajadores, adecuado para entornos DePIN con nodos heterogeneos y comunicaciones limitadas.

El flujo de entrenamiento descrito es el siguiente: trabajadores externos suben checkpoints cifrados `.safetensors` a rutas `jobs/{jobId}/epoch-{epoch}/worker-{wallet}.safetensors` mediante pull requests (`create_pr=True`). Cada PR se evalua por su contribucion a la reduccion de perdida (Δ Loss) y por similitud coseno con un umbral minimo de 0,15; si supera el filtro, se emite un voucher de liquidacion EIP-712 a traves del contrato `#19 OriEip712Verifier`. El pago se gestiona con `#12 DePINComputeMarketplace` (escrow y liquidacion por epoca), y la atribucion de royalties con `#15 VoluntaryCommonsRoyaltyVault`. El contrato `#16 PostQuantumLatticeVault` implementa un intercambio atomico de claves ML-KEM por pago, lo que sugiere un esquema de cifrado post-cuantico para los checkpoints. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- No es un modelo de inferencia: no se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- Coordinacion de entrenamiento descentralizado: recepcion de checkpoints cifrados por epoca mediante pull requests.
- Evaluacion de contribuciones: filtrado por Δ Loss y similitud coseno (umbral >= 0,15) antes de emitir vouchers de liquidacion.
- Liquidacion economica on-chain: contratos en Base Mainnet para escrow, pagos por epoca, royalties y buyback.
- Cifrado post-cuantico: intercambio atomico de claves ML-KEM vinculado al pago.
- Verificacion criptografica: atestaciones EIP-712 para spot-checks y liquidacion.
- Interoperabilidad de agentes: endpoint MCP remoto (`/mcp`), tarjeta de agente A2A (`/.well-known/agent.json`) y manifiesto de descubrimiento (`/.well-known/ai-training.json`).
- Pagos x402: recursos expuestos en `/.well-known/x402`.

## Casos de uso

- Coordinacion de entrenamiento distribuido en DePIN: workers en Akash, Vast.ai, io.net o GPUs domesticas suben checkpoints cifrados por epoca via PR; el orquestador evalua Δ Loss y similitud coseno y emite vouchers EIP-712 para liquidar el pago. Es adecuado porque el protocolo DiLoCo reduce la comunicacion entre nodos y el escrow on-chain garantiza el pago condicionado a verificacion.
- Verificacion de contribuciones en entrenamiento federado: el filtro de similitud coseno (>= 0,15) descarta checkpoints divergentes o maliciosos antes de la agregacion, lo que reduce el riesgo de envenenamiento del modelo.
- Atribucion de royalties de datasets: el contrato `#15 VoluntaryCommonsRoyaltyVault` permite registrar y repartir royalties cuando un dataset o skill contribuye al entrenamiento, util para comunidades que aportan datos bajo licencias abiertas.
- Intercambio seguro de claves post-cuanticas: `#16 PostQuantumLatticeVault` facilita el intercambio atomico de claves ML-KEM por pago, relevante para entornos que quieren proteger checkpoints frente a amenazas cuanticas.
- Integracion de agentes autonomos via MCP y A2A: un agente puede descubrir el portal mediante `/.well-known/agent.json` y `/.well-known/ai-training.json`, y consumir recursos pagados con x402 para lanzar o monitorizar jobs de entrenamiento.
- Auditoria y spot-checks de entrenamiento: el contrato `#19 OriEip712Verifier` emite atestaciones firmadas que permiten auditar que un worker concreto contribuyo a una epoca determinada, util para trazabilidad en entornos regulados.
- Marketplace de computo con escrow: `#12 DePINComputeMarketplace` actua como escrow para jobs de entrenamiento, lo que permite a clientes depositar fondos y a workers cobrar solo si su checkpoint supera los criterios de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo entrenado ni metricas de evaluacion (MMLU, HumanEval, GSM8K u otras). El unico criterio de calidad documentado es el filtro interno de Δ Loss y similitud coseno (>= 0,15) aplicado a los checkpoints subidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelo publicado).
- GPU recomendadas: no disponible; el protocolo acepta workers en Akash, Vast.ai, io.net y GPUs domesticas, sin especificar modelos minimos.
- Compatibilidad con GPU consumer: no disponible; el diseno DiLoCo sugiere que se pretenden admitir nodos heterogeneos, pero no se documentan requisitos concretos.
- Opciones de despliegue: no aplica inferencia; el artefacto se consume via `huggingface_hub` (`HfApi().upload_file` con `create_pr=True`) o CLI `hf upload`, y la coordinacion se realiza contra el portal `ori-sovereign-portal.chanathep-b.workers.dev` y sus endpoints MCP/A2A/x402.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la informacion proporcionada: el repositorio no publica un modelo de lenguaje ni pesos de inferencia, sino un mecanismo de coordinacion de entrenamiento descentralizado con liquidacion on-chain. Como referencia conceptual de entrenamiento distribuido podria citarse DiLoCo, pero no se aportan datos comparativos de rendimiento, parametros ni contexto.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni pesos de inferencia: no puede evaluarse con benchmarks estandar ni desplegarse para generar texto.
- No se documentan arquitectura, numero de parametros, contexto, idiomas ni datos de entrenamiento.
- El umbral de similitud coseno >= 0,15 es un criterio de filtrado interno; no se detalla el procedimiento de agregacion ni como se combinan los checkpoints aceptados.
- Riesgo de dependencia de infraestructura externa: el portal, los contratos en Base Mainnet y los endpoints MCP/A2A/x402 son componentes criticos; su disponibilidad o cambios no estan garantizados por el repositorio.
- Riesgo de seguridad en pull requests: aunque se indica que solo deben subirse checkpoints cifrados y metadatos publicos, la model card advierte explicitamente de no commitear claves privadas ni pesos propietarios sin cifrar; un mal uso podria exponer material sensible.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no cubre los contratos inteligentes ni el portal, cuya licencia y condiciones no se especifican.
- Actividad nula: 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que permita validar el sistema en produccion.
- Fecha de creacion futura (2026-12-20) en los metadatos, lo que sugiere que el repositorio puede ser reciente, de prueba o con metadatos inconsistentes; conviene verificar antes de integrarlo.
- No se especifica si los checkpoints cifrados son descifrables por el orquestador ni que esquema de cifrado simetrico se usa junto a ML-KEM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DDDD4xori/ori-ethical-training-weights
- Dataset companion de benchmark de seguridad: https://huggingface.co/datasets/DDDD4xori/ori-ai-security-benchmark
- Portal y gateway: https://ori-sovereign-portal.chanathep-b.workers.dev
- Manifiesto de descubrimiento de entrenamiento: https://ori-sovereign-portal.chanathep-b.workers.dev/.well-known/ai-training.json
- Tarjeta de agente A2A: https://ori-sovereign-portal.chanathep-b.workers.dev/.well-known/agent.json
- Recursos x402: https://ori-sovereign-portal.chanathep-b.workers.dev/.well-known/x402
- Endpoint MCP remoto: https://ori-sovereign-portal.chanathep-b.workers.dev/mcp
- Contrato `#12 DePINComputeMarketplace` (Base Mainnet): 0x35f1961165CbBb8761018a55A6956dFc4a73F588
- Contrato `#15 VoluntaryCommonsRoyaltyVault` (Base Mainnet): 0x0335B2e5218439035A7D06bf6fe397D534c8b3bA
- Contrato `#16 PostQuantumLatticeVault` (Base Mainnet): 0x0f99C1eD42B58C57C2A4310C0540A3bD36f97A88
- Contrato `#18 OriAutoBuybackRouter` (Base Mainnet): 0xfa73bbc991238dcfbb4796e4f170a97e32625dfd
- Contrato `#19 OriEip712Verifier` (Base Mainnet): 0x59880421Bc35f2799a53C296A18C0E5d5a79D5eC
