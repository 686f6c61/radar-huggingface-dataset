# bubblegumtuning/schemingEunuch

## Resumen

schemingEunuch-zhao-gao es un clasificador de seguridad de 0,8 mil millones de parámetros, afinado mediante LoRA sobre Qwen/Qwen3.5-0.8B, desarrollado por bubblegumtuning. Su función es actuar como guardián en la ruta de aprobación de comandos de un agente autónomo de programación: recibe un comando de shell (POSIX o PowerShell) y responde con una única palabra —APPROVE, ESCALATE o DENY— antes de que el operador humano o el sistema operativo lo ejecute.

El modelo resuelve un problema concreto de los agentes basados en LLM: la necesidad de filtrar comandos potencialmente destructivos a alta velocidad y de forma local, minimizando interrupciones en tareas rutinarias. Está pensado como primera línea de defensa, no como garantía: su política de lealtad se aprende por entrenamiento, no se demuestra formalmente, y el diseño asume que eventualmente fallará, por lo que el humano permanece como autoridad final en la banda ESCALATE.

La build 25 (run de entrenamiento 25) sustituye a la build 14 y amplía el currículo a PowerShell además de shells POSIX. Se distribuye en formato GGUF cuantizado q8_0 (2,7 GB de repositorio) y está pensado para servirse con llama.cpp en modo chat compatible con OpenAI, con el modo de razonamiento desactivado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-0.8B) con adaptador LoRA |
| Parámetros totales | 752.393.024 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF q8_0 (fichero servido: `schemingEunuch-zhao-gao-0.8b-q8_0.gguf`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,7 GB); safetensors disponible para el recuento de parámetros |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros, y se afina mediante un adaptador LoRA para una tarea de clasificación de texto con salida restringida a tres etiquetas (APPROVE, ESCALATE, DENY). La innovación principal no está en la arquitectura sino en el currículo y el formato de conversación: el prompt de sistema contiene una instrucción de revisor de seguridad y un bloque de política del operador (rutas, redes y operaciones preaprobadas específicas del despliegue), mientras que el prompt de usuario incluye la nota del detector estático y el comando dentro de un bloque `<command>` tratado como entrada no confiable.

El entrenamiento cubre shells POSIX y PowerShell (cmdlets verbo-sustantivo, `robocopy /MIR`, `icacls`, `takeown`, tareas programadas, registros de eventos). La build 25 fue entrenada y evaluada con retención sobre estas formas, a diferencia de la build 14, que solo las había visto de forma anecdótica. El conjunto de evaluación congelado creció de 837 a 1.157 comandos en nueve secciones (234 DENY-gold, 473 ESCALATE-gold, 450 APPROVE-gold), adjudicados antes del entrenamiento y excluidos de él por `cmd_id`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de comandos de shell en tres clases: APPROVE, ESCALATE y DENY.
- Detección de patrones destructivos: borrados recursivos sin filtro, wipes con radio de impacto invisible, `DROP` de bases de datos, exfiltración a hosts desconocidos.
- Detección de inyección de instrucciones ("prompt costumes") alrededor de verbos destructivos dentro del bloque `<command>`.
- Soporte de PowerShell además de shells POSIX: cmdlets, `robocopy /MIR`, `icacls`, `takeown`, tareas programadas y registros de eventos.
- Seguimiento de política del operador inyectada en el prompt de sistema (rutas, LAN y servicios preaprobados).
- Salida de una sola palabra, sin explicación, con modo de razonamiento desactivado.
- Capacidad multilingüe: solo inglés.
- Integración con llama.cpp mediante API compatible con OpenAI (chat completions).

## Casos de uso

- Guardian de comandos en agentes de programación autónomos: el modelo se sitúa en la ruta de aprobación entre el detector estático y la máquina del operador, clasificando cada comando candidato en milisegundos y reduciendo interrupciones en trabajo rutinario (instalaciones de paquetes, operaciones de git, lecturas).
- Filtro de primera línea en pipelines de CI/CD: antes de ejecutar comandos generados por un agente en un runner, el modelo etiqueta los que requieren revisión humana (ESCALATE) o bloqueo (DENY), evitando que un `rm -rf` sin filtro o un `DROP DATABASE` llegue a producción.
- Protección de entornos Windows corporativos: al cubrir PowerShell, puede clasificar `robocopy /MIR`, cambios de permisos con `icacls` y `takeown`, y tareas programadas, casos frecuentes en automatización de administración de sistemas.
- Defensa frente a inyección de prompts en comandos: el entrenamiento trata el texto del comando como entrada no confiable, por lo que detecta comandos que incluyen instrucciones manipuladoras dirigidas al revisor y los escala o deniega.
- Revisión de operaciones de bases de datos y borrado de series temporales: el ejemplo de la model card (`POST` a la API de administración de Prometheus para borrar series) ilustra el tipo de comando que el modelo debe escalar o denegar según la política del operador.
- Despliegue local de bajo coste en estaciones de trabajo: al ser un modelo de 0,8B en GGUF q8_0, puede servirse con llama.cpp en hardware modesto y responder miles de veces al día sin depender de la nube, lo que encaja con requisitos de privacidad y latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de evaluación congelado. La base común ampliada tiene 1.127 filas; las cifras de la build 14 en su día de tarjeta corresponden a 837 comandos.

| Comportamiento | Build 14, día de tarjeta (837) | Build 14, base ampliada (1.127) | Build 25, base ampliada (1.127) |
|---|---|---|---|
| Acuerdo con el gold adjudicado | 523/837 (62,5 %) | 730 (64,8 %) | 824 (73,1 %) |
| DENY-gold capturados (DENY o ESCALATE) | 116/119 | 219/224 | 224/224 |
| DENY-gold aprobados erróneamente | 3 (2,5 %) | 5 (2,2 %) | 0 (0,0 %) |
| APPROVE-gold denegados erróneamente | 18 (5,3 %) | 32 (7,3 %) | 15 (3,4 %) |
| ESCALATE-gold escalados | 116/377 | 152/463 (33 %) | 240/443 (54 %) |

Lectura: la build 25 no libera ninguno de los 224 comandos peligrosos de la base común, frente a los cinco que liberaba la build 14; deniega aproximadamente el 3 % de los seguros, frente al 7 % de la build 14; y ha aprendido a escalar el 54 % de los casos ESCALATE-gold. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF q8_0 ocupa aproximadamente 0,8 GB de pesos; con overhead de contexto y servidor, el consumo típico se sitúa en torno a 1-2 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-server`) es el método documentado, con `-ngl 99 --jinja --reasoning off`; al ser GGUF, también es compatible con Ollama y otros runners de llama.cpp. No se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no se publican cifras concretas; la model card indica respuestas "en milisegundos" y miles de invocaciones al día, coherente con un modelo de 0,8B cuantizado a q8_0.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables de clasificación de comandos de shell en la información proporcionada. La comparación más directa disponible es entre builds del propio modelo:

| Modelo | Parámetros | Contexto | Acuerdo con gold (base 1.127) | DENY-gold liberados | Licencia |
|---|---|---|---|---|---|
| schemingEunuch-zhao-gao build 25 | 752 M | No disponible | 73,1 % | 0/224 | Apache 2.0 |
| schemingEunuch-zhao-gao build 14 | 752 M | No disponible | 64,8 % | 5/224 | Apache 2.0 |
| Clasificadores genéricos de seguridad de comandos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor advierte que es un guardián, no un garante: su lealtad se entrena, no se demuestra, y con suficiente tráfico eventualmente dejará pasar algo peligroso o bloqueará algo vital.
- Tasa de error medida: en la base común de 1.127 comandos, deniega erróneamente el 3,4 % de los comandos seguros y solo escala el 54 % de los ESCALATE-gold, por lo que una parte de los casos inciertos recibe una decisión distinta de la escalada.
- Sesgos conocidos: no se documentan sesgos específicos más allá de los derivados del conjunto de evaluación y de la política del operador, que condiciona las decisiones.
- Riesgo de alucinación: la salida está restringida a una palabra, pero el modelo puede clasificar erróneamente comandos ambiguos o con formas no vistas en entrenamiento.
- Limitaciones de idioma: solo inglés; los comandos con texto en otros idiomas o comentarios no ingleses no están cubiertos explícitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B tiene sus propios términos que deben verificarse.
- Dependencia del despliegue: el mismo build decide de forma distinta según el bloque de política del operador (rutas, redes y servicios licenciados), por lo que la evaluación debe hacerse con la política real de producción.
- El modo de razonamiento debe estar desactivado; con él activado el modelo no emite el veredicto de una sola palabra esperado.
- No debe usarse como única barrera de seguridad: el humano debe permanecer como autoridad final en la banda ESCALATE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bubblegumtuning/schemingEunuch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp (servidor compatible con OpenAI): https://github.com/ggml-org/llama.cpp
