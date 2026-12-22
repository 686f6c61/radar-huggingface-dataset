# chibifire/Qwen4-35B-A3B-ja-clean-QEngine

## Resumen

Qwen4-35B-A3B-ja-clean-QEngine es una conversión al formato QEngine de un modelo derivado de la familia Qwen4, concretamente de la variante 35B-A3B con mezcla de expertos (MoE) y ajuste orientado al idioma japonés ("ja-clean") que ha pasado por un proceso de reducción de alineamiento de seguridad ("Heretic"). El autor de la conversión es chibifire, y el modelo base inmediato es OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic, que a su vez edita satost112/Qwen4-35B-A3B-ja-clean.

El repositorio no contiene el modelo completo: almacena únicamente los 30 archivos que difieren del repositorio base público bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine (4,9 GB), mientras que los otros 68 archivos (41 GB) son idénticos byte a byte a esa revisión base y se recuperan mediante el script `restore.sh`, que además verifica todos los 98 archivos con SHA256SUMS. La conversión se realizó con `qengine-convert r6.1` con el objetivo `qwen4:a-kf`.

Su relevancia es acotada: se trata de un artefacto de cuantización/formato para un servidor de inferencia específico (QEngine), con licencia Apache-2.0 y apenas 38 descargas, orientado a usuarios que ya trabajan con el ecosistema QEngine y necesitan una variante sin censura y centrada en japonés. No es un modelo publicado por el equipo de Qwen ni una versión oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`, familia Qwen4) |
| Parametros totales | 35B (según el nombre del modelo) |
| Parametros activos | 3B (A3B, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato QEngine con cuantización KF4 y DenseINT8 (según el repositorio base referenciado) |
| Idiomas soportados | no disponible (el sufijo "ja-clean" sugiere ajuste para japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato QEngine, target `qwen4:a-kf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen4 en configuración MoE con 35B parámetros totales y 3B activos por token, según la nomenclatura del modelo. El repositorio base empleado para la reconstrucción es bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine, revisión 93d42a4a509a2ef71987ef459be52c59ba9e51c9, lo que indica que el formato QEngine usa una combinación de cuantización KF4 y capas densas en INT8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card indica que el modelo fuente ha sufrido una reducción sustancial de su alineamiento de seguridad (proceso denominado "Heretic"), y que el ajuste "ja-clean" proviene de una edición previa de satost112/Qwen4-35B-A3B-ja-clean. El archivo `qengine_convert.json` documenta la conversión tensor a tensor.

## Capacidades

- Generación de texto y razonamiento propios de la familia Qwen4 (capacidades específicas no detalladas en la información disponible).
- Ajuste orientado al idioma japonés por herencia del modelo "ja-clean".
- Alineamiento de seguridad reducido de forma deliberada ("uncensored"), lo que amplía el rango de respuestas sin rechazo pero elimina salvaguardas.
- Soporte de tool calling, agentes, visión u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia con QEngine: el formato está pensado exclusivamente para el servidor QEngine (target `qwen4:a-kf`), por lo que su uso principal es servir el modelo en ese runtime con cuantización KF4/DenseINT8.
- Investigación sobre alineamiento y censura: útil para estudiar el efecto de la reducción de salvaguardas ("Heretic") en las respuestas del modelo, comparando contra la versión base.
- Procesamiento de texto en japonés: el ajuste "ja-clean" lo hace adecuado para tareas de generación y análisis en japonés, aunque no se documentan evaluaciones específicas.
- Reconstrucción reproducible de artefactos: el flujo con `restore.sh` y SHA256SUMS sirve como ejemplo de distribución diferencial de pesos (solo los 30 archivos modificados) para ahorrar ancho de banda.
- Experimentación en entornos controlados: al no estar recomendado para servicios de usuario final según la model card del modelo fuente, encaja en laboratorios y pruebas internas.
- Evaluación de cuantización MoE: permite medir la degradación de un MoE 35B-A3B al pasar a KF4/DenseINT8 en el runtime QEngine.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño completo del modelo reconstruido: aproximadamente 46 GB (4,9 GB del repo diferencial más 41 GB recuperados del repositorio base).
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de ~46 GB en KF4/DenseINT8 se requiere al menos una GPU con 48 GB (A6000, L40S, A100 80GB) o reparto entre varias GPU.
- GPU recomendadas: A100 80GB, H100, L40S o A6000 por capacidad de memoria; no cabe en GPUs de consumo de 24 GB con el formato completo.
- Opciones de despliegue: QEngine (runtime objetivo); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chibifire/Qwen4-35B-A3B-ja-clean-QEngine | 35B totales / 3B activos | no disponible | Apache-2.0 | Repo diferencial de 4,9 GB + base de 41 GB |
| OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | Modelo fuente en safetensors estándar |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B / 3B | no disponible | no disponible (sin licencia en metadatos) | Repositorio base QEngine completo |

La diferencia principal frente al modelo fuente es el formato (QEngine frente a safetensors estándar) y frente al repositorio base QEngine, el ajuste japonés y la reducción de alineamiento.

## Limitaciones y advertencias

- El modelo fuente declara una reducción sustancial de su alineamiento de seguridad y desaconseja su uso en servicios de usuario final; esta advertencia se traslada a esta conversión.
- El repositorio no es autocontenido: si el repositorio base público bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine se elimina, este repo no puede reconstruir el modelo.
- El repositorio base no declara licencia en sus metadatos; los archivos no copiados se obtienen de su propio repositorio, lo que genera incertidumbre jurídica sobre esa parte.
- No hay información sobre sesgos, riesgo de alucinación, longitud de contexto efectiva ni idiomas soportados más allá del indicio del sufijo "ja-clean".
- Dependencia exclusiva del runtime QEngine: no se documenta soporte en otros motores de inferencia.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chibifire/Qwen4-35B-A3B-ja-clean-QEngine
- Modelo fuente: https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic
- Modelo previo "ja-clean": https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Repositorio base QEngine: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Servidor QEngine: https://github.com/bpx03/QEngine
