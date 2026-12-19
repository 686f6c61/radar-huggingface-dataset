# baker76/textgen-models

## Resumen

`baker76/textgen-models` es un repositorio de parches de pesos, no un modelo completo. Contiene un único archivo safetensors de 415.242.280 bytes (aproximadamente 0,4 GB) con los 44 tensores en BF16 que `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` modificó respecto al modelo base `Qwen/Qwen4-35B-A3B`: proyecciones de salida de atención y de atención lineal, y proyecciones down del experto compartido, en las capas 18 a 39.

El repositorio lo mantiene baker76 como parte de textgen, un fork de Nibbler (Helge Keck, licencia MIT). Su función es permitir que textgen cargue esos tensores modificados sobre los mismos tensores de `nvidia/Qwen4-35B-A3B-NVFP4` cuando se arranca con el flag `--uncensored`, opción desactivada por defecto. El interés práctico es que evita distribuir el modelo completo de 35B: solo se publica el delta de 44 tensores, con un `manifest.json` que documenta el archivo de origen y el SHA-256 de cada tensor.

La relevancia es acotada: es un artefacto de distribución para un runtime concreto, orientado a experimentación con alineación de seguridad reducida, y no un checkpoint desplegable por sí mismo. La licencia declarada es Apache-2.0, heredada de Qwen4-35B-A3B, con los tensores modificados atribuidos a OS-Software y generados con la herramienta Heretic de p-e-w.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (según tags del repo y nombre del modelo base); el parche afecta a proyecciones de atención, atención lineal y experto compartido |
| Parámetros totales | No disponible en el repo; el modelo base se denomina Qwen4-35B-A3B (35B totales, 3B activos según nomenclatura) |
| Parámetros activos | No disponible en el repo; 3B según nomenclatura del modelo base |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 para los tensores del parche; el modelo base de destino es NVFP4 (`nvidia/Qwen4-35B-A3B-NVFP4`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un único archivo: `uncensored-heretic-v3/heretic-v3-44.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: publica un delta de pesos. El archivo contiene exactamente 44 tensores BF16 copiados sin cambios desde la revisión `f007c8c8a042a62c4e42eeb95e9003f3b560696e` de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`. Los tensores corresponden a proyecciones de salida de atención y de atención lineal, y a proyecciones down del experto compartido, en las capas 18 a 39 de un transformer MoE con atención lineal en parte de sus capas.

El proceso de modificación de esos tensores lo realizó OS-Software con Heretic (p-e-w), una herramienta de ablación de alineación. No hay información en el repositorio sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO. El `manifest.json` del directorio documenta, para cada tensor, el archivo de origen y su SHA-256, lo que permite verificar la procedencia del parche.

## Capacidades

- El repositorio no implementa capacidades propias: las capacidades son las del modelo base Qwen4-35B-A3B sobre el que se aplica el parche.
- Aplicación selectiva de tensores modificados mediante el flag `--uncensored` de textgen, desactivado por defecto.
- Verificación de integridad por SHA-256 de cada tensor vía `manifest.json`.
- Carga sobre `nvidia/Qwen4-35B-A3B-NVFP4` sustituyendo los tensores homónimos.
- Generación de texto, razonamiento, código, tool calling o capacidades multilingües: no disponibles en la información del repositorio; dependen del modelo base.
- Efecto declarado del parche: reducción sustancial de la alineación de seguridad, con mayor probabilidad de contenido dañino, inexacto u ofensivo.

## Casos de uso

- Investigación sobre ablación de alineación: aplicar el parche con `--uncensored` sobre el modelo NVFP4 para estudiar cómo cambia el comportamiento del modelo al sustituir 44 tensores en las capas 18-39, comparando con la ejecución sin el flag.
- Auditoría de seguridad de modelos: reproducir el experimento de OS-Software verificando el SHA-256 de cada tensor contra `manifest.json` y midiendo la tasa de respuestas dañinas antes y después del parche.
- Distribución eficiente de variantes: publicar solo el delta de 0,4 GB en lugar del checkpoint completo de 35B, lo que reduce el ancho de banda y el almacenamiento en entornos de investigación con múltiples variantes.
- Integración en pipelines de textgen: usar el flag `--uncensored` como interruptor de configuración para alternar entre el modelo alineado y la variante modificada sin duplicar pesos en disco.
- Evaluación de herramientas de edición de pesos: emplear el parche como caso de prueba reproducible para validar que una herramienta de ablación (Heretic) produce deltas pequeños y localizados en capas concretas.
- Reproducibilidad de artefactos: el `manifest.json` con origen y hash por tensor sirve como ejemplo de trazabilidad para publicar parches de modelos en repositorios de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio por sí solo no es inferible: requiere el modelo base `nvidia/Qwen4-35B-A3B-NVFP4` (35B parámetros, 3B activos) además del parche de 0,4 GB.
- VRAM estimada para el modelo base en NVFP4: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles; NVFP4 requiere hardware con soporte de FP4 (generaciones Blackwell en adelante según la especificación NVFP4), aunque no se confirma en el repositorio.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: textgen (fork de Nibbler por baker76), con el flag `--uncensored`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `baker76/textgen-models` (este repo) | Delta de 44 tensores (0,4 GB) | No disponible | Apache-2.0 | safetensors BF16 | Parche, no modelo completo; requiere textgen y el base NVFP4 |
| `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` | 35B totales / 3B activos | No disponible | No disponible | No disponible | Checkpoint completo del que se extraen los tensores |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos | No disponible | Apache-2.0 | No disponible | Modelo base original, alineado |
| `nvidia/Qwen4-35B-A3B-NVFP4` | 35B totales / 3B activos | No disponible | No disponible | NVFP4 | Modelo base cuantizado sobre el que se aplica el parche |

## Limitaciones y advertencias

- No es un modelo completo: sin el checkpoint base NVFP4 y el runtime textgen, el archivo safetensors no es utilizable.
- La alineación de seguridad está sustancialmente reducida; el modelo es más propenso a generar contenido dañino, inexacto u ofensivo.
- Los propios autores piden evitar su despliegue en servicios públicos o de cara al usuario final y lo destinan solo a investigación y experimentación.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el 2026-12-19: no hay evidencia de uso ni validación comunitaria.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la documentación disponible.
- La licencia Apache-2.0 cubre el modelo base y los tensores modificados, pero el uso comercial de una variante sin alineación conlleva riesgos legales y reputacionales no cubiertos por la licencia.
- El parche está acoplado a una revisión concreta (`f007c8c8a042a62c4e42eeb95e9003f3b560696e`) y a nombres de tensor específicos; cambios en el modelo base pueden invalidar la carga.
- No se documentan requisitos de hardware ni rendimiento, por lo que la planificación de despliegue requiere medir directamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baker76/textgen-models
- Modelo base del parche: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo NVFP4 de destino: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Nibbler (proyecto original, MIT): https://github.com/HelgeMagnusKeck/Nibbler
