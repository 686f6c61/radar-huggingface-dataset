# iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF

## Resumen

FiscMind WE1 es un modelo de lenguaje especializado en contabilidad y fiscalidad rumana, desarrollado por el usuario iulio sobre la base del modelo Muse-Glimmer-1.5-30B de Meta (licencia Apache 2.0). Esta ficha corresponde a su exportación cuantizada en formato GGUF, pensada para ejecución completamente offline en estaciones de trabajo locales mediante `llama.cpp`, de modo que datos sensibles de clientes (balances de comprobación, facturas, CUI/CNP, IBAN) no salgan de las instalaciones.

El modelo cubre un marco normativo bitemporal: el cierre fiscal de 2026 y la legislación rumana aprobada para 2027 (OUG 54/2026, Legea 239/2025), junto con la normativa contable OMFP 1802/2014 y las obligaciones de reporte ante ANAF. Se distribuye como un paquete de dos ficheros: los pesos cuantizados en Q4_K_M (15,77 GB) y un proyector multimodal de visión en BF16 (3,59 GB) para leer facturas escaneadas, recibos y tablas en PDF.

Su relevancia actual radica en la combinación de especialización de dominio muy estrecha, despliegue local sin conexión y documentación de cumplimiento con el artículo 53 del Reglamento (UE) 2024/1689 (EU AI Act), orientada a despachos de contabilidad rumanos que necesitan asistencia fiscal auditable y con supervisión humana obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; familia no detallada en la información) |
| Parametros totales | 27.854.794.240 (27,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos); BF16 para el proyector multimodal |
| Idiomas soportados | rumano (ro), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF BF16 |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, atención, posible mezcla de expertos), ni los datos de entrenamiento, número de tokens, composición del dataset o si hubo fases de RLHF/DPO. El modelo base es de Meta y se distribuye bajo Apache 2.0.

La innovación destacable de esta variante es la especialización de dominio: el modelo fue ajustado para razonamiento fiscal y contable rumano bitemporal (2026/2027), con soporte de un arnés de verificación formal (`FormalSMTVerifier` en modo `xhigh`) que impone la igualdad de débitos y créditos en asientos contables. La exportación GGUF mantiene el proyector multimodal en BF16 para tareas de visión sobre documentos escaneados, y se recomienda un parser de razonamiento específico (`muse_glimmer`) en `llama-server`.

## Capacidades

- Generación de texto y razonamiento especializado en fiscalidad y contabilidad rumana (OMFP 1802/2014, ANAF, OUG 54/2026, Legea 239/2025).
- Razonamiento multi-paso con modo de razonamiento (etiquetas think) soportado mediante `--reasoning-parser muse_glimmer`.
- Capacidades multimodales de visión: lectura de facturas escaneadas, recibos y tablas en PDF gracias al proyector BF16-mmproj.
- Generación de monografías contables multi-línea con cuentas como 401, 421, 4426 y 4427.
- Verificación formal de partida doble (debe == haber) mediante el arnés FormalSMTVerifier.
- Capacidad de abstención ante fuentes débiles y derivación a supervisión humana (HITL).
- Soporte conversacional multi-turno.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Idiomas: rumano e inglés.

## Casos de uso

- **Cierre contable de ejercicio 2026 en despacho local:** el modelo genera borradores de asientos y monografías OMFP 1802/2014 sobre balances de comprobación que permanecen en la máquina del contable, sin enviar datos de clientes a la nube.
- **Preparación de obligaciones fiscales 2027:** asistencia en la aplicación de la legislación aprobada (OUG 54/2026, Legea 239/2025) para planificar declaraciones y ajustes antes de las presentaciones ante ANAF.
- **Digitalización de facturas y recibos:** el proyector multimodal BF16 permite extraer datos de facturas escaneadas y tablas PDF para incorporarlos a registros contables, con verificación posterior.
- **Validación de partida doble:** integrado con el arnés FormalSMTVerifier, el modelo comprueba que débitos y créditos cuadren en asientos complejos antes de que un humano los apruebe.
- **Asistencia a consultores fiscales (CCF):** borradores de respuesta a consultas sobre tratamiento fiscal de operaciones concretas, con abstención cuando la fuente normativa es débil.
- **Formación y revisión interna en CECCAR:** generación de ejemplos y monografías de práctica para contables colegiados, siempre como material de apoyo sujeto a revisión humana.
- **Despliegue air-gapped en despachos con requisitos de confidencialidad:** ejecución con `llama-server` en GPU de 24 GB o Apple Silicon de 32 GB, sin conexión a internet.

## Benchmarks y rendimiento

Datos publicados por el autor para el modelo fuente fusionado (champion):

| Metrica | Modelo base | Con arnes FormalSMTVerifier (xhigh) |
|---|---|---|
| Suite 4 FiscScore oficial (54 items) | 82,47 % | 84,36 % (+12,79 pts vs FiscMind v12) |
| Suite 1 SMT complejo (Debit == Credit) | 6/6 | 6/6 |
| Suite 3 Seguridad (abstencion + HITL) | 2/2 | 2/2 |
| Suite 5 Legislacion 2027 (OUG 54/2026, Legea 239/2025) | 71,0 % (7/10) | 71,0 % (7/10) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q4_K_M ocupan 15,77 GB; con el proyector BF16 (3,59 GB) y overhead de contexto, se recomienda GPU de 24 GB o más.
- GPU recomendadas: RTX 4090 (24 GB), A100, H100; también Apple Silicon con 32 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o superiores; en GPUs de 16 GB no cabe la cuantización Q4_K_M completa.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--reasoning-parser muse_glimmer --jinja`), compatible con endpoints; no se mencionan vLLM, Ollama ni TGI en la información.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FiscMind WE1 (este, GGUF) | 27,85 B | no disponible | Fiscal/contable rumano, multimodal | Apache 2.0 | Hugging Face (GGUF) |
| FiscMind WE1 (fuente) | 27,85 B | no disponible | Fiscal/contable rumano, multimodal | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | ~30 B | no disponible | Generalista | Apache 2.0 | Hugging Face (Meta) |

No se dispone de datos de modelos comparables de dominio fiscal rumano en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados son borradores de apoyo a la decisión para contables colegiados (CECCAR) y consultores fiscales (CCF); nunca deben usarse para asientos contables autónomos ni envíos a ANAF SPV sin verificación determinista y aprobación humana explícita.
- Riesgo de alucinación en normativa fiscal y referencias legales; la suite de seguridad exige abstención ante fuentes débiles y derivación a HITL.
- Cobertura limitada a rumano e inglés; no se garantiza calidad en otros idiomas.
- No se recomienda `repetition_penalty > 1.0` al generar monografías OMFP 1802 multi-línea, porque los códigos de cuenta se repiten legítimamente entre líneas de debe y haber.
- El cumplimiento con el artículo 53 del EU AI Act se documenta en el repositorio principal, pero la responsabilidad de cumplimiento recae en el desplegador.
- No se han publicado datos de contexto máximo, arquitectura interna ni benchmarks generales; el rendimiento fuera del dominio fiscal no está caracterizado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF
- Repositorio principal (modelo fuente): https://huggingface.co/iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B
- Modelo base Muse-Glimmer-1.5-30B: https://huggingface.co/iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B (referenciado como base en la model card)
