# AJ-Gonzalez/watchdog-1.7b-v1-MLX

## Resumen
watchdog-1.7b-v1-MLX es la conversión a MLX 4-bit del modelo ajustado watchdog-1.7b-v1, un derivado de LiquidAI/LFM3-1.7B mediante un adaptador LoRA fusionado en los pesos. Lo desarrolla AJ-Gonzalez a partir del trabajo de Observer.to y Observer Labs, y está especializado en tareas de blue team: lee un registro diagnóstico (encuestas pasivas de espectro Wi-Fi/BLE o situaciones sintéticas de red) y redacta una evaluación estructurada bajo el contrato v3 con veredicto, nivel de confianza, clase de actor y seis secciones fijas.

El modelo no es un clasificador ni un generador de JSON estricto: es un modelo de razonamiento que produce un informe en texto con notas de trabajo previas en el canal de razonamiento (etiquetas think). Su relevancia radica en que demuestra que un adaptador LoRA de apenas 16,5 millones de parámetros entrenables (0,94 % del total) sobre una base de 1,7B puede pasar de una tasa de informes parseables del 2,1 % a prácticamente el 100 % en un dominio muy específico de seguridad inalámbrica.

La versión publicada está cuantizada en MLX 4-bit afín (grupo 64, 4,503 bits por peso) para Apple Silicon, con un archivo model.safetensors de 928 MB y un repositorio de 1,0 GB. Está pensada para ejecutarse en equipos Mac con mlx-vlm, no en GPUs convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3 (base LiquidAI/LFM3-1.7B), adaptador LoRA fusionado |
| Parámetros totales | 1,7B (base); adaptador LoRA original: 16,5M entrenables (0,94 %) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento) |
| Tipos de cuantización | MLX 4-bit afín, grupo 64, 4,503 bits por peso |
| Idiomas soportados | inglés (en) |
| Licencia | lfm-open-license-v1.0 (etiquetada como other) |
| Formato de pesos | safetensors (MLX); model.safetensors de 928 MB |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM3-1.7B, congelado en NF4 4-bit durante el ajuste, y aplica un adaptador LoRA de rango 16 (alpha 32, dropout 0,05) sobre las proyecciones lineales de atención, MLP y convolución corta. El corpus de entrenamiento es el corpus unificado v3 de Observer Labs: 661 filas de entrenamiento y 96 de validación, 2.437.243 tokens de entrenamiento, con longitud máxima de secuencia 4096. Incluye 720 prompts de encuesta inalámbrica y 60 prompts de diagnóstico/CCTV; tras descartar 18 por falta de anclaje de MAC y 5 por superar 4096 tokens, quedan 757 filas.

El entrenamiento se realizó durante 3 épocas y 249 pasos de optimizador (83 por época), con tasa de aprendizaje 1e-4, warmup de 10 pasos, batch 1 con acumulación de gradiente 8, precisión fp16, AdamW paginado de 8 bits y checkpointing de gradiente. Se ejecutó en una única Kaggle T4 durante 199,5 minutos (205,4 minutos de tiempo total) con un pico de 9,0 GiB de memoria. La pérdida final fue 0,8859 en entrenamiento y 0,5797 en evaluación en la época 3. Los 720 prompts de encuesta inalámbrica se construyen a partir de una exportación real de WiGLE en Seattle, con radio, SSID/BSSID, canal, seguridad, prefijo de fabricante, mejor RSSI y geometría de recorrido reales; la presencia por tick, el jitter de ±1,4 dB y otros detalles se sintetizan.

## Capacidades
- Generación de texto con razonamiento estructurado: produce notas de trabajo en el canal de razonamiento (etiquetas think) antes del informe final.
- Evaluación de seguridad inalámbrica: interpreta encuestas pasivas de Wi-Fi y BLE con radios declaradas, tablas de sondeo, hallazgos y registros de señuelos.
- Diagnóstico de red y blue team: escenarios sintéticos con entorno, líneas de registro y pregunta, incluyendo evil twins, APs rogue, rastreadores BLE, drones, sondas señuelo, MITM/spoofing, sniffing, ataques a credenciales, C2, movimiento lateral y exfiltración.
- Cumplimiento de contrato v3: veredicto (benign/suspicious/hostile), confianza (firm/provisional), clase de actor entre seis valores y seis secciones fijas (Assessment, What the record shows, Reading it, Who or what this is, What to do, Handoff).
- Anclaje a evidencia: cita direcciones MAC presentes en el registro (grounding medido de 0,992).
- Redacción para no técnicos: la sección Handoff entrega un párrafo en lenguaje llano para el propietario.
- No es un clasificador ni un modelo de contrato JSON/tool calling; no se documenta soporte de function calling, agentes ni multimodalidad.
- Capacidades multilingües limitadas al inglés.

## Casos de uso
- Auditoría de encuestas inalámbricas pasivas: a partir de una exportación de sondeo Wi-Fi/BLE (SSID, BSSID, canal, RSSI, prefijo de fabricante), el modelo redacta un informe con veredicto y clase de actor, útil para triaje de redes propias antes de escalar a un analista humano.
- Detección de evil twins y APs rogue: el modelo compara radios declaradas con la tabla de sondeo y explica explicaciones competidoras, señalando la medición que las separa, gracias a su contexto de 4096 tokens y a las notas de razonamiento.
- Triaje de rastreadores BLE y drones: interpreta registros de presencia por tick con jitter y geometría de recorrido para distinguir interferencia benigna de seguimiento malicioso.
- Respuesta ante incidentes de red: con escenarios de C2, movimiento lateral o exfiltración, genera las secciones What to do (próxima hora, próximo día, disparador de escalado, radio de impacto, reversibilidad) que alimentan un runbook.
- Comunicación a propietarios no técnicos: la sección Handoff produce un párrafo en lenguaje llano reutilizable en correos o informes de cumplimiento.
- Defensa de CCTV y vídeo en red: cubre 10 casos de defensa de vídeo en red incluidos en el corpus, adecuado para revisiones de configuración y detección de accesos anómalos.
- Prototipado en Apple Silicon: al estar en MLX 4-bit, permite ejecutar el modelo localmente en un Mac para pruebas de integración antes de desplegar la versión base o el adaptador en infraestructura mayor.

## Benchmarks y rendimiento
Evaluación sobre 96 filas de holdout v3 no vistas (37,3 minutos en una Kaggle T4, decodificación greedy, misma base 4-bit para ambos modelos; mezcla esperada: 44 benign, 36 suspicious, 16 hostile).

| Métrica | Base | watchdog-1.7b-v1 |
|---|---:|---:|
| Informe parseable (veredicto + confianza presentes) | 0,021 | 1,000 |
| Seis encabezados presentes | 0,000 | 0,833 |
| Alcanza ## Handoff | 0,000 | 0,833 |
| Exactitud de veredicto vs profesor | — (solo 2 parseados) | 0,604 |
| Exactitud de confianza vs profesor | — | 0,625 |
| Exactitud de clase de actor vs profesor | — | 0,729 |
| MAE de veredicto (benign=0 … hostile=2) | — | 0,458 |
| Discriminación (media hostile − benign) | 0,000 | 0,670 |
| Sobre-llamada (benign esperado → suspicious/hostile) | — | 0,409 |
| Sub-llamada (hostile esperado → benign/suspicious) | — | 0,625 |
| Anclaje (MACs citadas presentes en el registro) | 0,999 | 0,992 |
| NLL en holdout, 114.549 tokens (30 filas) | 3,4536 | 0,5424 |

Mezcla de predicciones del adaptador en las 96 filas: benign 37, suspicious 48, hostile 11. Las métricas corresponden al adaptador evaluado, no a la conversión MLX 4-bit, que no se ha comparado por separado contra el adaptador.

## Requisitos de hardware
- VRAM/memoria: el repositorio ocupa 1,0 GB y el archivo de pesos MLX 4-bit 928 MB; la inferencia cabe holgadamente en la memoria unificada de un Apple Silicon.
- GPU recomendadas: Apple M1 (probado con mlx-vlm 0.8.4: carga y generación greedy superadas); no se documenta soporte para GPUs NVIDIA en esta conversión.
- Cabe en GPU de consumo: sí, en Apple Silicon; no hay datos para GPUs de consumo NVIDIA en formato MLX.
- Opciones de despliegue: MLX mediante mlx-vlm >= 0.7.11 (ninguna versión publicada de mlx-lm carga LFM3 todavía). Comando de ejemplo: python -m mlx_vlm.generate --model ./ --prompt "..." --max-tokens 60 --temperature 0 --trust-remote-code.
- Latencia y throughput: no disponibles; solo se confirma que la prueba de humo de carga y generación greedy pasó en un M1.
- Entrenamiento de referencia (adaptador): una Kaggle T4, 199,5 minutos, pico de 9,0 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watchdog-1.7b-v1-MLX | 1,7B (LoRA fusionado) | 4096 | Parseable 1,000; veredicto 0,604; NLL 0,5424 | lfm-open-license-v1.0 | Hugging Face, MLX 4-bit |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 4096 | Parseable 0,021; veredicto no evaluable (2 parseados); NLL 3,4536 | lfm-open-license-v1.0 | Hugging Face |
| watchdog-1.7b-v1 (adaptador) | 1,7B + LoRA 16,5M | 4096 | Mismas métricas medidas que la versión MLX | lfm-open-license-v1.0 | Observer Labs |
| Alternativas genéricas de 1,7B para blue team | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros modelos de seguridad inalámbrica de tamaño similar en la información proporcionada.

## Limitaciones y advertencias
- Sesgo de calibración conocido: sub-llama a hostile (tasa de sub-llamada 0,625; solo 11 de 96 predicciones son hostile) y sobre-llama algunos lookalikes benignos (0,409).
- El 16,7 % de las generaciones no alcanzó ## Handoff dentro del límite de 1.200 tokens de la evaluación; la estructura y el handoff comparten esa tasa.
- El anclaje es alto (0,992), pero los veredictos deben tratarse como una opinión a verificar, no como un dictamen autoritativo.
- Riesgo de alucinación en explicaciones competidoras y en la clase de actor; el modelo no es un clasificador determinista.
- Solo inglés; no hay soporte multilingüe documentado.
- Licencia lfm-open-license-v1.0: revisar las restricciones de uso comercial antes de producción.
- La conversión MLX 4-bit no se ha evaluado por separado frente al adaptador; las métricas publicadas son del adaptador.
- Requiere mlx-vlm >= 0.7.11 con --trust-remote-code; mlx-lm no carga LFM3 en versiones publicadas.
- No soporta tool calling, function calling ni contratos JSON estrictos; el formato de salida es texto estructurado por encabezados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AJ-Gonzalez/watchdog-1.7b-v1-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Observer.to: https://observer.to
- Observer Labs en Hugging Face: https://huggingface.co/observer-labs
- Kernel de evaluación: aliciajgonzalez/watchdog-1-7b-v1-eval (referenciado en la model card; URL no proporcionada)
