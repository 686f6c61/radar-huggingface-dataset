# fiale-plus/Qwen4-35B-A3B-oQ3e-turbo-adapters

## Resumen

Qwen4-35B-A3B-oQ3e-turbo-adapters es un paquete de adaptadores ligeros (no un modelo completo) publicado por el usuario fiale-plus para el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. Los adaptadores estan disenados especificamente para la version cuantizada oQ3e distribuida por mlx-community y optimizada para Apple Silicon mediante la herramienta oMLX. El paquete incluye dos componentes principales: una cabeza MTP (multi-token prediction) destilada que mejora la aceptacion de la decodificacion especulativa, y un LoRA de rango 16 que reduce la longitud de las trazas de razonamiento (thinking) sin degradar la precision.

La relevancia de este paquete es practica: permite acelerar la inferencia de un modelo MoE de 35B en hardware de consumo Apple (M3 Pro de 36 GiB) sin reentrenar el tronco ni alterar las salidas del modelo base. La cabeza MTP destilada mantiene verificacion especulativa sin perdida, y el LoRA reduce entre un 15 % y un 36 % los tokens de pensamiento segun configuracion, con ganancias de velocidad de hasta 1,47x en decodificacion en caliente.

El repositorio es muy pequeno (0,1 GB) porque solo contiene los pesos de los adaptadores (31,54 MB la cabeza MTP y 22,64 MB el LoRA) mas scripts auxiliares. No incluye el modelo base, que debe descargarse por separado. La licencia es Apache 2.0 y el formato nativo es safetensors con variantes para MLX/oMLX y para peft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion QSA/GDN; adaptadores LoRA y cabeza MTP sobre el tronco |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-seq 65536`) |
| Tipos de cuantizacion | oQ3e (cuantizacion del tronco base via oMLX v0.8.5); adaptadores en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativo, MLX/oMLX y peft) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: son personalizaciones de pesos sobre el tronco Qwen4-35B-A3B, un MoE con 40 capas de atencion y proyecciones QSA/GDN. Se distribuyen dos artefactos. El primero es una cabeza MTP densa destilada (`native/mtp_override.safetensors`, 62 tensores, 31,54 MB) entrenada con LSQ+ que preserva escala y destilacion KL; los expertos enrutados, los embeddings y el `lm_head` de lista corta de 96K permanecen congelados. El segundo es un LoRA de rango 16 en FP16 sin fusionar (`22,64 MB`) sobre las 100 proyecciones QSA/GDN de las 40 capas del tronco.

El entrenamiento se realizo de forma nativa en MLX sobre un Apple M3 Pro de 36 GiB, con un pico de 21,7 GB de RAM, sin swap y sin coste de GPU en la nube. El LoRA se entreno durante aproximadamente 35 minutos sobre 149 trazas compactas autogeneradas y verificadas por el propio Qwen4 (sin datos de profesor de terceros). La cabeza MTP se entreno sobre 440 prompts y 86.721 pasos de decodificacion, sin solapamiento con el conjunto Holdout v1, con un error de desquantizacion en exportacion de 0,0 y un coseno de salida de 0,9999983 en el paso 0. Se incluyen scripts reproducibles: `strip_vision_mlx.py` (elimina 333 tensores `vision_tower.*` no usados, -0,832 GiB) y `export_hf_lora.py` (conversor entre formatos nativo, oMLX/MLX y peft).

## Capacidades

- Generacion de texto y razonamiento con modo thinking, heredado del modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mejorada mediante la cabeza MTP destilada, con verificacion sin perdida (paridad greedy 256/256).
- Reduccion de tokens de pensamiento mediante el LoRA de rango 16, con escala ajustable (1.0 recomendada, 2.0 agresiva).
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en esta ficha).
- Capacidades multimodales potenciales del modelo base (el script de limpieza elimina un vision tower no usado en el tronco cuantizado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con tres formatos de adaptador: nativo (runtime qwen4-m3pro-turbo), MLX/oMLX y peft.

## Casos de uso

- Aceleracion de inferencia en Apple Silicon: desplegar el modelo base oQ3e con la cabeza MTP y el LoRA en un M3 Pro de 36 GiB para obtener entre 72 y 76 tok/s en decodificacion en caliente, con picos de 85 tok/s en tareas de razonamiento de 1K tokens.
- Razonamiento con presupuesto de tokens ajustado: usar el LoRA a escala 1.0 o 2.0 para reducir entre un 15 % y un 26 % los tokens de pensamiento en tareas de codigo y matematicas, manteniendo la precision (45/50 y 46/50 en `fast_50`).
- Servicio local con contexto largo: el ejemplo de despliegue con `--max-seq 65536` y cache de prefijos permite atender conversaciones multi-turno o documentos largos en una estacion de trabajo Apple.
- Prototipado de pipelines de decodificacion especulativa: la cabeza MTP destilada sirve como referencia reproducible para investigar aceptacion de borradores en modelos MoE cuantizados.
- Evaluacion de adaptadores LoRA en produccion: los tres formatos (nativo, MLX, peft) permiten integrar el mismo adaptador en runtimes C++/Metal, oMLX y Hugging Face peft sin reconvertir manualmente.
- Reduccion de huella de almacenamiento: el script `strip_vision_mlx.py` elimina 0,832 GiB de pesos de vision no usados del checkpoint oQ3e, util para entornos con disco limitado.
- Investigacion sobre destilacion de cabezas MTP: el paquete documenta checksums SHA-256, configuracion de entrenamiento y metricas KL para reproducir el proceso.

## Benchmarks y rendimiento

Resultados verificados en Apple M3 Pro de 36 GiB con 0 MiB de swap, segun la model card.

Cabeza MTP destilada (Distill R3):

| Metrica | Baseline | Con MTP override |
|---|---|---|
| KL en validacion retenida | 1,7405 | 1,2675 (-27,2 %) |
| Decodificacion en caliente `test_mtp_accept` | 72,37 tok/s | 75,94 tok/s |
| `reason_1k_01` | no disponible | 85,22 tok/s (96,0 % aceptacion) |
| Holdout v1 caliente 4K | 65,6 tok/s (74,07 % aceptacion) | 70,2 tok/s (80,91 % aceptacion) |

LoRA de pensamiento corto (greedy, temperatura 0.0):

| Configuracion | `fast_50` aprobados | Tokens think `fast_50` | Pared `fast_50` | Holdout v1 frio (precision / think / pared) | Holdout v1 caliente (precision / think / pared) |
|---|---|---|---|---|---|
| Baseline (oQ3e + R3 MTP) | 45/50 (90 %) | 12.225 | 442,1 s | 16/24 / 15.852 / 455,2 s | 5/6 / 1.957 / 50,2 s |
| LoRA escala 1.0 (recomendada) | 45/50 (+0 pp) | 10.362 (-15,2 %) | 433,4 s (1,02x) | 17/24 / -23,9 % / 377,4 s (1,21x) | 6/6 / -36,2 % / 35,3 s (1,42x) |
| LoRA escala 2.0 (agresiva) | 46/50 (`code_exec` 9/10) | 9.079 (-25,7 %) | 388,1 s (1,14x) | 17/24 / -26,9 % / 357,9 s (1,27x) | 6/6 / -35,7 % / 34,2 s (1,47x) |

Advertencias del autor: las tareas de entrenamiento de `code_exec` reutilizan especificaciones de funciones de `release_240` con prompts y tests disjuntos; Holdout v1 es 100 % disjunto; la escala 1.5 mostro una caida no monotonica de una tarea; la escala 1.0 supero todas las puertas de regresion por categoria.

## Requisitos de hardware

- VRAM/RAM estimada: el entrenamiento del LoRA uso 21,7 GB de pico en un M3 Pro de 36 GiB; la inferencia del tronco oQ3e cuantizado requiere descargar el checkpoint completo (el script de limpieza indica que el checkpoint original ronda los 30 GB).
- GPU recomendadas: Apple Silicon (M3 Pro de 36 GiB verificado); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta; no hay datos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: runtime `qwen4-m3pro-turbo` (C++20 / Metal 4), oMLX, y peft sobre `Qwen4ExpForConditionalGeneration`. `mlx-lm` independiente aun no soporta Qwen4 segun el autor.
- Latencia y throughput: 72-76 tok/s en decodificacion en caliente y hasta 85 tok/s en razonamiento de 1K tokens con la cabeza MTP; el LoRA escala 2.0 reduce el tiempo de pared de `fast_50` a 388,1 s (1,14x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-turbo-adapters (este paquete) | 35B totales / 3B activos (base) | no disponible | 72-85 tok/s en M3 Pro con MTP; -15 % a -26 % tokens think con LoRA | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base sin adaptadores) | 35B totales / 3B activos | no disponible | Referencia baseline de la model card | no disponible | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 35B totales / 3B activos | no disponible | Baseline cuantizado con MTP original | no disponible | Hugging Face |

No se dispone de datos de benchmarks de terceros para establecer una comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo autonomo: requiere descargar el tronco Qwen4-35B-A3B oQ3e por separado (aproximadamente 30 GB).
- `mlx-lm` independiente no soporta Qwen4 segun el autor; es necesario usar oMLX, peft o el runtime qwen4-m3pro-turbo.
- El script `strip_vision_mlx.py` modifica los shards safetensors in situ; hay que hacer copia de seguridad o usar `--dry-run` antes.
- Los benchmarks se limitan a un unico hardware (Apple M3 Pro de 36 GiB); no hay datos para GPU NVIDIA, AMD u otros dispositivos.
- La escala 1.5 del LoRA mostro una caida no monotonica de una tarea; conviene validar la escala elegida en el dominio propio.
- Las tareas de `code_exec` reutilizan especificaciones de funciones de otro conjunto; aunque prompts y tests son disjuntos, puede haber sesgo residual.
- No se documentan sesgos conocidos, tasas de alucinacion ni cobertura idiomatica; el modelo base hereda los riesgos habituales de un LLM de 35B.
- La licencia Apache 2.0 del paquete cubre los adaptadores, pero el uso comercial del modelo base depende de la licencia de Qwen/Qwen4-35B-A3B, no especificada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fiale-plus/Qwen4-35B-A3B-oQ3e-turbo-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint cuantizado de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Herramienta oMLX: https://github.com/jundot/omlx
- Runtime qwen4-m3pro-turbo: https://github.com/fiale-plus/qwen4-m3pro-turbo
