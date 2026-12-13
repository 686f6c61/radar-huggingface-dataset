# hordebew/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una versión "abliterated" (sin rechazo de contenido) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hordebew a partir de la cuantización GGUF de Unsloth. Se trata de un modelo de mezcla de expertos (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, que además incorpora visión, decodificación especulativa MTP y una capa PLE (n-gram per-layer) de 20,5 mil millones de parámetros. La modificación "abliterated" elimina la dirección de rechazo en las proyecciones de escritura del flujo residual para permitir contenido sin restricciones.

El modelo se distribuye exclusivamente en formato GGUF cuantizado, con nueve niveles de cuantización dinámica generados mediante la técnica de "tensor transplant" de Unsloth. La intervención es quirúrgica: solo se modifican 78 de las 912 matrices tensoriales (las proyecciones de escritura del flujo residual en las capas L8–L33), mientras que el resto permanece byte-idéntico al modelo oficial. Esto preserva las capacidades originales del modelo base en la medida de lo posible.

Es relevante para investigadores en seguridad, red-teaming y evaluación de modelos sin alineación, así como para desarrolladores que necesiten un modelo multimodal de gran contexto ejecutable en hardware de consumo mediante llama.cpp. La licencia Apache-2.0 permite uso comercial, aunque la naturaleza "uncensored" plantea consideraciones éticas y de responsabilidad importantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con visión, MTP y capa PLE n-gram por capa |
| Parámetros totales | 35B (34.531.328 según safetensors del base; incluye 20,5B de PLE) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible (el tag indica "long-context" sin cifra concreta) |
| Tipos de cuantización | GGUF dinámico Unsloth, 9 niveles (tipos GGML por capa preservados del original) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y ~3B activos, al que se añaden tres componentes destacables: un codificador visual (pipeline image-text-to-text), decodificación especulativa mediante cabezas MTP (multi-token prediction) y una capa PLE (per-layer n-gram) de 20,5B parámetros que actúa como memoria n-gram por capa. La arquitectura exacta de atención, número de capas y dimensión oculta no se detalla en la información disponible.

El proceso de "abliteration" aplicado por hordebew es un transplante de tensores directo: se identifican las 78 proyecciones de escritura del flujo residual en las capas L8–L33 (26 capas × 3 escritores) y se modifican desde BF16 sin pérdida, recuantizándose después con la imatrix oficial de Unsloth a los tipos GGML originales por capa. Los 834 tensores restantes (de 912) permanecen byte-idénticos al modelo oficial, verificado mediante hash blake2b. No se especifican datos de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) según los tags del modelo.
- Procesamiento de imágenes y texto (pipeline image-text-to-text).
- Generación de código y matemáticas (heredado del modelo base, sin benchmarks publicados).
- Soporte de contexto largo (tag "long-context", sin cifra concreta disponible).
- Capacidades multilingües limitadas a inglés y chino.
- Contenido sin restricciones de rechazo (abliterated/uncensored), orientado a red-teaming.
- Posible soporte de tool calling y agentes (heredado del base, no confirmado en la información).
- Decodificación especulativa MTP para acelerar inferencia.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el modelo base rechazaría, lo que facilita la auditoría de filtros, clasificadores y salvaguardas en pipelines de producción.
- Investigación sobre alineación y rechazo: comparar las respuestas del modelo abliterated frente al oficial en las mismas prompts permite estudiar qué comportamientos dependen de la dirección de rechazo y cuáles son capacidades genuinas.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o narrativa que requiera temáticas sensibles, ejecutable localmente con llama.cpp.
- Análisis de imágenes en local: al ser multimodal y GGUF, permite describir o extraer información de imágenes en hardware de consumo sin enviar datos a la nube.
- Experimentación con MoE y cuantización dinámica: sirve para estudiar el impacto del "tensor transplant" y la cuantización por capas en la calidad de un MoE de 35B con solo 3B activos.
- Evaluación de robustez de clasificadores: usar el modelo como generador adversarial para probar sistemas de moderación de contenido en inglés y chino.
- Desarrollo de asistentes técnicos en entornos aislados: al ejecutarse con llama.cpp y pesos GGUF, puede desplegarse en máquinas sin conectividad con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 272,4 GB, lo que corresponde al conjunto de los nueve niveles de cuantización; cada nivel individual ocupa una fracción.
- VRAM estimada: no disponible con precisión; un MoE de 35B en GGUF suele requerir entre ~20 GB (Q4) y ~40 GB (Q8) de memoria, aunque los 20,5B de PLE pueden incrementar el requisito según cómo se carguen.
- GPU recomendadas: no disponible en la información; por tamaño, cabría esperar A100/H100 para los niveles altos y RTX 4090/3090 para cuantizaciones bajas.
- Compatibilidad con GPU de consumo: probable en cuantizaciones bajas (Q4 y similares) si el PLE se gestiona fuera de VRAM, pero no confirmado.
- Despliegue: llama.cpp (formato nativo GGUF); no se mencionan vLLM, TGI ni Ollama en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-GGUF | 35B | ~3B | no disponible | Apache-2.0 | GGUF | Abliterated, multimodal, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache-2.0 | safetensors/GGUF | Modelo oficial con alineación |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | ~3B | no disponible | Apache-2.0 | GGUF | Cuantización oficial de referencia |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo "abliterated": elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o sensible sin advertencia.
- Riesgo elevado de alucinación y de respuestas no veraces, agravado por la ausencia de benchmarks publicados.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- Solo se distribuye en GGUF; no hay pesos safetensors de la versión abliterated.
- La modificación afecta a 78 tensores de 912; aunque el resto es byte-idéntico, el impacto cualitativo en capacidades no está cuantificado.
- El tamaño del repositorio (272,4 GB) y la gestión del PLE de 20,5B pueden complicar el despliegue en hardware limitado.
- Uso responsable: no debe emplearse en aplicaciones de cara al público sin filtros externos de moderación.

## Enlaces

- Hugging Face: https://huggingface.co/hordebew/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo oficial Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
