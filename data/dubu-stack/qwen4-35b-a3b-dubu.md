# dubu-stack/Qwen4-35B-A3B-DUBU

## Resumen

Qwen4-35B-A3B-DUBU es una cuantización nativa en formato `.dubu` del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario dubu-stack el 19 de diciembre de 2026. El modelo base es un transformer MoE (Mixture of Experts) de 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador. Esta derivada cuantizada está pensada para ejecutarse con el motor Dubu, que soporta descarga a SSD activada por defecto (`ssd.offload=on`).

La publicación ofrece dos perfiles de cuantización: `20gb` y `42gb`, con pesos de 20 GB y 42 GB aproximadamente, y un perfil `28gb` retenido a la espera de investigación en precisión mixta DQ4/Q8_0 tras obtener puntuaciones inferiores al perfil de 42 GB en tareas de matemáticas y razonamiento. El repositorio ocupa 99,7 GB en total, incluyendo todos los perfiles, sumas de verificación SHA-256, `manifest.json` y `benchmarks.json`.

Su relevancia radica en que permite desplegar localmente un modelo MoE de gran tamaño en GPU de consumo o con descarga a SSD, manteniendo un rendimiento competitivo en MMLU-Pro (82,1 % en el perfil 42 GB; 85,7 % en el 20 GB), MATH-500 (92 % en ambos) y BBH CoT (85,2 %). La licencia Apache 2.0 facilita el uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada del Qwen/Qwen4-35B-A3B base) |
| Parámetros totales | 35B (según el identificador del modelo base) |
| Parámetros activos | 3B (según el identificador del modelo base) |
| Longitud de contexto | 32.768 tokens (configuración recomendada en la model card, `--ctx 32768`) |
| Tipos de cuantización | `.dubu` nativo en perfiles `20gb` y `42gb`; `28gb` retenido (DQ4/Q8_0 en investigación); KV cache en q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.dubu` (formato nativo del motor Dubu), con SHA-256 por fichero `model.dubu` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35.000 millones de parámetros totales con 3.000 millones activos por token. Esta publicación no modifica la arquitectura, sino que aplica cuantización nativa para el runtime Dubu. El motor admite descarga a SSD de forma predeterminada, lo que permite servir el modelo con un espacio de pesos superior a la VRAM disponible.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre RLHF o DPO del modelo base. Tampoco se documentan innovaciones técnicas propias de esta derivada más allá de la cuantización nativa y la gestión de KV cache en `q8`. El autor indica que los pesos provienen de un commit fijado del modelo upstream (`c93e56b88723044caa5fb44d752795e41f7a0cc8`), lo que asegura trazabilidad de la versión cuantizada.

## Capacidades

- Generación de texto con razonamiento: el autor indica que la inferencia se ejecuta con `--reasoning` activado, y la model card menciona el uso de etiquetas think internas.
- Razonamiento matemático: resultados de 92 % en MATH-500 y 72-76 % en GSM8K (flex) con muestreo pequeño.
- Resolución de problemas complejos multi-step: 85,2 % en BBH CoT zero-shot.
- Generación y finalización de código: 48-52 % pass@1 en HumanEval+ en los perfiles Dubu; la model card advierte que con `/v1/completions` en crudo el modelo puede anteponer comentarios o cabeceras antes del cuerpo de la función.
- Seguimiento de instrucciones: 72-76 % en IFEval strict.
- Conocimiento multidisciplinar: 82,1-85,7 % en MMLU-Pro (muestra reducida de n=28).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte explícito de tool calling, function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24-48 GB: el perfil `20gb` permite cargar el modelo con KV cache en q8 y contexto de 32.768 tokens en tarjetas como la RTX 4090 o A6000, ofreciendo un modelo MoE de 35B con activación de solo 3B por token.
- Razonamiento matemático automatizado: con un 92 % en MATH-500 y un 85,2 % en BBH CoT zero-shot, el modelo es adecuado para resolución de problemas algebraicos, demostraciones y problemas de concurso con generación paso a paso.
- Asistente de código en entornos con restricciones de red: la naturaleza local y la licencia Apache 2.0 permiten integrar un modelo de código en IDE o pipelines internos sin exfiltrar código; conviene comprobar el inicio de las respuestas de `/v1/completions` antes de insertarlas en fichero.
- Servicio de inferencia con descarga a SSD: para entornos donde la VRAM es insuficiente pero hay un SSD rápido disponible, `ssd.offload=on` por defecto permite servir el modelo con penalización de latencia controlada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `benchmarks.json` y comparativas frente a un GGUF `Q8_0` de llama.cpp, útil para equipos que necesitan decidir entre cuantización nativa Dubu y GGUF estándar.
- Experimentación con modelos MoE cuantizados en investigación: la diferencias de rendimiento entre los perfiles `20gb` y `42gb` en MMLU-Pro (85,7 % frente a 82,1 %) sirven de estudio de caso sobre el impacto de la cuantización en modelos sparse.
- Atención al cliente multi-turno: el contexto de 32.768 tokens permite gestionar conversaciones largas con historial extenso en un servidor local, útil en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con `seed=42`, `temperature=0.0`, KV en q8, razonamiento activado, `max_gen_toks=4096` en chat y `512` en HumanEval+. Muestras pequeñas (n entre 25 y 28), por lo que la significancia estadística es limitada.

| Motor / Perfil | MMLU-Pro (n=28) | IFEval strict (n=25) | MATH-500 (n=25) | GSM8K flex (n=25) | HumanEval+ (n=25) | BBH CoT (n=27) |
|---|---:|---:|---:|---:|---:|---:|
| Dubu `20gb` | 85,7 % | 72,0 % | 92,0 % | 76,0 % | 52,0 % | 85,2 % |
| Dubu `42gb` | 82,1 % | 76,0 % | 92,0 % | 72,0 % | 48,0 % | 85,2 % |
| `llama.cpp` Q8_0 (unsloth) | 89,3 % | 76,0 % | 96,0 % | 76,0 % | 96,0 % | 85,2 % |

Notas: el perfil `28gb` está retenido tras obtener puntuaciones inferiores al `42gb` en matemáticas y razonamiento. El autor indica que otras comparativas con GGUF de tamaño equivalente están en curso.

## Requisitos de hardware

- Perfil `20gb`: aproximadamente 20 GB de pesos más KV cache; encaja en GPU de 24 GB (RTX 4090, RTX 3090, L4) o de 32-48 GB (A6000, L40, RTX 6000 Ada).
- Perfil `42gb`: aproximadamente 42 GB de pesos más KV cache; recomendado GPU de 48 GB o superior (A6000 de 48 GB, A100 40/80 GB con margen, H100, RTX 6000 Ada en configuraciones con KV reducido).
- Perfil `28gb`: retenido; no se recomienda su uso en producción.
- Cabe en GPU de consumo: sí, el perfil `20gb` en RTX 4090 (24 GB) con KV en q8 y contexto ajustado.
- Opciones de despliegue: motor Dubu (`dubu pull` y `dubu serve --ctx 32768 --kv-dtype q8 --reasoning`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para el formato `.dubu`.
- Descarga a SSD: activada por defecto (`ssd.offload=on`); se recomienda mantener el fichero `model.dubu` en SSD.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro (n=28) | HumanEval+ (n=25) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-DUBU `20gb` | 35B totales / 3B activos | 32.768 | 85,7 % | 52,0 % | Apache 2.0 | Repo HF, runtime Dubu |
| Qwen4-35B-A3B-DUBU `42gb` | 35B totales / 3B activos | 32.768 | 82,1 % | 48,0 % | Apache 2.0 | Repo HF, runtime Dubu |
| Qwen4-35B-A3B en `llama.cpp` Q8_0 (unsloth) | 35B totales / 3B activos | no disponible | 89,3 % | 96,0 % | Apache 2.0 | Repo HF, llama.cpp |
| Modelo comparable adicional | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La tabla muestra un rendimiento inferior en HumanEval+ del formato `.dubu` frente al GGUF `Q8_0` (48-52 % frente a 96 %), lo que sugiere diferencias relevantes en el tratamiento de código entre motores o cuantizaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no se documenta; dado que las muestras de evaluación son pequeñas (n entre 25 y 28), las métricas presentadas tienen alta varianza y no deben extrapolarse a producción sin evaluación propia.
- Rendimiento en código inferior al GGUF `Q8_0`: 48-52 % frente a 96 % en HumanEval+ (n=25). Este es el mayor indicador de precaución.
- El perfil `20gb` obtiene puntuaciones superiores al `42gb` en MMLU-Pro y GSM8K, y similares en MATH-500 y BBH, lo que resulta contraintuitivo y sugiere variabilidad de muestreo, problemas de cuantización o desajustes de configuración.
- Completado de código: con `/v1/completions` en crudo el modelo puede añadir comentarios o cabeceras antes del cuerpo de la función; comprobar el inicio de la respuesta antes de insertarla en ficheros.
- Compatibilidad limitada: el formato `.dubu` requiere el runtime Dubu; no hay pruebas documentadas con vLLM, llama.cpp, Ollama o TGI.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Estado del modelo: descargas y likes en cero, con un solo autor humano y sin proceso de revisión externo; la licencia Apache 2.0 exige conservar avisos de atribución y modificación al redistribuir.
- Ausencia de información sobre entrenamiento, sesgos y vida útil del formato: precaución para entornos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dubu-stack/Qwen4-35B-A3B-DUBU
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit fijado del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Ficheros del repositorio mencionados en la model card: `SHA256SUMS`, `manifest.json`, `benchmarks.json` (en la raíz del repositorio de Hugging Face)
