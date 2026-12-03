# ArnabSaha1996/indiascam-9-qwen3.5-4b-lora

## Resumen

IndiaScam-9 es un adaptador LoRA de clasificación de texto construido sobre el modelo base `togethercomputer/Qwen3.5-4B`, desarrollado por ArnabSaha1996 como participación en el reto Adaptive Intelligence Challenge (Adaption × HackCulture). Su propósito es detectar y clasificar mensajes fraudulentos dirigidos a usuarios de la India, incluyendo registros en inglés de la India, hindi, hinglish y mezclas de código romanizadas. El modelo resuelve un problema concreto: los modelos generalistas de gran tamaño fallan como filtros de producción por su elevada tasa de falsos positivos.

El adaptador emite una única línea JSON con la clase de fraude (9 categorías), un indicador booleano de fraude, las tácticas de manipulación detectadas (6 etiquetas) y una justificación breve, lo que proporciona explicabilidad en una sola generación. Se entrenó mediante SFT con instrucciones y LoRA a través de Adaption AutoScientist, con tres iteraciones y una receta optimizada automáticamente.

La relevancia actual del modelo radica en su especialización: según la model card, un modelo generalista alojado de 27B en modo zero-shot obtiene solo 0,661 de macro-F1 en 9 clases y un 28,6% de falsos positivos en fraude sobre el benchmark IndiaScam-Bench-2026, mientras que un filtro de producción requiere ≤1% de FPR. El adaptador es pequeño (0,2 GB en el repositorio) y está pensado exclusivamente para uso defensivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base declara 4B en su denominación) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi (incluye hinglish y mezclas de código romanizadas) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre el modelo base `togethercomputer/Qwen3.5-4B`, un transformer de la familia Qwen3.5 alojado por Together/Adaption. El adaptador se entrenó con SFT (supervised fine-tuning) mediante instrucciones y la herramienta Adaption AutoScientist, con tres iteraciones y una receta optimizada automáticamente. La pérdida de entrenamiento descendió de aproximadamente 2,49 a 0,09, y la validación se estabilizó de forma limpia.

El conjunto de datos de entrenamiento consta de 1.829 filas, con las 9 clases equilibradas a través de 4 registros lingüísticos y 3 canales (SMS, WhatsApp, email). Incluye mensajes legítimos como negativos difíciles y aumentación adversarial con homoglifos y caracteres de ancho cero. Los datos son sintéticos (generados por LLM y defangados) junto con un pequeño conjunto de prueba real auditado manualmente. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Clasificación de mensajes fraudulentos en 9 clases: `legit_safe`, `legit_promo`, `bank_kyc_upi_otp`, `investment_trading`, `digital_arrest_impersonation`, `job_task_scam`, `apk_utility_govt_lure`, `loan_lottery_advance_fee`, `sextortion_account_hijack`.
- Emisión de un flag booleano de fraude junto con la clase predicha.
- Detección de 6 tácticas de manipulación: authority_impersonation, urgency_or_cutoff_threat, credential_otp_harvest, suspicious_link_or_apk, upfront_fee_or_upi_trap, unverified_callback_or_secrecy.
- Generación de una justificación breve (`why`) en la misma salida, aportando explicabilidad.
- Procesamiento de texto en inglés de la India, hindi, hinglish y mezclas de código romanizadas.
- Manejo de mensajes adversariales con homoglifos y caracteres de ancho cero gracias a la aumentación de entrenamiento.
- No soporta tool calling, agentes, visión ni audio según la información disponible; su capacidad generalista está reducida por diseño.

## Casos de uso

- Filtrado de SMS fraudulentos en operadores de telecomunicaciones: el modelo clasifica cada mensaje entrante en una de las 9 categorías y marca el flag de fraude, permitiendo bloquear o etiquetar mensajes antes de que lleguen al usuario. Su especialización busca reducir los falsos positivos que un modelo generalista produciría.
- Moderación de WhatsApp empresarial: integrado en el backend de un servicio de mensajería, triajea conversaciones multi-turno y detecta tácticas como `credential_otp_harvest` o `upfront_fee_or_upi_trap` para alertar al usuario.
- Protección de banca digital y UPI: clasificación de mensajes relacionados con KYC, OTP y trampas de UPI (`bank_kyc_upi_otp`), con la justificación `why` como evidencia para el equipo de fraude.
- Detección de "digital arrest" e impersonación de autoridades: identifica mensajes que simulan ser policía o agencias gubernamentales (`digital_arrest_impersonation`) y los etiqueta con `authority_impersonation`.
- Triaje en bandejas de correo corporativas: el modelo procesa correos en inglés de la India e hindi para separar promociones legítimas (`legit_promo`) de intentos de fraude, reduciendo el ruido en los equipos de seguridad.
- Análisis forense y generación de informes: la salida JSON estructurada con clase, tácticas y razón facilita la agregación de estadísticas sobre campañas de fraude y la elaboración de informes para autoridades.
- Investigación sobre fraude en mercados code-mixed: sirve como referencia para estudiar la detección de fraude en registros lingüísticos mixtos (hinglish, hindi romanizado) donde los modelos generalistas rinden peor.

## Benchmarks y rendimiento

La model card presenta datos del benchmark IndiaScam-Bench-2026 (467 filas) comparando un modelo generalista de 27B en zero-shot con el objetivo de un filtro usable. No se publican resultados del propio adaptador en la información disponible.

| Metrica | 27B zero-shot | Objetivo filtro usable |
|---|---|---|
| Macro-F1 en 9 clases | 0,661 | ≥ 0,85 |
| Tasa de falsos positivos en fraude | 28,6% (38 de 133 legítimos) | ≤ 1% |

No se han publicado resultados de benchmarks del adaptador en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB (safetensors), pero requiere el modelo base `togethercomputer/Qwen3.5-4B`, que no está publicado en Hugging Face público y solo se sirve en Adaption/Together.
- VRAM estimada para inferencia: no disponible; dependería del modelo base de 4B y de la cuantización empleada, dato no especificado.
- GPU recomendadas: no disponible en la información proporcionada.
- No se confirma que quepa en GPU de consumo, ya que el modelo base no es descargable públicamente.
- Opciones de despliegue: el adaptador no se puede cargar ni fusionar fuera de la plataforma Adaption/Together según la model card; no se indican opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (9 clases) | FPR fraude | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IndiaScam-9 (este adaptador) | LoRA sobre 4B | no disponible | no disponible | no disponible | other | Solo en Adaption/Together |
| Modelo generalista 27B (zero-shot) | 27B | no disponible | 0,661 | 28,6% | no disponible | Alojado |
| Objetivo de filtro de producción | no aplica | no aplica | ≥ 0,85 | ≤ 1% | no aplica | no aplica |

No se dispone de otros adaptadores especializados comparables en la información proporcionada.

## Limitaciones y advertencias

- No es ejecutable de forma independiente: el adaptador apunta a `togethercomputer/Qwen3.5-4B`, que no está publicado en Hugging Face público y solo se sirve en Adaption/Together; no se puede cargar ni fusionar fuera de esa plataforma.
- La capacidad generalista está reducida por diseño: el modelo puntúa bajo en la win-rate general de Adaption porque ya no mantiene conversación abierta, algo esperado y no un defecto.
- Los datos de entrenamiento son sintéticos (generados por LLM y defangados) más un pequeño conjunto real auditado manualmente; la distribución del mundo real diferirá.
- Solo cubre texto de mensajes (SMS, WhatsApp, email); no procesa llamadas de voz ni imágenes.
- Riesgo de alucinación en la justificación `why` y en las etiquetas de táctica, ya que se generan en la misma salida.
- Sesgos potenciales derivados de la composición sintética del dataset y de los registros lingüísticos cubiertos; no se documentan evaluaciones de sesgo.
- Licencia "other": no se especifican los términos exactos de uso comercial, por lo que debe consultarse antes de un despliegue en producción.
- No sustituye la revisión humana en acciones de alto impacto, según la propia model card.
- No se han publicado métricas del adaptador sobre el benchmark, solo las del modelo generalista de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/ArnabSaha1996/indiascam-9-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-4B
- Repositorio del proyecto (pipeline y scripts, según la model card): no disponible como URL directa en la información proporcionada
- Dataset y benchmark IndiaScam-Bench-2026: publicados por separado según la model card; URL no disponible en la información proporcionada
