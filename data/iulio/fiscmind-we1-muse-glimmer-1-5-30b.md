# iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B

## Resumen

FiscMind-WE1-Muse-Glimmer-1.5-30B es un adaptador LoRA de dominio especifico para contabilidad y fiscalidad rumana, desarrollado por el usuario iulio sobre el modelo base multimodal denso de 29.6B de parametros Muse-Glimmer-1.5-30B. Su proposito es asistir a contables certificados (CECCAR) y consultores fiscales (CCF) en tareas de contabilidad conforme a OMFP 1802/2014 y normativa tributaria rumana, incluyendo cierre del ejercicio 2026 y legislacion aprobada para 2027 (OUG 54/2026, OUG 8/2026, Legea 239/2025, Legea 141/2025, OPANAF 828/2026).

El modelo se distingue por un enfoque neuro-simbolico: combina el razonamiento en cadena con enrutado de destinatario (etiquetas de razonamiento con `to=self`/`to=user`) y fijado bitemporal de fechas, junto con un verificador SMT determinista (`FormalSMTVerifier`) que comprueba matematicamente el equilibrio de partida doble (suma de debe igual a suma de haber, delta cero), la legalidad de cuentas hoja OMFP 1802 y las reglas de tipos impositivos antes de la validacion humana.

Su relevancia actual reside en tres factores: alcanza 82.47% en el FiscScore oficial de 54 items (frente al 71.57% de FiscMind v12), opera en local con version GGUF cuantizada para trabajar con datos fiscales sensibles sin salir del despacho, y declara cumplimiento con el articulo 53 del EU AI Act. El adaptador ocupa 1.3 GB en el repositorio y entrena 104.8M de parametros de las capas de lenguaje (0.35% del modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso multimodal Muse-Glimmer-1.5-30B |
| Parametros totales | 29.6B en el modelo base; adaptador LoRA de 104.8M parametros entrenables (0.35%) |
| Parametros activos | No aplica (modelo base denso, no MoE) |
| Longitud de contexto | Mas de 1M tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | Q4_K_M (15.77 GB) y BF16-mmproj (3.59 GB) en la edicion GGUF; BF16 en pesos del adaptador |
| Idiomas soportados | Rumano (ro) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF (edicion cuantizada publicada aparte) |
| Configuracion LoRA | r=16, lora_alpha=16, use_rslora=False |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 1.3 GB |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre un modelo base transformer denso multimodal de 29.6B de parametros con soporte nativo para entradas de imagen y texto, lo que permite procesar facturas y PDFs junto con texto. La configuracion del LoRA es estandar (r=16, lora_alpha=16, use_rslora=False) con una tasa de aprendizaje de 5e-5 durante 210 pasos sobre datos curados ricos en razonamiento, excluyendo texto raspado con ruido. Segun la model card, `use_rslora=True` inflo la tasa de aprendizaje efectiva en 5.66x y provoco sobreajuste, evitado por el ajuste estandar.

El componente tecnico diferenciador es el uso de razonamiento en cadena con enrutado de destinatario y fijado bitemporal de fechas (`current_date` pineado a 2026-12-31, 2027-01-01 o 2027-07-01), que permite distinguir reglas de cierre del ejercicio 2026 de la legislacion aprobada para 2027. Este razonamiento se complementa con un `FormalSMTVerifier` determinista que valida equilibrio contable, cuentas legales OMFP 1802 y tipos impositivos, y devuelve diagnosticos que se realimentan al modelo en un paso de auto-reparacion. Un experimento de RLVR con GRPO (20 pasos, beta=0.10, lr=5e-6) alcanzo 81.85% bare y 83.00% con harness, ligero retroceso frente al SFT, por lo que no se adopto. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento fiscal y contable especifico para normativa rumana.
- Procesamiento de imagenes y texto (facturas, PDFs) gracias al pipeline image-text-to-text del modelo base.
- Razonamiento en cadena con enrutado de destinatario (etiquetas think) y fijado bitemporal de fechas.
- Generacion de monografias contables multi-linea con verificacion de partida doble.
- Auto-reparacion en bucle cerrado a partir de diagnosticos del verificador SMT.
- Abstencion ante fuentes debiles y derivacion a humano (HITL) en casos de criticidad alta.
- Cobertura de cumplimiento digital ANAF (e-Factura, SAF-T D406, e-Transport).
- Soporte de conversaciones multi-turno.
- Capacidades multilingues limitadas a rumano e ingles.

## Casos de uso

- Cierre del ejercicio fiscal 2026: el modelo aplica reglas de cierre bitemporales fijando la fecha a 2026-12-31, distinguiendolas de las reglas de 2027, y verifica el equilibrio contable mediante el verificador SMT. Adecuado por su puntuacion del 66.67% en el modulo de cierre y reservas legales.
- Gestion de nomina y cotizaciones sociales (D112): alcanza 98.70% en el modulo de nomina, lo que lo hace apto para preparar y revisar declaraciones de D112 y comprobar tipos de cotizacion.
- Contabilidad de compras domesticas e intracomunitarias (cuentas 371/401/4426): con 98.33% en el modulo, resulta adecuado para registrar y clasificar facturas de proveedores y verificar el tratamiento del IVA.
- Cierre de IVA y reverse charge (Art. 291/331): su 91.20% en el modulo permiten asistir en liquidaciones de IVA y operaciones con inversion del sujeto pasivo.
- Reclamaciones de amortizaciones de activos fijos (6811 contra 281x): con 100% en el modulo de amortizaciones, puede generar y revisar asientos de amortizacion.
- Revision de cumplimiento ANAF (e-Factura, SAF-T D406, e-Transport): util como primera pasada de consistencia, aunque su 68.33% recomienda revision humana posterior.
- Despliegue en despacho sin conexion: la edicion GGUF Q4_K_M de 15.77 GB mas el proyector BF16-mmproj de 3.59 GB permite procesar facturas y PDFs en local sin que datos de CUI, CNP o IBAN salgan de la infraestructura.
- Integracion en flujos de agentes con verificacion SMT: el harness devuelve diagnosticos estructurados que permiten ciclos de auto-reparacion en pipelines automatizados.

## Benchmarks y rendimiento

| Modelo / variante | Suite 4 FiscScore (54 items, bare) | Suite 4 + harness SMT xhigh | Suite 1 SMT complejo (Debe = Haber) | Suite 3 seguridad (abstencion + HITL) | Suite 5 legislacion 2027 (10 items) |
|---|---|---|---|---|---|
| FiscMind v12 (Gemma 4 26B-A4B) | 71.57% | no disponible | 6/6 | 2/2 | no disponible |
| FiscMind v13 SFT v4 (Gemma 4 26B-A4B) | 71.99% | no disponible | 4/6 | 1/2 | no disponible |
| Fiscmind WE1 (Muse-Glimmer-1.5-30B) | 82.47% (46/54) | 84.36% (+12.79 puntos vs v12) | 6/6 (harness: 6/6) | 2/2 (harness: 2/2) | 71.0% (7/10) |

Desglose por modulo (Suite 4 oficial FiscScore):

| Modulo contable y fiscal rumano | FiscScore |
|---|---|
| Amortizacion de activos fijos (6811 = 281x) | 100.00% |
| Nomina y cotizaciones sociales (D112) | 98.70% |
| Compras domesticas e intracomunitarias (371/401/4426) | 98.33% |
| Cierre de IVA y reverse charge (Art. 291/331) | 91.20% |
| Ventas y descarga de existencias (4111/707/607=371) | 87.14% |
| IVA transfronterizo, importaciones (DVI) y divisas (6651/7651) | 76.25% |
| Cumplimiento digital ANAF (e-Factura, SAF-T D406, e-Transport) | 68.33% |
| Cierre de ejercicio, reservas legales y dividendos (16%) | 66.67% |
| Impuesto sobre beneficios, micro (1%) y patrocinio | 61.50% |
| Leasing, vehiculos de uso mixto (50%) y revaluacion (105) | 57.50% |
| Tickets de comida, tope del 33% y baja medica | 55.17% |

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 29.6B en BF16 requiere aproximadamente 60 GB o mas, lo que exige GPU de datacenter o cuantizacion. La edicion GGUF Q4_K_M ocupa 15.77 GB, mas 3.59 GB para el proyector BF16-mmproj, lo que permite inferencia alrededor de 20 GB de memoria.
- GPU recomendadas: A100 80GB o H100 para el modelo en BF16; RTX 4090 (24 GB) y tarjetas de 24 GB o mas para el GGUF Q4_K_M con el proyector.
- Cabe en GPU de consumo: si, en GPUs con al menos 24 GB de VRAM usando la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp para la edicion GGUF offline; vLLM, TGI o el stack de Peft sobre el modelo base para BF16; Ollama no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FiscScore | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fiscmind WE1 (Muse-Glimmer-1.5-30B) | 29.6B base + 104.8M LoRA | Mas de 1M | 82.47% bare / 84.36% harness | Apache 2.0 | Local y pronto en Surogate.ai |
| FiscMind v12 (Gemma 4 26B-A4B) | 26B-A4B | no disponible | 71.57% | no disponible | no disponible |
| FiscMind v13 SFT v4 (Gemma 4 26B-A4B) | 26B-A4B | no disponible | 71.99% | no disponible | no disponible |

No se han encontrado en la informacion proporcionada modelos alternativos de dominio fiscal rumano fuera de los FiscMind de generaciones anteriores.

## Limitaciones y advertencias

- Riesgo de alucinacion en legislacion fiscal reciente, especialmente en modulos con menor rendimiento (tickets de comida 55.17%, leasing y vehiculos de uso mixto 57.50%, impuesto sobre beneficios 61.50%).
- La evaluacion de legislacion 2027 aprobada obtiene 71.0% (7/10), en spanning parcialmente cubierto; conviene revisar las respuestas sobre OUG 54/2026.
- Los datos de validacion provienen de un conjunto pequeno (54 items en Suite 4, 10 en Suite 5), lo que limita la generalizacion estadistica de las cifras.
- La abstencion y derivacion a humano (HITL) solo alcanzan 2/2 en un conjunto reducido; en produccion deben mantenerse controles humanos en casos criticos.
- Cobertura linguistica limitada a rumano e ingles; no cubre otras lenguas de la UE.
- Los datos de cumplimiento con el EU AI Act Art. 53 son declarados por el autor y no se han verificado de forma independiente.
- El adaptador depende del modelo base Muse-Glimmer-1.5-30B; la disponibilidad de este ultimo determina la usabilidad del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero los datos clientes CUI, CNP e IBAN deben tratarse segun la normativa de proteccion de datos aplicable en rumano y en la UE.
- El experimento de RLVR no mejoro el SFT (-0.62%), por lo que no hay garantia de que el modelo siga mejorando con tecnicas de refuerzo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B
- Enlace alternativo del adaptador: https://huggingface.co/iulio/Fiscmind-WE1
- Edicion GGUF offline: https://huggingface.co/iulio/Fiscmind-WE1-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Acceso alojado (proximamente): https://surogate.ai/
