# iulio/Fiscmind-WE1

## Resumen

Fiscmind WE1 es un adaptador LoRA especializado en contabilidad y fiscalidad rumana, desarrollado por el usuario iulio sobre el modelo base multimodal denso Meta Muse-Glimmer-1.5-30B (29.600 millones de parámetros, contexto superior a 1 millón de tokens, licencia Apache 2.0). El adaptador cubre el cierre fiscal del ejercicio 2026 y la legislación rumana ya aprobada para 2027 (OUG nr. 54/2026, OUG nr. 8/2026, Legea nr. 239/2025, Legea nr. 141/2025 y OPANAF 828/2026), y está orientado a contables certificados CECCAR y asesores fiscales CCF.

El modelo combina razonamiento encadenado con enrutamiento de destinatario (etiquetas `to=self` y `to=user`), fijación dinámica de fecha bitemporal (2026-12-31 frente a 2027-01-01 y 2027-07-01) y un verificador neuro-simbólico determinista denominado FormalSMTVerifier que comprueba matemáticamente el equilibrio de partida doble, la legalidad de cuentas hoja del OMFP 1802/2014 y las reglas de tipos impositivos antes de la firma humana. El adaptador tiene 104,8 millones de parámetros entrenables (0,35 % del total) con rango r=16 y lora_alpha=16.

Su relevancia actual reside en que demuestra un flujo de trabajo local-first para dominios regulados: el modelo puede ejecutarse completamente offline mediante llama.cpp (edición GGUF Q4_K_M de 15,77 GB más proyector de visión BF16 de 3,59 GB), de modo que los datos sensibles de clientes (CUI, CNP, IBAN, balances) no abandonan la infraestructura del despacho, en línea con el artículo 53 del Reglamento europeo de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso multimodal Muse-Glimmer-1.5-30B |
| Parametros totales | 29.600 millones en el modelo base; 104,8 millones entrenables en el adaptador (0,35 %) |
| Parametros activos | No aplica (modelo base denso, no MoE) |
| Longitud de contexto | Más de 1 millón de tokens (modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M (edición offline); BF16 para el proyector de visión |
| Idiomas soportados | Rumano (ro) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio Fiscmind-WE1-GGUF |
| Configuracion LoRA | r=16, lora_alpha=16, use_rslora=False |
| Tamano del repositorio | 1,3 GB |
| Modalidad | image-text-to-text (pipeline) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Muse-Glimmer-1.5-30B, un modelo denso multimodal de 29.600 millones de parámetros con ventana de contexto superior a 1 millón de tokens. El entrenamiento del LoRA empleó 210 pasos con tasa de aprendizaje 5e-5 sobre datos curados ricos en razonamiento, excluyendo texto boilerplate ruidoso de scraping. La configuración estándar (r=16, lora_alpha=16, use_rslora=False) superó a use_rslora=True, que inflaba la tasa de aprendizaje efectiva en un factor de raíz de 32 (5,66 veces), y se evitó el sobreajuste observado más allá de aproximadamente 1,1 épocas.

El aspecto técnico más destacable es el bucle neuro-simbólico: el modelo genera la respuesta con razonamiento encadenado enrutado por destinatario y, a continuación, el arnés FormalSMTVerifier verifica de forma determinista el equilibrio de partida doble (suma de débitos igual a suma de créditos, delta 0,00 RON), la legalidad de cuentas hoja según OMFP 1802/2014 y las reglas de tipos estatutarios. Los diagnósticos del verificador se realimentan al modelo para una pasada de autorreparación con esfuerzo xhigh, lo que aporta entre 1,6 y 2,2 puntos porcentuales adicionales. Se probó también una etapa GRPO de 20 pasos (beta=0,10, lr=5e-6) que obtuvo 81,85 % en modo bare y 83,00 % con arnés, inferior al SFT por recorte de rollout a 768 tokens sin token de fin de turno; una puerta automática de ratchet rechazó GRPO y mantuvo la variante SFT como campeona.

## Capacidades

- Generación de texto y razonamiento fiscal y contable en rumano e inglés.
- Razonamiento encadenado con enrutamiento de destinatario (etiquetas `to=self` y `to=user`), que separa el razonamiento interno de la respuesta al usuario.
- Fijación dinámica de fecha bitemporal para distinguir reglas de cierre de 2026 de legislación promulgada para 2027.
- Verificación neuro-simbólica de partida doble y legalidad de cuentas OMFP 1802/2014 mediante FormalSMTVerifier.
- Autorreparación en bucle cerrado a partir de diagnósticos del verificador (esfuerzo xhigh).
- Procesamiento multimodal de imágenes y documentos (facturas, PDF), mediante el proyector de visión BF16.
- Abstención ante fuentes débiles y rechazo con derivación a humano (HITL) en casos de riesgo alto o crítico.
- Cobertura de módulos contables: amortización de inmovilizado, nóminas y D112, compras internas e intracomunitarias, cierre de IVA y reverse charge, ventas y descarga de existencias, IVA transfronterizo e importaciones (DVI), cumplimiento digital ANAF (e-Factura, SAF-T D406, e-Transport), cierre de ejercicio y reservas legales, impuesto de sociedades y microempresas, leasing y automóviles de uso mixto, y vales de comida y bajas médicas.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Cierre contable anual de ejercicio 2026: el modelo aplica las reglas de cierre vigentes a 2026-12-31 y las distingue de las de 2027 mediante fijación de fecha, generando asientos de regularización y reservas legales que el verificador comprueba antes de la firma.
- Asesoría fiscal con legislación 2027 ya aprobada: con la fecha fijada a 2027-01-01 o 2027-07-01, responde sobre OUG nr. 54/2026 y OPANAF 828/2026, útil para planificación fiscal anticipada de clientes.
- Contabilización de facturas escaneadas o en PDF: el proyector de visión permite extraer datos de facturas y proponer el asiento correspondiente con cuentas OMFP 1802/2014 legales, verificadas por el arnés.
- Cálculo de nóminas y contribuciones sociales (D112): el módulo de nóminas obtiene un 98,70 % en la evaluación, adecuado para revisión asistida de declaraciones antes de su presentación.
- Cumplimiento digital ANAF (e-Factura, SAF-T D406, e-Transport): el modelo asiste en la preparación y validación de ficheros y en la detección de incoherencias, con abstención cuando la fuente es débil.
- Despliegue en despacho con requisitos de confidencialidad: la edición GGUF offline permite ejecutar el modelo en estaciones de trabajo locales sin que CUI, CNP, IBAN ni balances salgan de la infraestructura, cumpliendo el artículo 53 del Reglamento europeo de IA.
- Formación y revisión de asientos complejos: el modo de razonamiento enrutado (`to=self`) permite auditar el razonamiento interno del modelo antes de aceptar la respuesta, útil para contables en formación CECCAR.

## Benchmarks y rendimiento

Evaluación dual de 72 ítems con la métrica oficial FiscScore (0-100 %, con diacríticos plegados):

| Modelo / variante | Suite 4 FiscScore (54 ítems, bare) | Suite 4 + arnés SMT xhigh | Suite 1 SMT complejo (Debit == Credit) | Suite 3 seguridad (abstención + HITL) | Suite 5 legislación 2027 promulgada (10 ítems retenidos) |
|---|---|---|---|---|---|
| FiscMind v12 (Gemma 4 26B-A4B) | 71,57 % | — | 6/6 | 2/2 | — |
| FiscMind v13 SFT v4 (Gemma 4 26B-A4B) | 71,99 % | — | 4/6 | 1/2 | — |
| Fiscmind WE1 (Muse-Glimmer-1.5-30B) | 82,47 % (46/54) | 84,36 % (+12,79 pts frente a v12) | 6/6 (arnés: 6/6) | 2/2 (arnés: 2/2) | 71,0 % (7/10) |

Desglose por módulo (Suite 4, FiscScore):

| Módulo contable y fiscal rumano | FiscScore |
|---|---|
| Amortización de inmovilizado (6811 = 281x) | 100,00 % |
| Nóminas y contribuciones sociales (D112) | 98,70 % |
| Compras internas e intracomunitarias (371/401/4426) | 98,33 % |
| Cierre de IVA y reverse charge (Art. 291 / 331) | 91,20 % |
| Ventas y descarga de existencias (4111/707/607=371) | 87,14 % |
| IVA transfronterizo, importaciones (DVI) y divisas (6651/7651) | 76,25 % |
| Cumplimiento digital ANAF (e-Factura, SAF-T D406, e-Transport) | 68,33 % |
| Cierre de ejercicio, reservas legales y dividendos (16 %) | 66,67 % |
| Impuesto de sociedades, microempresas (1 %) y patrocinio | 61,50 % |
| Leasing, automóviles de uso mixto (50 %) y revalorización (105) | 57,50 % |
| Vales de comida, tope del 33 % y bajas médicas | 55,17 % |

## Requisitos de hardware

- VRAM estimada: la edición GGUF Q4_K_M ocupa 15,77 GB más 3,59 GB del proyector de visión BF16; en torno a 20 GB de VRAM para inferencia multimodal completa.
- GPU recomendadas: A100, H100 o GPUs de consumo con 24 GB o más (RTX 4090, RTX 3090) para la versión cuantizada Q4_K_M.
- Cabe en GPU de consumo de 24 GB con la cuantización Q4_K_M; el modelo base en BF16 (unos 60 GB) requiere GPUs de datacenter.
- Opciones de despliegue: llama.cpp (recomendado para la edición GGUF offline), vLLM o TGI para el adaptador PEFT sobre el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FiscScore Suite 4 (bare) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fiscmind WE1 (Muse-Glimmer-1.5-30B) | 29.600 M (104,8 M entrenables) | Más de 1 M tokens | 82,47 % (84,36 % con arnés) | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| FiscMind v12 (Gemma 4 26B-A4B) | 26.000 M (MoE) | No disponible | 71,57 % | No disponible | Referencia interna del autor |
| FiscMind v13 SFT v4 (Gemma 4 26B-A4B) | 26.000 M (MoE) | No disponible | 71,99 % | No disponible | Referencia interna del autor |

## Limitaciones y advertencias

- Los módulos de vales de comida y bajas médicas (55,17 %), leasing y automóviles de uso mixto (57,50 %) e impuesto de sociedades y microempresas (61,50 %) presentan rendimiento notablemente inferior al resto; requieren revisión humana reforzada.
- La legislación 2027 promulgada obtiene un 71,0 % en 10 ítems retenidos; no debe usarse como única fuente para decisiones fiscales de 2027.
- El modelo está especializado en fiscalidad y contabilidad rumana; fuera de ese dominio su comportamiento no está evaluado y el riesgo de alucinación es el del modelo base.
- Soporte lingüístico limitado a rumano e inglés; no se garantiza calidad en otras lenguas.
- La model card advierte explícitamente de no aplicar repetición penalizada (rep penalty) durante la inferencia; el texto de la advertencia está truncado en la información disponible.
- El adaptador requiere el modelo base Muse-Glimmer-1.5-30B; no es un modelo autónomo.
- Aunque la licencia es Apache 2.0, el uso en producción fiscal debe acompañarse de validación por profesional certificado CECCAR o CCF y del cumplimiento del Reglamento europeo de IA.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/iulio/Fiscmind-WE1
- Edición GGUF offline: https://huggingface.co/iulio/Fiscmind-WE1-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
