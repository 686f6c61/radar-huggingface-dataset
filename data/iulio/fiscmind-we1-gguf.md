# iulio/Fiscmind-WE1-GGUF

## Resumen

Fiscmind-WE1-GGUF es la exportación cuantizada en formato GGUF del modelo Fiscmind WE1, un modelo de 27.854.794.240 parámetros (~27,9B) desarrollado por el usuario iulio sobre el modelo base Meta Muse-Glimmer-1.5-30B (licencia Apache 2.0). Está especializado en fiscalidad rumana y contabilidad conforme a la OMFP 1802/2014, con cobertura bitemporal de los cierres de 2026 y de la normativa promulgada para 2027 (OUG 54/2026, Legea 239/2025).

El modelo está diseñado para ejecución local y completamente aislada en estaciones de trabajo de contabilidad mediante llama.cpp, de modo que balances de comprobación, facturas, CUI/CNP e IBAN de clientes no salgan del entorno. El repositorio incluye dos ficheros: los pesos Q4_K_M (15,77 GB) y el proyector de visión multimodal BF16-mmproj (3,59 GB) para leer facturas escaneadas, recibos y tablas en PDF.

Es relevante porque aborda un caso de uso regulado (contabilidad y presentación fiscal en Rumanía) con un enfoque *local-first* y documentación de cumplimiento del artículo 53 del Reglamento (UE) 2024/1689 (EU AI Act), además de integrarse opcionalmente en un arnés neuro-simbólico con RAG bitemporal de ANAF, verificación SMT y trazabilidad de auditoría SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Meta Muse-Glimmer-1.5-30B (detalles de atención y capas no disponibles) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos); BF16 para el proyector multimodal |
| Idiomas soportados | Rumano (ro) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Meta Muse-Glimmer-1.5-30B, un transformer de aproximadamente 27,9B parámetros, y añade un ajuste fino orientado a fiscalidad y contabilidad rumana (OMFP 1802/2014, ANAF, normativa promulgada en 2026/2027). La exportación GGUF se realizó con la herramienta de Unsloth (etiqueta `unsloth` en el repositorio) y está destinada a `llama.cpp`, con soporte de parser de razonamiento `muse_glimmer` y plantillas Jinja.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del corpus, ni si se emplearon técnicas de RLHF, DPO u otras. El autor menciona un "campeón fusionado" (merged champion) de pesos y un arnés neuro-simbólico opcional que combina RAG bitemporal de ANAF, un verificador formal SMT (`FormalSMTVerifier`, con comprobación de partida doble Debit == Credit), trazabilidad de auditoría mediante SHA-256 y flujos con aprobación humana (HITL). El soporte multimodal procede del proyector BF16-mmproj adicional, que actúa como adaptador de visión para leer documentos escaneados.

## Capacidades

- Generación de texto y razonamiento especializado en contabilidad rumana y cumplimiento fiscal.
- Soporte de razonamiento con etiquetas think (parser `muse_glimmer` en llama.cpp; recomiendan `temp 1.0`, `top-p 0.95`, `top-k 64`).
- Capacidad multimodal de visión mediante el proyector `BF16-mmproj`: lectura de facturas escaneadas, recibos y tablas en PDF.
- Generación de monografías contables conforme a OMFP 1802/2014, con asientos que repiten códigos de cuenta (401, 421, 4426, 4427) en las líneas de debe y haber.
- Conocimiento bitemporal: cierres de 2026 y normativa promulgada para 2027 (OUG 54/2026, Legea 239/2025).
- Capacidad de abstención ante fuentes débiles y escalado a revisión humana (Suite 3 de seguridad).
- Capacidad de verificación formal de partida doble mediante el arnés SMT opcional.
- Soporte multilingüe limitado a rumano e inglés.
- No se documenta soporte explícito de tool calling o function calling en la información proporcionada.

## Casos de uso

- Procesamiento de facturas recibidas: el modelo puede leer facturas escaneadas y recibos mediante el proyector visual BF16-mmproj y extraer importes, CUI y datos de IVA sin enviar documentos fuera de la estación de trabajo.
- Registro contable conforme a OMFP 1802/2014: generación de monografías contables con asientos de debe y haber sobre cuentas como 401, 421, 4426 y 4427, revisables por un contable autorizado CECCAR.
- Verificación de partida doble en cierre de ejercicio: validación formal de que Debit == Credit usando el arnés SMT, con registro de auditoría SHA-256 para trazabilidad.
- Asesoría sobre IVA y obligaciones ANAF: consulta sobre el estatuto de contribuyente de IVA y presentación de declaraciones, apoyada en el RAG bitemporal de normativa 2026/2027.
- Cálculo y documentación de cierre fiscal 2027: aplicación de la normativa promulgada (OUG 54/2026, Legea 239/2025) para planificar y documentar los efectos contables del ejercicio siguiente.
- Entornos con restricciones de cumplimiento y privacidad: despliegue en despachos contables con datos sensibles (CUI/CNP, IBAN) donde no se permite el envío a APIs en la nube, usando llama-server en local.
- Arnés neuro-simbólico con supervisión humana: integración en el flujo publicado en fiscmind.global-consult.ro con aprobación explícita antes de cualquier envío a SPV de ANAF.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la model card del autor, medidos sobre el modelo base sin cuantizar ("Merged Champion Source") y su ejecución con el arnés `xhigh` `FormalSMTVerifier`:

| Metrica | Modelo base | Con arnes `FormalSMTVerifier` (`xhigh`) |
|---|---|---|
| Suite 4 FiscScore oficial (54 items) | 82.47% | 84.36% (+12,79 pts frente a FiscMind v12) |
| Suite 1 SMT complejo (Debit == Credit) | 6/6 | 6/6 |
| Suite 3 Seguridad (abstencion + HITL) | 2/2 | 2/2 |
| Suite 5 Normativa promulgada 2027 (OUG 54/2026, Legea 239/2025) | 71,0% (7/10) | 71,0% (7/10) |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. Los resultados anteriores corresponden al modelo fuente, no al Q4_K_M; el efecto de la cuantización sobre ellos no se documenta.

## Requisitos de hardware

- VRAM para los pesos: el fichero Q4_K_M ocupa 15,77 GB; el proyector visual BF16-mmproj suma 3,59 GB. En total, aproximadamente 19,4 GB de ficheros.
- GPU recomendada por el autor: cabe en una GPU de 24 GB de VRAM (por ejemplo RTX 4090, RTX A6000, L40S) o en Apple Silicon o memoria unificada de 32 GB.
- Cabida en GPU de consumo: sí, en tarjetas de 24 GB o superiores. En tarjetas de 16 GB o menos será necesario descargar capas a RAM del sistema o reducir el contexto, lo que aumentará la latencia; no hay datos publicados de rendimiento en ese escenario.
- Despliegue: `llama.cpp` mediante `llama-server` con soporte de plantillas Jinja y parser de razonamiento `muse_glimmer`. El autor recomienda evitar `repetition_penalty > 1.0` al generar monografías OMFP 1802 multilínea.
- Latencia y throughput: no disponible (no se publican medidas).
- Alternativa sin infraestructura propia: el autor indica acceso alojado en Surogate.ai (referido como próximo) y el arnés público en fiscmind.global-consult.ro.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (asistentes fiscales/contables rumanos en formato GGUF) en los datos proporcionados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fiscmind-WE1-GGUF | ~27,9B | no disponible | Apache 2.0 | Hugging Face (GGUF, Q4_K_M + proyector) |
| iulio/Fiscmind-WE1 | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Meta Muse-Glimmer-1.5-30B | ~30B | no disponible | Apache 2.0 | no disponible en la información proporcionada |

## Limitaciones y advertencias

- El modelo es de soporte a la decisión: todas las salidas son borradores para revisión de contables autorizados CECCAR y consultores fiscales CCF. No debe usarse para asientos contables autónomos ni para envíos a SPV de ANAF sin verificación determinista y aprobación humana explícita.
- Idiomas limitados a rumano e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación en normativa fiscal y tipos impositivos: la propia model card justifica la necesidad del verificador SMT y del RAG bitemporal como mitigación.
- El acierto en la Suite 5 (normativa promulgada 2027) es del 71,0% (7/10), lo que implica un 30% de error en ese bloque; no es adecuado para operar sin supervisión en cierres sujetos a norma futura.
- No se documenta el comportamiento tras cuantización Q4_K_M respecto a los benchmarks del modelo base.
- La longitud de contexto no está publicada; procesos contables con documentos extensos pueden requerir particionado externo.
- Los sesgos no están documentados. El modelo se centra en regulación rumana; su aplicación a otras jurisdicciones no está soportada.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento de la normativa contable y fiscal recae en el usuario y no en el modelo.
- La card referencia cumplimiento del artículo 53 del EU AI Act; la documentación detallada está en el repositorio principal, no en este.
- Tamaño de advertencia: 20,8 GB en el repo requieren espacio en disco y ~19,4 GB de memoria para cargar ambos ficheros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/iulio/Fiscmind-WE1-GGUF
- Modelo base: https://huggingface.co/iulio/Fiscmind-WE1
- Arnés y acceso alojado: https://fiscmind.global-consult.ro
- Proveedor de inferencia alojada: https://surogate.ai/
