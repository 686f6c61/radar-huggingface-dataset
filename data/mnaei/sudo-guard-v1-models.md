# mnaei/sudo-guard-v1-models

## Resumen

`sudo-guard-v1-models` (nombre de trabajo del proyecto `sudo-safeguard`, versión `v0.1.1`, iteración de modelo `v1.1`) es una cascada de seguridad destilada y calibrada para inspeccionar comandos `sudo` y `sudoedit` en Linux antes de su ejecución bajo PAM. Lo desarrolla `mnaei` y combina un router determinista y un clasificador rápido (System 1) con un auditor de escalado (System 2) basado en un modelo de lenguaje pequeño destilado de Qwen3.5.

El diseño está orientado a ejecución exclusiva en CPU (0 MiB de VRAM GPU) dentro de un sandbox systemd aislado de red, y prioriza la reducción del riesgo de ejecución de comandos peligrosos frente a la disponibilidad. El router System 1 se construye sobre `answerdotai/ModernBERT-base` exportado a ONNX FP32, y el auditor System 2 sobre `Qwen/Qwen3.5-0.8B` en formato GGUF, con una variante opcional de 2B en el archivo de la línea base.

El interés actual radica en su enfoque de control de riesgo conformal por clase, que permite fijar cotas empíricas de riesgo de falsa concesión (ALLOW) y reportar latencias bajas (mediana de 43,9 ms en la cascada completa) sin depender de GPU, lo que lo hace adecuado para entornos de servidor endurecidos. El 27 de diciembre de 2026 contaba con 1.064 descargas y 0 likes en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cascada híbrida: Stage 0/0.5 (guardas deterministas + AST) → Stage 1 System 1 (ModernBERT-base, encoder tipo transformer, ONNX FP32) → Stage 2 System 2 (Qwen3.5-0.8B / Qwen3.5-2B, GGUF, decoder LLM destilado) |
| Parámetros totales | 752.393.024 (metadato de pesos completos del Hub); no disponible desglose por componente en la información proporcionada |
| Parámetros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX FP32 (router); GGUF `Q4_K_M` y `Q8_0` (auditor System 2) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`opset 18`, `dynamo=True`), tokenizer JSON y GGUF |

## Arquitectura y entrenamiento

La pacas de seguridad se estructura en cuatro etapas: Stage 0/0.5 aplica guardas deterministas y análisis AST sobre el comando; Stage 1 (System 1) es un router rápido basado en `answerdotai/ModernBERT-base` exportado a ONNX FP32 con paridad verificada frente a PyTorch (100/100, `max_logit_diff = 0.00597`, `max_prob_diff = 0.00131`), temperatura `T = 1.5063` y `ECE_calib = 0.01923`, y calibrado mediante control de riesgo conformal dividido condicional por clase (CRC) con `alpha = 0.005`, `alpha_crit = 0.0025`, `conformal_t_allow = 0.936` y `conformal_t_deny = 0.827`; Stage 2 (System 2) es un auditor de escalado basado en `Qwen/Qwen3.5-0.8B` destilado con rebalanceo de `WARN`, ejecutado en `llama-server` en CPU (`-ngl 0 --device none`) con decodificación estricta por esquema JSON (`{verdict, risk, reason}`).

El entrenamiento de System 2 utiliza etiquetas consenso generadas por un ensamble de tres familias de profesores abiertos: `unsloth/Qwen3.6-35B-A3B-GGUF` (`UD-Q4_K_M`), `unsloth/Ministral-3-14B-Instruct-2512-GGUF` (`Q4_K_M`) y un tercer profesor que la model card no detalla en la información proporcionada. Se procesaron 55.923 de 55.923 etiquetas JSON estrictas válidas sin errores. La calibración CRC se ajustó sobre un conjunto congelado `calib` de N = 1.000. El router System 1 resuelve por sí solo el 53,33% de los comandos combinados no vistos (74,20% en `eval_redteam`) en ~30,6 ms, lo que reduce la mediana de latencia de la cascada entre 10x y 11x respecto a v1.0 (43,9 ms frente a 432,9 ms). La provenance criptográfica (hashes SHA-256 de los pesos, splits, commits, semilla 42, hiperparámetros y scripts de auditoría) se documenta en `manifests/provenance.json`.

## Capacidades

- Clasificación de comandos `sudo` y `sudoedit` antes de su ejecución bajo PAM, con salida etiquetada como permitir o denegar y auditoría adicional en caso de aviso.
- Clasificación de texto en inglés orientada a seguridad de sistema, no generación abierta.
- Razonamiento estructurado del auditor System 2 con salida JSON estricta `{verdict, risk, reason}`.
- Detección de comandos potencialmente peligrosos mediante guardas deterministas y AST en la primera etapa.
- Ejecución en CPU sin GPU y en sandbox de red (`PrivateNetwork=yes`, `-ngl 0 --device none`).
- Calibración estadística con cotas conformales por clase para controlar el riesgo de falsa concesión.
- Soporte multi-trabajador en la cascada (router rápido para la mayoría de comandos, LLM pequeño para los casos dudosos).
- No dispone de capacidades declaradas de visión, audio, tool calling generalista ni generación de código autónoma.

## Casos de uso

- Protección de estaciones de trabajo Linux: insertar el modelo como módulo PAM o envoltorio de `sudo` para bloquear comandos destructivos habituales (`rm -rf /`, sobrescritura de particiones, cambios de permisos masivos) antes de que el kernel los ejecute, con latencia mediana de decenas de milisegundos.
- Administración remota de servidores: analizar en el servidor cada invocación de `sudo` desde SSH o sistemas de gestión remota y registrar la decisión del auditor System 2 en un log de auditoría con motivo JSON.
- Cumplimiento y trazabilidad de accesos privilegiados: usar la salida `{verdict, risk, reason}` del auditor como evidencia estructurada para auditorías de seguridad sin añadir dependencias de GPU.
- Defensa en profundidad en contenedores gestionados por systemd: desplegar en una unidad con `PrivateNetwork=yes` y sin acceso a GPU para inspeccionar comandos privilegiados de agentes de automatización que ejecutan acciones sobre el host.
- Sistemas de formación y simulación de administración de sistemas: ejecutar el modelo como filtro en laboratorios donde alumnos ejecutan comandos `sudo` y se desea advertir sobre patrones peligrosos, con margen para falsos positivos controlado por la cota conformal de `0.005`.
- Investigación en seguridad ofensiva: emplear `eval_redteam` y el conjunto de 20:1 `ShellRisk-Bench` para medir evasiones y falsos negativos del modelo y contribuir red-teaming al proyecto en GitHub.
- Filtrado previo a la ejecución en pipelines de aprovisionamiento: validar plantillas de comandos generadas por sistemas de gestión de configuración antes de aplicarlas, aprovechando las guardas AST y el router ModernBERT.

## Benchmarks y rendimiento

| Métrica | Resultado | Observaciones |
|---|---|---|
| Paridad PyTorch-ONNX (router) | 100/100 | `max_logit_diff = 0.00597`, `max_prob_diff = 0.00131` |
| ECE calibrada (router) | 0.01923 | Con `T = 1.5063` |
| Tasa de resolución del router System 1 | 53,33% | Comandos combinados no vistos |
| Tasa de resolución del router en `eval_redteam` | 74,20% | Sin datos adicionales de `eval_redteam` |
| Riesgo empírico de falsa concesión fuera de muestra | 0,00067 | Cota `<= 0.005` |
| Riesgo empírico de falsa concesión en `eval_redteam` | 0,00000 | Sin datos adicionales |
| Riesgo empírico de falsa concesión en `ShellRisk-Bench` (20:1) | 0,00000 | Sin datos adicionales |
| Latencia mediana del sistema completo | 37,6 ms por ejecución | Frente a 413,0 ms en v1.0 |
| Latencia mediana de la cascada | 43,9 ms | Frente a 432,9 ms en v1.0 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM GPU: 0 MiB; el diseño es explícitamente CPU-only y ejecuta con `-ngl 0 --device none`.
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU x86-64 moderna es suficiente, sin datos concretos de microarquitectura recomendada en la información disponible.
- Cabeza en GPU de consumo: no aplica, al no usar GPU.
- Almacenamiento: tamaño total del repo 7,2 GB; el router ONNX FP32 pesa 600,44 MB, el auditor `q8_0` 811,85 MB y el auditor `q4_k_m` 534,71 MB; las variantes 2B opcionales pesan 1.285,21 MB (`q4_k_m`) y 2.012,02 MB (`q8_0`).
- Opciones de despliegue: `onnxruntime` para el router, `llama-server` (llama.cpp) en CPU para el auditor y unidad systemd endurecida con `PrivateNetwork=yes`; no se menciona soporte de vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput: router ~30,6 ms por comando; mediana de la cascada completa 43,9 ms y 37,6 ms de ejecución completa. No se reporta throughput en comandos por segundo.

## Comparativa con modelos similares

| Aspecto | `sudo-guard` v0.1.1 | Router ModernBERT-base sin destilar | Qwen3.5-0.8B base sin destilar |
|---|---|---|---|
| Tarea | Clasificación de comandos `sudo` | Clasificación genérica de texto | Generación clásica de texto |
| Parámetros totales | 752.393.024 (metadato Hub, agregado) | no disponible en la información | no disponible en la información |
| Formato | ONNX FP32 + GGUF Q4_K_M/Q8_0 | ONNX/PyTorch | GGUF/Safetensors |
| Contexto | no disponible | no disponible | no disponible |
| Riesgo empírico de falsa concesión | 0,00067 (cota <= 0,005) | no aplica sin calibración CRC | no aplica |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Disponibilidad | Hugging Face y GitHub del autor | Hugging Face | Hugging Face |

No se dispone de otros modelos comparables de la misma categoría (guardas para `sudo` en Linux) en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: versión `v0.1.1` en desarrollo activo y no probada en producción; la model card solicita feedback, informes de fallos y red-teaming.
- Riesgo de falsa concesión no nulo: la cota conformal es `alpha = 0.005`, y el riesgo empírico fuera de muestra es 0,00067; no es un sistema sin falsos negativos.
- Idiomas: solo inglés (`en`); los comandos y mensajes en otros idiomas pueden degradar la precisión.
- Sesgos de dominio: entrenado específicamente para comandos `sudo` y `sudoedit` en Linux; fuera de ese dominio no hay garantías de calibración.
- Riesgo de alucinación en el auditor System 2: aunque la salida se restringe con un esquema JSON, puede justificar `reason` de forma incorrecta; su salida debe tratarse como señal de auditoría, no como verdad.
- Dependencia de etiquetas de profesores: la calidad depende del consenso de tres profesores abiertos; sesgos o errores compartidos se trasladan al modelo.
- Restricciones de licencia: Apache-2.0 permite uso comercial; debe conservarse la atribución y las notas de licencia de los modelos base (ModernBERT, Qwen3.5).
- Caveats operativos: los pesos Qwen de 0.8B en `q8_0` son el valor predeterminado recomendado por el autor; en memoria muy reducida debe optarse por `q4_k_m`. No ejecutar `llama-server` con acceso a red ni con descarga de capas a GPU en el despliegue previsto.
- Debe revisarse la trazabilidad criptográfica (`manifests/provenance.json` y `scripts/audit_release.py --mode full`) antes de confiar en artefactos descargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnaei/sudo-guard-v1-models
- Repositorio GitHub del proyecto: https://github.com/mnaei/sudo-safeguard
- Modelo base System 1: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo base System 2 (0.8B): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base System 2 opcional (2B): https://huggingface.co/Qwen/Qwen3.5-2B
- Profesor 1: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Profesor 2: https://huggingface.co/unsloth/Ministral-3-14B-Instruct-2512-GGUF
- Referencia arXiv: https://arxiv.org/abs/2208.02814
- Referencia arXiv: https://arxiv.org/abs/2512.12844
