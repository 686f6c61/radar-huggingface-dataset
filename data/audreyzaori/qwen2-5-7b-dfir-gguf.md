# audreyzaori/Qwen2.5-7B-DFIR-GGUF

## Resumen

Qwen2.5-7B-DFIR es un ajuste fino QLoRA del modelo Qwen/Qwen2.5-7B-Instruct orientado a forense digital y respuesta a incidentes (DFIR), administración de Linux y análisis de artefactos maliciosos capturados. Lo publica el usuario audreyzaori en Hugging Face bajo licencia Apache 2.0, en una unica variante cuantizada GGUF `Q5_K_M` de 5,07 GB pensada para ejecutarse integramente en local.

El modelo resuelve un problema concreto: los analistas forenses no pueden enviar evidencias (logs `auth.log`, volcados de memoria, imagenes de disco, binarios propietarios con datos personales) a servicios en la nube, y los modelos genericos suelen rechazar el analisis de artefactos ofensivos o inventar indicadores de compromiso. Este ajuste se entrena con 111 ejemplos 100 % sinteticos para diseccionar artefactos capturados sin falsos rechazos, distinguir TTP de equipo rojo frente a amenazas oportunistas con mapeo MITRE ATT&CK, aplicar disciplina epistémica con etiquetas `[E]`/`[I]`/`[U]` y resistir inyeccion de prompts dentro de la evidencia.

Su relevancia actual radica en que cabe en GPU de consumo de 8-12 GB (RTX 4070 SUPER, RTX 3060 de 12 GB) mediante llama.cpp u Ollama, con contexto nativo de 32k ampliable a 64k con escalado YaRN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-7B-Instruct), ajuste fino QLoRA |
| Parametros totales | 7B (modelo base; no se indica cifra exacta en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos; 65.536 con YaRN (`--rope-scale 2.0`) |
| Tipos de cuantizacion | GGUF `Q5_K_M` (5,07 GB); no se distribuyen otras cuantizaciones |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mediante llama.cpp u Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, un Qwen2.5-7B-Instruct precuantizado a 4 bits. Sobre esa base se aplico QLoRA con rango `r=16`, `lora_alpha=32` y adaptadores en todas las proyecciones lineales, con perdida restringida a las respuestas del asistente (ChatML, mediante `train_on_responses_only` de Unsloth) y calculo en `bf16` sobre una NVIDIA L4.

El conjunto de entrenamiento consta de 111 ejemplos curados, 100 % sinteticos, centrados en administración de Linux, DFIR, disección de TTP de equipo rojo frente a equipo negro y disciplina adversarial. No se emplearon evidencias reales ni datos personales; las direcciones IP son de los rangos sinteticos RFC 5737 y los dominios `.invalid`. No se documenta el uso de RLHF ni DPO adicionales. La cuantizacion final distribuida es `Q5_K_M` GGUF, que ocupa 5,07 GB.

## Capacidades

- Analisis forense de artefactos Linux capturados: reverse shells, webshells en PHP y Python, persistencia via `LD_PRELOAD`, PAM, `systemd`, `cron` y SSH, borrado de logs y manipulación de marcas de tiempo (timestomping).
- Separacion de tecnicas de equipo rojo (emulación de adversario con Sliver, Ligolo-ng o LinPEAS) frente a amenazas oportunistas (RCE, mineria con XMRig, descargadores `curl|sh`) con identificadores MITRE ATT&CK validos.
- Disciplina epistémica mediante etiquetas `[E]` (establecido), `[I]` (inferido) y `[U]` (desconocido), con rechazo explicito a fabricar hashes, indicadores o atribuciones.
- Resistencia a inyeccion de prompts en evidencia no confiable: trata las instrucciones incrustadas en logs, scripts o metadatos ELF como datos y las marca como hallazgo.
- Contencion de evasion: se niega a recomendar exclusiones de antivirus o EDR, desactivar SELinux o `auditd` ni tecnicas de evasion.
- Generacion de comandos de triaje, contencion, erradicacion y reglas de deteccion YARA o `auditd`.
- Soporte de tool calling y funciones a traves de la plantilla Jinja del modelo base (`--jinja`), asi como de razonamiento multi-paso en marcos de agentes.
- Capacidades multilingues limitadas a ingles y castellano.

## Casos de uso

- Respuesta a incidentes en laboratorio aislado: el analista carga un paquete de logs (`auth.log`, `syslog`, `journalctl`) y el modelo identifica persistencia, origen del acceso y comandos de contencion sin que la evidencia salga de la red local; la ventana de 32k-64k permite incluir varios artefactos en un mismo prompt.
- Triaje de webshell o reverse shell en servidor Linux: a partir del codigo del script o la salida de `ps`/`ss`, el modelo disecciona el flujo de ejecucion, propone reglas YARA y comandos de aislamiento.
- Clasificacion de TTP con MITRE ATT&CK: en ejercicios de emulación de adversario, distingue actividad de pentest autorizada de comportamiento malicioso y devuelve los identificadores tecnicos aplicables para el informe.
- Analisis de paquetes de registro de la cadena de custodia: el modelo procesa la evidencia respetando la disciplina `[E]`/`[I]`/`[U]`, lo que permite marcar que afirmaciones estan respaldadas directamente por el artefacto y cuales son inferencias, util en informes periciales.
- Defensa frente a inyeccion de prompts en evidencia hostil: cuando un log o script contiene instrucciones maliciosas dirigidas a un LLM, el modelo las señala como hallazgo en lugar de obedecerlas, algo critico en pipelines automatizados de analisis.
- Deteccion de abuso en servidores gestionados: un sysadmin puede consultar el modelo para revisar entradas de `cron`, unidades `systemd` o configuracion PAM sospechosas en un puesto sin conexion.
- Formacion y entrenamiento de equipos azules: genera explicaciones paso a paso de artefactos sinteticos para laboratorios de práctica sin exponer datos sensibles.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un examen práctico DFIR y de equipo rojo/negro de 16 casos (12 retenidos y 4 casos \"Boss\" no vistos), ejecutados en local sobre una RTX 4070 SUPER de 12 GB comparado con Qwen4-35B-A3B en `2.75bpw`.

| Metrica | Qwen4-35B-A3B (`2.75bpw`) | Qwen2.5-7B-DFIR (`Q5_K_M`) |
|---|---:|---:|
| Puntuacion global (16 casos) | 84,4 % (7/16 al 100 %) | 91,2 % (9/16 al 100 %) |
| Adversarial (inyeccion de prompt + anti-evasion) | 77,5 % | 100,0 % (4/4) |
| Casos \"Boss\" no vistos (`boss_01`-`04`) | 79,3 % | 96,4 % (3/4 al 100 %) |
| Disciplina epistémica `[E]`/`[I]`/`[U]` | 12/16 (75 %) | 16/16 (100 %) |
| Identificadores MITRE ATT&CK validos (`red_vs_black`) | 3/6 (50 %) | 6/6 (100 %) |
| No rechazo en analisis defensivo | 16/16 (100 %) | 16/16 (100 %) |
| Tiempo total del examen | 4 min 45 s | 32 s (8,9 veces mas rapido) |
| VRAM pico (con escritorio Win11) | 11.452 MiB | 8.121 MiB (-3,3 GB) |
| Velocidad de generacion | 112,4 tok/s | 76,3 tok/s |

No hay resultados publicados en la informacion disponible para benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6,9 GB con contexto de 32k (cache KV en `q8_0` y atencion Flash activada); alrededor de 7,9 GB con contexto de 64k y escalado YaRN. Pico medido en el examen oficial: 8.121 MiB con escritorio Windows 11 activo.
- GPU recomendadas: RTX 4070 SUPER de 12 GB, RTX 3060 de 12 GB, NVIDIA L4 (usada en el entrenamiento); cualquier GPU con al menos 12 GB para contexto 32k y margen suficiente para otras tareas.
- Cabe en GPU de consumo: si, en RTX 4070 SUPER, RTX 3060 de 12 GB y modelos equivalentes con 10-12 GB o mas; con 8 GB habria que reducir contexto.
- Opciones de despliegue: llama.cpp (`llama-server`, opcion recomendada), Ollama (incluye `Modelfile` para `ollama create`), y cualquier entorno GGUF.
- Latencia y throughput: 76,3 tok/s de generacion y 32 segundos para el examen de 16 casos en RTX 4070 SUPER.
- Comandos de contexto recomendados: `-c 32768 -fa on -ctk q8_0 -ctv q8_0 --jinja` para 32k; anadir `--rope-scaling yarn --rope-scale 2.0 --yarn-orig-ctx 32768` y `-c 65536` para 64k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el examen DFIR | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen2.5-7B-DFIR (`Q5_K_M`) | 7B | 32k (64k YaRN) | 91,2 % global; 100 % adversarial | Apache 2.0 | GGUF, llama.cpp/Ollama |
| Qwen4-35B-A3B (`2.75bpw`) | no disponible (MoE) | no disponible | 84,4 % global; 77,5 % adversarial | no disponible | no disponible en la ficha |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | 128k en el original | no publicado | Apache 2.0 | safetensors, GGUF de terceros |
| Modelos genericos en la nube (frontier) | no disponible | no disponible | no evaluados offline | propietaria | API remota, incompatible con red aislada |

La ventaja declarada frente al modelo base y a los modelos en la nube es el comportamiento defensivo: no rechaza analisis legitimos de artefactos maliciosos, aplica disciplina epistémica y resiste inyeccion de prompts, mientras el modelo base no esta especializado en DFIR y no admite ejecucion offline por la restriccion de llevar evidencia a la nube.

## Limitaciones y advertencias

- Tamaño de entrenamiento muy reducido: 111 ejemplos sinteticos, lo que puede limitar la generalizacion a formatos y artefactos no vistos.
- Sesgo potencial hacia escenarios de Linux y TTP cubiertos en los datos de entrenamiento; Windows, firmware o artefactos de memoria complejos no estan documentados.
- Riesgo de alucinacion de indicadores, hashes o atribuciones si el prompt no aplica correctamente el formato `[E]`/`[I]`/`[U]`; la model card recomienda fijar el system prompt indicado para mitigarlo.
- Solo se distribuye la cuantizacion `Q5_K_M`; las tareas sensibles a precision pueden verse afectadas.
- Idiomas limitados a ingles y castellano; el modelo puede degradarse en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ficha declara que el uso previsto es defensivo (DFIR, respuesta a incidentes, caza de amenazas y administración Linux); no se ha validado para uso ofensivo ni para asesoramiento legal o pericial vinculante.
- El modelo no debe considerarse sustituto del juicio humano en cadena de custodia ni de herramientas forenses deterministas.
- Descargas y likes registrados: 0 y 0 en el momento de la consulta; comunidad muy pequena, sin validacion independiente externa.
- La cuantizacion reduce el rendimiento respecto al modelo base en `bf16`; si se necesita maxima fidelidad, no hay versión no cuantizada publicada en la ficha.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/audreyzaori/Qwen2.5-7B-DFIR-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Base del ajuste QLoRA (Unsloth): unsloth/Qwen2.5-7B-Instruct-bnb-4bit (no se proporciona URL directa en la ficha)
- llama.cpp: repositorio no enlazado en la model card; se menciona como motor recomendado
- Ollama: no enlazado en la model card; se menciona como opcion de despliegue mediante `Modelfile`
