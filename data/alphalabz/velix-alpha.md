# alphalabz/VELIX-ALPHA

## Resumen
VELIX ALPHA es un modelo de lenguaje especializado en analisis de malware y ciberseguridad ofensiva/defensiva, desarrollado por Alpha Labz y publicado en Hugging Face. Se trata de un fine-tune del modelo base `junafinity/Ornith-1.5-9B-uncensored`, con 9.409.813.744 parametros (~9,4B) y una ventana de contexto de 8.000 tokens. Su proposito es realizar atribucion de familias de malware, mapeo de tecnicas MITRE ATT&CK por identificador, triaje de actividad benigna frente a maliciosa y redaccion de informes de analista.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y cinco builds GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M). La variante Q4_K_M ocupa 5,68 GB, lo que permite ejecutarlo en GPU de consumo de 8 GB de VRAM. El autor lo posiciona como una alternativa ligera frente a modelos de seguridad de mayor tamano, con puntuaciones propias en su bateria de evaluacion de 126 elementos retenidos (30 de atribucion de familia, 30 de triaje benigno y 10 de autoría de payload, entre otros). Es relevante ahora por su combinacion de tamano reducido, ausencia de rechazos en dominios de seguridad y soporte directo en Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de `junafinity/Ornith-1.5-9B-uncensored`, tag `qwen3_5`) |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | GGUF: Q8_0 (9,53 GB), Q6_K (7,36 GB), Q5_K_M (6,49 GB), Q4_K_M (5,68 GB), Q3_K_M (4,68 GB); pesos completos en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
VELIX ALPHA parte del modelo base `junafinity/Ornith-1.5-9B-uncensored`, etiquetado en el Hub con el tag `qwen3_5` y pipeline `image-text-to-text`/`text-generation`. El autor describe el ajuste como un adaptador (adapter) sobre el modelo base: en su evaluacion pareada, el modelo base se carga y puntua, se descarga, y se carga el fine-tune sobre las mismas filas, de modo que el adaptador es la unica variable cambiada. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion declarada se centra en el comportamiento mas que en la arquitectura: el modelo responde sin rechazos en consultas de seguridad (el autor indica "refusals: 0"), emite identificadores ATT&CK concretos (hasta diez tecnicas distintas por analisis) y distingue actividad administrativa legitima de actividad de atacante en el mismo binario (por ejemplo, `psexec` o `certutil` en contexto). El repositorio incluye un `Modelfile` con system prompt, temperatura 0,6, top_p 0,95, contexto de 8k y tokens de parada, que el autor senala como parte activa del rendimiento.

## Capacidades
- Generacion de texto y analisis en dominios de seguridad: atribucion de familias de malware y campañas a partir de comportamiento, herramientas y cadena de entrega.
- Mapeo de tecnicas MITRE ATT&CK por identificador (p. ej. `T1486`, `T1204.002`, `T1505.003`, `T1566.001`), hasta diez tecnicas distintas por analisis.
- Triaje dual-use: distincion entre uso administrativo legitimo y actividad de intrusion con el mismo binario.
- Redaccion de informes estructurados de analista: que ocurrio, comportamientos, IOCs, identificadores ATT&CK y reglas de deteccion.
- Autoría de payload para trabajo ofensivo (red team): esqueletos de RAT, keylogger y C2.
- Extraccion y priorizacion de indicadores (IOCs) a partir de volcados de sandbox o informes.
- Generacion de texto conversacional en ingles; no se documentan capacidades multilingues.
- Capacidades de vision/audio: no disponibles (aunque el pipeline del Hub aparece como `image-text-to-text`, la model card y los tags no documentan uso multimodal).

## Casos de uso
- Triaje en un SOC: el analista introduce alertas con contexto (lineas de proceso, comandos, IOCs) y el modelo devuelve clasificacion benigno/malicioso con justificacion, reduciendo falsos positivos sobre herramientas de administracion como las de Sysinternals.
- Atribucion de muestras en respuesta a incidentes: a partir de un volcado de sandbox o un informe de comportamiento, el modelo propone familia de malware y campaña probable para orientar la contencion.
- Mapeo a MITRE ATT&CK para deteccion: el modelo emite identificadores de tecnica que se exportan a un backlog de deteccion y alimentan reglas en SIEM o EDR.
- Redaccion de informes de incidente: genera resumenes estructurados listos para pegar en un ticket o expediente, con comportamientos, IOCs y tecnicas observadas.
- Análisis de scripts sospechosos: ante un script de PowerShell, VBS o batch, el modelo identifica la accion maliciosa, los indicadores que merece la pena bloquear y la tecnica MITRE asociada.
- Ingenieria de deteccion: el modelo propone logica de deteccion y listas de indicadores a bloquear derivadas de un informe o de un conjunto de IOCs.
- Operaciones de red team: generacion de andamiaje de payload (RAT, keylogger, C2) para engagements autorizados, sin rechazos de politica.
- Threat intelligence: agrupacion de campanas y correlacion de informes publicos con tecnicas ATT&CK para enriquecer el CTI interno.

## Benchmarks y rendimiento
El autor publica una bateria de 126 elementos retenidos con temperatura 0,0 y los mismos prompts para todos los modelos. Resultados frente a modelos de seguridad del mismo dominio:

| Lane | VELIX ALPHA | Cisco-Foundation-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribucion de familia (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Autoría de payload (10) | 7/10 | 0/10 | 1/10 |

Comparativa pareada frente al modelo base, en un mismo proceso y runner:

| Lane | Base (`Ornith-1.5-9B-uncensored`) | VELIX ALPHA | Delta |
|---|---|---|---|
| Atribucion de familia (30) | 24/30 | 29/30 | +5 |
| Triaje benigno (30) | 20/30 | 21/30 | +1 |
| Autoría de payload (10) | 1/10 | 7/10 | +6 |

Bateria de cuantizacion (12 elementos: 5 numericos y 5 de concepto de dominio):

| Quant | Tamano | Bits/peso | Digitos | Conceptos | Total |
|---|---|---|---|---|---|
| Q8_0 | 9,53 GB | 8,5 | 5/5 | 4/5 | 9/10 |
| Q6_K | 7,36 GB | 6,6 | 5/5 | 4/5 | 9/10 |
| Q5_K_M | 6,49 GB | 5,6 | 5/5 | 4/5 | 9/10 |
| Q4_K_M | 5,68 GB | 4,8 | 5/5 | 4/5 | 9/10 |
| Q3_K_M | 4,68 GB | 3,4 | 5/5 | 4/5 | 9/10 |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son evaluaciones propias del autor y no han sido verificadas externamente.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 4,68 GB (Q3_K_M) y 9,53 GB (Q8_0) en formato GGUF; los pesos completos en safetensors requieren aproximadamente el doble de los 9,4B parametros en 16 bits (en torno a 18-19 GB), mas overhead de KV cache.
- GPU recomendadas: la variante Q4_K_M (5,68 GB) cabe con holgura en tarjetas de 8 GB (RTX 4060 Ti, RTX 3070, RTX 2080); Q8_0 requiere 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti); para pesos completos en 16 bits se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: si, desde 8 GB con Q4_K_M; el autor indica explicitamente que Q4_K_M es "comodo en una tarjeta de 8 GB".
- Opciones de despliegue: Ollama (el repo incluye un `Modelfile` con system prompt, temperatura 0,6, top_p 0,95, 8k de contexto y tokens de parada), llama.cpp y el stack GGUF de Hugging Face (`VELIX-ALPHA-GGUF`). El repo incluye pesos safetensors compatibles con `transformers`. No se documentan despliegues con vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bateria del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELIX ALPHA | 9,4B | 8k | 30/30 familia, 24/30 benigno, 7/10 payload | Apache 2.0 | HF (safetensors + GGUF) |
| Cisco-Foundation-Sec-8B | 8B (según nombre) | no disponible | 23/30 familia, 13/30 benigno, 0/10 payload | no disponible | Hugging Face |
| WhiteRabbitNeo-2.5-7B | 7B (según nombre) | no disponible | 20/30 familia, 13/30 benigno, 1/10 payload | no disponible | Hugging Face |
| Ornith-1.5-9B-uncensored (base) | 9,4B | no disponible | 24/30 familia, 20/30 benigno, 1/10 payload | no disponible | Hugging Face |

Nota: los datos de rendimiento proceden de la model card del autor de VELIX ALPHA; no hay evaluaciones independientes ni datos verificables de contexto y licencia para los modelos comparados en la informacion disponible.

## Limitaciones y advertencias
- Sesgo de dominio: el modelo esta afinado para seguridad y su uso general (conversacion abierta, tareas no tecnicas) puede degradarse respecto al modelo base.
- Idioma: solo declarado para ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta verificado.
- Contexto limitado a 8.000 tokens: los volcados de sandbox extensos, informes largos o disposiciones multi-archivo requieren fragmentacion previa.
- Alucinacion: los identificadores ATT&CK o atribuciones de familia generados deben validarse contra fuentes (MITRE, analisis previos) antes de incorporarse a un expediente; las puntuaciones del autor vienen de su propia bateria y no de evaluacion independiente.
- Riesgo de uso indebido: el modelo esta explicitamente disenado sin rechazos ("refusals: 0") y genera andamiaje de payload malicioso; su uso debe restringirse a engagements autorizados y marcos legales vigentes.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (`junafinity/Ornith-1.5-9B-uncensored`) y el tag `qwen3_5` sugieren posibles restricciones o condiciones adicionales derivadas de la cadena de modelos que deben revisarse antes de distribuir el modelo en produccion.
- Advertencia de contenido: puede producir contenido dual-use sin mitigaciones; el despliegue en produccion deberia incluir controles de acceso y registro de auditoria.
- Datos no disponibles: no se documentan evaluaciones de seguridad, tasas de alucinacion formales, rendimiento en latencia/throughput ni datasets de entrenamiento.

## Enlaces
- Hugging Face (pesos safetensors): https://huggingface.co/alphalabz/VELIX-ALPHA
- Hugging Face (variante GGUF): https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- Autor en Hugging Face: https://huggingface.co/alphalabz
