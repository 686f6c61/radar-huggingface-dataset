# HyperionGrayAI/cybermodels-memory-safety-2.4t

## Resumen

HyperionGrayAI/cybermodels-memory-safety-2.4t (v0.3) es un adaptador LoRA de especialización en seguridad defensiva de la memoria para C, C++ y Rust, desarrollado por Hyperion Gray sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. El adaptador se centra en detección de vulnerabilidades, idioms seguros, sanitizers y hardening de compiladores para programación de sistemas con garantías de seguridad de memoria.

El entrenamiento se realizó con una técnica denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptación sparse de rango 4 sobre `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y evaluación. El paquete incluye el adaptador PEFT (`adapter_model.safetensors`), un índice de referencia offline en SQLite FTS5 (`references.sqlite`), puntuaciones de evaluación held-out y metadatos de procedencia (`release.json`).

Es relevante porque propone un flujo de especialización de bajo coste (entrenamiento sin GPU mediante MeZO y pTPU) aplicado a un dominio técnico acotado, con evaluación RAG explícita que separa el rendimiento closed-book del rendimiento con recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer `hyperiongray/qwennifer-flash-2.4t`; adaptación sparse de rango 4 en `lm_head` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no detalla su tamaño en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo PEFT que se aplica sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. La adaptación se limita a una modificación sparse de rango 4 sobre la capa `lm_head`, lo que implica un número muy reducido de parámetros entrenables y un coste de almacenamiento mínimo (el tamaño del repositorio figura como 0.0 GB).

El entrenamiento se describe como "GPUless native averaged MeZO + pTPU VNNI": optimización sin memoria de gradiente mediante MeZO (Zero-Order optimization) con promediado nativo y ejecución sobre pTPU con instrucciones VNNI. El autor indica que no hubo fuga de pasajes entre los conjuntos de entrenamiento y de evaluación held-out. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El paquete incluye un índice de referencia offline en SQLite FTS5 (`references.sqlite`) para recuperación de pasajes en tiempo de inferencia.

## Capacidades

- Generación de texto en inglés orientada a conocimiento técnico de seguridad defensiva.
- Detección de vulnerabilidades de seguridad de memoria en C, C++ y Rust.
- Recomendación de idioms seguros y patrones de programación memory-safe.
- Conocimiento sobre sanitizers (por ejemplo, ASan, UBSan) y hardening de compiladores.
- Soporte de flujo RAG mediante el índice FTS5 incluido (`references.sqlite`), que mejora la precisión en preguntas con recuperación de pasajes.
- Especialización de dominio acotada: seguridad defensiva y ingeniería de sistemas; no se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Revisión de código en C y C++ para detectar patrones de desbordamiento de buffer, use-after-free y dobles liberaciones: el adaptador aporta conocimiento específico de vulnerabilidades de memoria y puede integrarse en pipelines de análisis estático asistido por LLM.
- Asistencia en migración de código C/C++ a Rust: el modelo puede sugerir equivalentes seguros y señalar construcciones que requieren `unsafe` y por qué.
- Consulta técnica con recuperación documental: usando el índice FTS5 incluido, el sistema puede responder preguntas sobre sanitizers y flags de hardening recuperando primero pasajes relevantes y generando después la respuesta.
- Formación y concienciación en seguridad: generación de explicaciones sobre clases de vulnerabilidad de memoria y su mitigación para equipos de desarrollo.
- Configuración de toolchains de compilación endurecida: recomendaciones sobre flags de compilador y opciones de sanitizers en proyectos de sistemas.
- Base para especializaciones adicionales: al ser un adaptador LoRA sobre un modelo base compartido, puede combinarse o sustituirse por otros adaptadores de la familia Cybermodels para cubrir dominios de seguridad distintos.
- Evaluación comparativa de técnicas de entrenamiento sin GPU: el paquete incluye `eval/scores.json` y `release.json`, lo que permite reproducir y auditar la metodología MeZO + pTPU.

## Benchmarks y rendimiento

Evaluación held-out con cero fuga de pasajes entre train y test, según la model card:

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 251 | 48.21% | 49.40% | 3.258 | 3.084 |
| Con recuperación FTS5 (`test-rag`) | 647 | 77.28% | 78.21% | 1.374 | 1.312 |

La mejora del adaptador sobre el base es moderada en Top-1 (aproximadamente +1.2 puntos en ambas condiciones) y algo mayor en NLL (reducción de 0.174 en closed y 0.062 en RAG). El salto principal de rendimiento proviene de la recuperación FTS5, que eleva el Top-1 de ~48-49% a ~77-78%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `qwennifer-flash-2.4t`, cuyas especificaciones no se detallan en la información proporcionada. El adaptador LoRA en sí ocupa un espacio mínimo (repo de 0.0 GB).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el entrenamiento se realizó sin GPU (GPUless), pero la inferencia requiere cargar el modelo base.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, este adaptador se diferencia de otros modelos de seguridad por ser un LoRA de dominio acotado sobre un modelo base compartido, con evaluación RAG explícita y entrenamiento sin GPU, pero no hay cifras de parámetros, contexto ni benchmarks de alternativas para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cybermodels-memory-safety-2.4t | no disponible (LoRA sobre base) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre seguridad defensiva de memoria en C, C++ y Rust; fuera de ese ámbito el rendimiento no está garantizado.
- Solo inglés: no se documenta soporte multilingüe.
- Riesgo de alucinación en recomendaciones técnicas de seguridad: el Top-1 en modo closed-book es de 49.40%, por lo que conviene usar siempre la variante con recuperación FTS5 (78.21%) y validar las salidas.
- Requiere el modelo base `hyperiongray/qwennifer-flash-2.4t` para funcionar; el adaptador no es autónomo.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base, no detallada en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción.
- No se documentan longitudes de contexto, cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue.
- El entrenamiento GPUless con MeZO y pTPU es una metodología poco extendida; conviene auditar `eval/scores.json` y `release.json` antes de adoptarla en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-memory-safety-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: `hyperiongray/qwennifer-flash-2.4t` (referenciado en la model card; no se proporciona URL directa)
