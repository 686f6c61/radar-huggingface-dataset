# JackieMM/mani-probes

## Resumen
Mani robot probe checkpoints es un repositorio de 4.098 checkpoints en formato joblib procedentes de experimentos de sondas (probes) sobre manipulación robótica, tareas de clasificación de fase y progreso, incluyendo modelos por fold y ablaciones. Lo publica el usuario de Hugging Face JackieMM bajo el tag robotwin y la pipeline robotics.

El paquete pesa 17.319.792.466 bytes sin comprimir, distribuidos en 154 archivos tar que agrupan los checkpoints por experimento. No incluye entorno de ejecución, vídeos, datasets ni código de entrenamiento, por lo que cada sonda depende de la representación de características, el preprocesado y la convención de etiquetas originales.

Su relevancia es limitada y muy específica: complementa las sondas ya disponibles en JackieMM/progress_probe_repro y está orientado a reproducir análisis de representaciones en tareas de manipulación (robotwin), no a inferencia generativa. No hay arquitectura de lenguaje, contexto ni licencia declarados.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sondas de clasificación de progreso y fase en experimentos de robotwin) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en joblib) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | joblib dentro de archivos tar |

## Arquitectura y entrenamiento
No se proporciona información sobre la arquitectura de los modelos subyacentes ni sobre el procedimiento de entrenamiento. El repositorio contiene 4.098 checkpoints joblib agrupados en 154 archivos tar, correspondientes a experimentos de probing sobre manipulación robótica (clasificación de fase, progreso y tareas relacionadas), con variantes por fold y ablaciones.

La model card indica que cada sonda depende de su representación de características, preprocesado y convención de etiquetas originales, y que no se incluyen entorno, vídeos, datasets ni código de entrenamiento. Existe un índice `probes.jsonl` con una entrada por modelo (ruta, archivo, bytes y sha256) y un fichero `SHA256SUMS` con checksums de los archivos tar completos.

## Capacidades
- Clasificación de fase y de progreso en episodios de manipulación robótica, según las sondas incluidas.
- Modelos específicos por fold y ablaciones para comparación experimental.
- Verificación de integridad mediante índice JSONL con SHA-256 por checkpoint y checksums de archivos tar.
- Reproducción de análisis de representaciones en el entorno robotwin.
- No incluye generación de texto, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Reproducción de experimentos de probing en robotwin: descargar las sondas filtradas por ruta de tarea y fold para repetir los resultados publicados en JackieMM/progress_probe_repro.
- Análisis comparativo de representaciones: cargar las ablaciones y comparar la precisión de clasificación de fase entre variantes de características.
- Evaluación de progreso en episodios de manipulación: usar las sondas de progreso para etiquetar segmentos de trayectoria en un pipeline de robótica.
- Validación de integridad de artefactos: emplear `probes.jsonl` y `SHA256SUMS` para auditar descargas en pipelines de CI antes de cargar modelos.
- Selección de checkpoints por fold: filtrar por `fold_0.joblib` para validación cruzada y evitar fugas entre particiones.
- Base para transferencia a nuevas tareas: reutilizar la convención de etiquetas y preprocesado como referencia al entrenar nuevas sondas sobre representaciones similares.
- Archivo y trazabilidad académica: conservar el conjunto completo de 4.098 checkpoints como material suplementario de un estudio de probing.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Almacenamiento: 17,3 GB sin comprimir en 154 archivos tar; prever espacio adicional para la extracción.
- VRAM estimada para inferencia: no disponible; los checkpoints son joblib y no se declara tamaño ni arquitectura.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con `joblib` en el entorno de entrenamiento original; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JackieMM/mani-probes | no disponible | no disponible | no disponible | no disponible | Hugging Face, 17,3 GB, 4.098 checkpoints joblib |
| JackieMM/progress_probe_repro | no disponible | no disponible | no disponible | no disponible | Hugging Face; conjunto de sondas complementario citado por el autor |
| Alternativas de probing robótico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los archivos joblib pueden ejecutar código durante la deserialización: cargar solo modelos de fuentes de confianza y con el entorno de entrenamiento correspondiente.
- Cada sonda depende de su representación de características, preprocesado y convención de etiquetas originales; no son intercambiables sin ese contexto.
- No se incluyen entorno, vídeos, datasets ni código de entrenamiento, lo que dificulta la reproducción completa.
- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución.
- Idiomas no disponibles; el repositorio no es un modelo de lenguaje.
- Sin resultados de benchmarks publicados que permitan validar el rendimiento de forma independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario.
- El tamaño de 17,3 GB y la estructura en 154 tar obligan a planificar almacenamiento y a usar el índice `probes.jsonl` para localizar checkpoints concretos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/JackieMM/mani-probes
- Repositorio complementario: https://huggingface.co/JackieMM/progress_probe_repro
- Índice de checkpoints: https://huggingface.co/JackieMM/mani-probes/blob/main/probes.jsonl
- Checksums de archivos: https://huggingface.co/JackieMM/mani-probes/blob/main/SHA256SUMS
