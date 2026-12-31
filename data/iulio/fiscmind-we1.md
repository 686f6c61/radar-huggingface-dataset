# iulio/Fiscmind-WE1

## Resumen

Fiscmind WE1 (*Weekend Edition 1*) es un adaptador LoRA especializado desarrollado por el usuario iulio sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal denso de 29,6 mil millones de parámetros con más de 1 millón de tokens de contexto y licencia Apache 2.0. El adaptador está entrenado para razonamiento fiscal y contable rumano, cubriendo tanto el cierre del ejercicio fiscal 2026 como la legislación promulgadata para 2027 (OUG 54/2026, OUG 8/2026, Legea 239/2025, Legea 141/2025, OPANAF 828/2026), y está orientado a contables certificados CECCAR y consultores fiscales CCF.

La propuesta técnica combina razonamiento nativo en cadena de pensamiento con enrutamiento de destinatario (ATEM, `to=self` / `to=user`) y fijación dinámica de fecha bitemporal (`2026-12-31` frente a `2027-01-01` y `2027-07-01`), junto con un arnés neuro-simbólico determinista `FormalSMTVerifier` que verifica matemáticamente el equilibrio de partida doble (suma de debe igual a suma de haber, delta igual a 0,00 RON), la legalidad de cuentas hoja según OMFP 1802/2014 y las reglas de tipos impositivos antes de cualquier firma humana.

Es relevante ahora porque propone un enfoque local-first (inferencia 100 % offline con `llama.cpp`) que evita que datos sensibles de clientes (CUI, CNP, IBAN, balances de comprobación) salgan de la infraestructura del despacho, y porque declara cumplimiento del artículo 53 del Reglamento de IA de la UE. El adaptador ocupa 1,3 GB en el repositorio y entrena 104,8 millones de parámetros en capas de lenguaje (0,35 % del total). Existe además una edición GGUF cuantizada en `Q4_K_M` (15,77 GB) más un proyector de visión `BF16-mmproj` de 3,59 GB para facturas y PDF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (modelo base `Muse-Glimmer-1.5-30B`) con adaptador LoRA PEFT (r=16, lora_alpha=16, use_rslora=False) |
| Parametros totales | 29,6 mil millones en el modelo base; 104,8 millones entrenables en el adaptador (0,35 %) |
| Parametros activos | No aplica (arquitectura densa, no es MoE) |
| Longitud de contexto | Más de 1.000.000 de tokens (según la model card del base) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (15,77 GB) y proyector de visión `BF16-mmproj` (3,59 GB) en la edición GGUF publicada aparte |
| Idiomas soportados | Rumano (ro) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF en el repositorio `iulio/Fiscmind-WE1-GGUF` |

## Arquitectura y entrenamiento

Fiscmind WE1 no es un modelo de pesos completos, sino un adaptador LoRA de rango 16 y `lora_alpha=16` sin RS-LoRA (`use_rslora=False`), aplicado sobre el modelo denso multimodal `Muse-Glimmer-1.5-30B`. El entrenamiento se realizó con `lr=5e-5` durante 210 pasos sobre un conjunto de datos curado con abundante razonamiento contable. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal es la capa neuro-simbólica: el adaptador genera el asiento contable mediante cadena de pensamiento con etiquetas think y enrutamiento ATEM (`to=self` / `to=user`), y a continuación un verificador determinista `FormalSMTVerifier` comprueba formalmente tres condiciones: igualdad entre debe y haber con delta de 0,00 RON, validez de las cuentas hoja conforme a OMFP 1802/2014 y cumplimiento de tipos impositivos estatutarios. Los diagnósticos del verificador se realimentan al modelo en una pasada de reparación de esfuerzo `xhigh`, lo que según la model card aporta entre 1,6 y 2,2 puntos porcentuales en la métrica FiscScore (de 82,47 % en modo directo a 84,36 % con el arnés). La card menciona también "dual critics" (`VeriHarness`) y trazabilidad de auditoría con SHA-256 en la plataforma de producción.

## Capacidades

- Generación de asientos contables de partida doble conforme a OMFP 1802/2014, con verificación de equilibrio debe igual a haber y de legalidad de cuentas hoja.
- Razonamiento fiscal bitemporal: distingue reglas de cierre del ejercicio 2026 de las promulgadas para 2027 mediante fijación de fecha (`current_date`) en el prompt.
- Procesamiento de facturas y documentos PDF mediante el pipeline `image-text-to-text` (requiere el proyector de visión incluido en la edición GGUF).
- Cumplimiento normativo rumano: IVA y reverse charge (art. 291 / 331), D112, e-Factura, SAF-T D406, e-Transport, impuesto sobre beneficios, régimen microempresa al 1 %, reservas legales y dividendos al 16 %.
- Abstención ante fuentes débiles y rechazo con derivación a humano (HITL) en caso de alta criticidad.
- Modo de razonamiento con cadena de pensamiento y enrutamiento de destinatario mediante etiquetas think.
- Capacidad de autorreparación en un paso mediante realimentación del verificador SMT.
- Multilingüe limitado a rumano e inglés.
- Despliegue offline local mediante `llama.cpp`, con la promesa de que ningún dato de cliente sale del despacho.

## Casos de uso

- Cierre contable anual 2026: el modelo genera asientos de regularización, depreciación y provisiones distinguiendo las reglas vigentes hasta el 31 de diciembre de 2026 de las promulgadas para 2027, con validación automática del equilibrio de partida doble antes de que el contable firme.
- Procesamiento de facturas y documentos fiscales: gracias a la entrada `image-text-to-text` y al proyector de visión, el modelo extrae importes, bases imponibles y cuotas de IVA de facturas escaneadas o PDF y propone el asiento correspondiente (371/401/4426) en local.
- Cálculo de nóminas y contribuciones sociales (D112): con un 98,70 % de FiscScore declarado en este módulo, el adaptador puede asistir en el cálculo de retenciones, CAS y CASS y en la generación de la declaración.
- Asistencia en compliance ANAF: integración con la comprobación de socios `PlatitorTvaRest v9`, generación de registros SAF-T D406 y soporte de flujos de e-Factura y e-Transport, con derivación a revisión humana cuando el caso lo requiera.
- Auditoría de balances de pruebas: el verificador SMT comprueba automáticamente la legalidad de cuentas y el equilibrio de cada asiento, dejando un rastro de auditoría con hash SHA-256, útil para validación interna en despachos CECCAR.
- Consultoría fiscal sobre legislación 2027: respondiendo con la fecha fijada adecuadamente, el modelo puede responder a consultas sobre OUG 54/2026 o Legea 141/2025 sin mezclar reglas de años distintos (71,0 % en 7 de 10 preguntas trampa de 2027).
- Atención en despacho con privacidad estricta: despliegue 100 % local en una estación de trabajo para despachos que manejan CUI, CNP y datos bancarios y no pueden enviar información a servicios en la nube.

## Benchmarks y rendimiento

Los resultados publicados en la información disponible usan la métrica propia FiscScore (0–100 %), con texto rumano con diacríticos plegados:

| Modelo / variante | Suite 4 FiscScore (54 ítems, directo) | Suite 4 + arnés SMT `xhigh` | Suite 1 SMT complejo (debe == haber) | Suite 3 seguridad (abstención + HITL) | Suite 5 legislación 2027 (10 ítems reservados) |
|---|---|---|---|---|---|
| FiscMind v12 (`Gemma 4 26B-A4B`) | 71,57 % | No disponible | 6/6 | 2/2 | No disponible |
| FiscMind v13 SFT v4 (`Gemma 4 26B-A4B`) | 71,99 % | No disponible | 4/6 | 1/2 | No disponible |
| **Fiscmind WE1 (`Muse-Glimmer-1.5-30B`)** | **82,47 % (46/54)** | **84,36 % (+12,79 puntos frente a v12)** | **6/6** | **2/2** | **71,0 % (7/10)** |

Desglose por módulo (Suite 4, FiscScore directo):

| Módulo contable y fiscal rumano | FiscScore |
|---|---|
| Depreciación de activos fijos (6811 = 281x) | 100,00 % |
| Nóminas y contribuciones sociales (D112) | 98,70 % |
| Compras internas e intracomunitarias (371/401/4426) | 98,33 % |
| Cierre de IVA y reverse charge (art. 291 / 331) | 91,20 % |
| Ventas y coste de ventas (4111/707/607 = 371) | 87,14 % |
| IVA transfronterizo, importaciones (DVI) y diferencias de cambio (6651/7651) | 76,25 % |
| Compliance digital ANAF (e-Factura, SAF-T D406, e-Transport) | 68,33 % |
| Cierre anual, reservas legales y dividendos (16 %) | 66,67 % |
| Impuesto sobre beneficios, micro (1 %) y patrocinio | 61,50 % |
| Leasing, vehículos de uso mixto (50 %) y revalorización (105) | 57,50 % |
| Tickets de comida, tope del 33 % y bajas médicas | 55,17 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Todas las cifras anteriores proceden de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA de 1,3 GB se suma al modelo base de 29,6 mil millones de parámetros. La edición GGUF `Q4_K_M` ocupa 15,77 GB más 3,59 GB del proyector de visión `BF16-mmproj`, es decir, unos 19,4 GB adicionales al margen de activaciones y contexto KV.
- Con más de 1 millón de tokens de contexto, el consumo de memoria KV escala de forma lineal con la longitud real utilizada; en la práctica, el contexto largo requiere GPUs de gran memoria o poda.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño de la cuantización `Q4_K_M` y el proyector de visión, encaja en tarjetas con 24 GB o más para contexto moderado, y en múltiples GPU o GPUs de 48-80 GB para contextos largos.
- En GPU de consumo: la cuantización `Q4_K_M` más el proyector de visión (19,4 GB) debería caber en una RTX 4090 de 24 GB con contexto limitado; con el modelo sin cuantizar (`BF16`) no cabe en GPU de consumo.
- Opciones de despliegue: `llama.cpp` de forma explícita en la model card (edición GGUF offline); para el formato PEFT son de aplicación herramientas de la familia Transformers o vLLM, aunque la información proporcionada no los confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FiscScore directo (54 ítems) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Fiscmind WE1** | 29,6B denso + LoRA (104,8M entrenables) | Más de 1M tokens | 82,47 % (84,36 % con arnés) | Apache 2.0 | Hugging Face (`iulio/Fiscmind-WE1`, GGUF aparte) |
| FiscMind v12 (`Gemma 4 26B-A4B`) | 26B MoE con 4B activos | No disponible | 71,57 % | No disponible en la información | No disponible |
| FiscMind v13 SFT v4 (`Gemma 4 26B-A4B`) | 26B MoE con 4B activos | No disponible | 71,99 % | No disponible en la información | No disponible |

Frente a las versiones anteriores del propio proyecto, Fiscmind WE1 sube 12,79 puntos en FiscScore y mejora la seguridad de 1/2 a 2/2 y la exactitud SMT compleja de 4/6 a 6/6 en el caso de v13. No se conocen en la información disponible modelos comparables de otros autores especializados en contabilidad fiscal rumana; en consecuencia, la comparación externa con modelos generalistas queda como no disponible.

## Limitaciones y advertencias

- Sesgo de dominio muy acusado: está entrenado exclusivamente para fiscalidad y contabilidad rumana, con inglés como segundo idioma; su uso fuera de ese dominio no está evaluado.
- Riesgo de alucinación en cuentas contables y tipos impositivos si se usa sin el `FormalSMTVerifier`; la propia model card recomienda el arnés cerrado para reducir errores (su ganancia de 1,6-2,2 puntos indica margen de error remanente cerca del 15 % en la Suite 4).
- Los módulos de leasing y vehículos de uso mixto (57,50 %), tickets de comida y bajas médicas (55,17 %) y compliance digital ANAF (68,33 %) presentan rendimiento notablemente inferior; conviene revisión humana y uso del arnés en esos ámbitos.
- Los benchmarks provienen de la model card del autor, tienen 54 ítems en la suite principal y 10 en la de legislación 2027: son muestras pequeñas y no verificadas por terceros, por lo que la generalización a casos reales no está demostrada.
- Dependencia de la fijación explícita de `current_date` en el prompt: sin ella, podría mezclar reglas de 2026 y 2027.
- La información sobre el entrenamiento (tokens, composición del dataset, RLHF/DPO) no está disponible en la model card, por lo que se desconocen posibles sesgos heredados del dataset y del modelo base.
- La licencia del adaptador es Apache 2.0; la del modelo base se declara asimismo Apache 2.0, pero el cumplimiento del artículo 53 del Reglamento de IA de la UE es una afirmación del autor no verificada.
- El despliegue con contexto de 1 millón de tokens en `llama.cpp` no tiene cifras de memoria o latencia publicadas; los planes de producción deben validarlo empíricamente.
- La card menciona un acceso alojado futuro en Surogate.ai y una plataforma de producción en `fiscmind.global-consult.ro`, sin datos técnicos publicados de dichos servicios.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/iulio/Fiscmind-WE1
- Edición GGUF offline: https://huggingface.co/iulio/Fiscmind-WE1-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Plataforma de producción y arnés neuro-simbólico: https://fiscmind.global-consult.ro
- Acceso alojado futuro: https://surogate.ai/
