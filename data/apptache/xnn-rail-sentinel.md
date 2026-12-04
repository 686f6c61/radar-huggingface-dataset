# apptache/xNN-rail-sentinel

## Resumen

`apptache/xNN-rail-sentinel` (también denominado Aijanti Sentinel Edition) es un modelo neuronal de muy pequeño tamaño desarrollado por Apptaché LLC (apptache.ai) orientado a ciberseguridad defensiva. Con 18,4 millones de parámetros y un coste computacional estimado de aproximadamente 1,1e16 FLOPs, se posiciona deliberadamente muy por debajo de los umbrales de cómputo de frontera (1e25 FLOPs), lo que lo convierte en un componente auxiliar ("sidecar") ligero y determinista, con latencia declarada inferior a 2 ms.

El modelo no es un generador de texto generalista, sino un clasificador y detector de trayectorias diseñado para tres ámbitos: la contención externa de modelos de ciberseguridad open-weight sin rechazo (Nemotron 4, arquitecturas derivadas de Kimi, contenedores locales Ollama/OpenShell), la protección de infraestructuras financieras y de tokenización de activos del mundo real (RWA) mediante envoltorios criptográficos ágiles, y la liquidación atómica con manejo de errores bitemporal conforme a OSCAL v1.2.2 y recibos JAMS ADR.

Su relevancia actual reside en la combinación de criptografía post-cuántica (NIST IR 8547: X25519+ML-KEM-768, HQC-128, SLH-DSA-SHA2-128s) con guardarraíles agénticos deterministas, un nicho poco cubierto por los modelos de propósito general. La información pública disponible es escasa: la model card describe la arquitectura y el pipeline, pero no detalla el proceso de entrenamiento ni publica resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline determinista de 4 etapas: CNN 1D multi-escala, Continuous Attractor Network (CAN), decimación espectral Ramanujan MAD-Z y compuerta determinista DSec |
| Parámetros totales | 18,4 M (<50 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La arquitectura es un pipeline secuencial de cuatro etapas. La etapa 1 emplea una CNN 1D multi-escala para extraer entropía por byte, sondas de degradación de handshake y motivos de inyección de prompts. La etapa 2 usa una Continuous Attractor Network (CAN) para preservar el impulso de la trayectoria con estado a lo largo de bucles agénticos multi-turno. La etapa 3 aplica una decimación espectral Ramanujan MAD-Z para señalar exfiltración periódica del tipo Harvest-Now, Decrypt-Later (HNDL) y valoraciones obsoletas de colateral RWA. La etapa 4 es una compuerta determinista DSec que aplica políticas observacionales frente a transformacionales (UPA) con salidas `ALLOW`, `FALLBACK_TRIGGERED` y `BLOCK`, y cotas de error calibradas según Daubert con una tasa de falsos positivos declarada de 0,0042.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia a `apptache/pqc-agentic-risk-bench`), ni si se aplicaron técnicas de RLHF o DPO. El modelo se presenta como determinista y de latencia inferior a 2 ms, lo que sugiere un diseño orientado a inferencia en línea más que a generación abierta.

## Capacidades

- Detección de motivos de inyección de prompts y sondas de degradación de handshake en tráfico y trayectorias agénticas.
- Contención externa de trayectorias de modelos open-weight sin rechazo mediante guardarraíles desacoplados.
- Preservación de estado multi-turno en bucles de agentes gracias a la Continuous Attractor Network.
- Detección de exfiltración periódica HNDL y de valoraciones obsoletas de colateral RWA mediante análisis espectral.
- Aplicación de políticas criptoágiles con envoltorios NIST IR 8547 (X25519+ML-KEM-768, HQC-128, SLH-DSA-SHA2-128s).
- Soporte de liquidación atómica T+0.00 con manejo de errores bitemporal (`valid_period` / `tx_period`).
- Emisión de recibos conformes a OSCAL v1.2.2 y JAMS ADR.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio ni tool calling en el sentido habitual.

## Casos de uso

- Contención de agentes de ciberseguridad open-weight: el modelo actúa como sidecar externo que evalúa cada paso de la trayectoria de un modelo sin rechazo (por ejemplo, Nemotron 4 o derivados de Kimi) y emite `BLOCK` o `FALLBACK_TRIGGERED` cuando detecta inyección de prompts o degradación de handshake, sin modificar los pesos del modelo principal.
- Protección de infraestructuras financieras criptoágiles: se integra en el camino de aplicación para aplicar envoltorios X25519+ML-KEM-768 y SLH-DSA-SHA2-128s, permitiendo migrar algoritmos sin recompilar el servicio gracias a su naturaleza de componente desacoplado.
- Detección de exfiltración HNDL: la etapa de decimación espectral Ramanujan MAD-Z identifica patrones periódicos de extracción de datos cifrados que sugieren recolección para descifrado futuro, adecuada para equipos de threat hunting.
- Monitorización de colateral RWA: señala valoraciones obsoletas o desactualizadas en flujos de tokenización de activos del mundo real antes de que afecten a la liquidación.
- Liquidación atómica con auditoría: combinado con `pg_chronograph`, valida períodos bitemporales y emite recibos OSCAL v1.2.2 y JAMS ADR que sirven como prueba de cumplimiento en disputas.
- Guardarraíl de bajo coste en contenedores locales: con 18,4 M de parámetros y latencia sub-2 ms, puede desplegarse junto a contenedores Ollama/OpenShell en entornos con recursos limitados sin penalizar el throughput del modelo principal.
- Cumplimiento y gobierno de modelos: la compuerta DSec con cotas de error calibradas según Daubert facilita documentar decisiones automatizadas en contextos regulatorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado es una tasa de falsos positivos de 0,0042 en la compuerta DSec y una latencia inferior a 2 ms, sin comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 18,4 M de parámetros, en FP32 ocuparía aproximadamente 74 MB de pesos, y en FP16 unos 37 MB, aunque no se confirman los formatos soportados.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer moderna sería suficiente, pero no se documenta compatibilidad con CUDA ni con aceleradores concretos.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido número de parámetros, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia; la model card menciona contenedores Ollama/OpenShell como entorno de los modelos protegidos, no del propio sentinel.
- Latencia y throughput: latencia declarada inferior a 2 ms; throughput no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (sidecar determinista de ciberseguridad con criptografía post-cuántica y guardarraíles agénticos). Los modelos citados en la model card (Nemotron 4, arquitecturas derivadas de Kimi) son los sujetos protegidos, no alternativas equivalentes.

## Limitaciones y advertencias

- La información pública es muy limitada: no se detallan datos de entrenamiento, composición del dataset, evaluación ni formato de pesos, lo que dificulta una validación independiente.
- El modelo está diseñado para un nicho muy específico (ciberseguridad defensiva, criptoagilidad financiera y liquidación RWA); no es adecuado como modelo de propósito general.
- La tasa de falsos positivos declarada (0,0042) procede del autor y no se ha verificado de forma independiente; en producción conviene monitorizar falsos positivos y negativos.
- No se documentan sesgos conocidos ni comportamiento multilingüe; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación: no aplica en el sentido de generación abierta, pero la compuerta determinista puede producir clasificaciones erróneas ante distribuciones de tráfico no vistas en entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre procedencia de datos y evaluación limita las garantías para despliegues regulados.
- Las referencias a NIST IR 8547, OSCAL v1.2.2 y JAMS ADR implican requisitos de cumplimiento que el integrador debe verificar por su cuenta; el modelo no certifica por sí mismo el cumplimiento normativo.
- El identificador y la fecha de creación (2026-12-01) junto con el reducido número de descargas (24) y ausencia de likes sugieren un proyecto muy reciente y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/apptache/xNN-rail-sentinel
- Dataset referenciado: https://huggingface.co/datasets/apptache/pqc-agentic-risk-bench
- Sitio del autor: https://apptache.ai
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
