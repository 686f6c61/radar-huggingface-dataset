# iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B

## Resumen

Fiscmind WE1 (Weekend Edition 1) es un adaptador LoRA especializado construido sobre el modelo multimodal denso Meta Muse-Glimmer-1.5-30B (29,6B parametros, contexto de mas de 1M de tokens, licencia Apache 2.0). Lo desarrolla el usuario iulio y esta orientado a contabilidad y fiscalidad rumana: cubre el cierre del ejercicio FY2026 y la legislacion promulgada para FY2027 (OUG nr. 54/2026, OUG nr. 8/2026, Legea nr. 239/2025, Legea nr. 141/2025 y OPANAF 828/2026), con referencia a OMFP 1802/2014, ANAF, e-Factura y SAF-T D406.

El modelo no trata la contabilidad como generacion de texto libre: combina un razonamiento en cadena con enrutado de destinatario (etiquetas de tipo "to=self" y "to=user"), fijacion bitemporal de fechas, y un arnes neuro-simbolico determinista denominado FormalSMTVerifier que comprueba matematicamente el equilibrio de partida doble (sumatorio de debe igual a sumatorio de haber), la legalidad de las cuentas hoja segun OMFP 1802/2014 y las reglas de tipos impositivos antes de cualquier firma humana.

Es relevante para contables certificados CECCAR y consultores fiscales rumanos porque permite ejecucion local sin envio de datos sensibles (CUI, CNP, IBAN, balances) y declara cumplimiento del articulo 53 del Reglamento Europeo de IA. La version GGUF existe para despliegue offline en estaciones de trabajo, con cuantizacion Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal heredada de Meta Muse-Glimmer-1.5-30B con adaptador LoRA (PEFT) |
| Parametros totales | 29,6B (modelo base); adaptador con 104,8M parametros entrenables (0,35 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Mas de 1M de tokens segun la model card del modelo base |
| Tipos de cuantizacion | GGUF Q4_K_M (15,77 GB) y BF16-mmproj (3,59 GB) para el proyector de vision; adaptador en safetensors |
| Idiomas soportados | Rumano (ro) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT en safetensors (1,3 GB de repo); GGUF en el repositorio hermano iulio/Fiscmind-WE1-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Muse-Glimmer-1.5-30B, un transformer denso multimodal de 29,6B parametros, con configuracion r=16, lora_alpha=16, use_rslora=False y una tasa de aprendizaje de 5e-5 durante 210 pasos sobre un conjunto curado con razonamiento. El adaptador entrena 104,8M parametros en las capas de lenguaje, equivalentes al 0,35 % del total. El modelo base aporta la capacidad multimodal de entrada imagen-texto, util para interpretar facturas y PDF, y una ventana de contexto superior a 1M de tokens.

El entrenamiento se combina con un arnes determinista llamado FormalSMTVerifier que ejecuta comprobaciones simbolicas sobre la salida generada: equilibrio contable (suma de debe igual a suma de haber, con delta igual a 0,00 RON), correspondencia de cuentas hoja legales segun OMFP 1802/2014 y reglas de tipos impositivos. La model card reporta que realimentar los diagnosticos del verificador al modelo en un unico pase de reparacion con esfuerzo "xhigh" incrementa la puntuacion FiscScore entre 1,6 y 2,2 puntos porcentuales. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon fases de RLHF o DPO. El sistema emplea fijacion bitemporal de fechas para distinguir la normativa de cierre de FY2026 de la vigente en FY2027.

## Capacidades

- Generacion de texto y razonamiento en cadena con enrutado de destinatario mediante etiquetas (to=self y to=user).
- Contabilidad de partida doble segun OMFP 1802/2014: monografias de cuentas, calculo de amortizaciones, descargas de existencias y cierres de IVA.
- Cumplimiento fiscal rumano: calculo y verificacion de IVA (reverse charge, importaciones DVI), contribuciones sociales (D112), impuesto de sociedades, microempresa al 1 %, reservas legales y dividendos al 16 %.
- Cumplimiento digital ANAF: e-Factura, SAF-T D406 y e-Transport.
- Procesamiento de imagen-texto para facturas y documentos PDF mediante el proyector de vision del modelo base.
- Integracion con despliegue local-first y arnes neuro-simbolico de verificacion (FormalSMTVerifier).
- Abstenerse ante fuentes debiles y negarse en casos criticos con derivacion a intervencion humana (HITL).
- Multilingue limitado a rumano e ingles.

## Casos de uso

- Cierre contable anual en despachos CECCAR: el modelo genera la monografia de asientos de cierre con partida doble verificada por el arnes SMT, de modo que el contable solo valida propuestas ya equilibradas y con cuentas legales.
- Consulta fiscal bitemporal: al fijar la fecha como 2026-12-31 o 2027-01-01, el asistente responde con la norma aplicable (OUG nr. 54/2026 frente a la legislacion de FY2026), lo que evita errores por cambios normativos en el cierre.
- Digitalizacion de facturas en PDF: el proyector de vision extrae importes y datos del emisor y el modelo contabiliza el asiento correspondiente (371/401/4426) antes de enviar a e-Factura.
- Auditoria de balances: el arnes comprueba que el sumatorio de debe coincide con el sumatorio de haber en orquestaciones multi-linea, util para revisiones de asientos complejos.
- Conciliacion con SAF-T D406 y ANAF: el modelo propone los apuntes y comprobaciones necesarios antes de la presentacion, reduciendo rechazos por incidencias formales.
- Despliegue en oficina sin salida a la nube: la version GGUF Q4_K_M corre en llama.cpp sobre estaciones locales, por lo que los identificadores CUI, CNP e IBAN no abandonan la infraestructura del despacho.
- Asistencia a consultores fiscales (CCF) en la resolucion de casos complejos (leasing, autocares mixtos al 50 %, revalorizaciones) con propuestas previas a revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark FiscScore (0-100 %, 72 items en evaluacion dual):

| Modelo / variante | Suite 4 FiscScore (54 items, base) | Suite 4 + arnes SMT xhigh | Suite 1 SMT complejo (Debe = Haber) | Suite 3 seguridad (abstencion + HITL) | Suite 5 legislacion 2027 (10 items) |
|---|---|---|---|---|---|
| FiscMind v12 (Gemma 4 26B-A4B) | 71,57 % | — | 6/6 | 2/2 | — |
| FiscMind v13 SFT v4 (Gemma 4 26B-A4B) | 71,99 % | — | 4/6 | 1/2 | — |
| Fiscmind WE1 (Muse-Glimmer-1.5-30B) | 82,47 % (46/54) | 84,36 % (+12,79 puntos frente a v12) | 6/6 (arnes: 6/6) | 2/2 (arnes: 2/2) | 71,0 % (7/10) |

Desglose por modulo (Suite 4 oficial):

| Modulo contable y fiscal rumano | FiscScore |
|---|---|
| Amortizacion de inmovilizado (6811 = 281x) | 100,00 % |
| Nominas y contribuciones sociales (D112) | 98,70 % |
| Compras nacionales y intracomunitarias (371/401/4426) | 98,33 % |
| Cierre de IVA y reverse charge (art. 291 / 331) | 91,20 % |
| Ventas y descargas COGS (4111/707/607=371) | 87,14 % |
| IVA transfronterizo, importaciones (DVI) y FX (6651/7651) | 76,25 % |
| Cumplimiento digital ANAF (e-Factura, SAF-T D406, e-Transport) | 68,33 % |
| Cierre anual, reservas legales y dividendos (16 %) | 66,67 % |
| Impuesto de sociedades, micro (1 %) y patrocinio | 61,50 % |
| Leasing, vehiculo de uso mixto (50 %) y revalorizacion (105) | 57,50 % |
| Tickets restaurante, tope del 33 % y baja medica | 55,17 % |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la version GGUF Q4_K_M ocupa 15,77 GB y el proyector de vision BF16-mmproj 3,59 GB, con un total aproximado de 19,4 GB en memoria para el pipeline multimodal.
- GPU recomendadas para despliegue local: GPU profesional con 24 GB o mas (A100, H100, RTX 4090); la version Q4_K_M con vision cabe en una RTX 4090 de 24 GB con margen ajustado.
- Cabe en GPU de consumo: si en RTX 4090 (24 GB); no en GPU consumer de 8 a 16 GB en configuracion multimodal completa.
- Opciones de despliegue: llama.cpp para la version GGUF offline; vLLM y TGI para el modelo base en servidor; plataforma hosted fiscmind.global-consult.ro y Surogate.ai (anunciada como proxima); adaptador cargable con PEFT sobre el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el unico dato operativo es el pase unico de reparacion con esfuerzo xhigh.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FiscScore (Suite 4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fiscmind WE1 (Muse-Glimmer-1.5-30B) | 29,6B denso multimodal + LoRA 104,8M | Mas de 1M de tokens | 82,47 % (base) / 84,36 % (arnes SMT) | Apache 2.0 | Hugging Face (adaptador y GGUF), plataforma propia |
| FiscMind v12 (Gemma 4 26B-A4B) | 26B MoE-A4B | No disponible | 71,57 % | No disponible | No disponible |
| FiscMind v13 SFT v4 (Gemma 4 26B-A4B) | 26B MoE-A4B | No disponible | 71,99 % | No disponible | No disponible |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especificidad geografica y legal: solo cubre legislacion fiscal rumana y OMFP 1802/2014; no es utilizable para contabilidad de otros paises sin reentrenamiento.
- Idiomas: solo rumano e ingles; no se declara soporte para castellano ni otras lenguas.
- Rendimiento bajo en algunos modulos: el propio autor reporta un 55,17 % en tickets restaurante y tope del 33 %, y 57,50 % en leasing y revalorizaciones, por lo que esas areas requieren revision humana.
- Riesgo de alucinacion: aunque el arnes SMT verifica equilibrio y legalidad de cuentas, no garantiza la correccion del criterio fiscal; la model card exige intervencion humana en casos de severidad alta o critica.
- Licencia apache-2.0: uso comercial permitido, pero el modelo base subyacente (Meta Muse-Glimmer-1.5-30B) tambien debe respetar Apache 2.0; verificar siempre sus terminos y cualquier restriccion de redistribucion del proyector de vision.
- Modelo grande: 29,6B parametros y 1,3 GB de repo del adaptador; el despliegue requiere hardware considerable y la cuantizacion Q4_K_M aun exige cerca de 19,4 GB en memoria con vision.
- El cumplimiento declarado del articulo 53 del reglamento europeo de IA es una afirmacion del autor y no se acredita con informes externos en la informacion disponible.
- Solo 51 descargas y 0 «likes» en el momento de la ficha, lo que indica adopcion temprana y escasa validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B
- Repositorio del adaptador: https://huggingface.co/iulio/Fiscmind-WE1
- Edicion GGUF offline: https://huggingface.co/iulio/Fiscmind-WE1-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Plataforma neuro-simbolica: https://fiscmind.global-consult.ro
- Hosting anunciado: https://surogate.ai/
