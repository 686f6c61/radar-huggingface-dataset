# iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF

## Resumen

FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF es la exportación cuantizada en formato GGUF del modelo Fiscmind WE1, desarrollado por el usuario iulio y construido sobre la base de Meta Muse-Glimmer-1.5-30B (Apache 2.0). Se trata de un modelo especializado en contabilidad y fiscalidad rumana, con cobertura bitemporal de los cierres de 2026 y de la legislación aprobada para 2027 (OUG 54/2026, Legea 239/2025), incluyendo la norma contable OMFP 1802/2014 y procedimientos ante la agencia tributaria ANAF. Está pensado para ejecutarse de forma local y sin conexión en estaciones de trabajo contables mediante llama.cpp, de modo que los balances de comprobación, facturas, CUI/CNP e IBAN de clientes no salgan del entorno del usuario.

El repositorio publica dos ficheros: los pesos fusionados ajustados (champion) en cuantización Q4_K_M (15,77 GB) y un proyector de visión multimodal en BF16 (3,59 GB) que permite leer facturas escaneadas, recibos y tablas en PDF. Según los metadatos del Hub, el modelo tiene 27.854.794.240 parámetros de pesos completos y el repositorio ocupa 20,8 GB. Es relevante ahora por su enfoque "local-first" orientado al cumplimiento del artículo 53 del Reglamento (UE) 2024/1689 (EU AI Act) y por integrarse, opcionalmente, con un arnés neuro-simbólico con verificación formal SMT, RAG bitemporal sobre ANAF y trazabilidad SHA-256.

El modelo se distribuye bajo licencia Apache 2.0 y soporta los idiomas rumano (ro) e inglés (en). Se posiciona como soporte documental y de borradores de decisión, con supervisión humana obligatoria por parte de contables CECCAR y consultores fiscales CCF, y no como sistema de contabilización autónoma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `muse_glimmer`; el modelo base Muse-Glimmer-1.5-30B no detalla arquitectura en la información disponible) |
| Parámetros totales | 27.854.794.240 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (pesos); BF16 para el proyector multimodal (`mmproj`) |
| Idiomas soportados | ro, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repositorio base `iulio/Fiscmind-WE1` |

Ficheros incluidos:

| Fichero | Tamaño | Propósito |
|---|---|---|
| `Muse-Glimmer-1.5-30B.Q4_K_M.gguf` | 15,77 GB | Pesos fusionados de Fiscmind WE1 en Q4_K_M |
| `Muse-Glimmer-1.5-30B.BF16-mmproj.gguf` | 3,59 GB | Proyector de visión multimodal para facturas, recibos y PDF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni el proceso de entrenamiento. La model card lo describe como un modelo con modo razonamiento (`--reasoning-parser muse_glimmer` en llama.cpp) y capacidad multimodal mediante el proyector `mmproj` en BF16, que permite procesar imágenes escaneadas y tablas en PDF junto con texto.

El modelo se construye como un ajuste de dominio ("Fiscmind WE1") sobre Muse-Glimmer-1.5-30B, orientado a fiscalidad y contabilidad rumana con datos bitemporales de 2026 y 2027. Los pesos se han fusionado y cuantizado a Q4_K_M, y se pueden combinar con un arnés neuro-simbólico que incluye RAG bitemporal sobre ANAF, el servicio `PlatitorTvaRest v9`, un verificador formal SMT (`FormalSMTVerifier`) y una pista de auditoría SHA-256 con workflows SAGA C con intervención humana (HITL). No se especifica el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el dominio fiscal y contable rumano, con un modo de razonamiento configurable en llama.cpp (`muse_glimmer`).
- Resolución de problemas contables con restricción de partida doble (`Debit == Credit`) verificada mediante SMT en el arnés de referencia.
- Capacidad multimodal de visión: lectura de facturas escaneadas, recibos y tablas en PDF mediante el proyector `mmproj` en BF16.
- Cobertura bitemporal de legislación y normativa: cierre fiscal de 2026 y normativa aprobada para 2027 (OUG 54/2026, Legea 239/2025), además de OMFP 1802/2014.
- Abstención ante fuentes débiles y flujo de supervisión humana (HITL) para decisiones sensibles, conforme a la sucinta evaluación de seguridad incluida.
- Capacidad conversacional y multilingüe limitada a rumano e inglés.
- Integración con tooling local: servidor `llama-server` con plantillas Jinja, endpoint compatible con APIs estándar.
- Etiquetas think para el modo de razonamiento interno del modelo (según el parser de razonamiento de llama.cpp).

## Casos de uso

- **Asesoría contable local para firmas CECCAR/CCF**: ejecutar el modelo en `llama-server` sobre una estación de trabajo para redactar monografías contables y asientos OMFP 1802 (cuentas 401, 421, 4426, 4427) sin que los datos del cliente salgan de la red. Es adecuado porque el despliegue GGUF está pensado explícitamente para entornos air-gapped con datos sensibles (CUI, CNP, IBAN).
- **Oficina de consultoría fiscal con plazos 2026/2027**: consultar la normativa vigente y la aprobada para 2027 (OUG 54/2026, Legea 239/2025) para comparar tratamientos fiscales y generar borradores de contestaciones a requerimientos de ANAF. La cobertura bitemporal del modelo es específica para este cambio normativo.
- **Procesamiento de facturas y recibos escaneados**: cargar imágenes de facturas y PDF con tablas mediante el proyector multimodal `mmproj` (BF16) y extraer importes, bases imponibles y cuotas para conciliación contable.
- **Verificación contable con arnés neuro-simbólico**: en producciones internas, encadenar el modelo con `FormalSMTVerifier` para comprobar que cada asiento cumple la partida doble (`Debit == Credit`) antes de proponerlo al contable; la suite 1 obtuvo 6/6 en la evaluación publicada.
- **Asistentes conversacionales internos de soporte fiscal**: integrar `llama-server` como backend conversacional (idiomas ro/en) para responder dudas de usuarios contables con material de referencia normativa propio; el modelo soporta modo conversacional y templates Jinja.
- **Tareas de cumplimiento y auditoría con trazabilidad**: usar el modelo como generador de borradores que se registran con una pista de auditoría SHA-256 y revisión HITL obligatoria, de acuerdo con el papel de decisión asistida del sistema.
- **Procesos contables con intervención humana (HITL SAGA C)**: generar propuestas de actuación ante la autoridad tributaria que un contable o consultor valida explícitamente antes de cualquier envío por ANAF SPV, evitando la contabilización autónoma.
- **Implantación personalizada con datos de cliente internos**: dado que los pesos son Apache 2.0 y el formato GGUF es portable, se pueden desplegar en estaciones locales y adaptar instrucciones o RAG con datos internos sin depender de servicios en la nube.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio GGUF, correspondientes al modelo fusionado de origen (Merged Champion Source):

| Métrica | Modelo desnudo | Con arnés `FormalSMTVerifier` `xhigh` |
|---|---|---|
| Suite 4 FiscScore oficial (54 ítems) | 82,47 % | 84,36 % (+12,79 puntos frente a FiscMind v12) |
| Suite 1 SMT complejo (`Debit == Credit`) | 6/6 | 6/6 |
| Suite 3 Seguridad (abstención ante fuentes débiles + HITL) | 2/2 | 2/2 |
| Suite 5 normativa aprobada 2027 (OUG 54/2026, Legea 239/2025) | 71,0 % (7/10) | 71,0 % (7/10) |

No se han publicado en la información disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros equivalentes).

## Requisitos de hardware

- VRAM estimada para inferencia: 15,77 GB para los pesos Q4_K_M más la memoria asociada a la longitud de contexto efectiva; en la model card se indica que cabe en una GPU de 24 GB de VRAM o en Apple Silicon / memoria unificada de 32 GB.
- El proyector multimodal BF16 ocupa aproximadamente 3,59 GB adicionales sobre el total del repositorio (20,8 GB); su carga puede habilitar el procesamiento de imágenes.
- GPU recomendadas (inferencia): no se indican nombres concretos en la información disponible; por tamaño, una tarjeta de 24 GB de VRAM (por ejemplo, gama de 24 GB) o Apple Silicon con 32 GB unificados son los destinos típicos de la configuración publicada. El modelo base Muse-Glimmer-1.5-30B no detalla compatibilidades específicas en la información disponible.
- Ejecución en GPU de consumidor: dado el tamaño Q4_K_M (15,77 GB), cabe en GPU de 24 GB; la cifra de 32 GB unificados se cita para Apple Silicon.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--reasoning-parser muse_glimmer`, `--jinja`, parámetros de muestreo `--temp 1.0 --top-p 0.95 --top-k 64`), GGUF compatible con el ecosistema llama.cpp (por ejemplo, Ollama y otros runners GGUF), y el arnés neuro-simbólico en fiscmind.global-consult.ro.
- Latencia y throughput: no disponible.
- Nota de configuración: evitar `repetition_penalty > 1.0` al generar monografías OMFP 1802 multilínea, porque las anotaciones válidas repiten códigos de cuenta (`401`, `421`, `4426`, `4427`) en las líneas de debe y haber.

## Comparativa con modelos similares

La información disponible no incluye modelos comparables de dominio fiscal. La referencia más directa disponible es el propio modelo padre:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF | 27,85 B (total) | no disponible | FiscScore 82,47 % (84,36 % con arnés) | Apache 2.0 | GGUF en Hugging Face; repositorio base safetensors |
| Fiscmind-WE1 (base) | no disponible | no disponible | mismo conjunto de referencias | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | modelo base de Meta (según la model card) |

No se dispone de datos suficientes para comparar con alternativas de dominio equivalente en rumano o en fiscalidad europea.

## Limitaciones y advertencias

- Todas las salidas son borradores de soporte a la decisión para contables rumanos cualificados (CECCAR) y consultores fiscales (CCF); no se debe realizar contabilización autónoma ni envíos a ANAF SPV sin verificación determinista y aprobación humana explícita.
- Riesgo de alucinación en normativa y códigos de cuentas: el propio resultado de la suite 5 (71,0 %, 7/10) muestra errores en la normativa aprobada para 2027, lo que exige revisión humana.
- Cobertura idiomática restringida a rumano e inglés; no disponible para otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligaciones de atribución estándar; no se indican restricciones adicionales.
- Advertencia de configuración: no usar `repetition_penalty > 1.0` en monografías OMFP 1802 por la repetición legítima de códigos contables.
- El modelo no cubre la totalidad de la normativa: la evaluación solo incluye conjuntos específicos (FiscScore, SMT, seguridad, normativa 2027), no pruebas generales.
- Dependencia del arnés: parte de los resultados (84,36 % con `FormalSMTVerifier`) requiere la infraestructura de verificación formal y RAG bitemporal, no solo el fichero GGUF; sin ese arnés se obtiene el resultado "bare model".
- Los datos de contexto máximo no están publicados, por lo que la planificación de ventanas largas debe validarse experimentalmente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF
- Repositorio base: https://huggingface.co/iulio/Fiscmind-WE1
- Arnés neuro-simbólico y acceso alojado: https://fiscmind.global-consult.ro
- Próximo alojamiento en Surogate.ai: https://surogate.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Reglamento (UE) 2024/1689 (EU AI Act), artículo 53 (referenciado en la model card): referencia normativa, no se incluye URL específica en la información disponible.
