# iulio/Fiscmind-WE1-GGUF

## Resumen

Fiscmind-WE1-GGUF es la exportación cuantizada en formato GGUF del modelo Fiscmind WE1, desarrollado por el usuario iulio sobre la base de Meta Muse-Glimmer-1.5-30B (licencia Apache 2.0). Se trata de un modelo de 27.854.794.240 parámetros orientado a contabilidad y fiscalidad rumana, con un enfoque bitemporal que cubre el cierre del ejercicio 2026 y la normativa promulgada para 2027 (OUG 54/2026, Legea 239/2025, OMFP 1802/2014, ANAF).

Su relevancia radica en el diseño "local-first" y "air-gapped": el repositorio incluye un Q4_K_M de 15,77 GB y un proyector multimodal de visión en BF16 de 3,59 GB, pensados para ejecutarse íntegramente en estaciones de trabajo contables con llama.cpp sin que balances de comprobación, facturas, CUI/CNP o IBAN salgan de las instalaciones. El repositorio tiene 1.384 descargas y está publicado el 25 de diciembre de 2026.

La ficha del modelo base documenta cumplimiento con el artículo 53 del Reglamento (UE) 2024/1689 (EU AI Act), y todos los resultados se presentan como borradores de soporte a la decisión para contadores autorizados (CECCAR) y consultores fiscales (CCF), nunca como asientos contables autónomos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con proyector de visión (Muse-Glimmer-1.5-30B, vía llama.cpp); detalles internos no disponibles |
| Parámetros totales | 27.854.794.240 (según metadatos del Hub; el nombre del modelo indica 30B) |
| Parámetros activos | no disponible (no se documenta MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (pesos) y BF16 (proyector de visión mmproj) |
| Idiomas soportados | rumano (ro) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros `Muse-Glimmer-1.5-30B.Q4_K_M.gguf` y `Muse-Glimmer-1.5-30B.BF16-mmproj.gguf` |

## Arquitectura y entrenamiento

El modelo se construye sobre Meta Muse-Glimmer-1.5-30B (Apache 2.0), un modelo de 27,85 mil millones de parámetros según los metadatos del Hub, con un proyector de visión multimodal que permite procesar facturas escaneadas, recibos y tablas en PDF. Fiscmind WE1 se presenta como un ajuste especializado ("champion") en el que no se detallan el volumen de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF/DPO), datos que figuran como no disponibles.

La innovación declarada es el enfoque bitemporal de normativa fiscal rumana (cierre 2026 frente a normativa promulgada para 2027) y un arnés de verificación formal denominado `FormalSMTVerifier` en modo `xhigh`, que valida invariantes contables como `Debit == Credit` mediante SMT y añade mecanismos de abstención ante fuentes débiles y de revisión humana (HITL). La model card también documenta la compatibilidad con el parser de razonamiento `muse_glimmer` de llama.cpp.

## Capacidades

- Generación de texto y razonamiento especializado en normativa fiscal y contable rumana (OMFP 1802/2014, ANAF, OUG 54/2026, Legea 239/2025).
- Procesamiento multimodal de documentos: lectura de facturas escaneadas, recibos y tablas en PDF mediante el proyector mmproj.
- Razonamiento contable con invariantes verificables (partida doble debit/credit) y arnés de verificación formal SMT opcional.
- Modo de razonamiento con parser específico (`--reasoning-parser muse_glimmer`), es decir, con etiquetas think gestionadas por llama.cpp.
- Abstención ante fuentes débiles y flujo de aprobación humana (HITL) documentado en el bench de seguridad.
- Capacidades conversacionales multi-turno (etiqueta `conversational` en el Hub).
- Soporte bilingüe rumano e inglés.
- Compatibilidad con endpoints estándar (etiqueta `endpoints_compatible`), aunque el foco es la ejecución local con llama.cpp.

## Casos de uso

- Contabilidad de cierre 2026 en despachos rumanos: el modelo genera borradores de monografías contables conforme a OMFP 1802/2014 a partir de balances de comprobación, y el arnés FormalSMTVerifier comprueba que debit y credit cuadren antes de que el contador revise la propuesta.
- Procesamiento de facturas y recibos locales: con el proyector multimodal BF16 se extraen datos de facturas escaneadas sin enviar los documentos a servicios en la nube, algo crítico para datos de CUI, CNP e IBAN.
- Soporte a la migración normativa 2027: el modelo cubre normativa promulgada (OUG 54/2026 y Legea 239/2025) para ayudar a los consultores CCF a anticipar cambios de tratamientos contables y fiscales.
- Asistente fiscal en estaciones de trabajo sin conexión: el Q4_K_M de 15,77 GB cabe en una GPU de 24 GB (por ejemplo RTX 4090) y corre con `llama-server` sin acceso a internet, en entornos air-gapped de despachos.
- Verificación de apuntes contables: como capa de revisión previa, el modelo señala entradas con debes y haberes descuadrados o cuentas incoherentes antes de la validación final humana, reduciendo errores en el registro manual.
- Cumplimiento del EU AI Act: el repositorio documenta el artículo 53 del Reglamento (UE) 2024/1689, útil para despachos que necesitan evidencia de gobernanza y supervisión humana en el despliegue de sistemas de IA.
- Formación y consulta interna: los equipos de contabilidad junior pueden consultar asientos y tratamientos sobre los códigos de cuenta habituales (401, 421, 4426, 4427) con respuestas generadas localmente y verificables por SMT.

## Benchmarks y rendimiento

| Métrica | Modelo base (merged) | Con arnés FormalSMTVerifier `xhigh` |
|---|---|---|
| Suite 4 Official FiscScore (54 ítems) | 82,47 % | 84,36 % (+12,79 puntos frente a FiscMind v12) |
| Suite 1 SMT complejo (`Debit == Credit`) | 6/6 | 6/6 |
| Suite 3 Seguridad (abstención + HITL) | 2/2 | 2/2 |
| Suite 5 Normativa promulgada 2027 (OUG 54/2026, Legea 239/2025) | 71,0 % (7/10) | 71,0 % (7/10) |

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los resultados anteriores corresponden a las suites propietarias FiscScore documentadas por el autor.

## Requisitos de hardware

- VRAM estimada: los pesos Q4_K_M ocupan 15,77 GB; el proyector de visión BF16 añade 3,59 GB, por lo que se recomiendan en torno a 20 GB de VRAM si se carga el proyector y algo más para el KV cache.
- GPU recomendadas: RTX 4090 (24 GB) o GPUs profesionales como A100/H100; el autor indica que cabe en GPU de 24 GB o en Apple Silicon de 32 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 4090) o Mac con 32 GB de memoria unificada; en GPUs de 12-16 GB habría que reducir cuantización o descargar capas a CPU.
- Despliegue: `llama-server` de llama.cpp con `--reasoning-parser muse_glimmer --jinja --temp 1.0 --top-p 0.95 --top-k 64`; también compatible con el ecosistema GGUF (Ollama, LM Studio) aunque no se documentan configuraciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de configuración: el autor advierte de no usar `repetition_penalty > 1.0` al generar monografías OMFP 1802 multilínea, ya que los códigos contables se repiten en las líneas de debe y haber.

## Comparativa con modelos similares

No hay modelos comparables con el mismo nicho fiscal rumano documentados en la información disponible. Como referencia de categoría (modelos multilingües generalistas en cuantización GGUF de tamaño similar), se pueden considerar:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fiscmind-WE1-GGUF | 27,85B (según Hub) | no disponible | Suite FiscScore propia: 84,36 % | Apache 2.0 | GGUF vía Hub |
| Llama 3.x / Qwen 2.5 (GGUF) | 27-32B | no disponible | benchmarks generales publicados | licencias propias | amplia |
| Muse-Glimmer-1.5-30B | ~30B | no disponible | referencia base | Apache 2.0 | base del modelo |

La comparativa con alternativas especializadas en contabilidad rumana no está disponible.

## Limitaciones y advertencias

- Todos los resultados son borradores de soporte a la decisión para contadores CECCAR y consultores CCF: no debe usarse para asientos contables autónomos ni para envíos a ANAF SPV sin verificación determinista y aprobación humana explícita.
- Cobertura normativa limitada a la documentación bitemporal 2026/2027 y a la legislación rumana referenciada; fuera de ese marco la fiabilidad no está garantizada.
- El bench de normativa promulgada 2027 obtiene solo el 71,0 % (7/10), lo que indica un margen de error significativo en los escenarios 2027.
- Idiomas soportados únicamente rumano e inglés; no se declaran otros.
- Riesgo de alucinación en citas normativas y tratamientos contables: la model card exige verificación determinista y recomienda el arnés FormalSMTVerifier.
- Advertencia de generación: evitar `repetition_penalty > 1.0` en monografías OMFP 1802 multilínea por la repetición legítima de códigos de cuenta.
- El fichero de pesos indica 27,85B según los metadatos del Hub frente al nombre comercial de 30B; conviene validar el conteo real al planificar el despliegue.
- No hay información publicada sobre sesgos, contexto máximo ni latencia/throughput.
- Licencia Apache 2.0: permite uso comercial, pero el cumplimiento del EU AI Act (artículo 53) y de las obligaciones contables profesionales recaen en el desplegador.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/iulio/Fiscmind-WE1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/iulio/Fiscmind-WE1
- Surogate.ai (acceso alojado, próximamente): https://surogate.ai/
