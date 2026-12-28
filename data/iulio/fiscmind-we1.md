# iulio/Fiscmind-WE1

## Resumen

Fiscmind-WE1 es un adaptador LoRA especializado en contabilidad y fiscalidad rumana, construido sobre el modelo multimodal denso Meta Muse-Glimmer-1.5-30B (29,6B parámetros, contexto superior a 1 millón de tokens, licencia Apache 2.0). Lo desarrolla el usuario iulio y está orientado a contables certificados (CECCAR) y consultores fiscales (CCF) que necesitan razonamiento contable reproducible conforme a la normativa OMFP 1802/2014 y a la legislación fiscal rumana vigente.

El adaptador combina razonamiento en cadena con enrutado de destinatario nativo (etiquetas ATEM), fijación dinámica de fechas bitemporales (2026-12-31 frente a 2027-01-01 y 2027-07-01) y un verificador neuro-simbólico determinista (`FormalSMTVerifier`) que comprueba matemáticamente el equilibrio de partida doble, la legalidad de las cuentas hoja y las reglas de tipos impositivos antes de la firma humana. El adaptador tiene 104,8 millones de parámetros entrenables (0,35% del total) con rango 16 y `lora_alpha=16`.

Es relevante porque permite ejecución totalmente local (edición GGUF con cuantización `Q4_K_M` de 15,77 GB más proyector visual BF16 de 3,59 GB), de modo que datos sensibles de clientes (CUI, CNP, IBAN) no salen de la infraestructura del despacho, y declara cumplimiento con el artículo 53 del Reglamento Europeo de IA. Cubre el cierre fiscal de 2026 y legislación ya promulgado para 2027 (OUG 54/2026, OUG 8/2026, Legea 239/2025, Legea 141/2025, OPANAF 828/2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (modelo base Muse-Glimmer-1.5-30B) con adaptador LoRA PEFT |
| Parametros totales | 29,6B (modelo base); 104,8M entrenables en el adaptador (0,35%) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Superior a 1 millón de tokens (según el modelo base) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (15,77 GB) en la edición iulio/Fiscmind-WE1-GGUF; proyector visual BF16 (3,59 GB) |
| Idiomas soportados | Rumano (ro), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en la edición cuantizada |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (`r=16`, `lora_alpha=16`, `use_rslora=False`) acoplado a Muse-Glimmer-1.5-30B, un modelo denso multimodal de 29,6B parámetros con más de 1M de tokens de contexto y capacidades de entrada imagen-texto. El adaptador afecta únicamente a capas de lenguaje (104,8M parámetros entrenables). Se entrenó durante 210 pasos con tasa de aprendizaje `5e-5` sobre datos curados con razonamiento contable, excluyendo texto raspado de baja calidad. El autor indica que `use_rslora=True` multiplicó por √32 = 5,66 la tasa de aprendizaje efectiva y empeoró el resultado, y que más allá de aproximadamente 1,1 épocas apareció sobreajuste.

El componente diferencial es el arnés neuro-simbólico `FormalSMTVerifier`: un verificador determinista que valida que la suma de débitos iguale la de créditos (Δ = 0,00 RON), que las cuentas hoja empleadas sean legales según OMFP 1802/2014 y que los tipos impositivos cumplan las reglas estatutarias. Sus diagnósticos se realimentan al modelo en una pasada de autorreparación en modo `xhigh`. Además, el modelo usa etiquetas ATEM con enrutado de destinatario (`to=self` y `to=user`) para el razonamiento en cadena y fijación bitemporal de `current_date` para distinguir reglas de cierre de 2026 de reglas promulgadas para 2027. Se realizó también un experimento de 20 pasos con GRPO (RLVR, `beta=0.10`, `lr=5e-6`) que obtuvo 81,85% sin arnés y 83,00% con arnés, un 0,62% por debajo del SFT, por lo que no se adoptó.

## Capacidades

- Generación de texto especializada en contabilidad y fiscalidad rumana (OMFP 1802/2014, ANAF, e-Factura, SAF-T D406, e-Transport).
- Razonamiento en cadena con enrutado de destinatario mediante etiquetas ATEM.
- Procesamiento de imágenes y documentos (facturas, PDF, balances de comprobación) mediante el proyector visual del modelo base.
- Asientos contables de partida doble verificables por el arnés `FormalSMTVerifier`.
- Fijación bitemporal: distingue reglas de cierre de 2026 de las promulgadas para 2027 (OUG 54/2026, OUG 8/2026, Legea 239/2025, Legea 141/2025, OPANAF 828/2026).
- Abstención ante fuentes débiles y derivación a humano (HITL) en casos de severidad alta o crítica.
- Multilingüe limitado a rumano e inglés.
- Capacidad de autorreparación en un paso a partir de diagnósticos simbólicos del verificador.

## Casos de uso

- Asistencia al cierre fiscal anual: el modelo genera propuestas de asientos de cierre de ejercicio 2026 y las somete al verificador de partida doble antes de incorporarlas al balance; resulta adecuado por la distinción explicita entre reglas de 2026 y 2027.
- Confección de monografías contables: produce asientos multi-línea conformes a OMFP 1802/2014 con cuentas hoja legales; el arnés descarta cualquier cuenta inválida.
- Procesamiento de facturas: el proyector visual del modelo base permite extraer imágenes o PDF de facturas y contabilizarlas (371/401/4426), con ABSA de abstencion si la fuente es ambigua.
- Cálculo de nómina y contribuciones sociales (D112): módulo con 98,70% de FiscScore en la evaluación oficial, aplicable a la generación y revisión de declaraciones.
- Cumplimiento digital ANAF: apoyo en la generación y validación de ficheros SAF-T D406, e-Factura y e-Transport.
- Asesoría bitemporal en despacho: responda consultas sobre qué norma aplica en una fecha determinada (2026-12-31 frente a 2027-01-01) mediante la fijación de `current_date`.
- Verificación de IVA y operaciones intracomunitarias: módulo de cierre de IVA y autoliquidación inversa (art. 291/331) con 91,20% de FiscScore.
- Despliegue local en estación de trabajo: la edición GGUF permite trabajar sin conexión, de modo que los datos de CUI, CNP e IBAN no salen del despacho.

## Benchmarks y rendimiento

Los resultados se han medido sobre FiscScore oficial (0-100%, con diacríticos normalizados). La suite 4 consta de 54 ítems; la suite 5 de 10 ítems retenidos de legislación 2027.

| Modelo / variante | Suite 4 (54 ítems, sin arnés) | Suite 4 + arnés SMT `xhigh` | Suite 1 SMT complejo (`Debit == Credit`) | Suite 3 seguridad (abstención + HITL) | Suite 5 legislación 2027 promulgada (10 ítems) |
|---|---:|---:|---:|---:|---:|
| FiscMind v12 (Gemma 4 26B-A4B) | 71,57% | No disponible | 6/6 | 2/2 | No disponible |
| FiscMind v13 SFT v4 (Gemma 4 26B-A4B) | 71,99% | No disponible | 4/6 | 1/2 | No disponible |
| Fiscmind WE1 (Muse-Glimmer-1.5-30B) | 82,47% (46/54) | 84,36% | 6/6 (arnés: 6/6) | 2/2 (arnés: 2/2) | 71,0% (7/10) |

Desglose por módulo de la suite 4:

| Módulo contable-fiscal rumano | FiscScore |
|---|---:|
| Amortización de activos fijos (6811 = 281x) | 100,00% |
| Nómina y contribuciones sociales (D112) | 98,70% |
| Compras nacionales e intracomunitarias (371/401/4426) | 98,33% |
| Cierre de IVA y autoliquidación inversa (art. 291/331) | 91,20% |
| Ventas y descarga de COGS (4111/707/607=371) | 87,14% |
| IVA transfronterizo, importaciones (DVI) y divisas (6651/7651) | 76,25% |
| Cumplimiento digital ANAF (e-Factura, SAF-T D406, e-Transport) | 68,33% |
| Cierre de ejercicio, reservas legales y dividendos (16%) | 66,67% |
| Impuesto sobre sociedades, microempresa (1%) y patrocinio | 61,50% |
| Leasing, vehículos de uso mixto (50%) y revalorización (105) | 57,50% |
| Vales de comida, tope del 33% y baja médica | 55,17% |

El bucle cerrado de verificación neuro-simbólica aportó entre +1,6 y +2,2 puntos porcentuales (82,47% a 84,36%). No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la edición GGUF `Q4_K_M` ocupa 15,77 GB más 3,59 GB del proyector visual BF16, es decir, aproximadamente 19,4 GB de memoria si se carga el proyector junto con los pesos cuantizados; en BF16 completo, un modelo de 30B rondaría unos 60 GB.
- GPU recomendadas: A100 80GB, H100 80GB o tarjetas con 24-32 GB de VRAM para la versión `Q4_K_M`; para ejecución en BF16 sin cuantizar son necesarios 80 GB aproximadamente.
- ¿Cabe en GPU de consumo?: la edición `Q4_K_M` (≈19,4 GB con proyector) puede ejecutarse al límite en tarjetas de 24 GB (RTX 3090, RTX 4090) o con descarga parcial de capas a CPU; no cabe en tarjetas de 16 GB o menos.
- Despliegue: `llama.cpp` (motor indicado por el autor para ejecución offline), vLLM, TGI y Ollama para el adaptador o modelos convertidos a GGUF.
- Latencia y rendimiento: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FiscScore suite 4 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Fiscmind-WE1 | 29,6B (base) + 104,8M (LoRA) | >1M tokens | 82,47% (84,36% con arnés) | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| FiscMind v12 (Gemma 4 26B-A4B) | 26B (base) | No disponible | 71,57% | No disponible | No disponible |
| FiscMind v13 SFT v4 (Gemma 4 26B-A4B) | 26B (base) | No disponible | 71,99% | No disponible | No disponible |

No se dispone de otros modelos comparables de contabilidad rumana en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no hay auditoría de sesgos publicada; el modelo solo cubre rumano e inglés y está entrenado sobre normativa rumana, por lo que no debería aplicarse a otras jurisdicciones.
- Riesgo de alucinación: aunque el arnés verifica el equilibrio y la legalidad de las cuentas, las referencias normativas y los importes extraídos de documentos pueden contener errores; el autor recomienda revisión humana (HITL) y abstención ante fuentes débiles.
- Limitaciones por módulo: los peores resultados se dan en leasing y vehículos de uso mixto (57,50%), vales y baja médica (55,17%), microempresa y patrocinio (61,50%) y cierre de ejercicio (66,67%); en esos ámbitos la fiabilidad es baja.
- Legislación 2027: la precisión sobre legislación promulgada para 2027 es del 71,0% (7/10), insuficiente para uso sin supervisión.
- Contexto e idioma: no se han detallado límites concretos por idioma; el modelo base ofrece más de 1M de tokens, pero no se ha verificado el comportamiento del adaptador con prompts extremadamente largos.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribución; deben respetarse las condiciones del modelo base Muse-Glimmer-1.5-30B.
- Caveats de producción: el autor declara cumplimiento con el artículo 53 del Reglamento Europeo de IA; la edición GGUF es la única que garantiza el procesamiento local sin salida de datos. El experimento RLVR (GRPO) no superó al SFT, por lo que no está incluido.
- El modelo no es un sustituto de un contable certificado CECCAR o un consultor fiscal CCF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iulio/Fiscmind-WE1
- Edición GGUF: https://huggingface.co/iulio/Fiscmind-WE1-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Acceso alojado (próximamente): https://surogate.ai/
