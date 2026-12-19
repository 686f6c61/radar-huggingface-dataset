# Hkanhkan/universal-knowledge-protocol

## Resumen

`Hkanhkan/universal-knowledge-protocol` no es un modelo de lenguaje en el sentido habitual, sino un repositorio de Hugging Face que contiene el código fuente de un protocolo abierto denominado "Universal Knowledge & Shared Utility Protocol" (Evrensel Bilgi ve Ortak Fayda Protokolü), publicado por el usuario Hkanhkan bajo licencia MIT. El proyecto se presenta como un núcleo "headless" y "quantum-resistant" (con SHA3-512) orientado a registrar conocimiento del mundo real sin categorías rígidas, valorarlo mediante endosos comunitarios ponderados por reputación y distribuir utilidad de forma atómica (90 % a creadores y constructores de herramientas, 10 % a un fondo de renta básica universal).

Aunque la model card incluye etiquetas propias de fichas de modelos (idiomas, licencia, tags como `autonomous-agents` o `self-sovereign-identity`), el contenido describe una API de Python con funciones para crear identidades auto-soberanas (`did:universal:...`), publicar registros con prueba de mundo real, emitir endosos con bloqueos anti-Sybil, ejecutar intercambios atómicos y sincronizar estado P2P/DTN entre nodos terrestres y espaciales. No se proporciona información sobre arquitectura de red neuronal, pesos, parámetros, contexto ni entrenamiento.

Su relevancia actual es discutible y debe evaluarse con cautela: el repositorio tiene 0 descargas y 0 likes, fue creado y actualizado en diciembre de 2026 (fechas futuras respecto a la redacción de esta ficha) y no incluye artefactos de modelo ni resultados empíricos. Debe tratarse como una propuesta de protocolo/software, no como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio describe un protocolo/software en Python, no una arquitectura de red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | tr, en, zh, es, ar, hi, fr, de, ru, ja (según metadatos; corresponden al manifiesto traducido, no a capacidades lingüísticas de un modelo) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos; el contenido es código Python y documentación Markdown) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. El repositorio contiene un módulo `core.py` con una API de funciones: `create_identity(name, secret_seed)` para emitir pares de claves `did:universal:...`; `publish_record(did, priv, method_tag, payload, real_world_proof)` para sellar estructuras de datos con protección antiplagio; `endorse_record(voter_did, priv, record_id, weight)` para validación comunitaria ponderada por reputación con bloqueos de autovoto y Sybil; `atomic_swap(consumer_did, priv, record_id, amount)` para intercambio atómico de utilidad con reparto 90/10; y `export_p2p_bundle(node_name)` / `import_p2p_bundle(bundle)` para sincronización de estado P2P y DTN con modelo de confianza cero y detección de manipulación.

El único detalle criptográfico explícito es el uso de SHA3-512, presentado como "quantum-resistant". No se documentan datos de entrenamiento, tokens, composición del dataset, RLHF, DPO ni innovaciones de inferencia (decodificación especulativa, atención lineal, etc.). Tampoco se incluye paper, informe técnico ni evaluación reproducible.

## Capacidades

- Registro de conocimiento del mundo real mediante payloads arbitrarios con `method_tag` y `real_world_proof` (según la descripción de la API).
- Emisión de identidades auto-soberanas descentralizadas con formato `did:universal:...`.
- Endosos comunitarios ponderados por reputación con mecanismos anti-Sybil y bloqueo de autovoto.
- Intercambio atómico de utilidad con reparto 90 % creadores / 10 % fondo UBI proporcional.
- Sincronización de estado P2P y DTN entre nodos, con exportación e importación de bundles tamper-evident.
- Etiquetado como orientado a agentes autónomos, ciencia descentralizada y utilidad compartida (tags del repositorio).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, modo thinking, audio ni multilingüismo efectivo más allá de las traducciones del manifiesto.

## Casos de uso

- Registro trazable de conocimiento científico abierto: usar `publish_record` para sellar datasets, resultados o metodologías con `real_world_proof`, de modo que quede una huella verificable y resistente a la apropiación.
- Validación comunitaria de contribuciones: aplicar `endorse_record` con pesos de reputación para priorizar registros respaldados por pares, con bloqueos anti-Sybil que reducen la manipulación por cuentas múltiples.
- Reparto de ingresos a creadores y fondo UBI: emplear `atomic_swap` para liquidar pagos de forma atómica con la división 90/10 documentada, útil en mercados de datos o herramientas.
- Sincronización en entornos desconectados o de conectividad intermitente: usar `export_p2p_bundle` / `import_p2p_bundle` para replicar estado entre nodos DTN, por ejemplo en estaciones remotas o escenarios de campo.
- Identidad auto-soberana para agentes y usuarios: emitir DIDs con `create_identity` para que agentes autónomos firmen publicaciones y endosos sin depender de un proveedor central.
- Prototipado de plugins y nodos satélite: el repositorio invita explícitamente a construir interfaces, agentes de IA, plugins y nodos satelitales sobre el núcleo, con un `example_plugin.py` como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica en el sentido de inferencia de un modelo: no hay pesos ni arquitectura de red neuronal que cargar en GPU.
- El código es Python (`python3 example_plugin.py`) y, por la descripción, no requiere VRAM ni GPU dedicada; los requisitos reales dependen del tamaño de los payloads y del almacenamiento de registros, no documentados.
- No hay datos de latencia ni throughput.
- Opciones de despliegue: ejecución local con Python 3 según el "Quick Start"; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este repositorio.
- No se especifican versiones de Python, dependencias ni requisitos de red.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han identificado alternativas comparables en la información proporcionada. Como referencia conceptual, los protocolos de identidad descentralizada (DID) y los sistemas de registro distribuido comparten objetivos parciales, pero no se aportan datos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de IA: no hay pesos, arquitectura, contexto ni capacidad de generación; no debe evaluarse como LLM.
- Metadatos engañosos o incompletos: las etiquetas de idioma y los tags de modelo pueden llevar a confusión sobre la naturaleza del repositorio.
- Fechas anómalas: creación y actualización en diciembre de 2026, posteriores a la fecha habitual de consulta, lo que sugiere metadatos no verificados.
- Señales de madurez nulas: 0 descargas y 0 likes; sin paper, sin tests publicados, sin auditoría de seguridad.
- Afirmaciones no verificadas: "quantum-resistant" se basa únicamente en SHA3-512, sin análisis criptográfico ni revisión por pares; los mecanismos anti-Sybil y de reputación no están evaluados empíricamente.
- Riesgo de seguridad y legal: un sistema de pagos atómicos y reparto 90/10 implica implicaciones regulatorias, fiscales y de cumplimiento que no se abordan; el código no ha sido auditado.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; el autor no ofrece soporte ni mantenimiento documentado.
- Ausencia de especificación formal: no se detallan formatos de payload, esquemas de prueba de mundo real, ni el funcionamiento exacto de la ponderación por reputación.

## Enlaces

- Hugging Face: https://huggingface.co/Hkanhkan/universal-knowledge-protocol
- Manifiesto (referenciado en la model card): ./MANIFESTO.md
- Licencia (referenciada en la model card): ./LICENSE
- Ejemplo de plugin (referenciado en la model card): example_plugin.py
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
