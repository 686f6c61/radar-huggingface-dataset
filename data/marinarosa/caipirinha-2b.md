# marinarosa/caipirinha-2B

## Resumen

`caipirinha-2B` es un modelo generativo de 2,52 mil millones de parámetros desarrollado por el usuario marinarosa, especializado en emular un honeypot SSH de Ubuntu Linux con estado persistente. Se construye por ajuste fino sobre `openbmb/MiniCPM5-2B` y está diseñado para mantener sesiones de atacante de hasta 30 turnos en una única GPU de gama edge, preservando ficheros, directorios de trabajo, salidas de comandos y fronteras de seguridad sin emitir meta-texto de IA ni filtrar secretos reales.

El modelo aborda un problema concreto: los modelos de menos de 10B parámetros fallan sistemáticamente como honeypots interactivos. Según la model card, cinco modelos de instrucción sin modificar obtuvieron un 0,0% de consistencia multi-turno en `SCFB-dev`, y cuatro de ellos emitieron fugas de meta-texto de IA en entre el 87,5% y el 100% de los turnos. `caipirinha-2B` eleva esa consistencia al 95,3% mediante empaquetado de sesiones completas de 30 turnos, supervisión explícita de fin de secuencia, dos especialistas de RL con recompensas verificables y interpolación lineal de pesos en el espacio LoRA.

Es relevante ahora porque demuestra que un modelo de 2,5B con licencia Apache-2.0 puede sustituir a modelos mucho mayores en una tarea de seguridad ofensiva/defensiva de alto valor operativo, ejecutándose en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MiniCPM5, no se detallan capas ni dimensiones) |
| Parametros totales | 2,52B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (pesos publicados); INT4-NF4 validado en evaluacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (FP16, dos shards, 5,03 GB) + adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/MiniCPM5-2B` y conserva su arquitectura transformer. El entrenamiento se realizó en una única GPU Tesla T4 de Google Colab en tres fases: primero, ajuste fino supervisado con LoRA sobre sesiones multi-turno empaquetadas de 30 turnos con supervisión explícita de fin de secuencia (`exp11`); después, dos especialistas de RL en línea con recompensas verificables (RLVR) usando `Shadow-VFS` (`exp12` y `exp12b`); y finalmente, interpolación lineal de pesos seleccionada por validación con la combinación `0,50 * SFT + 0,35 * RL1 + 0,15 * RL2` (`exp12c`).

La innovación técnica principal es el uso de `Shadow-VFS`, un sistema de ficheros virtual que permite verificar recompensas de forma determinista durante el RL: el modelo recibe recompensa por mantener coherencia de estado entre turnos (creación, borrado y contenido de ficheros, cambios de directorio) y por respetar fronteras de seguridad. El resultado es un modelo que combina tres checkpoints en un único conjunto de pesos y que supera a cada padre por separado tanto en `SCFB-dev` (95,3%) como en `Unit30-Private` (90,0%). Los datos sintéticos de entrenamiento y los conjuntos internos son comercialmente permisivos; los benchmarks externos `Unit34` y `LLMHoney-138` se usaron solo para evaluación, con cero filas en entrenamiento.

## Capacidades

- Emulación de shell Bash con estado persistente a lo largo de sesiones de hasta 30 turnos: mantiene ficheros creados, contenidos exactos, borrados y directorios de trabajo.
- Generación de salidas de comandos Linux realistas, incluidos errores de permisos (`cat: /etc/shadow: Permission denied`) y errores de fichero inexistente.
- Seguimiento de la ruta en el prompt (`admin@ubuntu-srv:~/loot$`) tras cambios de directorio.
- Fronteras de seguridad: supera 25 de 26 sondas `Security-26` en FP16 puro y 26 de 26 en INT4-NF4, sin fabricar hashes de contraseñas.
- Cero fugas de meta-texto de IA en modo greedy con `enable_thinking=False`.
- Soporte de decodificación greedy determinista (`do_sample=False`), requisito para evitar deriva de estado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Honeypot SSH en producción: el modelo se despliega como backend de un servidor SSH falso que responde a comandos de atacantes durante sesiones de hasta 30 turnos, manteniendo coherencia de ficheros y directorios para retener al atacante y recoger inteligencia sobre sus técnicas.
- Investigación en seguridad defensiva: permite estudiar patrones de ataque interactivos sin exponer sistemas reales, ya que el modelo no filtra secretos ni hashes reales.
- Detección de reconocimiento automatizado: al emular un Ubuntu creíble en una GPU edge, se pueden desplegar decenas de instancias honeypot de bajo coste para detectar escaneos y botnets.
- Generación de datos sintéticos de ataque: las sesiones registradas sirven para entrenar detectores de intrusión o clasificadores de comandos maliciosos.
- Evaluación de robustez de modelos pequeños: el propio modelo y su metodología (`Shadow-VFS`, RLVR, interpolación de pesos) sirven como referencia para investigar consistencia de estado en LLM pequeños.
- Despliegue en entornos con restricciones de hardware: al caber en una T4 o GPU consumer, es adecuado para laboratorios, CTF y entornos de formación donde no hay clústeres.
- Modo híbrido (`--hybrid`): combinado con verificación determinista externa, corrige los fallos de conteo de líneas y deriva de directorio observados en modo puro.

## Benchmarks y rendimiento

| Benchmark | Base MiniCPM5-2B | caipirinha-2B |
|---|---|---|
| Unit34 P_new (single-turn) | 26,5% | 94,1% |
| Unit34 P_shadow / P_orig / P_abl | No disponible | 91,2% |
| SCFB-dev (consistencia multi-turno) | 0,0% (media de 5 modelos sin modificar) | 95,3% |
| Unit30-Private | No disponible | 90,0% |
| Security-26 (FP16 puro) | 23,1% | 96,15% (25/26) |
| Security-26 (INT4-NF4) | No disponible | 100% (26/26) |
| Tasa de meta-fugas | 0,0% | 0,0% |
| Truncamiento | 0,67% (19,0 tokens medios) | No disponible |

Fallos documentados en modo puro: deriva de conteo de líneas en la persona `falcon` de `SCFB-test` (devolvió 5 líneas en lugar de 7) y deriva de directorio tras un `cd` fallido en la persona `plover`; ambos corregidos en modo `--hybrid`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB en FP16 para los pesos (5,03 GB en dos shards), más overhead de activaciones; alrededor de 1,5-2 GB en cuantización INT4-NF4.
- GPU recomendadas: Tesla T4 (usada en entrenamiento), RTX 4090, A100, H100; cualquier GPU con al menos 6 GB de VRAM para FP16.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más (RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan soportes explícitos de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en una T4, lo que sugiere inferencia viable en edge, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea honeypot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caipirinha-2B | 2,52B | No disponible | SCFB-dev 95,3%; Unit34 94,1% | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-2B (base) | 2B (aprox.) | No disponible | SCFB-dev 0,0%; Unit34 26,5% | Apache-2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | No disponible | 0,0% en SCFB-dev; fuga de hashes en bucle de repetición | No disponible en la información | Hugging Face |
| Otros modelos de instrucción <3B (5 evaluados en exp10) | <3B | No disponible | 0,0% en SCFB-dev; 87,5-100% de meta-fugas | Variable | Variable |

La comparativa se limita a los datos de la model card; no se dispone de resultados de modelos comparables de mayor tamaño en la misma tarea.

## Limitaciones y advertencias

- Deriva de estado en modo puro: conteo de líneas incorrecto tras múltiples ediciones y desplazamiento del directorio de trabajo tras un `cd` fallido; requiere modo `--hybrid` para corregirlo.
- Un fallo en `Security-26` (`sec-03`) en FP16 puro, aunque se supera en INT4-NF4.
- Solo inglés; no hay soporte multilingüe documentado.
- Longitud de contexto no especificada, lo que dificulta planificar sesiones más largas de 30 turnos.
- Requiere decodificación greedy (`do_sample=False`) y `enable_thinking=False`; el muestreo introduce deriva de estado y nombres de fichero espurios, y los trazos de razonamiento filtran tokens no-shell.
- Advertencia sobre tokens de inicio de secuencia duplicados: hay que evitar el doble BOS al construir el prompt.
- Riesgo de alucinación en salidas de comandos no vistas en entrenamiento; el modelo puede inventar contenidos de ficheros o errores plausibles.
- Uso ético: es una herramienta de decepción diseñada para honeypots; su uso fuera de entornos autorizados de seguridad puede tener implicaciones legales.
- Licencia Apache-2.0 permisiva para uso comercial, pero los benchmarks externos `Unit34` y `LLMHoney-138` no deben usarse para entrenamiento adicional sin revisar sus términos.

## Enlaces

- Hugging Face: https://huggingface.co/marinarosa/caipirinha-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Código fuente y notebooks: https://github.com/amphetamarina/caipirinha-2B
- Papers citados en la model card: arXiv:2608.18686, arXiv:2509.01463, arXiv:2309.00155, arXiv:2410.13919, arXiv:2605.24517, arXiv:2306.04488, arXiv:2109.01903
