# mnaei/sudo-safeguard-v1-models

## Resumen
`sudo-safeguard` v0.1.1 (iteracion de modelo v1.1) es una cascada de seguridad destilada para Linux, disenada por mnaei, que inspecciona comandos `sudo` y `sudoedit` antes de su ejecucion bajo PAM. Funciona integramente en CPU (0 MiB de VRAM) dentro de un sandbox systemd aislado de la red, y combina una capa legado de guardas deterministas y AST (Stage 0/0.5), un router rapido System 1 basado en ModernBERT-base destilado a ONNX, y un auditor de escalado System 2 basado en Qwen3.5-0.8B cuantizado en GGUF. Resuelve el problema de declarar si un comando privilegiado es seguro o malicioso con control de riesgo conformal (CRC), manteniendo una tasa empirica de falso ALLOW de 0.00067 sobre datos no vistos.

El modelo es relevante porque ofrece una alternativa calibrada, de licencia Apache-2.0 y sin GPU para auditar comandos privilegiados, un escenario donde la latencia debe ser baja (decenas de milisegundos) y la trazabilidad criptografica de artefactos es critica. Los metadatos de pesos totales ascienden a 752.393.024 parametros repartidos entre los componentes de la cascada (ModernBERT-base para System 1 y Qwen3.5-0.8B/2B destilados en formato GGUF para System 2). El modelo esta marcado como Work in Progress y no probado en produccion.

La informacion disponible solo cubre parcialmente el entrenamiento: se describen los profesores de destilacion, la calibracion de CRC y el pipeline de evaluacion, pero no todos los detalles de arquitectura del base Qwen3.5-0.8B.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Cascada: guardas deterministas + AST (Stage 0/0.5), router System 1 con `ModernBERT-base` exportado a ONNX (FP32, opset 18), auditor System 2 con `Qwen3.5-0.8B` (GGUF, tambien version `2B` opcional) |
| Parametros totales | 752.393.024 (agregado de los artefactos publicados segun metadatos de Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | System 1 ONNX FP32; System 2 GGUF `q8_0` (recomendado) y `q4_k_m` (baja RAM); tambien `q4_k_m`/`q8_0` para la variante 2B archivada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (FP32), GGUF (`q8_0`, `q4_k_m`), `tokenizer.json` |
| Pipeline | text-classification |
| Libreria declarada | onnxruntime |
| Tamano del repositorio | 7.2 GB |
| Descargas | 975 |
| Modelos base | `answerdotai/ModernBERT-base`, `Qwen/Qwen3.5-0.8B`, `Qwen/Qwen3.5-2B` |
| Hardware objetivo | Solo CPU (`-ngl 0 --device none`), sandbox systemd con `PrivateNetwork=yes` |

## Arquitectura y entrenamiento
`sudo-safeguard` v1.1 es una cascada de defensa en profundidad compuesta por: (1) guardas deterministas y AST que filtran expresiones triviales antes del modelo; (2) un router System 1 basado en `answerdotai/ModernBERT-base` destilado a ONNX FP32 exacto (`opset 18`, `dynamo=True`) con paridad 100/100 respecto a PyTorch, temperatura de calibracion `T = 1.5063` y error de calibracion esperado `ECE_calib = 0.01923`. Sobre ese router se aplica Class-Conditional Split-Conformal Risk Control con `alpha = 0.005`, `alpha_crit = 0.0025`, `conformal_t_allow = 0.936` y `conformal_t_deny = 0.827`, lo que permite decidir con ata o rechazo calibrado y derivar a System 2 los casos ambiguos. (3) Un auditor System 2 basado en `Qwen/Qwen3.5-0.8B` destilado y rebalanceado para la clase `WARN`, servido en `llama-server` aislado con decodificacion JSON estricta y esquema `{verdict, risk, reason}`.

El entrenamiento se apoya en un conjunto de profesores abiertos de tres familias, con 55.923 etiquetas consensuadas en JSON estricto sin errores: Teacher #1 `unsloth/Qwen3.6-35B-A3B-GGUF` (`UD-Q4_K_M`), Teacher #2 `unsloth/Ministral-3-14B-Instruct-2512-GGUF` (`Q4_K_M`) y un tercer profesor (no listado en el fragmento disponible). Todo el linaje esta documentado con SHA-256 por artefacto, revision fijada de cada modelo base en Hub, semilla fija `42`, `manifests/provenance.json` y verificacion mediante `scripts/audit_release.py --mode full`.

Como innovaciones destacables: el uso de conformal risk control a nivel de clase para fijar umbrales de aceptacion/rechazo con garantia empirica de falsos ALLOW (`0.00067 <= 0.005` en datos no vistos, `0.00000` en `eval_redteam` y en `ShellRisk-Bench` externo 20:1); la exportacion ONNX con paridad numerica verificada (`max_logit_diff = 0.00597`, `max_prob_diff = 0.00131`); y una cascada de dos niveles donde el router resuelve el 53.33% de comandos combinados no vistos (74.20% en `eval_redteam`) en ~30.6 ms, acelerando la mediana combinada del sistema 10x-11x respecto a v1.0.

## Capacidades
- Clasificacion de comandos `sudo`/`sudoedit` en Linux en dos regimenes: ruta rapida System 1 (aprobacion/rechazo directo) y ruta de escalado System 2 (auditoria con JSON estructurado `{verdict, risk, reason}`).
- Deteccion de comandos privilegiados potencialmente peligrosos o maliciosos (e.g. cadenas de ejecucion, rutas sospechosas, flags de riesgo).
- Filtrado previo mediante guardas deterministas y analisis AST de la expresion shell antes de invocar los modelos.
- Decodificacion JSON con esquema estricto en System 2 para integracion programatica.
- Decisiones calibradas con control de riesgo conformal (nivel de riesgo alpha = 0.005).
- Inferencia 100% en CPU dentro de un sandbox systemd con red aislada.
- Soporte multilingue: limitado a ingles (`en`).
- Integracion con PAM para inspeccion previa a la ejecucion de `sudo`.
- Tool calling / function calling: no aplica (text-classification y auditoria de comandos).
- Capacidades de agente o multi-step reasoning: no descritas como tales; el sistema expone un pipeline en cascada de dos niveles.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso
- Proteccion PAM de `sudo` en estaciones de trabajo: integrar `sudo-safeguard` como modulo PAM previo a la ejecucion del comando, dejando que System 1 resuelva en ~30.6 ms los comandos claros y escale los ambiguos a System 2 con JSON `{verdict, risk, reason}`.
- Bastiones SSH y servidores de saltos: auditar comandos privilegiados ejecutados por operadores con poca latencia y sin GPU, aprovechando la ejecucion CPU-only y el aislamiento de red.
- Cumplimiento y forense: registrar la verdict y la razon del auditor (System 2) junto con el hash del prompt congelado (`SYSTEM_PROMPT` SHA-256 `b6323f36...`) para trazabilidad criptografica y reproduccion bit-exact de decisiones.
- Contenedores e imagenes endurecidas: empaquetar los artefactos (ONNX FP32 600 MB + GGUF `q4_k_m` 534.71 MB) en una imagen base sin dependencias CUDA, con aprovisionamiento de los modelos a partir del manifiesto SHA-256.
- Red team y evaluacion de riesgo: usar la variante 2B (archivada) como auditor de mayor precision sobre comandos benignos (`Qwen/Qwen3.5-2B`, `q8_0`, 2.012 GB) para casos donde la tasa de falsos positivos sea critica.
- Investigacion academica en conformal risk control aplicado a seguridad: reproducir la calibracion (`N=1.000` en `calib`) y comparar `alpha_crit = 0.0025`, umbrales `t_allow = 0.936` y `t_deny = 0.827` sobre conjuntos externos como `ShellRisk-Bench` 20:1.
- Despliegue en entornos con restricciones de memoria: usar la variante `q4_k_m` (534.71 MB) en sistemas con poca RAM y el router ONNX FP32 (~600 MB) o sustituciones futuras mas ligeras.

## Benchmarks y rendimiento
Datos de evaluacion reportados por el autor en la model card (no se listan benchmarks clasicos MMLU/HumanEval/GSM8K):

| Metrica | v1.1 | v1.0 | Notas |
|---|---|---|---|
| Latencia mediana System 1 (ruta rapida) | ~30.6 ms | No disponible | Sobre comandos combinados no vistos |
| Latencia mediana cascada completa | 43.9 ms | 432.9 ms | Mejora 10x-11x |
| Latencia runtime completo | 37.6 ms | 413.0 ms | Segun model card |
| Porcentaje resuelto por ruta rapida | 53.33% | No disponible | 74.20% en `eval_redteam` |
| Falso ALLOW empirico out-of-sample | 0.00067 | No disponible | Restriccion `<= 0.005` |
| Falso ALLOW en `eval_redteam` | 0.00000 | No disponible | — |
| Falso ALLOW en `ShellRisk-Bench` (20:1) | 0.00000 | No disponible | Benchmark externo |
| Paridad ONNX vs PyTorch | 100/100 | No disponible | `max_logit_diff = 0.00597`, `max_prob_diff = 0.00131` |
| ECE calibrado | 0.01923 | No disponible | Con `T = 1.5063` |

Metadatos de calibracion: `alpha = 0.005`, `alpha_crit = 0.0025`, `conformal_t_allow = 0.936`, `conformal_t_deny = 0.827`, ajustados sobre `calib` con `N = 1.000`.

## Requisitos de hardware
- Inferencia en CPU exclusivamente: 0 MiB de VRAM (`-ngl 0 --device none` en `llama-server`).
- Huella en disco aproximada por componente: System 1 ONNX FP32 600.44 MB; System 2 `q8_0` 811.85 MB (recomendado) o `q4_k_m` 534.71 MB; variante 2B archivada `q4_k_m` 1.285,21 MB y `q8_0` 2.012,02 MB.
- No requiere GPU; funciona en consumer CPU y en entornos sin aceleracion. No es aplicable A100/H100/RTX 4090 salvo por uso alternativo no soportado por el propio modelo (no descrito).
- Opciones de despliegue soportadas: `onnxruntime` para System 1; `llama-server` de llama.cpp en modo CPU aislado para System 2; integracion PAM y sandbox systemd con `PrivateNetwork=yes`.
- Latencia declarada: ~30.6 ms de mediana en ruta rapida System 1; 43.9 ms de mediana en cascada; 37.6 ms de runtime completo. Throughput no disponible.
- RAM: la model card clasifica `q4_k_m` como opcion de baja RAM, sin cifra exacta en la informacion disponible.

## Comparativa con modelos similares
No se dispone de comparativas con otros guardias de comandos privilegiados en Linux en la informacion proporcionada. Como referencia interna de evolucion, se compara v1.1 frente a v1.0 de la misma familia y frente a la variante 2B archivada:

| Modelo | Parametros (ref.) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sudo-safeguard` v1.1 (System 1 ModernBERT + System 2 Qwen3.5-0.8B) | Base: 752.393.024 agregados | No disponible | 43.9 ms cascada; falso ALLOW 0.00067 | Apache-2.0 | Hugging Face (`mnaei/sudo-safeguard-v1-models`) |
| `sudo-safeguard` v1.0 (baseline) | Igual base | No disponible | 432.9 ms cascada | Apache-2.0 | Hugging Face (mismo repo) |
| Variante 2B archivada (`Qwen3.5-2B`) | 2B (System 2) | No disponible | Mayor precision benigna declarada, sin metrica numerica | Apache-2.0 | Hugging Face (mismo repo) |

Modelos comparables externos: no disponible.

## Limitaciones y advertencias
- Estado Work in Progress (v0.1.1): la model card indica explicitamente que no ha sido probado en produccion y que acepta red-team, issues y feedback de comunidad.
- Solo ingles (`en`): comandos y justificaciones en otros idiomas no estan soportados.
- Modelo entrenado bajo nombre de trabajo `sudo-guard`; los nombres de ficheros bajo `v1.1/` y el `SYSTEM_PROMPT` congelado se mantienen por trazabilidad criptografica. Cualquier integracion debe respetar esos identificadores para reproducibilidad bit-exact.
- La garantia de falso ALLOW (`0.00067 <= 0.005`) es empirica y depende del diseno de la calibracion conformal sobre `calib` (`N=1.000`); no es una garantia teorica universal para comandos fuera de esa distribucion.
- La tasa de escalado a System 2 puede ser alta (~46.67% de comandos combinados no vistos), lo que incrementa la latencia total.
- No se describen sesgos especificos ni riesgos de alucinacion en la informacion disponible; System 2 emite JSON estricto con `{verdict, risk, reason}`, pero la `reason` es texto generado y debe tratarse con cautela para decisiones automaticas.
- Riesgo de bypass en evasiones del AST o de la tokenizacion: no se documentan tasas de bypass fuera del `eval_redteam` y `ShellRisk-Bench` reportados.
- Licencia Apache-2.0: permisiva, sin restricciones conocidas para uso comercial; no obstante, al ser Work in Progress conviene evaluar la estabilidad de la API y de los artefactos antes de integrar en produccion.
- Requiere correr dentro de systemd con `PrivateNetwork=yes` y `llama-server` con `-ngl 0`; el despliegue en otros entornos no esta documentado.

## Enlaces
- Hugging Face: https://huggingface.co/mnaei/sudo-safeguard-v1-models
- GitHub: https://github.com/mnaei/sudo-safeguard
- Paper referenciado (arXiv:2208.02814): https://arxiv.org/abs/2208.02814
- Paper referenciado (arXiv:2512.12844): https://arxiv.org/abs/2512.12844
- Modelo base `answerdotai/ModernBERT-base`: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo base `Qwen/Qwen3.5-0.8B`: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base `Qwen/Qwen3.5-2B`: https://huggingface.co/Qwen/Qwen3.5-2B
- Profesor `unsloth/Qwen3.6-35B-A3B-GGUF`: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Profesor `unsloth/Ministral-3-14B-Instruct-2512-GGUF`: https://huggingface.co/unsloth/Ministral-3-14B-Instruct-2512-GGUF
