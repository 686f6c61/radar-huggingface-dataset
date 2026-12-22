# HyperionGrayAI/cybermodels-owasp-appsec-deep

## Resumen

HyperionGrayAI/cybermodels-owasp-appsec-deep (v0.4) es un adaptador LoRA de tipo PEFT orientado a seguridad defensiva, especializado en la guía OWASP WSTG (Web Security Testing Guide) y en defensa de aplicaciones web. Lo desarrolla Hyperion Gray y se construye sobre el modelo base Qwen/Qwen3-Coder-Next, con licencia Apache 2.0 y alcance estrictamente defensivo.

El adaptador se entrena mediante una técnica que el autor denomina GPUless native averaged MeZO + pTPU VNNI, con adaptación sparse de rango 8 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación. El repositorio incluye el adaptador en safetensors, la configuración PEFT, un índice SQLite FTS5 de referencias offline y los resultados exactos de evaluación held-out.

Es relevante ahora porque propone un patrón de especialización en dominio muy barato en cómputo (entrenamiento sin GPU, adaptador de rango bajo) aplicado a un caso de seguridad defensiva, con evaluación explícita de fuga de datos y métricas reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; rango 8, adaptación sparse de `lm_head` |
| Parametros totales | No disponible (el adaptador no declara recuento; el modelo base Qwen3-Coder-Next no especifica cifra en la información disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; incluye references.sqlite (índice FTS5) y eval/scores.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 sobre el modelo base Qwen/Qwen3-Coder-Next, con adaptación sparse aplicada a la capa `lm_head`. El entrenamiento se realizó con la técnica propietaria del autor "GPUless native averaged MeZO + pTPU VNNI", es decir, optimización sin memoria de primer orden (MeZO, zeroth-order optimization) ejecutada sin GPU y con instrucciones VNNI sobre pTPU. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

El alcance temático es la guía OWASP WSTG y la defensa de aplicaciones web: autenticación, sesiones, control de acceso, remediación de inyección, SSRF y XXE, y endurecimiento de CSP/CORS. El autor declara ausencia de fuga de pasajes entre los conjuntos de entrenamiento y de evaluación held-out, y distribuye un índice SQLite FTS5 con referencias offline para recuperación aumentada (RAG) local.

## Capacidades

- Generación de texto en inglés orientada a conocimiento de seguridad defensiva y OWASP WSTG.
- Remediación y explicación de vulnerabilidades web: autenticación, sesiones, control de acceso, inyección, SSRF, XXE.
- Endurecimiento de cabeceras y políticas: CSP y CORS.
- Integración con recuperación offline mediante el índice SQLite FTS5 incluido (patrón RAG local sin dependencias de red).
- Especialización de dominio sobre un modelo base orientado a código (Qwen3-Coder-Next), por lo que hereda capacidades de generación de código del base.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Revisión de código de aplicaciones web: el adaptador puede señalar patrones de autenticación o sesión inseguros y proponer remediaciones basadas en OWASP WSTG, aprovechando el conocimiento de dominio inyectado por el LoRA.
- Asistente de hardening de cabeceras: generar y explicar configuraciones de CSP y CORS ajustadas al contexto de la aplicación, con referencias del índice FTS5 local.
- Formación y concienciación en seguridad: responder preguntas técnicas sobre control de acceso, inyección, SSRF y XXE con base en la guía WSTG, en un entorno offline.
- Pipeline de análisis estático asistido: combinar el adaptador con el índice de referencias para enriquecer hallazgos de escáneres con explicaciones y remediaciones concretas.
- Documentación de seguridad interna: redactar guías de remediación y checklists de pruebas de penetración defensivas a partir de los pasajes recuperados por FTS5.
- Despliegue en entornos sin GPU: al entrenarse con MeZO sin GPU y ser un adaptador de rango bajo, es adecuado para laboratorios y equipos con recursos limitados que necesiten un especialista de dominio ligero.

## Benchmarks y rendimiento

Resultados held-out publicados por el autor (sin fuga de pasajes entre train y test):

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2014 | 39.37% | 39.62% | 3.328 | 3.301 |
| Con recuperación FTS5 (`test-rag`) | 2807 | 85.25% | 86.28% | 0.821 | 0.757 |

La mejora del LoRA sobre el base es marginal en Top-1 (0.25 puntos en closed, 1.03 puntos en RAG) y algo mayor en NLL (0.027 y 0.064 respectivamente). El salto principal proviene de la recuperación FTS5, que eleva el Top-1 de ~39% a ~85-86%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3-Coder-Next y de la cuantización elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el adaptador es ligero (repo de 0.0 GB), pero el modelo base condiciona el requisito real.
- Opciones de despliegue: PEFT (librería declarada); el resto de servidores (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el propio autor publica otros adaptadores del catálogo HyperionGrayAI/cybermodels (v0.4), pero no se incluyen sus métricas en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-owasp-appsec-deep | No disponible (LoRA rango 8 sobre Qwen3-Coder-Next) | No disponible | Top-1 86.28% con RAG FTS5 (held-out) | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; no se declara soporte multilingüe.
- El alcance es estrictamente defensivo; el autor advierte que no cubre usos ofensivos.
- La mejora del LoRA sobre el modelo base es pequeña en las métricas publicadas; la mayor parte del rendimiento proviene de la recuperación FTS5, por lo que el adaptador debe usarse junto con el índice de referencias para aprovechar su valor.
- Riesgo de alucinación no cuantificado; no se publican tasas de error fuera de las condiciones de evaluación descritas.
- No se especifican parámetros totales, contexto ni requisitos de hardware, lo que dificulta la planificación de producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Coder-Next, que puede tener términos propios.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-owasp-appsec-deep
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
