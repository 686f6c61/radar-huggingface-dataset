# HyperionGrayAI/cybermodels-k8s-containers-2.4t

## Resumen

HyperionGrayAI/cybermodels-k8s-containers-2.4t (v0.4) es un adaptador LoRA de especialización en seguridad defensiva y conocimiento técnico de Kubernetes y runtimes de contenedores, publicado por Hyperion Gray. No es un modelo base completo: se distribuye como adaptador PEFT (rank-8 sobre `lm_head`) que se aplica sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, un modelo de generación de texto orientado a inglés.

El adaptador está entrenado con una técnica denominada "GPUless native averaged MeZO + pTPU VNNI", que según el autor permite el ajuste sin GPU dedicada y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación. El alcance declarado es estrictamente defensivo: Pod Security Standards, RBAC de mínimo privilegio, sandboxing en Linux, NetworkPolicies y verificación de cadena de suministro de imágenes.

Su relevancia es limitada pero específica: es un ejemplo de adaptador de dominio muy acotado, con evaluación held-out publicada y un índice de referencia offline en SQLite FTS5 incluido en el repositorio, lo que facilita reproducir el flujo RAG que el autor reporta. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0.0 GB, por lo que la disponibilidad real de artefactos debe verificarse directamente en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer base `hyperiongray/qwennifer-flash-2.4t`; rank-8 sparse sobre `lm_head` |
| Parametros totales | No disponible (el adaptador no declara recuento; el modelo base se denomina "2.4t" pero no se especifica si son parámetros totales o activos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la evaluación usa ventanas de 236 y 512 tokens, pero no se declara el contexto máximo del base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT); incluye `references.sqlite` (índice FTS5), `eval/scores.json` y `release.json` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 con adaptación dispersa sobre la capa `lm_head`, empaquetado en formato PEFT. El modelo base declarado es `hyperiongray/qwennifer-flash-2.4t`, del que no se proporcionan detalles de arquitectura interna (número de capas, dimensión, tipo de atención o si emplea mezcla de expertos) en la información disponible.

El entrenamiento se describe como "GPUless native averaged MeZO + pTPU VNNI": MeZO (zeroth-order optimization) con promediado nativo y aceleración pTPU con instrucciones VNNI, lo que sugiere un ajuste de orden cero sin retropropagación completa y ejecutado sobre hardware sin GPU dedicada. El autor afirma que no hay fuga de pasajes entre los splits de entrenamiento y held-out, y publica las puntuaciones exactas de evaluación en `eval/scores.json`. No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés sobre temas de seguridad defensiva y sistemas.
- Conocimiento especializado en Kubernetes y runtimes de contenedores: Pod Security Standards, RBAC de mínimo privilegio, sandboxing en Linux, NetworkPolicies y verificación de cadena de suministro de imágenes.
- Integración con recuperación aumentada (RAG) mediante el índice SQLite FTS5 incluido (`references.sqlite`), que permite recuperar pasajes de referencia offline.
- Evaluación con dos condiciones: pregunta cerrada (`test-closed`) y con recuperación FTS5 (`test-rag`).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.

## Casos de uso

- Auditoría de manifiestos de Kubernetes: el adaptador puede responder preguntas sobre configuración de Pod Security Standards y señalar desviaciones respecto a políticas restrictivas, usando el índice FTS5 para citar la referencia correspondiente.
- Revisión de políticas RBAC: dado un conjunto de roles y bindings, el modelo puede explicar por qué una asignación viola el principio de mínimo privilegio y proponer una alternativa más restrictiva.
- Generación de NetworkPolicies: a partir de una descripción de flujos permitidos entre servicios, el modelo puede redactar borradores de políticas de red y justificar cada regla con pasajes recuperados del índice.
- Endurecimiento de runtimes de contenedores: consultas sobre configuración de sandboxing en Linux (seccomp, AppArmor, capabilities) para equipos de plataforma que preparan guías internas.
- Verificación de cadena de suministro de imágenes: asistencia en la definición de controles de firma y procedencia de imágenes dentro de un pipeline de CI/CD, con el modelo como capa de consulta documental.
- Base para un asistente interno de seguridad defensiva: desplegado junto con el índice SQLite FTS5 en un entorno aislado, responde consultas del equipo de operaciones sin depender de servicios externos.
- Evaluación comparativa de adaptadores de dominio: el repositorio publica `eval/scores.json` con condiciones cerradas y RAG, lo que permite reproducir la metodología y comparar con otros adaptadores del mismo autor.

## Benchmarks y rendimiento

El autor publica una evaluación held-out con dos condiciones y métricas de Top-1 y NLL (log-verosimilitud negativa):

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 236 | 41.53% | 42.37% | 3.786 | 3.435 |
| Con recuperación FTS5 (`test-rag`) | 512 | 67.77% | 69.53% | 2.157 | 1.999 |

La mejora del adaptador sobre el base es modesta en Top-1 (+0.84 puntos en `test-closed`, +1.76 puntos en `test-rag`) y algo mayor en NLL (−0.351 y −0.158 respectivamente). El salto principal proviene de la recuperación FTS5, no del ajuste LoRA. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un adaptador LoRA sobre un modelo base denominado "2.4t", el requisito real depende por completo del base, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer el tamaño del modelo base.
- Opciones de despliegue: el artefacto es un adaptador PEFT, por lo que requiere cargar el base `hyperiongray/qwennifer-flash-2.4t` y aplicar el adaptador con la librería `peft`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- El entrenamiento se describe como "GPUless" (MeZO + pTPU VNNI), pero eso aplica al ajuste, no a la inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el adaptador se aplica sobre `hyperiongray/qwennifer-flash-2.4t`, pero no se han publicado especificaciones de ese base ni de alternativas de la misma categoría (adaptadores LoRA de seguridad defensiva sobre modelos de generación de texto) en el material disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-k8s-containers-2.4t | No disponible (adaptador LoRA rank-8) | No disponible | Top-1 42.37% / 69.53% (held-out propio) | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autónomo: sin el base `hyperiongray/qwennifer-flash-2.4t` no es funcional.
- El alcance es estrictamente defensivo y limitado a Kubernetes, contenedores y hardening; fuera de ese dominio el adaptador no aporta ventaja sobre el base.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Las mejoras medidas sobre el base son pequeñas (menos de 2 puntos de Top-1); la mayor parte del rendimiento en `test-rag` proviene de la recuperación FTS5.
- El modelo base se denomina "2.4t", pero no se aclara si se refiere a parámetros totales, activos o a otra convención; esto impide estimar requisitos de hardware con fiabilidad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual fuera del conjunto held-out propio, y el conjunto de evaluación es pequeño (236 y 512 tokens), lo que limita la generalización de las métricas.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base, que no se detalla en la información disponible.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0.0 GB, lo que sugiere que los artefactos pueden no estar efectivamente publicados o que el repo está vacío; conviene comprobarlo antes de integrarlo en producción.
- La fecha de creación indicada (2026-12-22) es posterior a la fecha habitual de consulta; debe verificarse la procedencia en `release.json`.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-k8s-containers-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
