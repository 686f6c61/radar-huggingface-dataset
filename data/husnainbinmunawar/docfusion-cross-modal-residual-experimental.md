# husnainbinmunawar/docfusion-cross-modal-residual-experimental

## Resumen

DocFusion cross-modal residual relation experiment es un checkpoint de investigación publicado por el usuario independiente husnainbinmunawar dentro de su portfolio de investigación DocFusion. No es un modelo de lenguaje generativo, sino una rama residual de clasificación de relaciones entre entidades para análisis de maquetación documental (document layout analysis). El punto de partida es un encoder "flagship" congelado (encoder, entity head, reading-order head y relation head) sobre el que se entrena únicamente una rama pairwise cross-modal que combina tres grupos de características derivadas: geometría, estadísticas de celdas OCR/PDF y estadísticas de recortes de imagen.

La relevancia del artefacto es metodológica más que de producto: el autor documenta un protocolo estricto de validación con separación por documento (62 documentos de entrenamiento, 18 de validación, document-disjoint), verificación independiente en proceso limpio y SHA-256 del checkpoint. La mejora reportada se limita a la precisión de relación (0,961027 a 0,967228), mientras que las métricas de entidad y de orden de lectura permanecen idénticas porque sus cabezas están congeladas.

El repositorio es de tamaño 0,0 GB y el recuento de parámetros en safetensors es de 76.820 tensores-elementos según el dato disponible, lo que sitúa el artefacto en la categoría de experimento ligero, no de modelo fundacional. La licencia es CDLA-Permissive-1.0 y los datos subyacentes derivan de DocLayNet, sin redistribución de imágenes, PDF ni texto OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder flagship congelado más rama residual pairwise cross-modal (proyecciones por modalidad e interacciones left/right/absolute-difference/product) |
| Parametros totales | 76.820 (recuento de elementos en safetensors; no equivale a parámetros de un LLM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de layout documental, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cdla-permissive-1.0 |
| Formato de pesos | safetensors y checkpoint PyTorch (.pt) |

## Arquitectura y entrenamiento

La arquitectura parte de un modelo DocFusion previamente entrenado cuyas cabezas de entidad, orden de lectura y relación se mantienen congeladas. Sobre esa base se añade una rama residual que opera sobre pares de entidades y tres grupos de características derivadas: geometría (posiciones y cajas), estadísticas de celdas OCR/PDF y estadísticas de recortes de imagen. Cada modalidad tiene su propia proyección y las interacciones de par se modelan con operaciones left, right, diferencia absoluta y producto, con una puerta de confianza fija aplicada sobre los logits de relación del modelo congelado.

El entrenamiento se realizó sobre 62 documentos y se validó sobre 18 documentos disjuntos a nivel de documento (document-disjoint: true), con huella de dataset f6b223903a0de82723b7b4d653686734ccd0de0b9c07de62218b1877104b96af y SHA-256 de checkpoint fcd6b88b2270ef6f2c98ef06b891a5b5ee3995fe1ab6b3f73ba30d35baa8e189. La verificación independiente reporta PASS con reproducción de todas las puertas estrictas en un proceso nuevo. No se documentan número de tokens, composición del dataset ni uso de RLHF/DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Clasificación de relaciones pairwise entre entidades de layout documental (relation accuracy 0,967228 en held-out).
- Predicción de entidades documentales (entity accuracy 0,838298; macro-F1 0,474231), heredada del flagship congelado.
- Predicción de orden de lectura (Kendall tau 0,639207), también heredada y sin cambios.
- Fusión cross-modal de geometría, estadísticas OCR/PDF y estadísticas de recortes de imagen.
- Puerta de confianza fija sobre logits de relación para modular la contribución de la rama residual.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un motor OCR, ni un enlazador semántico de entidades, ni un parser PDF de producción.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación reproducible en layout documental: sirve como artefacto de referencia para replicar el protocolo de validación document-disjoint y la verificación en proceso limpio descritos en verification.json.
- Evaluación de ramas residuales sobre cabezas congeladas: permite estudiar cuánto mejora la precisión de relación al añadir características cross-modal sin reentrenar el flagship.
- Auditoría de metodología de benchmarks: el par evaluation.json/verification.json ejemplifica cómo documentar huellas de dataset, SHA-256 y reproducción de métricas para revisión por pares.
- Prototipado de post-procesado de relaciones en pipelines de digitalización: la rama puede integrarse aguas abajo de un extractor de entidades para refinar pares candidatos en documentos con estructura tabular.
- Análisis de sensibilidad a la puerta de confianza: al ser una puerta fija sobre logits congelados, es útil para experimentos controlados sobre calibración de relaciones.
- Docencia y formación en ML aplicado a documentos: el repositorio incluye config.json con el contrato de características, lo que facilita explicar la ingeniería de features por modalidad.

## Benchmarks y rendimiento

| Metrica | Flagship (antes) | Con rama residual (despues) |
|---|---|---|
| Entity accuracy | 0,838298 | 0,838298 |
| Entity macro-F1 | 0,474231 | 0,474231 |
| Reading-order Kendall tau | 0,639207 | 0,639207 |
| Relation accuracy | 0,961027 | 0,967228 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el recuento de elementos en safetensors es de 76.820, lo que sugiere un artefacto muy ligero, pero el tamaño real depende de la implementación Python del flagship congelado, no redistribuida en el repo (tamaño 0,0 GB).
- GPU recomendadas: no disponibles; por el tamaño del artefacto, cualquier GPU consumer reciente debería bastar para la rama residual, pero el flagship completo no se incluye como implementación ejecutable en el repo.
- Compatibilidad con GPU consumer: probablemente sí para la rama, no verificable para el pipeline completo.
- Opciones de despliegue: requiere la implementación Python del modelo DocFusion; no se ofrece despliegue en navegador (el autor lo indica explícitamente). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DocFusion cross-modal residual (este) | 76.820 elementos en safetensors | no aplica | Relaciones de layout documental | CDLA-Permissive-1.0 | Hugging Face, requiere implementación Python |
| DocFusion flagship (referencia del autor) | no disponible | no aplica | Layout documental completo | no disponible | Space del autor, sin cambios |
| LayoutLMv3 (alternativa de la categoría) | no disponible en la información | no aplica | Layout documental multimodal | no disponible en la información | no disponible en la información |
| Donut (alternativa de la categoría) | no disponible en la información | no aplica | Comprensión documental | no disponible en la información | no disponible en la información |

No se dispone de datos comparativos verificados en la información proporcionada para LayoutLMv3 ni Donut; se citan solo como categorías de referencia y sus cifras deben consultarse en sus fuentes originales.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts.
- No es un motor OCR, ni un enlazador semántico de entidades, ni un parser PDF de producción, según el propio autor.
- Solo se redistribuyen características numéricas derivadas de DocLayNet; no se redistribuyen imágenes, PDF ni texto OCR.
- La mejora reportada se limita a relation accuracy (+0,006201); entidad y orden de lectura no cambian porque sus cabezas están congeladas.
- El conjunto de validación es pequeño (18 documentos), lo que limita la generalización de las métricas.
- Requiere la implementación Python del modelo flagship, no incluida como despliegue ejecutable en el repositorio.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática; deben considerarse no disponibles.
- Licencia CDLA-Permissive-1.0: permite uso comercial con atribución, pero conviene revisar los términos completos antes de integrar en producción.
- El artefacto tiene 49 descargas y 0 likes, señal de adopción muy baja; no debe tratarse como componente estable.

## Enlaces

- Hugging Face: https://huggingface.co/husnainbinmunawar/docfusion-cross-modal-residual-experimental
- Research Lab del autor: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-04-docfusion
- DocLayNet (origen de los datos): no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
