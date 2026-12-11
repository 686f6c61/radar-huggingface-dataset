# Makise-Kurisu/MyOPD

## Resumen

MyOPD es un repositorio de checkpoints y materiales de reproducibilidad para experimentos de destilación on-policy (on-policy distillation, OPD) sobre modelos de lenguaje de la familia Qwen. Lo publica el usuario Makise-Kurisu y no constituye un modelo único, sino una colección de cuatro checkpoints finales en BF16 organizados en dos reproducciones: la comparación OPD frente a BinaryOPD de la tabla 2 (sobre DeepSeek-R1-Distill-Qwen-1.5B) y la comparación MOPD frente a C-MOPD con tres profesores de la tabla 4 (sobre Qwen3-4B).

El interés del artefacto es metodológico más que de producto: sirve para verificar experimentalmente una técnica de destilación sin término KL (KL-free OPD) aplicada a tareas matemáticas, con los datos de entrenamiento, evaluación y resultados incluidos en el propio repositorio. No hay model card descriptiva de capacidades, idiomas ni benchmarks propios; el README se limita a enumerar checkpoints, rutas y un ejemplo de carga con transformers.

Los modelos base son DeepSeek-R1-Distill-Qwen-1.5B y Qwen3-4B, ambos transformers densos con licencia heredada. El tamaño del repositorio es de 24,8 GB, coherente con cuatro checkpoints en BF16 más datos auxiliares. La licencia es "terms-by-component", lo que implica que cada componente conserva sus propios términos y obliga a revisar la atribución antes de cualquier uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base Qwen) |
| Parámetros totales | 1,5 mil millones (checkpoints tabla 2) y 4 mil millones (checkpoints tabla 4) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos publicados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | terms-by-component (other), con enlace a LICENSE.md por reproducción |
| Formato de pesos | safetensors |
| Librería | transformers |
| Modelos base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, Qwen/Qwen3-4B |
| Checkpoints incluidos | 4 (OPD, BinaryOPD, MOPD, C-MOPD) |
| Tamaño del repositorio | 24,8 GB |

## Arquitectura y entrenamiento

Los checkpoints son estudiantes obtenidos mediante destilación on-policy. En la reproducción KL-Free OPD se comparan dos variantes sobre el mismo estudiante DeepSeek-R1-Distill-Qwen-1.5B: OPD y BinaryOPD, ambas detenidas en el paso 165 según la tabla 2 del artículo de referencia. En la segunda reproducción se comparan MOPD enrutado y C-MOPD con tres profesores sobre Qwen3-4B, detenidos en el paso 300 según la tabla 4. La innovación central del método es prescindir del término de divergencia KL en la destilación on-policy, de ahí el nombre KL-Free.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO posteriores. El dominio experimental es matemático, según se desprende de la descripción de la comparación "mathematical OPD/BinaryOPD". Los pesos se distribuyen en BF16, sin cuantizaciones alternativas publicadas, y la carga se realiza con `AutoModelForCausalLM` indicando el subdirectorio del checkpoint.

## Capacidades

- Generación de texto con transformers, cargando cada checkpoint por subdirectorio del repositorio.
- Razonamiento matemático: los experimentos se evalúan sobre tareas de matemáticas, aunque no se publican puntuaciones en la información disponible.
- Destilación on-policy reproducible: los checkpoints permiten replicar las tablas 2 y 4 del artículo enlazado.
- Comparación controlada de variantes: OPD frente a BinaryOPD y MOPD frente a C-MOPD con idénticos estudiantes.
- Herencia de capacidades del modelo base Qwen3-4B y de DeepSeek-R1-Distill-Qwen-1.5B, no documentadas de forma explícita en este repositorio.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Reproducción de resultados académicos: cargar los cuatro checkpoints y ejecutar la evaluación incluida en `reproductions/kl-free-opd/results/` para verificar las cifras de las tablas 2 y 4 del artículo.
- Investigación en destilación de conocimiento: comparar OPD con BinaryOPD sobre el mismo estudiante de 1,5B para aislar el efecto de la variante sin KL.
- Estudio de destilación multi-profesor: usar los checkpoints MOPD y C-MOPD de Qwen3-4B para analizar el enrutado entre tres profesores.
- Docencia y formación: emplear el repositorio como ejemplo completo de pipeline de destilación con datos, resultados y licencias separadas por componente.
- Punto de partida para fine-tuning matemático: partir de los checkpoints de 1,5B o 4B ya destilados y continuar el entrenamiento con datos propios.
- Auditoría de licencias: revisar `LICENSE.md` por reproducción para determinar la trazabilidad de cada checkpoint antes de integrarlo en un producto.
- Inferencia local de investigación: desplegar los checkpoints de 1,5B en una GPU de consumo para pruebas cualitativas de razonamiento matemático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite a la carpeta `reproductions/kl-free-opd/results/` y al artículo de OpenReview, pero las cifras concretas no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3 GB para los checkpoints de 1,5B y 8 GB para los de 4B, sin contar el overhead de activaciones y caché KV.
- VRAM estimada en FP16: idéntica a BF16 por tamaño de palabra.
- GPU recomendadas para 4B: A100, H100, L40S o RTX 4090; para 1,5B basta una RTX 3060 de 12 GB o superior.
- GPU de consumo: los checkpoints de 1,5B caben en RTX 3060, 4060 Ti, 4070 y superiores; los de 4B caben en RTX 3090, 4090 y GPUs con 12-16 GB usando cuantización, que no está publicada.
- Despliegue: transformers es la vía documentada; vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MyOPD (tabla 2) | 1,5B | no disponible | terms-by-component | Hugging Face, 4 checkpoints |
| MyOPD (tabla 4) | 4B | no disponible | terms-by-component | Hugging Face, 4 checkpoints |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | MIT (según modelo original) | Hugging Face |
| Qwen3-4B | 4B | no disponible | Apache 2.0 (según modelo original) | Hugging Face |

La comparación de rendimiento no está disponible porque el repositorio no publica métricas propias. La diferencia principal frente a los modelos base es que MyOPD contiene checkpoints destilados experimentalmente y no un modelo listo para producción.

## Limitaciones y advertencias

- No es un modelo de propósito general: son checkpoints de investigación para reproducir experimentos concretos.
- Ausencia de model card descriptiva: no hay información sobre sesgos, idiomas, contexto o seguridad.
- Licencia "terms-by-component": cada checkpoint hereda los términos de su modelo base y de los datos de destilación; el uso comercial requiere revisión legal caso por caso.
- Riesgo de alucinación inherente a los modelos base, no evaluado en este repositorio.
- Sin benchmarks publicados en la información disponible, no es posible comparar su calidad con alternativas.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado.
- Los pesos en BF16 ocupan 24,8 GB en total; no hay versiones cuantizadas para despliegue ligero.
- Fecha de creación futura (2026-12-11) en los metadatos, lo que puede indicar un artefacto de prueba o un error de registro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Makise-Kurisu/MyOPD
- Artículo de referencia (OpenReview): https://openreview.net/forum?id=kK5dgC2n6K
- Detalles de reproducción: https://huggingface.co/Makise-Kurisu/MyOPD/blob/main/reproductions/kl-free-opd/README.md
- Licencias y atribución: https://huggingface.co/Makise-Kurisu/MyOPD/blob/main/reproductions/kl-free-opd/LICENSE.md
- Datos de entrenamiento y evaluación: https://huggingface.co/Makise-Kurisu/MyOPD/blob/main/reproductions/kl-free-opd/data/README.md
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
