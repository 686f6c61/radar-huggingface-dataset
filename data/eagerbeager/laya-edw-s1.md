# EagerBeager/laya-edw-s1

## Resumen
Laya-EDW-S1 (v0.5.0) es un modelo de decisión no autorregresivo de 322 millones de parámetros, afinado y calibrado por InfoLabs para el ecosistema de publicación y MDM semántico django-edw / edw-publisher. Se construye sobre convaiinnovations/laya-multilingual (encoder jhu-clsp/mmBERT-base más una cabeza de decisión tipada de dos capas) y evalúa estados estructurados JSON o texto contra cuestionarios dinámicos de tipo choice, noul y score en un único forward pass, sin generación de texto.

Su relevancia radica en que sustituye el enrutado basado en LLM generativo por una clasificación zero-shot calibrada y determinista, con cero fallos de parseo JSON, cero alucinaciones y 0 MB de VRAM en modo ONNX sobre CPU. Está orientado a enrutado de taxonomías ontológicas, flujos editoriales y triaje de formularios web sin PII, con cobertura multilingüe de más de 100 idiomas y hasta 8.192 tokens de contexto en el encoder base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder jhu-clsp/mmBERT-base + cabeza de decisión tipada de 2 capas (no autorregresiva, System-One) |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens (según model card del encoder base) |
| Tipos de cuantizacion | FP32 ONNX y QInt8 ONNX dinámico (~872 MB) |
| Idiomas soportados | ru, en, multilingüe (más de 100 idiomas según model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y QInt8) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer (mmBERT-base de JHU-CLSP) combinado con una cabeza de decisión tipada de dos capas que emite etiquetas para preguntas de tipo choice (clasificación multiclase), noul (sí/no/no sé) y score. No genera texto: evalúa el estado estructurado contra un cuestionario dinámico y devuelve decisiones calibradas en un solo forward pass, lo que elimina el parseo de salidas y la deriva generativa.

El entrenamiento se realizó sobre un corpus Zero-PII de 11.671 documentos multitarea y 92.403 pares pregunta-respuesta compilados a partir de fuentes de medios online de código abierto, documentación de producto software y cuestionarios contrastivos de triaje de formularios web. Incluye supervisión de rutas jerárquicas MPTT de django-edw, atributos de término (ATTR_CHARACTERISTIC, ATTR_MARK), geo-enrutado municipal de 23 distritos y plantillas de presentación (LayoutTemplate). La calibración se reporta con ECE en el rango 0,0131-0,0355 en los conjuntos principales. No se detalla en la información disponible si hubo RLHF o DPO.

## Capacidades
- Clasificación zero-shot contra cuestionarios dinámicos con tipos choice, noul y score.
- Enrutado jerárquico de taxonomías (rutas MPTT con breadcrumbs de ancestros) y distinción entre rúbricas temáticas, características semánticas y marcas editoriales.
- Decisión calibrada con métricas de ECE explícitas y abstención limpia en casos ambiguos o fuera de dominio.
- Triaje de formularios web sin PII: detección de spam binaria y clasificación de intención en 4 vías.
- Enrutado geográfico municipal (23 distritos) y de líneas de producto software B2B/B2G.
- Enrutado de plantillas de presentación y features de layout.
- Multilingüe (ru, en y más de 100 idiomas según el encoder base).
- Inferencia en CPU con ONNX QInt8 (p50 = 69,9 ms, p95 = 79,3 ms en 12 hilos) y en GPU con FP32 ONNX o PyTorch.
- No incluye generación de texto, tool calling ni razonamiento multi-paso; es un clasificador de decisión de un solo paso.

## Casos de uso
- Triaje de formularios web de contacto: el modelo clasifica cada envío en legítimo, promoción comercial, flood o abuso tóxico en un solo forward pass, con F1 = 1,000 en la puerta anti-spam binaria y 0,0 % de falsos positivos sobre consultas B2B/B2G legítimas.
- Enrutado editorial en redacciones: asigna piezas a rúbricas L1-L3 de la jerarquía MPTT y distingue formatos (reportaje fotográfico, vídeo, entrevista, podcast, especial) usando las marcas ATTR_MARK, con 94,13 % de exactitud en el benchmark de rúbrica editorial.
- Enrutado geográfico municipal: dirige incidencias o contenidos a uno de los 23 distritos con 94,86 % de exactitud y ECE de 0,0131, adecuado para portales de medios regionales.
- Cumplimiento editorial y erid: verifica cumplimiento de requisitos regulatorios en textos completos dentro del flujo de publicación, con 94,13 % de exactitud en el conjunto de rúbrica y marcas.
- Enrutado de líneas de producto B2B/B2G: clasifica consultas entrantes hacia la línea de producto o departamento correspondiente, con 100 % de exactitud en el conjunto de triaje departamental (419 ítems).
- Decisión de layout y presentación: selecciona plantilla de vista y features de layout (view-layout, shape-length, shape-features) para el renderizado en edw-publisher.
- Despliegue como worker CPU sin GPU: integración vía edw-ai-worker con ONNX QInt8, 0 MB de VRAM y sin puertos entrantes, apto para entornos con restricciones de hardware o de red.
- Moderación de apelaciones y pitches cortos: clasifica solicitudes breves y Q&A de apelaciones con 92,79 % de exactitud y F1 noul de 0,8757.

## Benchmarks y rendimiento

| Conjunto de evaluación (held-out disjunto por entidad) | Ítems | Exactitud choice | Agreement | F1 noul | ECE |
|---|---:|---:|---:|---:|---:|
| Unified Multi-Portal Benchmark (v0.5.0) | 9.204 | 94,14 % | 90,35 % | 0,8542 | 0,0317 |
| Regional Media & 23-District Geo Benchmark | 3.842 | 94,86 % | 93,75 % | 0,8879 | 0,0131 |
| Full-Text Editorial Rubrication, Marks & erid Compliance | 7.197 | 94,13 % | 89,73 % | 0,8463 | 0,0355 |
| Short Intake, Q&A Appeals & Pitch Routing | 1.574 | 92,79 % | 90,53 % | 0,8757 | 0,0322 |
| Web-Form Triage & Departmental Routing | 419 | 100,0 % | 100,0 % | 1,0000 | 0,0320 |
| Disjoint Live Portal Gold (publication + layout + person) | 45 | 77,78 % | 88,89 % (+33,3 pp) | 0,9231 | 0,1681 |

- Puerta anti-spam binaria (GateProfile publisher_full): F1 = 1,000, 100 % de recall de spam, 0,0 % de falsos positivos y 100,0 % de exactitud en intención de 4 vías.
- Inferencia CPU ONNX QInt8: p50 = 69,9 ms, p95 = 79,3 ms por pregunta en 12 hilos.
- Fidelidad de exportación FP32 ONNX: max_logit_diff = 2e-6 frente a PyTorch.

## Requisitos de hardware
- VRAM en modo CPU ONNX QInt8: 0 MB de GPU; el archivo QInt8 ocupa aproximadamente 872 MB en disco y en RAM.
- VRAM en modo FP32 ONNX o PyTorch: no disponible explícitamente; con 322 M de parámetros en FP32 se estima en torno a 1,3 GB de pesos más overhead de activaciones (estimación, no dato del autor).
- GPU recomendadas: no se especifican en la información disponible; el modelo está diseñado para ejecutarse en CPU y no requiere GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~2 GB de VRAM en FP32 (estimación); en CPU no requiere GPU.
- Opciones de despliegue: worker edw-ai-worker con ONNX (variantes int8 y fp32), librería laya con PyTorch/Safetensors, y exportación ONNX verificada por SHA-256.
- Latencia y throughput: p50 = 69,9 ms y p95 = 79,3 ms por pregunta en CPU con 12 hilos (ONNX QInt8); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya-EDW-S1 | 322 M | 8.192 tokens | Clasificación zero-shot calibrada, enrutado editorial y triaje | Apache-2.0 | Hugging Face (EagerBeager/laya-edw-s1) |
| convaiinnovations/laya-multilingual (base) | no disponible | 8.192 tokens | Modelo base multilingüe de decisión | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base (encoder base) | no disponible | 8.192 tokens | Encoder multilingüe de propósito general | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos base en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias
- Es un clasificador de decisión de un solo paso: no genera texto, no hace razonamiento multi-paso ni soporta tool calling; no debe usarse para tareas generativas.
- El conjunto Disjoint Live Portal Gold (45 ítems) muestra exactitud choice de 77,78 % y ECE de 0,1681, muy por debajo de los conjuntos principales; indica degradación en datos de portal en vivo y riesgo de decisiones menos calibradas fuera de distribución.
- La calibración depende del dominio de entrenamiento (medios, documentación de producto, formularios); en dominios nuevos puede aumentar el error de calibración.
- El corpus de entrenamiento procede de fuentes online de código abierto y documentación de producto; pueden persistir sesgos de esas fuentes, aunque el autor declara Zero-PII.
- La cobertura lingüística se hereda del encoder base; el ajuste específico se centra en ru y en, por lo que el rendimiento en otros idiomas no está verificado en los benchmarks publicados.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias de los modelos base (no disponibles en la información).
- El modelo está acoplado al ecosistema django-edw / edw-publisher (esquemas de cuestionarios, atributos ATTR_CHARACTERISTIC y ATTR_MARK, LayoutTemplate); su uso fuera de ese ecosistema requiere adaptar el formato de entrada.
- No se han publicado datos de sesgos específicos ni de robustez frente a ataques adversariales.

## Enlaces
- Hugging Face: https://huggingface.co/EagerBeager/laya-edw-s1
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Encoder base: https://huggingface.co/jhu-clsp/mmBERT-base
- InfoLabs: https://infolabs.ru
- django-edw: https://github.com/infolabs/django-edw
- edw-publisher: https://github.com/infolabs/edw-publisher
