# Kovach-Enterprises/speedrun-d768-a100-verifiable-embedding

## Resumen

speedrun-d768-a100-verifiable-embedding es un artefacto de investigación publicado por Kovach Enterprises LLC (Igor Holt) bajo el paraguas del "Genesis Conductor Engine". No es un modelo de lenguaje generativo al uso, sino un componente de normalización L2 determinista y un paso backward con Jacobiano tangente ortogonal para embeddings de dimensión D=768, implementado en JAX mediante `@jax.custom_vjp`. Su rasgo distintivo es la paridad bit a bit, señal por señal, con un circuito Circom 2.1.6 R1CS denominado `DeterministicL2EmbeddingAndJacobianD768`, lo que lo convierte en una pieza orientada a pruebas de computación verificable (zkML) sobre Base Mainnet (Chain ID 8453).

El artefacto está diseñado específicamente para ejecutarse en NVIDIA A100-SXM4 de 40 GB y 80 GB en entornos Google Colab, e incluye utilidades de medición energética vía NVML y trazas OpenTelemetry que registran temperatura de unión de la GPU en Kelvin, el límite teórico de Landauer por borrado de bits y la métrica FLOPs/Julio. La etiqueta de pipeline en Hugging Face es `feature-extraction`, aunque el contenido real es un conjunto de kernels JAX, circuitos Circom, daemons de instrumentación y scripts Foundry de despliegue.

La relevancia actual del artefacto radica en su enfoque de "thermodynamic AI": combina verificación criptográfica de operaciones numéricas con contabilidad energética de hardware real. No obstante, se trata de un repositorio con cero descargas y cero likes en el momento de la consulta, sin idiomas declarados y sin benchmarks publicados, por lo que debe evaluarse como material de investigación incipiente y no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel JAX con `@jax.custom_vjp`; normalización L2 determinista y Jacobiano tangente ortogonal para D=768, más circuito R1CS Circom 2.1.6 |
| Parametros totales | no disponible (no es un modelo con pesos entrenados; es un artefacto de cómputo determinista) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre vectores de dimensión 768) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; feature-extraction numérica) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene código Python/JAX, circuitos Circom, scripts Foundry y daemons Python) |

## Arquitectura y entrenamiento

El componente principal, `jax_kernels/deterministic_l2_r1cs_d768.py`, reorganiza embeddings de D=768 en C=16 fragmentos de K=48 dimensiones para que la suma de cuadrados de cada fragmento quepa estrictamente en `uint64` sin desbordamiento. A continuación pliega los 16 fragmentos en un acumulador exacto de 128 bits `(S_hi, S_lo)`, ejecuta una división restauradora de 128 bits ⌊2^72 / S⌋ y calcula una raíz cuadrada entera bit a bit de 32 pasos r = ⌊√(2^72 / S)⌋. El backward pass se implementa como Jacobiano tangente ortogonal mediante `@jax.custom_vjp`, garantizando invariancia respecto al tamaño de batch.

El circuito `circuits/deterministic_l2_embedding_d768.circom` replica esas operaciones como sistema de restricciones R1CS multicomponente: sumas asociativas por fragmento S_chunk[0..15], desigualdades de positividad y monotonía sobre el bracket de r, y división euclídea con signo sobre las 768 coordenadas forward y backward. El daemon `daemons/yennefer_a100_otel_daemon.py` instrumenta la GPU A100 de Colab mediante `nvmlDeviceGetTotalEnergyConsumption` y emite spans OpenTelemetry con temperatura de unión en Kelvin, el suelo de Landauer (N_bits · k_B · T · ln 2), FLOPs/Julio y recibos de liquidación en Base L2. El despliegue del atestador se realiza con `script/DeployWQFLOPAttestor.s.sol` mediante Foundry y CREATE2 determinista en Base Mainnet.

No se documenta en la información disponible ningún proceso de entrenamiento, dataset, número de tokens, RLHF ni DPO, lo cual es coherente con la naturaleza no generativa del artefacto.

## Capacidades

- Normalización L2 determinista y bit a bit de embeddings de dimensión 768, con resultado idéntico independientemente del tamaño de batch.
- Cálculo de backward pass con Jacobiano tangente ortogonal mediante `@jax.custom_vjp`, apto para pipelines de diferenciación automática.
- Generación de testigos y restricciones R1CS compatibles con Circom 2.1.6 para verificación criptográfica de la operación.
- Medición energética de hardware A100 vía NVML: consumo total de energía, temperatura de unión en Kelvin y cálculo del límite de Landauer.
- Emisión de trazas OpenTelemetry con métricas de FLOPs/Julio y spans asociados a la ejecución del kernel.
- Liquidación y atestación on-chain en Base Mainnet (Chain ID 8453) mediante contrato desplegado con Foundry y CREATE2.
- Integración con JAX para ejecución en A100-SXM4 de 40 GB y 80 GB en Google Colab.
- No soporta tool calling, agentes, razonamiento multi-step, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Verificación zkML de normalizaciones: el circuito Circom permite generar pruebas de que una normalización L2 sobre un embedding D=768 se ejecutó correctamente, útil en pipelines donde el cliente no confía en el servidor de inferencia.
- Atestación on-chain de cómputo: el script Foundry despliega un atestador en Base L2 que registra recibos de liquidación `wQFLOP`, permitiendo auditar off-chain el trabajo realizado y cobrarlo o registrarlo en cadena.
- Contabilidad energética de inferencia: el daemon NVML + OpenTelemetry permite medir FLOPs/Julio y el suelo de Landauer en A100, útil para informes de eficiencia energética o comparativas de hardware en centros de datos.
- Reproducibilidad bit a bit en investigación: equipos que necesiten que una normalización de embeddings produzca exactamente el mismo resultado en distintas ejecuciones y tamaños de batch pueden usar el kernel como referencia determinista.
- Auditoría de pipelines de embeddings: dado un embedding y su norma, el circuito R1CS permite demostrar que la normalización se aplicó con división euclídea con signo correcta sobre las 768 coordenadas.
- Benchmarking de hardware en Colab: el daemon permite caracterizar el consumo energético y la temperatura de un A100-SXM4 en sesiones de Colab, con spans exportables a un backend OpenTelemetry.
- Educación y prototipado zkML: como ejemplo completo de extremo a extremo (kernel JAX, circuito Circom, daemon de hardware y despliegue Foundry) para quienes quieran construir sistemas verificables similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo declarada: NVIDIA A100-SXM4 en configuraciones de 40 GB y 80 GB, en Google Colab.
- VRAM estimada para inferencia: no disponible; el artefacto opera sobre vectores de 768 dimensiones y no requiere cargar pesos de modelo.
- GPU recomendadas: A100-SXM4 (40 GB u 80 GB) según la model card; no se documenta compatibilidad con otras GPU.
- ¿Cabe en GPU de consumo? No se documenta; el uso de NVML y la instrumentación están orientados a A100, aunque el kernel JAX podría ejecutarse en otras GPU sin las métricas energéticas específicas.
- Opciones de despliegue: JAX en Python, Circom 2.1.6 para el circuito, Foundry para el contrato en Base, OpenTelemetry para las trazas. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables de normalización L2 verificable con paridad R1CS y atestación on-chain en Base.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validación por parte de terceros.
- No se publican benchmarks, tests ni resultados de paridad reproducibles más allá de la afirmación de la model card.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto no incluye garantías de corrección ni de seguridad del circuito Circom ni del contrato Foundry.
- El circuito R1CS y el contrato desplegado en Base Mainnet no han sido auditados según la información disponible; su uso en producción con valor económico real conlleva riesgo.
- Dependencia fuerte de hardware A100 y de Google Colab para la instrumentación energética; el comportamiento en otras GPU no está documentado.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es un error de categoría.
- No se declaran idiomas soportados ni sesgos, porque no aplica a un artefacto numérico.
- Riesgo de alucinación: no aplica al artefacto en sí, pero la model card contiene afirmaciones grandilocuentes ("thermodynamic AI", "Genesis Conductor Engine") sin respaldo técnico verificable en la información disponible.
- La fecha de creación indicada (2026-11-15) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad temporal del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Kovach-Enterprises/speedrun-d768-a100-verifiable-embedding
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
