# mason-keller/vulnforge-mcp

## Resumen

VulnForge MCP es un servidor MCP (Model Context Protocol) escrito en TypeScript ESM que empaqueta un conjunto de utilidades de auditoría de seguridad orientadas a modelos de IA. Lo publica el usuario mason-keller en Hugging Face bajo el identificador `mason-keller/vulnforge-mcp`. No es un modelo de lenguaje: no declara arquitectura, parámetros, contexto ni pesos, sino una herramienta de línea de comandos y servidor stdio que audita artefactos de infraestructura (manifiestos de Kubernetes, políticas eBPF, configuraciones de malla de servicios, SBOM, firmas Cosign, configuraciones de KMS/HSM, contratos inteligentes, circuitos cuánticos, etc.).

El proyecto se presenta como una suite de auditoría de vulnerabilidades "AI-native" con inyección automática de parches, cubriendo dominios muy dispares que van de lo convencional (OWASP Top 10, CI/CD, contenedores, cadena de suministro) a lo especulativo (esteganografía en secuencias de ADN, trenzado de modos cero de Majorana, magnetometría con centros NV de diamante). La relevancia práctica para un desarrollador es limitada: la ficha refleja la ausencia de datos verificables sobre modelo, benchmarks y licencia, y advierte de que el alcance declarado mezcla áreas consolidadas con afirmaciones no contrastables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (servidor MCP en TypeScript ESM; no es un modelo de lenguaje) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la documentación se ofrece en inglés, coreano, chino, español, hindi, árabe, portugués, ruso, francés e indonesio) |
| Licencia | Propietaria, todos los derechos reservados (según badge "License: Proprietary" y referencia a ./LICENSE) |
| Formato de pesos | No disponible (no hay pesos; se distribuye como paquete npm vía `npx vulnforge-mcp`) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura de red neuronal ni sobre entrenamiento, porque el artefacto no es un modelo entrenado. Según la model card, se trata de un servidor MCP que expone herramientas de auditoría y que también puede invocarse como CLI con más de treinta banderas (`--audit-graphql`, `--audit-container`, `--audit-ebpf`, `--audit-sbom`, `--audit-cosign`, `--audit-pqc`, `--audit-tee`, `--audit-smart-contract`, `--audit-majorana`, entre otras). El texto menciona "30 pilares arquitectónicos", protección criptográfica con `age X25519`, cumplimiento de OWASP Top 10 y una función de parcheo automático.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF, DPO) porque no proceden. Tampoco se describe cómo se implementan las auditorías (reglas estáticas, heurísticas, llamadas a modelos externos ni motores de análisis concretos), lo que impide evaluar su rigor técnico.

## Capacidades

- Servidor MCP sobre stdio, invocable con `npx vulnforge-mcp`, pensado para integrarse en clientes compatibles con Model Context Protocol.
- Modo demostración integrado (`--test-demo`) para ejecutar una auditoría de seguridad de ejemplo.
- Auditoría de consultas GraphQL (`--audit-graphql`) con detección de consultas anidadas potencialmente abusivas.
- Auditoría de manifiestos de contenedores y Kubernetes (`--audit-container`).
- Auditoría de políticas eBPF y de seguridad en tiempo de ejecución (`--audit-ebpf`, `--audit-ebpf-speculative`).
- Fuzzing dinámico de API (`--fuzz-api`) y de contratos inteligentes Web3 (`--audit-smart-contract`).
- Auditoría de IAM y políticas Zero Trust (`--audit-iam`), de bóvedas de secretos (`--audit-vault`) y de KMS/HSM (`--audit-kms`).
- Auditoría de cadena de suministro con SBOM y confusión de dependencias (`--audit-sbom`), y de firmas Cosign y atestaciones OCI (`--audit-cosign`).
- Auditoría de microsegmentación (`--audit-microsegmentation`), malla de servicios con mTLS y SPIFFE (`--audit-service-mesh`), micro-VM y sandboxes efímeros (`--audit-microvm`).
- Auditoría de criptografía post-cuántica ML-KEM (`--audit-pqc`), computación confidencial con atestación TEE (`--audit-tee`), MPC y firmas umbral (`--audit-mpc`).
- Auditoría de guardarraíles de LLM y fuzzing de inyección de prompt (`--audit-llm-guard`).
- Capacidades declaradas en dominios no convencionales: telemetría Wasm/eBPF (`--audit-wasm-ebpf`), fuzzing de sandbox Wasm (`--audit-wasm-fuzz`), esteganografía en secuencias de ADN (`--audit-dna-steganography`), trenzado de modos cero de Majorana (`--audit-majorana`), memoria cuántica en cavidad QED (`--audit-cavity-qed`), magnetometría con centros NV (`--audit-nv-magnetometry`) y optomecánica cuántica (`--audit-optomechanics`).
- No se documenta soporte de tool calling genérico, razonamiento multi-paso ni capacidades multilingües del propio artefacto más allá de la localización de la documentación.

## Casos de uso

- Auditoría de manifiestos de Kubernetes en pipelines de CI: el comando `--audit-container --file k8s/deployment.yaml` permitiría revisar configuraciones de despliegue antes de aplicar cambios, siempre que se valide previamente la calidad de las reglas implementadas.
- Revisión de consultas GraphQL en preproducción: `--audit-graphql` con una consulta anidada de ejemplo sirve para señalar patrones de consulta profundamente anidados que podrían facilitar ataques de denegación de servicio.
- Comprobación de políticas eBPF y de segmentación de red: `--audit-ebpf` y `--audit-microsegmentation` encajan en revisiones de seguridad de clústeres que ya usan Tetragon o Cilium, como paso adicional de validación.
- Verificación de cadena de suministro en repositorios: `--audit-sbom --file package.json` y `--audit-cosign` pueden incorporarse a flujos de release para detectar confusión de dependencias y comprobar atestaciones de artefactos OCI.
- Integración como servidor MCP en un asistente de desarrollo: un cliente compatible con MCP podría invocar las herramientas de auditoría durante una sesión de revisión de código, aunque la falta de documentación sobre el esquema de herramientas limita su uso inmediato.
- Auditoría de guardarraíles de LLM: `--audit-llm-guard --file system_prompt.js` apunta a la revisión de prompts de sistema frente a inyección, un caso de uso plausible si las comprobaciones están implementadas con reglas verificables.
- Evaluación exploratoria de configuraciones criptográficas: `--audit-pqc` y `--audit-kms` podrían servir para inventariar parámetros de intercambio de claves híbrido y políticas de KMS, con la cautela de que no se documenta la base de conocimiento utilizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM: el artefacto no carga pesos de modelo. Se ejecuta como proceso Node.js/TypeScript.
- Requiere un entorno con Node.js y acceso a npm para `npx vulnforge-mcp`; no se especifica versión mínima de Node.
- Cualquier equipo de desarrollo convencional (portátil, estación de trabajo, contenedor CI) es suficiente en principio; no se documentan requisitos de CPU, memoria ni disco.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje. El despliegue previsto es como servidor MCP por stdio o como CLI.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables, y el artefacto no pertenece a la categoría de modelos de lenguaje. Como referencia de categoría, herramientas de auditoría estática de infraestructura como Checkov, Trivy, kube-score o Semgrep cubren parte del alcance declarado (contenedores, IaC, SBOM), pero no se dispone de datos de este proyecto para establecer una comparación cuantitativa.

| Criterio | VulnForge MCP | Herramientas de auditoría estática consolidadas |
|---|---|---|
| Tipo | Servidor MCP / CLI en TypeScript | Analizadores estáticos y escáneres |
| Parámetros / contexto | No aplica | No aplica |
| Licencia | Propietaria | Variables (Apache-2.0, MIT, etc.) |
| Datos de rendimiento | No disponibles | No comparados aquí |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal. Cualquier expectativa de generación de texto, razonamiento o código es improcedente.
- La licencia es propietaria con todos los derechos reservados; el uso comercial, la redistribución y la modificación requieren autorización expresa del titular. No se incluye el texto de la licencia en la información disponible.
- No hay documentación técnica sobre cómo se implementan las auditorías (reglas, motores, dependencias), por lo que no es posible verificar la tasa de falsos positivos ni la cobertura real.
- El alcance declarado mezcla dominios consolidados (Kubernetes, SBOM, eBPF) con afirmaciones no contrastables (esteganografía en ADN, trenzado de Majorana, optomecánica cuántica). Esto sugiere que parte de las capacidades pueden ser superficiales o experimentales.
- El proyecto tiene 0 descargas y 1 like en el momento de la consulta, sin pipeline declarado ni idiomas especificados en los metadatos; la madurez y el mantenimiento son inciertos.
- Riesgo de dependencia de un paquete npm de autor único sin auditoría de seguridad publicada; conviene revisar el código y fijar versiones antes de usarlo en producción.
- No se documentan sesgos, límites de contexto ni comportamiento multilingüe porque no proceden para este tipo de artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/mason-keller/vulnforge-mcp
- Protocolo Model Context Protocol: https://modelcontextprotocol.io/
- Documentación localizada en español (referenciada en la model card): ./docs/locales/es.md
- Licencia (referenciada en la model card): ./LICENSE
