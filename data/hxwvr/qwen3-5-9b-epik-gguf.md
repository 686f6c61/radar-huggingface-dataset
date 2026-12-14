# Hxwvr/Qwen3.5-9B-Epik-GGUF

## Resumen

Qwen3.5-9B-Epik es un adaptador LoRA publicado por el usuario Hxwvr sobre el modelo base Qwen/Qwen3.5-9B de Alibaba, orientado a ciberseguridad defensiva, ingenieria de sistemas y generacion de codigo con anclaje factual ("grounded coding"). El autor lo distribuye en dos formatos: pesos LoRA en safetensors (carpeta `lora_safetensors/`) y un unico fichero GGUF cuantizado en Q8_0 de aproximadamente 13 MB, pensado para cargarse con `--lora` sobre el modelo base en formato GGUF Q4_K_M con soporte de Multi-Token Prediction (MTP).

El objetivo declarado del autor es que el modelo quepa comodamente en GPU de 8 GB de VRAM (AMD RX 6600, RTX 3060/4060) manteniendo 32K de contexto y decodificacion especulativa MTP activa, evitando fusionar el LoRA en el modelo base para no degradar la precision de los deltas ni perder la aceleracion por MTP. El adaptador se entreno con Unsloth (`gguf_packed=True`) sobre una Radeon RX 9060 XT con ROCm 7.2, con r=8 y lora_alpha=16, y se destilo a partir de un corpus verificado del modelo mayor Hxwvr/Qwen4-35B-A3B-Epik-LoRA.

La relevancia actual del modelo es acotada: se trata de un ajuste comunitario de muy bajo rango (9 millones de parametros entrenables, un 0,1479% del total del modelo base), con cero descargas y cero likes en el momento de la consulta, y con una model card que mezcla afirmaciones de rendimiento con material promocional. No dispone de resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5; el modelo base usa decodificacion especulativa MTP |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina Qwen3.5-9B pero el recuento no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun la model card, con MTP activado en 8 GB) |
| Tipos de cuantizacion | LoRA en Q8_0 (GGUF, ~13 MB) y safetensors; el base se usa en Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (LoRA Q8_0) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (r=8, lora_alpha=16, bf16) aplicado sobre el modelo Qwen3.5-9B. Segun la model card, se entreno con Unsloth usando `gguf_packed=True` directamente sobre el fichero `Qwen3.5-9B-Q4_K_M.gguf`, con 24 pasos, learning rate 8e-5 y una loss media final de 2,5765, alcanzando un pico de 11.245 MiB de VRAM en una RX 9060 XT. Los parametros entrenables ascienden a 9.056.256 (0,1479% del total).

El corpus de entrenamiento procede de una destilacion de "Stage 2" desde el modelo Hxwvr/Qwen4-35B-A3B-Epik-LoRA, descrito como un conjunto de 87 filas compiladas y verificadas contra esquema. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset. La innovacion tecnica principal que reivindica el autor no esta en el entrenamiento sino en el despliegue: mantener el LoRA separado del GGUF base preserva la precision exacta de los deltas (frente al re-redondeo a 4 bits de una fusion) y conserva la decodificacion especulativa MTP nativa, con tasas de aceptacion de borrador del 74,1-75,4%.

## Capacidades

- Generacion de texto y codigo ejecutable, con enfasis en codigo que compila y JSON valido.
- Ciberseguridad defensiva: el autor reporta mejoras en tareas de auditoria (por ejemplo, analisis de puertos y ejecucion via auditd) y un estilo "zero-preaching" (sin sermon).
- Tool calling y function calling: la model card menciona "tool guards" y pruebas de esquemas JSON dentro de su suite de 16 tareas.
- Razonamiento multi-paso orientado a agentes de codigo, mediante la integracion con la CLI oficial Qwen Code (v0.30.0) preconfigurada.
- Anclaje factual ("grounding") y prosa sin relleno, segun la evaluacion propia del autor.
- Capacidades multilingues: no disponibles (heredadas del modelo base, sin datos concretos).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de configuracion de red en local: el adaptador se usaria para revisar reglas de cortafuegos y puertos (el autor cita el caso `C1_ss_dport`) en una estacion de trabajo con GPU de 8 GB, sin enviar datos a la nube.
- Analisis de trazas de auditoria del sistema: interpretacion de eventos `execve` de auditd para detectar ejecuciones sospechosas, aprovechando el ajuste especifico sobre este tipo de tareas.
- Asistente de codigo en terminal: integrado en la CLI Qwen Code con `llama-server` local, para autocompletar, refactorizar y generar parches en un repositorio, con 32K de contexto para ficheros completos.
- Generacion de JSON y llamadas a herramientas en pipelines: gracias a las pruebas de "tool guards" y esquemas, encaja en flujos que exigen salida estructurada validable.
- Despliegue en hardware de consumo: al ocupar unos 6,8 GB de VRAM en Q4_K_M con el LoRA Q8_0, permite inferencia interactiva (57-92 tok/s segun GPU) en equipos con RTX 3060/4060 o RX 6600 sin GPU dedicada de datacenter.
- Entornos ROCm/AMD: es una de las pocas recetas documentadas de LoRA + llama.cpp + MTP sobre RDNA 2/RDNA 4, util para equipos que trabajan exclusivamente con GPUs AMD.
- Prototipado de agentes de ciberseguridad: como base para construir asistentes de triaje de alertas en local, con la advertencia de que requiere validacion humana y no sustituye herramientas de deteccion.

## Benchmarks y rendimiento

Los unicos datos disponibles son la suite interna de 16 tareas del autor, no benchmarks estandar. Se reproducen tal cual:

| Metrica | Base Q4_K_M | Epik + LoRA Q8_0 | Entorno |
|---|---|---|---|
| Suite 16 tareas (global) | 14/16 PASS | 15/16 PASS | RX 6600 (8 GB) |
| Pilar 1: codigo, JSON y tool guards | 7/7 | 7/7 | RX 6600 |
| Pilar 2: ciberdefensa | 4/6 | 5/6 | RX 6600 |
| Pilar 4: grounding | 3/3 | 3/3 | RX 6600 |
| Velocidad media de generacion | 60,9 tok/s | 57,3 tok/s | RX 6600 |
| Aceptacion especulativa MTP | 74,1% | 75,4% | RX 6600 |
| VRAM pico | 6.771 MiB | 6.784 MiB | RX 6600 |
| Suite 16 tareas (global) | no medido | 15/16 PASS | RX 9060 XT (16 GB) |
| Velocidad generacion / prefill | no medido | 92,0 tok/s / 774,5 tok/s (hasta 108,9 tok/s) | RX 9060 XT |
| VRAM pico | no medido | 6.186 MiB | RX 9060 XT |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,8 GB en el escenario medido (base Q4_K_M + LoRA Q8_0 + contexto de 32K con MTP), con unos 1,4 GB de margen en GPU de 8 GB.
- GPU recomendadas: AMD RX 6600 (8 GB, RDNA 2), AMD RX 9060 XT (16 GB, RDNA 4), NVIDIA RTX 3060/4060 (8 GB, segun el autor). Para mayor contexto o cuantizaciones superiores conviene 16 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con la configuracion descrita.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--lora`; el autor proporciona scripts (`epik-launch-server.sh`, `install-epik-cli.sh`) y la CLI Qwen Code v0.30.0. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 57,3 tok/s en RX 6600 y 92,0 tok/s (hasta 108,9) en RX 9060 XT; prefill de 774,5 tok/s en RX 9060 XT. Sin MTP fusionado, el autor reporta unos 55,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Epik (este) | LoRA de 9,06 M sobre base 9B | 32K | Suite interna 15/16; sin benchmarks estandar | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B (no verificado) | 32K segun este autor | 14/16 en la misma suite interna | Apache-2.0 | Hugging Face |
| Hxwvr/Qwen4-35B-A3B-Epik-LoRA | MoE 35B (segun nombre) | No disponible | Fuente de destilacion; sin datos publicos | No disponible | Hugging Face |

No se dispone de datos para comparar con alternativas de la misma categoria fuera del ecosistema del autor.

## Limitaciones y advertencias

- Ajuste de muy bajo rango (9 millones de parametros entrenables, 24 pasos): el impacto real sobre el modelo base es limitado y no esta validado de forma independiente.
- Los benchmarks presentados son una suite interna de 16 tareas disenada por el propio autor, sin protocolo publico ni comparacion con estandares como MMLU o HumanEval.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de replicacion de resultados.
- Riesgo de alucinacion: inherente al modelo base; el ajuste no incluye mecanismos de verificacion propios.
- Idiomas soportados no documentados; el rendimiento fuera de ingles (y probablemente chino, por el base) es desconocido.
- La model card contiene elementos promocionales (enlace a Ko-fi, arte ASCII, afirmaciones de "zero-slop") que deben tratarse con cautela.
- Dependencia de una configuracion concreta (llama.cpp + `--lora` + base Q4_K_M con MTP): fusionar el LoRA o usar otro runtime puede degradar la precision de los deltas o perder la aceleracion MTP.
- Licencia Apache-2.0 declarada, compatible con uso comercial, pero hereda las condiciones del modelo base Qwen3.5-9B, que conviene revisar por separado.
- Uso en ciberseguridad: cualquier salida debe validarse por un analista; no debe emplearse como unica fuente en decisiones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hxwvr/Qwen3.5-9B-Epik-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Base GGUF con MTP: https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF
- Modelo fuente de la destilacion: https://huggingface.co/Hxwvr/Qwen4-35B-A3B-Epik-LoRA
- CLI Qwen Code: https://github.com/QwenLM/qwen-code
- Apoyo al autor (Ko-fi): https://ko-fi.com/hxztck
