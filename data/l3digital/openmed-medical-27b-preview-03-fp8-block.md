# L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block

## Resumen

OpenMed-Medical-27B-Preview-03-FP8-Block es una conversión a FP8 del checkpoint OpenMed-Medical-27B-Preview-03, un fine-tune médico experimental de Qwen3.8-27B (modelo de la familia Qwen con capas de atención y gated DeltaNet) realizado por OpenMed. La conversión la firma L3Digital y su objetivo es reducir el peso del modelo en disco y en memoria para hacerlo desplegable en GPUs de gama profesional: los pesos pasan de aproximadamente 55,6 GB en FP16 a 30,9 GB en 18 shards safetensors en formato compressed-tensors.

El modelo conserva el contexto nativo de 262.144 tokens y está pensado para tareas de generación de texto y razonamiento clínico en inglés. No es un producto clínico: el propio autor lo describe como un research preview, y la cuantización no ha sido validada con benchmarks, solo con comprobaciones funcionales en SGLang.

Su relevancia actual radica en que ofrece un baseline médico de 27B con ventana de contexto muy larga y cuantización FP8 en bloques de 128x128, lo que reduce el coste de servir documentos médicos extensos en una sola GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y gated DeltaNet (base Qwen3.8-27B) |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | FP8 e4m3 en bloques de 128x128 (esquema FP8_BLOCK, compressed-tensors); activaciones cuantizadas dinámicamente en grupos de 128 valores; resto de tensores en 16 bits |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards, formato compressed-tensors; 30,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune médico experimental sobre Qwen3.8-27B, un modelo de 27B parámetros que combina capas de atención estándar con capas gated DeltaNet (arquitectura lineal recurrente) y dispone de una torre de visión. La conversión a FP8 afecta a 407 tensores: proyecciones de atención del modelo de texto, proyecciones de las capas gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), proyecciones MLP y las proyecciones de atención y MLP de la capa de predicción multi-token.

Los 792 tensores restantes se mantienen en 16 bits byte a byte, incluida la torre de visión. La cuantización se realizó con `llm-compressor 0.15.0` mediante `model_free_ptq` (esquema FP8_BLOCK), ejecutada en CPU y sin datos de calibración ni ajuste posterior. No se dispone de información sobre el dataset de entrenamiento original de OpenMed, número de tokens, uso de RLHF/DPO ni de la composición de los datos clínicos empleados.

## Capacidades

- Generación de texto y razonamiento de dominio médico en inglés, orientado a preguntas y respuestas clínicas.
- Capa de predicción multi-token incluida (compatible con drafter opcional DFlash 2, no incluido en el repositorio).
- Soporte de tool calling: se comprobó correctamente el parseo de una llamada a función.
- Ventana de contexto de 262.144 tokens, con una entrada de 257.898 tokens probada con éxito.
- Torre de visión incluida en los pesos, aunque no se ha probado.
- Modo de razonamiento (etiquetas think) configurable, desactivado en las pruebas de L3Digital porque, al activarlo, el modelo tiende a omitir el razonamiento.
- Capacidad monolingüe: no se ha validado el rendimiento en castellano ni en otros idiomas.

## Casos de uso

- Resumen de historiales clínicos extensos: con 262.144 tokens de contexto, el modelo puede ingerir múltiples informes, analíticas y notas clínicas en una sola petición sin fragmentación, lo que resulta adecuado para documentación hospitalaria larga.
- Asistente de preguntas clínicas en inglés: respuesta a consultas sobre guías y protocolos médicos, con razonamiento activable cuando se necesiten justificaciones paso a paso.
- Extracción estructurada mediante tool calling: integrar el modelo en un pipeline que llame a funciones para poblar fichas de paciente o códigos de diagnóstico en formato JSON.
- Investigación en NLP clínico: uso como base de comparación en estudios sobre cuantización FP8 versus FP16 en tareas médicas, dado que el repositorio incluye checksums SHA-256 de todos los ficheros.
- Búsqueda y QA sobre corpus científicos: indexar artículos y notas de revisión en una base vectorial y usar el modelo para respuestas ancladas en pasajes largos.
- Clasificación y triaje de consultas: etiquetado de telemensajes o solicitudes de pacientes en inglés mediante generación condicionada y ventana amplia.
- Generación de borradores de informes: redacción asistida de resúmenes clínicos a partir de múltiples fuentes textuales, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. L3Digital indica explícitamente que solo realizó comprobaciones de configuración y funcionalidad (sin ejecutar benchmarks) en SGLang 0.5.24.dev1 sobre una RTX PRO 6000 Blackwell de 96 GB: 28,5 GB de pesos cargados en la GPU con contexto de 262.144 tokens y una entrada máxima probada de 257.898 tokens. No se midieron latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: 28,5 GB de pesos en GPU medidos en FP8 (bloques de 128x128); el consumo total dependerá de la activación y del tamaño de la caché KV, no medida.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), único entorno probado; por el tamaño de pesos, una H100 80GB o A100 80GB resultan adecuadas, si bien no se han validado.
- GPUs de consumo: no cabe en tarjetas de 24 GB (RTX 4090) sin cuantización adicional; no se ha probado con versiones GGUF u otras cuantizaciones.
- Opciones de despliegue: SGLang 0.5.24.dev1 (el único motor probado); vLLM, llama.cpp, Ollama y TGI no están validados por el autor.
- Latencia y throughput: no disponibles.
- RAM del sistema: no medida, aunque se recomienda margen suficiente para cargar 30,9 GB de shards desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Disponibilidad |
|---|---|---|---|---|---|
| L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block | 27B | 262.144 | apache-2.0 | FP8 bloques 128x128 | Hugging Face, safetensors |
| OpenMed/OpenMed-Medical-27B-Preview-03 | 27B | 262.144 | apache-2.0 | FP16/16 bits | Hugging Face (base) |
| L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block | 27B | no disponible | apache-2.0 | FP8 bloques 128x128 | Hugging Face (preview anterior) |

No se dispone de resultados de benchmarks para ninguna de las tres variantes, por lo que la comparación de rendimiento se limita a tamaño y formato de pesos: la versión FP8 ocupa 30,9 GB frente a 55,6 GB del checkpoint original en FP16.

## Limitaciones y advertencias

- Es un research preview experimental y no una herramienta clínica; no debe usarse para decisiones diagnósticas o terapéuticas sin supervisión profesional.
- La conversión no ha sido revisada ni respaldada por OpenMed ni por el equipo de Qwen: es una conversión independiente de L3Digital.
- No se ejecutaron benchmarks tras la cuantización, por lo que se desconoce el impacto real de FP8 en la calidad médica.
- Solo se ha probado en SGLang 0.5.24.dev1 y sobre una única GPU (RTX PRO 6000 Blackwell); otros motores y GPUs están sin validar.
- La torre de visión está presente pero no se ha probado; el modo de razonamiento tiende a omitir la cadena de pensamiento cuando está activado, y la llamada a herramientas solo se validó en un caso.
- Modelo en inglés únicamente: no hay evidencia de calidad en castellano.
- Riesgo de alucinación inherente a un modelo de lenguaje de dominio clínico; no se han publicado evaluaciones de seguridad.
- Sin datos sobre sesgos, composición del corpus de entrenamiento ni auditoría clínica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block
- Modelo base: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03
- Conversión análoga sobre Preview 02: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block
- Colección de conversiones FP8 de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-fp8-model-releases-6b26c4194f572e3dc373bdb8
- Perfil del autor de la conversión: https://huggingface.co/L3Digital
- Perfil de OpenMed: https://huggingface.co/OpenMed
