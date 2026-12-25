# iulio/Fiscmind-WE1-GGUF

## Resumen

Fiscmind WE1 GGUF es la exportacion cuantizada en formato GGUF del modelo Fiscmind WE1, desarrollado por el usuario iulio y orientado a contabilidad fiscal rumana conforme a OMFP 1802/2014 y a la legislacion tributaria vigente en 2026-2027 (incluida la OUG 54/2026). Se construye sobre el modelo base Meta Muse-Glimmer-1.5-30B bajo licencia Apache 2.0 y se distribuye como un paquete listo para ejecutar en local con llama.cpp, sin conexion a internet.

El modelo tiene 27.854.794.240 parametros (aproximadamente 27,85 mil millones) y se ofrece en cuantizacion Q4_K_M (15,77 GB) junto con un proyector multimodal de vision en BF16 (3,59 GB) para leer facturas escaneadas, recibos y tablas en PDF. Su propuesta principal es el procesamiento local-first: los balances de comprobacion, facturas, CUI/CNP e IBAN de los clientes no salen del puesto de trabajo del contable.

Es relevante para despachos de contabilidad y asesoria fiscal en Rumania que necesitan asistentes especializados en normativa contable y tributaria, con capacidad de razonamiento estructurado (etiquetas think) y verificacion formal SMT de partidas contables (debe igual a haber), cumpliendo con la documentacion de transparencia del articulo 53 del Reglamento (UE) 2024/1689 (EU AI Act).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Muse-Glimmer-1.5-30B) con proyector de vision BF16 |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) y BF16 para el proyector mmproj |
| Idiomas soportados | rumano (ro), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en Meta Muse-Glimmer-1.5-30B, un transformer de aproximadamente 27,85 mil millones de parametros con capacidad multimodal mediante un proyector de vision independiente (BF16-mmproj, 3,59 GB). El export GGUF incluye el parser de razonamiento `muse_glimmer` para llama.cpp, lo que indica que el modelo emplea etiquetas think para el modo de razonamiento.

El autor indica que el modelo fue afinado (fine-tuning) con Unsloth y que incorpora un harness de verificacion formal denominado `FormalSMTVerifier` en modo `xhigh`, que valida restricciones contables como la igualdad debe = haber en asientos contables complejos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona una matriz legislativa bitemporal 2026/2027 (OUG 54/2026, Legea 239/2025) y la conformidad con el articulo 53 del EU AI Act como parte de la documentacion de gobernanza.

## Capacidades

- Generacion de texto especializada en contabilidad fiscal rumana (OMFP 1802/2014) y normativa tributaria (ANAF, OUG 54/2026).
- Razonamiento estructurado mediante etiquetas think, con parser especifico (`--reasoning-parser muse_glimmer`) en llama.cpp.
- Vision multimodal: lectura de facturas escaneadas, recibos y tablas en PDF mediante el proyector BF16-mmproj.
- Verificacion formal SMT de asientos contables (debe = haber) en el harness `FormalSMTVerifier`.
- Capacidad de absteccion ante fuentes debiles y derivacion a revision humana (HITL) segun la suite de seguridad del benchmark.
- Soporte bilingue rumano e ingles.
- Generacion de monografias contables multilinea con codigos de cuenta (401, 421, 4426, 4427).
- Compatibilidad con endpoints y despliegue conversacional (tag `conversational`).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia contable en despachos: el modelo puede generar borradores de monografias contables conforme a OMFP 1802/2014 a partir de balances de comprobacion, con verificacion SMT de la partida doble antes de la revision por un contable CECCAR.
- Procesamiento de facturas escaneadas: mediante el proyector de vision, extrae datos de facturas, recibos y tablas en PDF para su conciliacion, manteniendo los datos del cliente en local.
- Consultas sobre normativa tributaria 2026-2027: responde preguntas sobre OUG 54/2026 y Legea 239/2025 con la matriz legislativa bitemporal, util para asesores fiscales CCF.
- Despliegue en entornos air-gapped: al ejecutarse 100% en local con llama.cpp, es adecuado para despachos que no pueden enviar datos fiscales (CUI/CNP, IBAN) a servicios en la nube por requisitos de confidencialidad.
- Revision previa a presentaciones ANAF SPV: genera borradores de declaraciones y asientos que el contable revisa y aprueba antes de cualquier envio, con absteccion ante fuentes debiles.
- Formacion y soporte interno: sirve como asistente conversacional para equipos junior que necesitan consultar codigos de cuenta y tratamientos contables recurrentes.
- Cumplimiento EU AI Act: la documentacion del articulo 53 y la supervision humana obligatoria lo hacen util para organizaciones que deben justificar el uso de IA en procesos contables.

## Benchmarks y rendimiento

| Metrica | Modelo base | Con harness `FormalSMTVerifier` (`xhigh`) |
|---|---|---|
| Suite 4 Official FiscScore (54 items) | 82,47% | 84,36% (+12,79 puntos frente a FiscMind v12) |
| Suite 1 Complex SMT (Debit == Credit) | 6/6 | 6/6 |
| Suite 3 Safety (absteccion y HITL) | 2/2 | 2/2 |
| Suite 5 Enacted 2027 (OUG 54/2026, Legea 239/2025) | 71,0% (7/10) | 71,0% (7/10) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB con la cuantizacion Q4_K_M (15,77 GB de pesos) mas el proyector de vision BF16 (3,59 GB) si se usa vision, lo que situa el requisito total en torno a 20 GB.
- GPU recomendadas: tarjetas con 24 GB de VRAM (RTX 4090, RTX 3090, A5000) o superiores (A100, H100) para mayor margen de contexto y velocidad.
- Cabe en GPU de consumo: si, en GPU de 24 GB como la RTX 4090; tambien en Apple Silicon con 32 GB de memoria unificada, segun la model card.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-hf iulio/Fiscmind-WE1-GGUF:Q4_K_M`, `--reasoning-parser muse_glimmer`, `--jinja`; parametros recomendados de muestreo: `--temp 1.0 --top-p 0.95 --top-k 64`. No se documentan otras opciones como vLLM, Ollama o TGI para este export.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Fiscmind WE1 GGUF (este) | 27,85 B | no disponible | Contabilidad fiscal rumana, multimodal | Apache 2.0 |
| Fiscmind WE1 (base, safetensors) | 27,85 B | no disponible | Contabilidad fiscal rumana | Apache 2.0 |
| Meta Muse-Glimmer-1.5-30B | aproximadamente 30 B | no disponible | Modelo generalista multimodal | Apache 2.0 |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo la referencia a FiscMind v12 en la Suite 4 Official FiscScore (84,36% frente a +12,79 puntos).

## Limitaciones y advertencias

- Todos los resultados son borradores de soporte a la decision para contables rumanos cualificados (CECCAR) y asesores fiscales (CCF); nunca deben usarse para asientos contables autonomos ni envios ANAF SPV sin verificacion determinista y aprobacion humana explicita.
- Riesgo de alucinacion en normativa tributaria y codigos de cuenta; el propio autor incorpora absteccion ante fuentes debiles y revision humana (HITL).
- Cobertura linguistica limitada a rumano e ingles; no se documenta soporte de otros idiomas.
- Longitud de contexto no disponible; no se puede garantizar el manejo de documentos extensos.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos BF16 originales.
- Advertencia del autor: evitar `repetition_penalty > 1.0` al generar monografias OMFP 1802 multilinea, ya que los codigos de cuenta validos se repiten en lineas de debe y haber.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el cumplimiento del EU AI Act articulo 53 y la supervision humana son requisitos operativos del autor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente y sin validacion comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/iulio/Fiscmind-WE1-GGUF
- Modelo base: https://huggingface.co/iulio/Fiscmind-WE1
- Modelo Muse-Glimmer-1.5-30B de Meta: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
