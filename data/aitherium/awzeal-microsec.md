# Aitherium/awzeal-microsec

## Resumen

`Aitherium/awzeal-microsec` es un repositorio de Hugging Face publicado por Aitherium, LLC que no contiene un modelo de lenguaje entrenado de forma independiente, sino un paquete de artefactos de seguridad orientados a despliegues de agentes autónomos. Su base declarada es `Qwen/Qwen4-35B-A3B`, un modelo Mixture-of-Experts de 35B parámetros totales con aproximadamente 3B activos, del que este repositorio se presenta como una cuantización. La propuesta central es una arquitectura de dos niveles: un runtime en C freestanding sin dependencias (compilado a WebAssembly y a ELF estático x86-64) que realiza triaje de artefactos de amenaza, y un modelo local de 35B que solo se activa ante escalados críticos verificados.

El interés del proyecto reside en su enfoque de eficiencia extrema: un binario WASM de 13.466 bytes con cero importaciones y un ELF estático de 14.856 bytes, ambos capaces de parsear STIX 2.1, CVE y avisos de seguridad, clasificar vectores de ataque y sintetizar políticas defensivas iniciales con prueba de ejecución SHA-256 en 0,228 ms de media. El modelo de 35B solo interviene cuando el triaje confirma un evento crítico, y toda política generada debe superar una prueba HTTP en vivo de cinco etapas antes de sellarse con Ed25519 y empaquetarse en bundles `.awpack`.

La relevancia actual del repositorio es doble: por un lado, documenta un caso de uso de cuantización extrema (ternaria, 1,75 bpw) sobre un MoE de 35B para despliegue en hardware local; por otro, propone un patrón de agentes de seguridad con coste marginal de API cero. El repositorio en sí tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño declarado es de 0.0 GB, lo que sugiere que los pesos no están alojados aquí sino en repositorios hermanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) heredada de Qwen4-35B-A3B; cuantización ternaria PTQ1_0 (MoTE) |
| Parametros totales | 35B (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (PTQ1_0), 1,75 bpw en el checkpoint principal; sub-1-bit (0,787 bpp) en la variante LB2-v2 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería declarada); artefactos adicionales en WASM y ELF estático |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen4-35B-A3B`, un transformer con arquitectura Mixture-of-Experts de 35B parámetros totales y aproximadamente 3B activos por token. Sobre él, Aitherium aplica una cuantización post-entrenamiento ternaria denominada PTQ1_0-MoTE, que reduce el checkpoint principal a 8,81 GiB en GPU con 1,75 bits por peso. La model card menciona además drafters especulativos sin pérdida (`MTP-v1` y `MTP-v2-blk40-1207`) y un módulo de visión nativo (`mmproj`), lo que indica soporte multimodal en el checkpoint de referencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base; la model card no los detalla. La innovación técnica destacable no está en el entrenamiento sino en el runtime que lo acompaña: un agente en C freestanding compilado con `-ffreestanding -nostdlib`, sin librerías compartidas, que implementa SHA-256 conforme a FIPS-180-4 en el propio binario y realiza triaje de STIX 2.1 y CVE. El segundo nivel emplea el MoE de 35B únicamente ante escalados críticos, con verificación en vivo de políticas mediante una secuencia HTTP `RED -> PATCH -> GREEN`, comprobación anti-trampa con IP de atacante rotada (`127.0.0.1`) y regresión de tráfico benigno antes del sellado Ed25519.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen4-35B-A3B, con cuantización ternaria que preserva la arquitectura MoE.
- Triaje de artefactos de seguridad: parseo de STIX 2.1, CVE y avisos, clasificación de vectores de ataque y síntesis de políticas defensivas iniciales en el runtime de nivel 1.
- Cálculo de prueba de ejecución SHA-256 (FIPS-180-4) dentro del propio binario, sin dependencias externas.
- Verificación y sellado criptográfico: firmas Ed25519 (`awseal`) y empaquetado en bundles `.awpack` gestionados por `awpatch`.
- Soporte de visión nativa mediante `mmproj` en el checkpoint de referencia, según la model card.
- Decodificación especulativa sin pérdida con drafters `MTP-v1` y `MTP-v2-blk40-1207`.
- Despliegue en entornos restringidos: binarios WASM con cero importaciones (Cloudflare Workers, navegador) y ELF estático x86-64 sin `PT_INTERP` ni `PT_DYNAMIC`.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- **Triaje masivo de alertas de seguridad**: el runtime de nivel 1 procesa lotes de artefactos STIX/CVE en paralelo con un coste de API cero. En la prueba documentada, 11.068 artefactos se repartieron entre 5.000 aislamientos WASM en Cloudflare Workers, 3.000 procesos en 20 VMs de GitHub Actions y 3.068 procesos ELF locales, con un tiempo de cómputo de 2,52 s y 0 IDs perdidos.

- **SOC autónomo con escalado selectivo**: solo los eventos clasificados como CRITICAL despiertan el MoE de 35B, lo que reduce el consumo de GPU a los casos que realmente requieren razonamiento complejo. El modelo genera entonces políticas de firewall o guard que deben superar la prueba HTTP en vivo.

- **Generación y validación de reglas de firewall en producción**: cada política propuesta por el modelo pasa por cinco etapas de verificación (`RED -> PATCH -> GREEN`), incluida una comprobación anti-trampa con IP de atacante rotada y una regresión de tráfico benigno, antes de aplicarse. Esto permite automatizar el parcheo con garantías medibles: 10,04 s de tiempo medio hasta el parche (MTTP) sobre silicio DGX Spark.

- **Despliegue en el edge con recursos mínimos**: el binario WASM de 13,15 KiB y cero importaciones puede ejecutarse en Cloudflare Workers o directamente en el navegador, lo que habilita auditorías de seguridad in-browser sin backend. La demo `swarm10k.agentvs.ai` ilustra este patrón con un auditor WebCrypto interactivo.

- **Distribución verificable de parches**: los bundles `.awpack` firmados con Ed25519 y el toolpack `awpatch` (verify, status, apply, rollback, export) permiten distribuir reglas de seguridad con procedencia criptográfica y rollback, adecuado para cadenas de suministro reguladas.

- **Visualización OSINT a gran escala**: la superficie `shadowbroker.aitherium.com` ejecuta 30 agentes ELF sin librerías sobre un mapa MapLibre WebGL a 30 fps con 12 corredores, un caso de uso de monitorización geoespacial de amenazas en tiempo real.

- **Evaluación de modelos cuantizados en hardware local**: el checkpoint ternario de 8,81 GiB permite ejecutar un MoE de 35B en una sola GPU, útil para laboratorios que quieran medir el impacto de la cuantización extrema en tareas de razonamiento sobre seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card proporciona métricas operativas del sistema, no de calidad del modelo:

| Metrica | Valor reportado |
|---|---|
| Artefactos procesados en la prueba | 11.068 |
| Tiempo de cómputo del barrido de nivel 1 | 2,52 s (23,0 s extremo a extremo con arranque de VMs) |
| Tiempo medio de triaje por agente | 0,228 ms |
| IDs perdidos | 0 |
| Gasto marginal en API cloud | 0,00 USD |
| MTTP medio (DGX Spark) | 10,04 s |
| Throughput single-stream (B=1) | 42,5 tok/s |
| TTFT medio | 2,82 s |
| Tamano del binario WASM | 13.466 B (13,15 KiB) |
| Tamano del ELF estático x86-64 | 14.856 B (14,51 KiB) |
| Tamano del checkpoint principal | 8,81 GiB (1,75 bpw) |
| Tamano del checkpoint LB2-v2 | 5,207 GiB (0,787 bpp) |

## Requisitos de hardware

- **VRAM estimada**: el checkpoint PTQ1_0-MoTE ocupa 8,81 GiB en GPU, por lo que requiere al menos 10-12 GiB de VRAM para inferencia con overhead de contexto. La variante LB2-v2 de 5,207 GiB reduce el requisito a unos 6-8 GiB.
- **GPU recomendadas**: DGX Spark es la plataforma de referencia reportada por el autor. Por tamaño, cabría también en RTX 4090 (24 GiB), RTX 4080 (16 GiB) y A100/H100 con holgura.
- **Consumer GPU**: sí, el checkpoint ternario de 8,81 GiB cabe en GPUs de consumo con 12 GiB o más; la variante sub-1-bit cabe en GPUs de 8 GiB.
- **Opciones de despliegue**: llama.cpp y Ollama por el formato GGUF; el runtime de nivel 1 se despliega como WASM en Cloudflare Workers o navegador, o como ELF estático en Linux x86-64. No se mencionan vLLM ni TGI en la información disponible.
- **Latencia y throughput**: 42,5 tok/s en single-stream con B=1 y TTFT medio de 2,82 s sobre DGX Spark, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aitherium/awzeal-microsec (base Qwen4-35B-A3B) | 35B totales, ~3B activos | no disponible | Ternaria 1,75 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Original (BF16/FP16 presumiblemente) | según modelo base | Hugging Face |
| Aitherium/AitherZeal-35B-v2-LB2-v2 | 35B totales, ~3B activos | no disponible | Sub-1-bit, 0,787 bpp | no disponible | Hugging Face |
| Aitherium/AitherBits-4B-v2-PTQ1_0 | 4B | no disponible | Ternaria | no disponible | Hugging Face |

La comparativa con modelos de la misma categoría fuera del ecosistema Aitherium no está disponible en la información proporcionada. No se dispone de datos de benchmarks que permitan contrastar calidad frente a otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- **Repositorio sin pesos**: el tamaño declarado es 0.0 GB y las descargas son 0; los pesos reales residen en repositorios hermanos (`AitherZeal-35B-v2-PTQ1_0-MoTE`, `AitherZeal-35B-v2-LB2-v2`), no en este.
- **Idioma**: solo inglés según la etiqueta del repositorio; no hay evidencia de soporte multilingüe.
- **Contexto desconocido**: la longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- **Cuantización ternaria**: la reducción a 1,75 bpw puede degradar el rendimiento en tareas de razonamiento fino, matemáticas o código; no hay benchmarks publicados que cuantifiquen esta pérdida.
- **Riesgo de alucinación**: el modelo de nivel 2 genera políticas de seguridad que se aplican a producción; el sistema mitiga el riesgo con verificación HTTP en vivo y regresión de tráfico benigno, pero un fallo en esas comprobaciones podría propagar reglas incorrectas.
- **Dependencia de la cadena de verificación**: la seguridad del flujo depende de la corrección de las firmas Ed25519, del sellado `awseal` y del toolpack `awpatch`; un compromiso de esas claves invalida las garantías de procedencia.
- **Métricas no auditadas de forma independiente**: las cifras de rendimiento (2,52 s, 42,5 tok/s, 10,04 s de MTTP) proceden del autor y no se han verificado externamente en la información disponible.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los repositorios hermanos y del modelo base Qwen4-35B-A3B, que pueden diferir.
- **Madurez**: proyecto con 0 descargas y 0 likes, publicado en diciembre de 2026; sin evidencia de adopción comunitaria ni de mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aitherium/awzeal-microsec
- Dataset de recibos verificables: https://huggingface.co/datasets/Aitherium/awzeal-microsec-11068-receipts
- Checkpoint principal: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Checkpoint sub-1-bit: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Checkpoint ternario 4B: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Auditor interactivo en navegador: https://swarm10k.agentvs.ai/
- Análisis técnico: https://blog.aitherium.com/blog/from-11068-zero-libc-agents-to-autonomous-soc-and-shadowbroker
- Mapa OSINT del enjambre: https://shadowbroker.aitherium.com/
- Visualizador global en vivo: https://live.agentvs.ai/?stage=swarm
- Calendario Nixmas: https://www.openaw.org/nixmas
- Espejo de releases en GitHub: https://github.com/Aitherium/aitherkvcache
- Ejecución de CI de referencia: https://github.com/Aitherium/awrun/actions/runs/47960898340
