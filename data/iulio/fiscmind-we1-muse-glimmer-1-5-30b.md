# iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B

## Resumen

FiscMind WE1 (Weekend Edition 1) es un adaptador LoRA sobre el modelo base multimodal denso Muse-Glimmer-1.5-30B de Meta, desarrollado por el autor iulio para razonamiento fiscal y contable rumano bajo la normativa OMFP 1802/2014. El modelo esta disenado especificamente para contables certificados CECCAR y consultores fiscales CCF, cubriendo tanto el cierre fiscal del ejercicio 2026 como la legislacion rumana promulgada para 2027 (OUG 54/2026, OUG 8/2026, Legea 239/2025, Legea 141/2025, OPANAF 828/2026).

La propuesta tecnica combina razonamiento en cadena de pensamiento con enrutado de destinatario nativo (ATEM, con etiquetas think y enrutado a `self` o `user`) y fijacion dinamica de fecha bitemporal (2026-12-31 frente a 2027-01-01 frente a 2027-07-01), junto con un arnes neuro-simbolico determinista denominado FormalSMTVerifier que verifica matematicamente el equilibrio de partida doble (suma de debe igual a suma de haber, delta igual a 0,00 RON), la legalidad de cuentas hoja OMFP 1802/2014 y las reglas de tipos impositivos antes de cualquier firma humana.

El adaptador tiene 104,8 millones de parametros entrenables (0,35% del total) con rango LoRA 16 y alpha 16. El modelo base soporta mas de 1 millon de tokens de contexto y capacidad multimodal imagen-texto, lo que permite procesar facturas y PDFs directamente. Se distribuye bajo licencia Apache 2.0 y existe una edicion GGUF cuantizada para despliegue local sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (modelo base Muse-Glimmer-1.5-30B) con adaptador LoRA PEFT |
| Parametros totales | 29.600 millones (modelo base); adaptador LoRA con 104,8 millones de parametros entrenables (0,35%) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Mas de 1.000.000 de tokens (segun model card del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M (15,77 GB) y BF16-mmproj (3,59 GB) para el proyector de vision; adaptador en safetensors |
| Idiomas soportados | Rumano (ro), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con `lora_alpha=16` y `use_rslora=False`, entrenado sobre el modelo base denso multimodal Muse-Glimmer-1.5-30B de Meta. El adaptador afecta unicamente a las capas de lenguaje (104,8 millones de parametros entrenables, el 0,35% del total). El entrenamiento se realizo durante 210 pasos con tasa de aprendizaje 5e-5 sobre datos curados ricos en razonamiento, excluyendo texto boilerplate ruidoso de scraping. El autor reporta que `use_rslora=True` inflaba la tasa de aprendizaje efectiva por un factor de raiz de 32 (5,66x) y provocaba sobreajuste mas alla de aproximadamente 1,1 epocas, por lo que se descarto.

El modelo incorpora dos innovaciones tecnicas destacables. La primera es el razonamiento en cadena de pensamiento con enrutado de destinatario nativo (ATEM), que distingue entre razonamiento interno (`to=self`, marcado con etiquetas think) y respuesta al usuario (`to=user`). La segunda es la fijacion dinamica de fecha bitemporal, que permite al modelo distinguir explicitamente entre reglas de cierre del ejercicio 2026 y reglas promulgadas para 2027 mediante prompting con `current_date` fijado. Sobre esta base, el arnes FormalSMTVerifier cierra el bucle de verificacion: alimenta diagnosticos deterministas al modelo para una pasada de autorreparacion de esfuerzo `xhigh`, lo que segun el autor incrementa la puntuacion FiscScore entre 1,6 y 2,2 puntos porcentuales. Se realizo tambien un experimento de GRPO (20 pasos, beta 0,10, lr 5e-6) que puntuo 81,85% en modo Bare y 83,00% con arnes, inferior al SFT, por lo que una puerta automatica de ratchet lo rechazo.

## Capacidades

- Generacion de texto y razonamiento especializado en fiscalidad y contabilidad rumana (OMFP 1802/2014, ANAF, CECCAR, D112, e-Factura, SAF-T D406, e-Transport).
- Procesamiento multimodal imagen-texto: lectura de facturas, PDFs y documentos contables mediante el proyector de vision BF16-mmproj.
- Razonamiento en cadena de pensamiento con etiquetas think y enrutado de destinatario (ATEM: `to=self` / `to=user`).
- Razonamiento bitemporal: distincion explicita entre reglas fiscales de 2026 y de 2027 (OUG 54/2026, OUG 8/2026, Legea 239/2025, Legea 141/2025, OPANAF 828/2026).
- Verificacion neuro-simbolica mediante FormalSMTVerifier: comprobacion determinista de partida doble (suma de debe igual a suma de haber), legalidad de cuentas hoja OMFP 1802 y reglas de tipos estatutarios.
- Capacidad de abstencion ante fuentes debiles y derivacion a supervision humana (HITL) en casos de riesgo alto o critico.
- Soporte de conversacion multi-turno con contexto de mas de 1 millon de tokens.
- Capacidades multilingues limitadas a rumano e ingles.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible; el enrutado ATEM es interno al modelo, no una API de herramientas externas.

## Casos de uso

- Cierre contable anual de ejercicio 2026: el modelo aplica las reglas de cierre vigentes en 2026 (amortizaciones 6811 = 281x, reservas legales, dividendos al 16%) y distingue estas de las reglas promulgadas para 2027 mediante fijacion de fecha bitemporal, evitando mezclar normativas de ejercicios distintos.
- Contabilidad de nominas y contribuciones sociales (D112): con una puntuacion FiscScore del 98,70% en este modulo, el modelo genera asientos de nominas y calcula contribuciones sociales con verificacion SMT del equilibrio de partida doble antes de la firma.
- Procesamiento de facturas y documentos contables: gracias a la capacidad multimodal imagen-texto y al proyector de vision, el modelo extrae datos de facturas en PDF o imagen y propone asientos contables (371/401/4426 para compras nacionales e intracomunitarias).
- Cumplimiento digital ANAF (e-Factura, SAF-T D406, e-Transport): el modelo asiste en la generacion y validacion de ficheros de cumplimiento fiscal, con abstencion automatica cuando la fuente normativa es debil.
- Auditoria y revision de asientos contables: el arnes FormalSMTVerifier verifica matematicamente que todo asiento cumple suma de debe igual a suma de haber y que las cuentas utilizadas son hojas legales OMFP 1802, sirviendo como control de calidad previo a la revision humana.
- Despliegue local en despachos contables con datos sensibles: la edicion GGUF Q4_K_M (15,77 GB) mas el proyector de vision BF16 (3,59 GB) permite ejecutar el modelo 100% sin conexion con llama.cpp, de modo que CUI, CNP, IBAN y balances de clientes no abandonan la infraestructura local, en linea con el articulo 53 del Reglamento Europeo de IA.
- Asistencia en IVA transfronterizo e importaciones (DVI): el modelo cubre operaciones de IVA intracomunitario, tipo inverso del sujeto pasivo (articulos 291 y 331) y diferencias de cambio (6651/7651), con una puntuacion del 76,25% en este modulo.
- Formacion y consulta normativa para contables CECCAR: el modelo responde consultas sobre legislacion fiscal rumana con distincion bitemporal y trazabilidad de la fuente normativa aplicada.

## Benchmarks y rendimiento

Los resultados publicados por el autor se miden sobre la metrica FiscScore (0-100%, con diacriticos eliminados) en una evaluacion dual de 72 items. Se comparan el modelo Bare (sin arnes) y el modelo con una pasada de autorreparacion `xhigh` del FormalSMTVerifier.

| Modelo / Variante | Suite 4 FiscScore (54 items, Bare) | Suite 4 + arnes SMT `xhigh` | Suite 1 SMT complejo (Debit == Credit) | Suite 3 Seguridad (abstencion + HITL) | Suite 5 Legislacion 2027 promulgada (10 items retenidos) |
|---|---|---|---|---|---|
| FiscMind v12 (Gemma 4 26B-A4B) | 71,57% | no disponible | 6/6 | 2/2 | no disponible |
| FiscMind v13 SFT v4 (Gemma 4 26B-A4B) | 71,99% | no disponible | 4/6 | 1/2 | no disponible |
| FiscMind WE1 (Muse-Glimmer-1.5-30B) | 82,47% (46/54) | 84,36% (+12,79 pts vs v12) | 6/6 (arnes: 6/6) | 2/2 (arnes: 2/2) | 71,0% (7/10) |

Desglose por modulo (Suite 4 oficial FiscScore, modo Bare):

| Modulo contable y fiscal rumano | FiscScore |
|---|---|
| Amortizacion de activos fijos (6811 = 281x) | 100,00% |
| Nominas y contribuciones sociales (D112) | 98,70% |
| Compras nacionales e intracomunitarias (371/401/4426) | 98,33% |
| Cierre de IVA y tipo inverso (Art. 291 / 331) | 91,20% |
| Ventas y descarga de COGS (4111/707/607=371) | 87,14% |
| IVA transfronterizo, importaciones (DVI) y diferencias de cambio (6651/7651) | 76,25% |
| Cumplimiento digital ANAF (e-Factura, SAF-T D406, e-Transport) | 68,33% |
| Cierre anual, reservas legales y dividendos (16%) | 66,67% |
| Impuesto de sociedades, microempresa (1%) y patrocinio | 61,50% |
| Leasing, automoviles de uso mixto (50%) y revalorizacion (105) | 57,50% |
| Tickets de comida, tope del 33% y bajas medicas | 55,17% |

## Requisitos de hardware

- VRAM estimada para inferencia: la edicion GGUF Q4_K_M ocupa 15,77 GB y el proyector de vision BF16-mmproj 3,59 GB, lo que suma aproximadamente 19,4 GB en disco y en VRAM para carga completa con vision.
- GPU recomendadas: para la cuantizacion Q4_K_M con vision, se requiere una GPU con al menos 24 GB de VRAM (RTX 4090, RTX A6000, A100 40/80 GB, H100). Para el adaptador LoRA sobre el modelo base en BF16 completo (29,6B parametros), se necesitan multiples GPU de 80 GB (A100/H100).
- Cabe en GPU de consumo: si, en GPUs de 24 GB como la RTX 4090 o RTX 3090, usando la cuantizacion Q4_K_M y el proyector de vision BF16; no cabe en GPUs de 8-16 GB con el modelo completo.
- Opciones de despliegue: llama.cpp (edicion GGUF local sin conexion), vLLM y TGI para el modelo base en BF16 con el adaptador PEFT, Ollama (si se importa el GGUF), y despliegue PEFT con la libreria `peft` para cargar el adaptador sobre Muse-Glimmer-1.5-30B.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FiscScore (Suite 4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FiscMind WE1 (Muse-Glimmer-1.5-30B) | 29,6B denso + LoRA 104,8M | Mas de 1M tokens | 82,47% Bare / 84,36% con arnes | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| FiscMind v12 (Gemma 4 26B-A4B) | 26B (MoE, A4B activos) | no disponible | 71,57% | no disponible | no disponible |
| FiscMind v13 SFT v4 (Gemma 4 26B-A4B) | 26B (MoE, A4B activos) | no disponible | 71,99% | no disponible | no disponible |

La comparativa se limita a las variantes previas de la misma familia FiscMind, ya que no se dispone de datos de modelos fiscales rumanos comparables externos. FiscMind WE1 supera a v12 en 10,9 puntos porcentuales en modo Bare y 12,79 puntos con arnes SMT, y mantiene 6/6 en equilibrio de partida doble frente a 4/6 de v13.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente para el dominio fiscal y contable rumano; fuera de ese ambito su rendimiento no esta evaluado y puede degradarse.
- Riesgo de alucinacion: aunque el arnes FormalSMTVerifier reduce errores en equilibrio de partida doble y legalidad de cuentas, los modulos con puntuaciones mas bajas (tickets de comida 55,17%, leasing y automoviles de uso mixto 57,50%, impuesto de sociedades 61,50%) presentan un riesgo elevado de respuestas incorrectas que requieren revision humana.
- Limitaciones de contexto o idioma: solo soporta rumano e ingles; no se ha evaluado su comportamiento en castellano ni en otras lenguas. El contexto de mas de 1 millon de tokens corresponde al modelo base y no se ha verificado su calidad efectiva en tareas fiscales largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Muse-Glimmer-1.5-30B debe verificarse por separado para confirmar compatibilidad de licencias en produccion.
- Caveat importante para produccion: el modelo no sustituye la firma de un contable certificado CECCAR ni de un consultor fiscal CCF; los casos de riesgo alto o critico derivan a supervision humana (HITL) por diseno. La legislacion fiscal rumana cambia con frecuencia y el modelo tiene fecha de corte de conocimiento en diciembre de 2026 (OUG 54/2026); normativa posterior no estara cubierta.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion independiente de la comunidad.
- El experimento GRPO fue rechazado por la puerta de ratchet; no se ha explorado si un ajuste posterior con RL mejoraria los modulos de menor puntuacion.
- No se menciona soporte explicito de tool calling ni function calling, lo que limita su integracion en pipelines de agentes que requieran invocacion de herramientas externas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B
- Edicion GGUF local: https://huggingface.co/iulio/FiscMind-WE1-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
