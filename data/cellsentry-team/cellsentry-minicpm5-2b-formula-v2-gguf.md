# cellsentry-team/cellsentry-minicpm5-2b-formula-v2-GGUF

## Resumen

CellSentry MiniCPM5 Formula Review v2 es un ajuste fino (finetune) del modelo base `openbmb/MiniCPM5-2B`, publicado por el equipo cellsentry-team como un artefacto de compatibilidad y recuperación de una línea base histórica para la auditoría de fórmulas de hoja de cálculo. No es un modelo de propósito general: es un revisor generativo de alertas de fórmulas que, dada una regla, una dirección de celda, una hoja, una fórmula, un hallazgo (finding) y contexto de negocio, emite un juicio estructurado en JSON sobre si el hallazgo de la regla constituye un error real. El modelo se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M, con pesos ya fusionados, de modo que no requiere descargar el modelo base ni un adaptador por separado.

El modelo tiene 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) y se apoya en la arquitectura del MiniCPM5-2B, aunque la model card no detalla sus características internas. Su relevancia actual es acotada y deliberadamente marcada como "legacy-baseline": el autor indica que los nuevos repositorios independientes basados en mmBERT no sustituyen automáticamente esta línea base, y que el artefacto se mantiene para compatibilidad y recuperación de un protocolo histórico concreto (llama.cpp b11429, contexto de 1024 tokens, temperatura 0, máximo de 420 tokens y modo de razonamiento desactivado).

La publicación incluye datos de evaluación honestos pero limitados: la precisión de descarte bruto sobre un conjunto externo es del 75,6% (65/86), con 21 errores reales descartados incorrectamente, y una puerta conservadora seleccionada sobre validación alcanza el 77,3% (58/75) con 17 descartes inseguros y una cobertura del 12,9%, sin llegar al objetivo del 95%. El modelo se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openbmb/MiniCPM5-2B; detalles internos no disponibles) |
| Parametros totales | 2.516.756.480 (aprox. 2,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (contexto de prueba histórico documentado) |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada) |
| Idiomas soportados | zh (chino), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `cellsentry-minicpm5-2b-cancel2-q4_k_m.gguf`, 1.561.314.592 bytes) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint `openbmb/MiniCPM5-2B` en la revisión `f97400052a43d642bbc6e9975e2397e3ae6a6b52`. Según la model card, se seleccionó el paso de entrenamiento 340 de la "fórmula v2", se fusionaron los pesos y se cuantizó a Q4_K_M. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla si el modelo base emplea atención lineal, decodificación especulativa u otras innovaciones arquitectónicas.

La model card sí documenta el protocolo de inferencia histórico: llama.cpp b11429, contexto de 1024 tokens, una sola petición/hallazgo por invocación, temperatura 0, `max_tokens` de 420 y razonamiento desactivado (`enable_thinking=false`), usando la plantilla de chat embebida y el mensaje de sistema "You are a spreadsheet formula auditor.". El modelo debe devolver un array JSON de un solo objeto con los campos `cellAddress`, `ruleId`, `isValid`, `adjustedConfidence` y `reasoning`. El autor advierte explícitamente que `isValid=true` significa que el hallazgo de la regla es un error real (no que la fórmula sea válida) y que las puntuaciones de confianza no están calibradas.

## Capacidades

- Generación de texto orientada a una tarea muy específica: revisión generativa de alertas de fórmulas de hoja de cálculo.
- Emisión de salida estructurada en JSON con un esquema fijo de cinco campos.
- Razonamiento acotado de un solo paso sobre evidencia proporcionada (regla, dirección, hoja, fórmula, hallazgo, confianza de la regla y contexto de negocio).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el protocolo documentado es de una finding por petición).
- Capacidades multilingües: limitadas a chino e inglés según los metadatos; no se documenta calidad por idioma.
- Capacidades especiales: modo de razonamiento (thinking) presente pero desactivado en el protocolo histórico; no se documenta visión ni audio.
- No es un modelo de extracción general ni de detección de PII, según aclara el autor.

## Casos de uso

- Auditoría de fórmulas en hojas de cálculo: dado un hallazgo de una regla (por ejemplo, una referencia circular o un rango inconsistente), el modelo emite un juicio JSON sobre si el hallazgo es un error real, integrándose en un pipeline de revisión de libros de trabajo.
- Triaje de falsos positivos en herramientas de linting de hojas de cálculo: el modelo revisa alertas generadas por reglas deterministas y propone un descarte conservador, siempre que la aplicación valide el JSON y no descarte hallazgos de forma silenciosa ante errores o truncamientos.
- Revisión asistida en entornos de compatibilidad: al ser un artefacto de recuperación de una línea base histórica, sirve para reproducir el comportamiento del protocolo original en sistemas que dependen de él.
- Verificación de consistencia de reglas de negocio: con contexto de negocio en la petición, el modelo puede razonar sobre si una fórmula incumple una regla concreta en una hoja determinada.
- Despliegue local con llama.cpp: al distribuirse como GGUF Q4_K_M de 1,56 GB, puede ejecutarse en entornos con recursos limitados usando llama.cpp, sin necesidad de infraestructura de GPU dedicada.
- Evaluación comparativa de líneas base: útil como referencia para comparar frente a los nuevos artefactos mmBERT del mismo proyecto, aunque el autor advierte que estos no lo sustituyen automáticamente.
- Generación de explicaciones breves (`reasoning`) para acompañar cada decisión de auditoría, facilitando la revisión humana posterior.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision de descarte bruto (external580) | 65/86 = 75,6% (21 errores reales descartados incorrectamente) |
| Puerta conservadora seleccionada en validacion | 58/75 = 77,3% (17 descartes inseguros, cobertura 12,9%) |
| Objetivo de precision externa del 95% | No alcanzado |
| Regresion original180 | 164/180 (frente a 170/180 de v1) |

El autor indica que no se ejecutó ningún benchmark de modelo nuevo en esta publicación y que los resultados sintéticos no constituyen una validación independiente sobre libros de trabajo reales. La puerta conservadora es lógica de aplicación separada del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 1.561.314.592 bytes (aproximadamente 1,56 GB); con overhead de contexto de 1024 tokens, la huella en memoria es de unos 2 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con al menos 2-3 GB de memoria libre podría alojarlo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050); el autor no confirma modelos concretos.
- Opciones de despliegue: llama.cpp (runtime histórico b11429); no se documentan vLLM, TGI, Ollama ni otros.
- Latencia y throughput estimados: no disponible.
- Inferencia en móvil: el autor declara explícitamente que no se hace ninguna afirmación al respecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cellsentry-minicpm5-2b-formula-v2-GGUF | 2,5 mil millones | 1024 | Auditoría de fórmulas (GGUF Q4_K_M) | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-2B (base) | 2,5 mil millones | no disponible | Modelo de propósito general | no disponible en la información | Hugging Face |
| Artefactos mmBERT de CellSentry | no disponible | no disponible | Clasificación (según la model card) | no disponible | Hugging Face |

La información disponible no permite comparar rendimiento numérico con alternativas de la misma categoría; no se han publicado benchmarks comparativos.

## Limitaciones y advertencias

- El modelo es un artefacto "legacy-baseline" de compatibilidad, no una versión recomendada para nuevos desarrollos.
- La precisión de descarte no alcanza el objetivo del 95%: 21 errores reales fueron descartados incorrectamente en la evaluación externa bruta.
- Las puntuaciones de confianza no están calibradas; no deben usarse como probabilidades.
- `isValid=true` significa que el hallazgo es un error real, no que la fórmula sea válida; una interpretación errónea invierte el significado de la salida.
- Los errores, truncamientos o evidencia ausente no deben provocar el descarte silencioso de hallazgos; la aplicación debe validar el JSON y las identidades.
- La validación se basa en resultados sintéticos y no constituye una validación independiente sobre libros de trabajo reales.
- Idiomas limitados a chino e inglés; no se documenta calidad en castellano.
- Contexto de 1024 tokens y una sola finding por petición limitan su uso en escenarios más amplios.
- No es un modelo de extracción general ni de detección de PII.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías de idoneidad para producción.
- No se declara soporte de inferencia en móvil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cellsentry-team/cellsentry-minicpm5-2b-formula-v2-GGUF
- Model card histórica fija: https://huggingface.co/OriginTone/cellsentry-minicpm5-2b-formula-v2-GGUF/blob/989a466c0568703d9016c9493d4afd42ac5437ce/README.md
- Página del proyecto CellSentry: https://github.com/almax000/cellsentry
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
