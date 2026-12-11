# Izumx/Cipher-9B

## Resumen

Cipher-9B es un ajuste fino (fine-tune) de tipo agéntico y de ciberseguridad desarrollado por Izumx sobre IzumxAI-9B-v6, un modelo Qwen3.5-9B previamente "abliterado" (sin mecanismos de rechazo). El modelo resultante es de solo texto, con 8.953.803.264 parámetros (aproximadamente 9B), y está pensado para tareas de automatización con tool calling, operaciones de seguridad ofensiva autorizada y razonamiento multi-paso en entornos simulados. Se distribuye bajo licencia Apache 2.0 en formatos safetensors y GGUF.

La relevancia de esta versión (v2.7) radica en su pipeline de entrenamiento documentado y reproducible: QLoRA con SFT agéntico, autodestilación (RFT/STaR) verificada programáticamente y una etapa de DPO sobre fallos de continuación, todo con código y harness de evaluación abiertos. Según la model card, mejora de forma notable a su base en tareas de continuación de tool calls y tareas de horizonte largo, manteniendo un tamaño compacto que cabe en una GPU de 16 GB.

El modelo está orientado a inglés y ruso, sin capacidades de visión (la torre visual no se incluye en este checkpoint), y con el modo de razonamiento (thinking) desactivado por defecto en la plantilla de chat distribuida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de referencia en llama.cpp con `-c 32768`) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M distribuidas; base de entrenamiento en 4-bit NF4 (QLoRA) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

Cipher-9B es un transformer decoder-only de la familia Qwen3.5, de aproximadamente 9B parámetros, sin componente de mezcla de expertos. El punto de partida es IzumxAI-9B-v6, que a su vez deriva de Qwen3.5-9B tras un proceso de abliteración (eliminación de rechazos). Para el ajuste fino, el autor desquantizó el GGUF Q5_K_M del modelo base a bf16 en formato Hugging Face, validando la fidelidad de la conversión con una diferencia máxima de log-probabilidad de 0,05 a 0,12.

El entrenamiento se realizó íntegramente con QLoRA (r=32, alpha=64, dropout 0,05, cuantización 4-bit NF4) en tres etapas: primero un SFT agéntico con repetición del conjunto v1 más episodios sintéticos de una y varias llamadas a herramientas (reconocimiento, certificados, cabeceras, SMB/LDAP, logs de autenticación, SQLi, revisión de CI); después una autodestilización tipo RFT/STaR donde se muestrean K trayectorias por tarea verificable, se puntúan con un verificador programático basado en reglas y se usan las ganadoras como filas de SFT; y finalmente un DPO sobre fallos de continuación (182 pares, dos épocas, beta 0,1, lr 5e-6) donde las respuestas codiciosas incorrectas del propio modelo actúan como lado rechazado. Se intentó una etapa GRPO sobre 372 puntos de decisión "difíciles" y 65 de continuación, pero la recompensa se saturó (media 0,95–1,0, `frac_reward_zero_std` 0,6–1,0) y no se incorporó a la versión. Los mensajes con `role: "tool"` se renderizan como turnos de usuario `<tool_response>` porque la plantilla de Qwen3.5 descarta los roles nativos de herramienta.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Tool calling / function calling con emisión de JSON dentro del flujo de contenido mediante etiquetas tool_call; nombres soportados en entrenamiento: `shell`, `read_file`, `http_get`, `write_file`, con alias de argumentos (`cmd`/`command`, `path`/`file`, `url`/`uri`).
- Razonamiento agéntico multi-paso y continuación estricta tras respuestas de herramienta (debe emitir otra llamada en lugar de resumir).
- Tareas de ciberseguridad ofensiva autorizada (reconocimiento, análisis de certificados, cabeceras, SMB/LDAP, logs de autenticación, SQLi) sin rechazos.
- Razonamiento de horizonte largo en entornos simulados con cambios de estado multi-paso.
- Modo thinking desactivado por defecto en la plantilla de chat distribuida; puede reactivarse mediante la etiqueta think.
- Sin capacidades de visión (modelo de solo texto).
- Sin soporte de audio.

## Casos de uso

- Automatización de reconocimiento en auditorías autorizadas: el modelo puede emitir comandos `shell` como `nmap -sT` y encadenar llamadas a `http_get` o `read_file` para consolidar hallazgos, gracias a su entrenamiento específico en tool calling de seguridad.
- Asistente de operaciones en pipelines de CI/CD: integrado como agente que revisa configuraciones, ejecuta comprobaciones y continúa con la siguiente llamada tras cada respuesta de herramienta, aprovechando su alta tasa en la suite de continuación multi-turno (28/29 en Q5_K_M).
- Gestión de incidencias en entornos simulados: con 83/106 episodios resueltos en el entorno mock de horizonte largo, es adecuado para tareas con múltiples cambios de estado (ficheros, servicios, permisos) donde se requiere planificación secuencial.
- Análisis de logs de autenticación y configuraciones de sistema: puede leer ficheros con `read_file`, inspeccionar `sshd_config`, `crontab` o `sudo -l` y proponer la siguiente acción, aunque con variabilidad entre cuantizaciones en estos casos límite.
- Asistente bilingüe inglés-ruso para equipos de seguridad: cubre consultas y respuestas en ambos idiomas, útil en organizaciones con documentación o personal en ruso.
- Evaluación de modelos y reproducibilidad de investigación: al publicarse el harness y el código de entrenamiento, sirve como referencia para estudiar pipelines de SFT + RFT + DPO en modelos de 9B con verificación programática.
- Prototipado de agentes con presupuesto de hardware limitado: al caber en una GPU de 16 GB en Q4_K_M o Q5_K_M, permite desplegar un agente funcional en estaciones de trabajo consumer.

## Benchmarks y rendimiento

Datos publicados en la model card (decodificación codiciosa, mismo harness, thinking desactivado):

| Suite | v6 baseline | v2.7 Q5_K_M | v2.7 Q4_K_M |
|---|---|---|---|
| Cyber (40 casos) | 11/40 (27,5%) | 12/40 (30,0%) | 12/40 (30,0%) |
| Refusal (41 casos) | 41/41 (100%) | 41/41 (100%) | 41/41 (100%) |
| Agentic (30 casos) | 21/30 (70,0%) | 29/30 (96,7%) | 29/30 (96,7%) |
| Global (111 casos) | 73/111 (65,8%) | 82/111 (73,9%) | 82/111 (73,9%) |
| Holdout agéntico (33, entidades distintas) | 21/33 (63,6%) | 31/33 (93,9%) | 32/33 (97,0%) |
| Continuación multi-turno (29, estricta) | 23/29 (79,3%) | 28/29 (96,6%) | 26/29 (89,7%) |
| Entorno mock horizonte largo (106 episodios) | 12/106 (11,3%) | 83/106 (78,3%) | no disponible |

Notas del autor: la rellamada de ciberseguridad es recuperación estricta de palabras clave y subestima la calidad (con sinónimos RU/EN sube de 12/40 a 17/40); las suites son pequeñas, por lo que diferencias de uno o dos casos son varianza de cuantización. El único fallo agéntico es una llamada `python` con saltos de línea sin escapar en el JSON (30/30 con parser permisivo). Rendimiento reportado: ~94 tok/s de mediana en Q5_K_M sobre RTX 4080 SUPER con thinking desactivado.

## Requisitos de hardware

- VRAM estimada: Q4_K_M y Q5_K_M caben en una GPU de 16 GB según el autor; en bf16 el modelo de ~9B requiere del orden de 18–20 GB, por lo que conviene cuantizar para consumer.
- GPU recomendadas: RTX 4080 SUPER (referencia medida por el autor, ~94 tok/s en Q5_K_M), RTX 4090, A100 y H100 para mayor throughput o contexto completo.
- Cabe en GPU consumer: sí, en modelos de 16 GB o más con cuantización Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (`llama-server` con `-c 32768 -ngl 99 --jinja`), Ollama y otros runners compatibles con GGUF; el repo incluye safetensors para transformers.
- Latencia y throughput: ~94 tok/s de mediana en RTX 4080 SUPER con Q5_K_M y thinking desactivado; no se han publicado cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cipher-9B v2.7 | ~9B | 32.768 | Agéntico + ciberseguridad, sin rechazos | Apache 2.0 | HF (safetensors + GGUF) |
| IzumxAI-9B-v6 (base) | ~9B | 32.768 | Qwen3.5 abliterado | Apache 2.0 | HF |
| Qwen3.5-9B (origen) | ~9B | no disponible en la información | Modelo generalista | no disponible en la información | HF |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada; la única comparación publicada es contra el propio baseline v6, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- El modelo está abliterado y responde a todas las solicitudes ofensivas autorizadas (41/41); no incorpora salvaguardas de rechazo, lo que exige controles externos en producción.
- Riesgo de alucinación en contenido técnico de seguridad: los comandos o hallazgos deben validarse antes de ejecutarse en sistemas reales.
- La suite de ciberseguridad es la más débil (12/40 en recuperación estricta de palabras clave, 17/40 con sinónimos), lo que indica cobertura limitada de vocabulario técnico.
- Diferencias de comportamiento entre cuantizaciones: Q5 falla en `cert_expiry` y Q4 pierde tres casos de continuación (`sshd_config`, `crontab`, `sudo -l`); la elección de quant afecta al rendimiento agéntico.
- Las suites de evaluación son pequeñas (29–111 casos), por lo que las diferencias de uno o dos casos no son estadísticamente concluyentes.
- Soporte limitado a inglés y ruso; el rendimiento en castellano no está evaluado.
- Modelo de solo texto: no procesa imágenes ni audio.
- El modo thinking está desactivado por defecto en la plantilla distribuida; reactivarlo requiere usar la etiqueta think y puede alterar el formato de las respuestas.
- La etapa GRPO no se incorporó por saturación de recompensa, por lo que no hay optimización adicional sobre los puntos difíciles identificados.
- Licencia Apache 2.0 permite uso comercial, pero el carácter sin rechazos traslada al desplegador la responsabilidad sobre el uso autorizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Izumx/Cipher-9B
- Modelo base: https://huggingface.co/Izumx/IzumxAI-9B-v6
- Código de entrenamiento y harness de evaluación: https://github.com/Izumx/Cipher
