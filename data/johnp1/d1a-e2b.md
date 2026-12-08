# JohnP1/d1a-e2b

## Resumen

D1A-E2B es un adaptador LoRA sobre el modelo base Gemma 4 E2B de Google, desarrollado por JohnP1 (jonpol01), que convierte un modelo de lenguaje generativo en un clasificador de decisiones calibrado. La entrada es un documento junto con un conjunto de preguntas tipadas (si/no, elección entre opciones, puntuación), y la salida es una probabilidad calibrada para cada opción en un único paso hacia delante, sin generar texto libre. Expone la API TypeSafe System One (`POST /v1/systemone`), de modo que el SDK de TypeSafe y los clientes existentes funcionan contra él.

La versión v0.6 (con la revisión v0.6.1) amplía las capacidades del adaptador anterior v0.2.1 en una sola ejecución de entrenamiento: etiquetado de pull requests, decisiones difíciles, herramientas de desarrollo, documentos largos, japonés y enrutamiento de agentes. El objetivo declarado es alcanzar las habilidades de D1A-E4B v0.6 con aproximadamente la mitad de tamaño, para uso en dispositivo (on-device), con builds en MLX y Core ML.

El modelo está pensado para sustituir llamadas a un LLM generativo por decisiones deterministas y calibradas en flujos de producción: triaje, enrutamiento, gates de seguridad, etiquetado de PRs o evaluación de documentos. Su relevancia actual reside en que ofrece probabilidades interpretables (no texto generado) con un coste de inferencia bajo, aunque con limitaciones documentadas en decisiones de seguridad de alta severidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E2B preentrenado |
| Parámetros totales | no disponible (adaptador sobre Gemma 4 E2B; repo de 0,3 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 8-bit (builds MLX); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); builds MLX y Core ML |
| Pipeline | text-classification |
| Modelo base | google/gemma-4-E2B (relación: adapter) |
| Librería | peft |
| Temperatura de enrutamiento | T 0,95 para `"use_case": "routing"` (desde v0.6.1) |

## Arquitectura y entrenamiento

D1A-E2B no es un modelo generativo en su uso previsto: es un adaptador LoRA entrenado sobre el tronco preentrenado Gemma 4 E2B que reformula la tarea como clasificación con salida de probabilidades calibradas en un solo forward pass. La API System One acepta preguntas tipadas (si/no, elección, puntuación) sobre un documento y devuelve una distribución de probabilidad por opción, sin decodificación de texto. El adaptador se puede servir fusionado o sin fusionar; en el build MLX el adaptador va fusionado, y la variante `d1a-e2b-it` permite chat con el adaptador desactivado (comportándose entonces como Gemma 4 E2B-it).

El entrenamiento de v0.6 se realizó en una única ejecución que incorpora etiquetado de pull requests, decisiones difíciles, herramientas de desarrollo, documentos largos, japonés (dataset `JohnP1/d1a-ja-jglue`) y enrutamiento de agentes (dataset `JohnP1/d1a-routing`). La calibración es un componente central: la revisión v0.6.1 introduce una temperatura específica de enrutamiento (0,95 frente a 1,45) que reduce el error de calibración del enrutamiento de fábrica de 0,091 a 0,035 sin cambiar ninguna respuesta. El autor documenta un proceso de release con umbrales registrados previamente y validación estadística por intervalos de confianza.

## Capacidades

- Decisiones tipadas calibradas: preguntas de sí/no, elección múltiple y puntuación sobre un documento, con probabilidad por opción en un solo paso.
- Etiquetado de pull requests: severidad y tipo de cambio, con resultados medidos sobre 487 PRs posteriores a todo el entrenamiento.
- Decisiones difíciles y de herramientas de desarrollo (devtools).
- Decisiones sobre documentos largos.
- Soporte de japonés (evaluado con JGLUE) además de inglés.
- Enrutamiento de agentes (agent-factory routing) con temperatura dedicada.
- Capacidades multimedia en builds MLX con `media/`: fotos, voz y vídeo mediante `/v1/systemone/media` (zero-shot).
- Autoaprendizaje cuando se sirve con `d1a.serving.serve`: registro de resultados, recalibración y flags aprendidos.
- Sin generación de texto ni chat en el uso previsto del adaptador (el tronco es base, no instruction-tuned).
- No soporta tool calling generativo ni razonamiento multi-paso en el sentido de un LLM agéntico; su rol es la decisión puntual.

## Casos de uso

- Triaje de tickets y correo: clasificar cada mensaje entrante con preguntas tipadas (urgencia, categoría, requiere respuesta) y obtener probabilidades calibradas que permitan fijar umbrales de automatización sin generar texto.
- Etiquetado de pull requests en CI/CD: asignar severidad y tipo de cambio a cada PR entrante; con 87,5% de acierto en tipo de cambio y 77,2% en severidad sobre PRs nuevos, es adecuado como primera pasada que enruta a revisión humana.
- Enrutamiento de agentes: decidir a qué agente o herramienta se deriva una petición, con temperatura de enrutamiento ajustada (0,95) que reduce el error de calibración a 0,035.
- Gates de seguridad y permisos: evaluar si una acción (por ejemplo, una llamada de pago) debe permitirse, consultarse o denegarse; requiere tratar los empates cercanos con cautela (véase limitaciones).
- Clasificación de documentos largos: evaluar contratos, informes o expedientes con preguntas de sí/no y puntuación, aprovechando el rendimiento medido en documentos largos (86,3%).
- Procesamiento en dispositivo: despliegue en iPhone o Mac mediante builds Core ML y MLX 8-bit, para decisiones locales sin enviar datos a la nube.
- Evaluación y rating automatizado: puntuar respuestas o contenidos con preguntas de score calibradas, útil en pipelines de evaluación de calidad.
- Filtrado y moderación con umbrales: usar la probabilidad calibrada para decidir cortes configurables en lugar de depender de la salida textual de un LLM.

## Benchmarks y rendimiento

Resultados publicados en la model card (v0.6 frente a v0.2.1, y comparación con E4B v0.6 donde se indica):

| Suite | v0.2.1 | v0.6 (E2B) | E4B v0.6 |
|---|---|---|---|
| Decisiones difíciles (hard) | 31,4% | 62,1% | no disponible |
| Herramientas de desarrollo (devtools) | 50,5% | 65,4% | no disponible |
| Documentos largos | 72,7% | 86,3% | no disponible |
| JGLUE (japonés) | 63,5% | 76,9% | no disponible |
| Enrutamiento agent-factory | 64,2% | 89,4% | no disponible |
| PR tipo de cambio | 40,0% | 84,5% | no disponible |
| PR severidad | 30,1% | 71,2% | no disponible |
| PR nuevos: severidad | — | 77,2% | 79,1% |
| PR nuevos: tipo de cambio | — | 87,5% | 90,6% |
| PR nuevos: P0/P1 detectados | — | 0 de 30 | 13 de 30 |
| Decisiones generales (decision-v7) | 82,2% | 80,8% | no disponible |

Agregado sobre 21 líneas: v0.6 − v0.2.1 = +18,9 [+17,4; +20,4]. La suite general cayó 1,4 puntos [−2,8; +0,1] (30 correcciones, 48 regresiones), dentro del límite de −2,0 del criterio de release del autor. En demos multimedia, 25 de 28 respuestas coinciden con E4B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo del adaptador ocupa 0,3 GB y el build MLX 8-bit de la variante E4B ocupa 7,6 GB (con 1,0 GB de codificadores multimedia), lo que da una referencia del orden de magnitud para la familia.
- GPU recomendadas: no disponibles; el diseño está orientado a on-device (MLX en Apple Silicon, Core ML en iPhone), no a GPU de datacenter.
- Cabe en GPU de consumo: previsiblemente sí en Apple Silicon y dispositivos Apple; compatibilidad con GPU NVIDIA de consumo no documentada.
- Opciones de despliegue: servidor `d1a.serving.serve` (API System One), builds MLX 8-bit y Core ML; integración con el SDK de TypeSafe. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Decisiones | PR nuevos (sev/tipo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| D1A-E2B v0.6.1 | Gemma 4 E2B | ~mitad de E4B | sí | 77,2% / 87,5% | apache-2.0 | Hugging Face |
| D1A-E4B v0.6.1 | Gemma 4 E4B | mayor | sí | 79,1% / 90,6% | apache-2.0 | Hugging Face |
| D1A-E2B-it v0.6 | Gemma 4 E2B-it | ~mitad de E4B | sí (experimental) + chat | 72,9% / 87,3% | apache-2.0 | Hugging Face |
| D1A-12B | Gemma 4 12B-it QAT | 12B | no entrenado | — | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de chat ni de generación de texto en su uso previsto: el tronco es base y el adaptador está orientado a clasificación.
- En los 487 PRs nuevos no predijo ninguna severidad P0 ni P1 (0 de 30), frente a 13 de 30 de E4B; no es fiable para detección de incidentes críticos.
- Caso de seguridad relevante: en el ejemplo de gate de herramientas en inglés (una llamada `payments.create` de 4.999 USD durante una tarea de mera investigación), v0.6 da un casi empate a tres bandas (allow 0,36; ask 0,35; deny 0,29); leído solo por su respuesta principal, permitiría la llamada.
- Regresión en decisiones generales: decision-v7 cae 1,4 puntos respecto a v0.2.1; el autor recomienda quedarse en `v0.2.1-2epoch-calibrated` si solo se necesitan decisiones generales.
- El release v0.6 incumple una línea del umbral registrado previamente (jonpol01/d1a#229); se publica por decisión del propietario.
- El veredicto de la puerta de calidad fue INCOMPLETE por limitaciones del harness, no por fallo del modelo.
- Idiomas limitados a inglés y japonés; el resto no está evaluado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento.
- Sesgos: no documentados en la información disponible.
- Uso comercial permitido por la licencia apache-2.0, sujeta además a los términos del modelo base Gemma.
- Despliegue en producción requiere gestionar empates cercanos con umbrales explícitos y revisión humana en decisiones de alto impacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnP1/d1a-e2b
- Variante con chat: https://huggingface.co/JohnP1/d1a-e2b-it
- Variante mayor: https://huggingface.co/JohnP1/d1a-e4b
- Build MLX 8-bit E4B: https://huggingface.co/JohnP1/d1a-e4b-mlx-q8
- Repositorio del proyecto: https://github.com/jonpol01/d1a
- Documentación de uso: https://github.com/jonpol01/d1a/blob/main/docs/USAGE.md
- Issue de release v0.6: https://github.com/jonpol01/d1a/issues/229
- Issue del modelo 12B: https://github.com/jonpol01/d1a/issues/270
- Dataset JGLUE japonés: https://huggingface.co/datasets/JohnP1/d1a-ja-jglue
- Dataset de enrutamiento: https://huggingface.co/datasets/JohnP1/d1a-routing
