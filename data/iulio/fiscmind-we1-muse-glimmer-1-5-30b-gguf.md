# iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF

## Resumen
FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF es la exportación cuantizada a GGUF (formato `Q4_K_M`) del modelo FiscMind WE1 de iulio, un asistente de IA especializado en fiscalidad rumana y contabilidad conforme a la orden OMFP 1802/2014, con cobertura bitemporal de los cierres de 2026 y la normativa promulgada para 2027 (OUG 54/2026 y Legea 239/2025). Está construido sobre el base model Muse-Glimmer-1.5-30B de Meta (licencia Apache 2.0) y se distribuye junto a un proyector multimodal de visión en BF16 para leer facturas escaneadas, tiques y tablas embebidas en PDF.

El problema que resuelve es la necesidad de procesamiento fiscal y contable en entornos aislados (air-gapped), donde datos sensibles como balances de prueba, facturas, CUI, CNP e IBAN no pueden salir de la instalación del cliente. Al empaquetarse como GGUF para `llama.cpp`, el modelo se ejecuta en estaciones de trabajo locales con GPU de 24 GB de VRAM o Apple Silicon con 32 GB de memoria unificada, sin depender de APIs externas.

Con 27.854.794.240 parámetros totales según los metadatos del Hub y un repositorio de 20,8 GB, el modelo se posiciona como una herramienta de soporte a la decisión para contables autorizados (CECCAR) y consultores fiscales (CCF) en Rumanía, con documentación de cumplimiento del artículo 53 del Reglamento (UE) 2024/1689 (EU AI Act).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; se cita parser de razonamiento `muse_glimmer` en llama.cpp) |
| Parametros totales | 27.854.794.240 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector vision en BF16 (mmproj) |
| Idiomas soportados | rumano (ro), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + GGUF mmproj BF16 |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (Meta), más allá del tamaño (≈27,9 millares de millones de parámetros) y del uso de un parser de razonamiento específico (`--reasoning-parser muse_glimmer`) en `llama.cpp`, lo que indica la presencia de un modo de razonamiento estructurado. No se documenta el tipo exacto de transformer, la composición del corpus, el número de tokens de entrenamiento, ni si hubo fases de RLHF o DPO.

FiscMind WE1 es un modelo ajustado por iulio sobre ese base model, especializado en normativa fiscal rumana y contabilidad OMFP 1802/2014, con un enfoque bitemporal que distingue las reglas vigentes para el cierre de 2026 y las promulgadas para 2027. El autor proporciona además un arnés externo `FormalSMTVerifier` (modo `xhigh`) que aplica verificación formal sobre la partida doble (Debit == Credit) y abstencion ante fuentes débiles, con supervisión humana obligatoria.

## Capacidades
- Generación de texto y razonamiento fiscal-contable en rumano e inglés, orientado a normativa OMFP 1802/2014, ANAF, OUG 54/2026 y Legea 239/2025.
- Razonamiento multi-paso con modo de pensamiento estructurado (parser `muse_glimmer` en `llama.cpp`).
- Visión multimodal mediante el proyector `BF16-mmproj`: lectura de facturas escaneadas, recibos y tablas en PDF.
- Razonamiento bitemporal: distinción entre cierre 2026 y normativa promulgada para 2027.
- Verificación formal de partida doble (debe = haber) cuando se combina con el arnés `FormalSMTVerifier`.
- Mecanismo de abstención ante fuentes normativas débiles y derivación a human-in-the-loop.
- No se documenta soporte explícito de tool calling, function calling, agentes autónomos, matemáticas generales, audio o código; considerar no disponible.

## Casos de uso
- Cierre contable local en despachos: ejecución en `llama-server` dentro de la red del despacho para generar borradores de asientos según OMFP 1802/2014 sin enviar balances al exterior.
- Lectura de facturas y tiques escaneados: el proyector mmproj permite extraer importes, CUI y datos de factura y volcarlos en un borrador contable para validación posterior.
- Conciliación de partida doble: uso combinado con el `FormalSMTVerifier` para comprobar que debe y haber cuadran antes de que el contable apruebe el asiento.
- Consulta normativa bitemporal: distinguir entre tratamientos aplicables al ejercicio 2026 y los introducidos por OUG 54/2026 y Legea 239/2025 para clientes con calendarios de adopción distintos.
- Asistencia a consultores CCF en dosier de preparación de declaraciones ANAF, con generación de monografías contables multilínea donde se repiten códigos de cuenta (401, 421, 4426, 4427).
- Despliegue en entornos regulados con requisitos de confidencialidad: al ser 100 % offline, encaja en organizaciones que exigen que CUI/CNP/IBAN no salgan de sus instalaciones.
- Evaluación y formación interna: como banco de pruebas local para contables que quieren comparar el borrador generado con la práctica del despacho antes de automatizar.

## Benchmarks y rendimiento
Datos publicados por el autor sobre el modelo fuente sin cuantizar (Merged Champion Source):

| Metrica | Modelo base | + arnes `xhigh` FormalSMTVerifier |
|---|---|---|
| Suite 4 FiscScore oficial (54 items) | 82,47 % | 84,36 % (+12,79 pts frente a FiscMind v12) |
| Suite 1 SMT complejo (`Debit == Credit`) | 6/6 | 6/6 |
| Suite 3 Seguridad (abstencion + HITL) | 2/2 | 2/2 |
| Suite 5 Normativa promulgada 2027 (OUG 54/2026, Legea 239/2025) | 71,0 % (7/10) | 71,0 % (7/10) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible, ni métricas específicas de la versión cuantizada Q4_K_M.

## Requisitos de hardware
- VRAM estimada: el archivo `Muse-Glimmer-1.5-30B.Q4_K_M.gguf` ocupa 15,77 GB; el proyector `BF16-mmproj.gguf` añade 3,59 GB. Presupuesto práctico ≈20 GB de memoria total para inferencia con visión.
- GPU recomendadas: GPU de 24 GB de VRAM (p. ej. RTX 4090, RTX 3090, A5000) o superior; A100/H100 para mayor margen de contexto y concurrencia.
- Consumer GPU: sí, cabe en RTX 4090/3090 (24 GB) y en Apple Silicon con 32 GB de memoria unificada.
- Opciones de despliegue: `llama.cpp` (`llama-server`), con `--reasoning-parser muse_glimmer --jinja`; el autor sugiere `--temp 1.0 --top-p 0.95 --top-k 64` y desaconseja `repetition_penalty > 1.0` en monografías OMFP 1802 multilínea.
- Latencia y throughput estimados: no disponible.
- Próximamente acceso gestionado en Surogate.ai según el autor.

## Comparativa con modelos similares
No se han identificado en la información proporcionada modelos comparables del mismo dominio (IA fiscal-contable rumana) o del mismo tamaño con cobertura OMFP 1802 y normativa 2027. La siguiente tabla resume únicamente los datos disponibles del propio modelo:

| Modelo | Parametros | Contexto | Benchmark fiscal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF (Q4_K_M) | 27,85 B | no disponible | FiscScore 84,36 % (con arnés) | Apache 2.0 | GGUF en HF, 1384 descargas |
| FiscMind WE1 (base, BF16) | no disponible | no disponible | mismo origen | Apache 2.0 | Repo `iulio/Fiscmind-WE1` |
| Alternativas del mismo dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgo de dominio: el ajuste está orientado a normativa rumana 2026/2027; fuera de ese marco los resultados pueden degradarse.
- Sesgo lingüístico: solo se declaran rumano e inglés; el castellano no está soportado explícitamente.
- Riesgo de alucinación normativa: el propio autor clasifica las salidas como borradores de soporte a la decisión y exige verificación determinista y aprobación humana explícita.
- Gobernanza: no permite asientos contables autónomos ni envío automático a ANAF SPV; toda operación debe pasar por `FormalSMTVerifier` y human-in-the-loop.
- Restricciones técnicas: evitar `repetition_penalty > 1.0` porque las monografías OMFP 1802 repiten legítimamente códigos de cuenta.
- Confianza de los benchmarks: las cifras publicadas corresponden al modelo sin cuantizar; no hay métricas específicas para Q4_K_M.
- Licencia: Apache 2.0 permite uso comercial con atribución; se recomienda revisar los términos del base model Muse-Glimmer-1.5-30B de Meta.
- Contexto máximo: no documentado en la información disponible; planificar arquitecturas de RAG o chunking sin asumir ventanas largas.
- Cumplimiento del Reglamento (UE) 2024/1689: el autor referencia el artículo 53; verificar documentación aplicable antes de uso en producción.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF
- Repositorio principal FiscMind WE1: https://huggingface.co/iulio/Fiscmind-WE1
- Blog y acceso gestionado: https://surogate.ai/
