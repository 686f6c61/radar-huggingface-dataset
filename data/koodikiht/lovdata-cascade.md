# koodikiht/lovdata-cascade

## Resumen

lovdata-cascade es un sistema de cumplimiento normativo en dos etapas desarrollado por KoodiKiht OÜ, entrenado sobre archivos legales abiertos de Noruega (Lovdata, bajo licencia NLOD 2.0) y de la Unión Europea (CELLAR). No es un modelo único, sino un paquete que combina un clasificador de triaje y un generador de respuestas estructuradas, ambos orientados a la verificación de cumplimiento regulatorio (EU AI Act, RGPD) en noruego bokmål e inglés.

La primera etapa es un ajuste fino completo de jhu-clsp/mmBERT-base (307M parámetros, licencia MIT), cuantizado a ONNX INT8 dinámico para inferencia en CPU con una latencia p50 de 31,4 ms y p95 de 45,71 ms en Apple Silicon. La segunda etapa es un adaptador QLoRA (r=16, alpha=32) sobre Qwen/Qwen3-4B-Instruct-2507, entrenado con enmascaramiento de pérdida solo en la respuesta para producir JSON estricto validado con Pydantic, con citas literales de la ley o abstención explícita cuando la consulta queda fuera de alcance.

El interés del proyecto reside en su enfoque de cascada: un modelo pequeño y barato filtra y clasifica en CPU, y solo los casos relevantes pasan al modelo generativo de 4B. El bundle incluye evaluaciones con bootstrap (B=2000), comprobación de memorización mediante cadenas canario, manifiesto SHA-256 y SBOM CycloneDX v1.6, lo que lo convierte en una referencia de I+D reproducible más que en un producto listo para producción legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de dos etapas: encoder transformer (mmBERT-base) + adaptador LoRA sobre decoder transformer (Qwen3-4B-Instruct-2507) |
| Parametros totales | 307M (etapa 1) + 4B (etapa 2, con adaptador LoRA r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8 dinámico (etapa 1); QLoRA para el adaptador (etapa 2) |
| Idiomas soportados | noruego bokmål (nb), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (etapa 1), safetensors (adaptador LoRA, etapa 2) |

## Arquitectura y entrenamiento

La etapa 1 parte de jhu-clsp/mmBERT-base, un encoder multilingüe de 307M parámetros, sometido a ajuste fino completo y posterior cuantización dinámica a ONNX INT8 para triaje en CPU. Incorpora escalado de temperatura mediante L-BFGS-B con calibración registrada en `calibration.json` y un error de calibración esperado (ECE) de 0,0350. La etapa 2 es un adaptador QLoRA de rango 16 y alpha 32 sobre Qwen/Qwen3-4B-Instruct-2507, entrenado en una única GPU L4 durante 607 segundos, con enmascaramiento de pérdida únicamente sobre la respuesta para forzar la salida de JSON Pydantic estricto con citas literales de la norma.

Los datos de entrenamiento provienen exclusivamente de archivos legales abiertos: Lovdata bajo licencia NLOD 2.0 y CELLAR de la UE, sin datos de clientes ni privados. Los escenarios de entrenamiento se generaron por destilación sintética anclada en texto estatutario real. El paquete incluye comprobaciones de memorización con 10 cadenas canario sintéticas (0/10 completaciones exactas a temperatura 0,0) y evaluaciones bootstrap con B=2000 sobre un conjunto holdout de 367 ejemplos con partición agrupada por capítulo, garantizando que ningún capítulo de evaluación apareció en entrenamiento.

## Capacidades

- Clasificación y triaje de consultas de cumplimiento normativo en noruego bokmål e inglés (etapa 1, CPU).
- Generación de respuestas estructuradas en JSON validado con Pydantic (etapa 2).
- Citación literal de texto estatutario con anclaje verificable (96,32% de grounding en el holdout).
- Abstención explícita cuando la consulta queda fuera del alcance normativo cubierto (98,89% en holdout).
- Cobertura de marcos regulatorios: EU AI Act, RGPD y legislación noruega archivada en Lovdata.
- Inferencia totalmente offline, sin dependencia de servicios externos.
- No se documenta soporte de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Triaje de consultas legales internas: la etapa 1 clasifica en CPU con latencia p50 de 31,4 ms si una consulta entra en el ámbito regulatorio cubierto, permitiendo descartar masivamente consultas irrelevantes antes de invocar el modelo generativo.
- Verificación de cumplimiento del EU AI Act: el sistema puede responder con JSON estructurado y citas literales de los artículos aplicables, útil para auditorías internas de sistemas de IA.
- Evaluación de tratamiento de datos personales bajo RGPD: dado un escenario descrito, el modelo devuelve la base jurídica citada o se abstiene si el caso excede el corpus entrenado.
- Generación de borradores de dictámenes con trazabilidad: las citas literales permiten que un revisor humano verifique cada afirmación contra el texto legal original.
- Despliegue en entornos con requisitos de soberanía de datos: al ser completamente offline y no tocar datos de clientes en entrenamiento, encaja en organizaciones que no pueden enviar consultas a APIs externas.
- Referencia de I+D para pipelines de cumplimiento: el bundle incluye eval, registry, SBOM y manifiesto SHA-256, lo que facilita reproducir y auditar el sistema en investigaciones sobre verificación normativa automática.
- Filtrado previo en asistentes legales noruegos: la cascada puede integrarse como capa de enrutamiento que solo escala a modelos mayores los casos que requieren razonamiento jurídico complejo.

## Benchmarks y rendimiento

Evaluación sobre holdout `golden_v1` (n=367, partición agrupada por capítulo, bootstrap B=2000):

| Metrica | Resultado | IC 95% |
|---|---|---|
| F2 de cumplimiento (cascada) | 0,9855 | [0,9718, 0,9971] |
| Recall | 98,19% | no disponible |
| Validez JSON Pydantic en bruto | 99,64% | [98,91%, 100,0%] |
| Grounding de citas literales | 96,32% | [93,75%, 98,53%] |
| Abstención fuera de alcance | 98,89% | [96,67%, 100,0%] |
| Fugas de canario (memorización) | 0/10 | no disponible |
| ECE (calibración etapa 1) | 0,0350 | no disponible |

Comparación con el modelo base sin ajustar: Qwen3-4B sin entrenar obtuvo 0,27% de JSON válido y 0,0% de abstención sobre el esquema estricto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Etapa 1: inferencia en CPU con ONNX INT8; latencia medida de 31,4 ms p50 y 45,71 ms p95 en Apple Silicon. No requiere GPU.
- Etapa 2: adaptador QLoRA sobre Qwen3-4B; el entrenamiento se completó en una sola GPU L4 en 607 segundos.
- VRAM estimada para la etapa 2: no disponible de forma explícita; un modelo de 4B en cuantización de 4 bits requiere del orden de 3-4 GB, aunque el dato no se confirma en la información proporcionada.
- GPU recomendadas: L4 (validada para entrenamiento del adaptador); A100, H100 o RTX 4090 son opciones razonables para inferencia del modelo de 4B, aunque no se documentan mediciones.
- Cabe en GPU de consumo: previsiblemente sí para la etapa 2 cuantizada, si bien no se aportan cifras verificadas.
- Opciones de despliegue: ONNX Runtime para la etapa 1; vLLM, llama.cpp, Ollama o TGI para la etapa 2 (no documentadas explícitamente en la model card).
- Throughput de la etapa 2: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lovdata-cascade | 307M + 4B (LoRA) | no disponible | Cumplimiento normativo noruego/UE en cascada | Apache-2.0 | Hugging Face + GitHub |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Propósito general, instrucciones | Apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-base (base) | 307M | no disponible | Encoder multilingüe | MIT | Hugging Face |
| Modelos legales noruegos especializados | no disponible | no disponible | Dominio jurídico noruego | no disponible | no disponible |

No se dispone de comparativas publicadas frente a otros sistemas de cumplimiento normativo especializados en la información proporcionada.

## Limitaciones y advertencias

- El bundle es una referencia abierta de I+D, no asesoramiento jurídico; no debe usarse como sustituto de revisión legal profesional.
- Los escenarios de entrenamiento proceden de destilación sintética anclada en texto real, por lo que documentos internos ruidosos (PDFs escaneados, formatos inconsistentes) requerirán anotación local y recalibración de umbrales con `val_calib.jsonl` antes de uso en producción.
- Qwen3-4B emite una etiqueta de plantilla tool_call inicial antes del objeto JSON bajo SFTTrainer; es necesario eliminar ese envoltorio antes del parseo con Pydantic en lugar de parchear el JSON malformado.
- Cobertura lingüística limitada a noruego bokmål e inglés; no se documenta soporte de nynorsk ni de otras lenguas.
- Riesgo de alucinación jurídica: aunque el grounding de citas alcanza 96,32%, existe margen de error y toda cita debe verificarse contra la fuente original.
- La abstención fuera de alcance es alta (98,89%) pero no perfecta; casos límite pueden recibir respuestas no aplicables.
- Sin datos publicados sobre sesgos demográficos o geográficos del corpus legal subyacente.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el uso en contextos regulatorios recae en el integrador.
- No se documentan benchmarks estándar de razonamiento, código o matemáticas, lo que limita la comparación con modelos de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koodikiht/lovdata-cascade
- Repositorio con scripts y procedencia: https://github.com/koodikiht/lovdata-cascade
- Modelo base etapa 1: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo base etapa 2: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
