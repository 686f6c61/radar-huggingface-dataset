# gregrsea/HumpBack

## Resumen

HumpBack v2 es un proyecto publicado en Hugging Face bajo el identificador `gregrsea/HumpBack` que, pese a estar etiquetado en la plataforma como `text-generation`, no es un modelo de lenguaje con pesos entrenados. Se trata de un motor de memoria de creencias local ("local belief-memory engine") escrito en Python que emula de forma determinista un LLM congelado y cuantizado mediante un componente denominado `RuleCore`. El sistema combina SQLite, embeddings por hash, recuperación BM25 y un esquema de confianza en log-odds con volatilidad y decaimiento temporal.

El objetivo del proyecto es ofrecer un sustrato de memoria persistente y auditable para agentes o asistentes, con una API FastAPI y una interfaz web de un solo archivo, sin necesidad de descargar pesos de ningún modelo. Incorpora además módulos de metacognición (política de decisión y cálculo de ECE), resolución de conflictos entre creencias, expiración y olvido, un registro de habilidades con router, y un bucle de evolución multiobjetivo basado en genomas y fitness.

Su relevancia actual es acotada pero específica: sirve como banco de pruebas reproducible y determinista para estudiar memoria de largo plazo, gestión de hechos cambiantes y calibración de confianza en agentes, sin depender de inferencia de un LLM real. El repositorio ocupa 0.0 GB y no contiene pesos en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de memoria local determinista: emulador `RuleCore` de un LLM congelado y cuantizado, con SQLite, embeddings por hash, BM25 y confianza en log-odds |
| Parametros totales | No disponible (no es un modelo neuronal con pesos publicados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el emulador se describe como "frozen, quantized LLM", sin detalle de esquema) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no incluye pesos; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El sistema se organiza en módulos Python independientes. `humpback2/memory.py` actúa como orquestador (aprendizaje, recuperación, consulta, barrido de expiración, olvido y tamaño). `humpback2/belief_store.py` implementa el almacén de creencias sobre SQLite con índice BM25 y embeddings por hash, incluyendo resolución de conflictos, decaimiento y expulsión. `humpback2/confidence.py` gestiona la actualización en log-odds y su decaimiento. `humpback2/core.py` define la clase abstracta `Core` y el emulador determinista `RuleCore`. `humpback2/metacognition.py` aporta la política de decisión y el cálculo de ECE (Expected Calibration Error).

La recuperación combina señales según la fórmula `0.3 * cosine(vector) + 0.7 * BM25`, con pesos de fuente configurables en `config.SOURCE_WEIGHT` y un umbral efectivo `EFFECTIVE_THRESHOLD = 0.50`. La volatilidad de los hechos se modela en tres niveles: `static` (sin decaimiento), `slow` (365 días) y `fast` (2 días). Existen además módulos de habilidades (`skills.py` con registro, router y biblioteca verificada), multimodalidad (`multimodal.py`, con encoders de imagen, audio y vídeo en modo text-fallback), servidor (`server.py`, API JSON FastAPI y UI oscura) y un directorio `evolution/` con genoma, fitness y bucle multiobjetivo.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, dado que no hay un modelo neuronal entrenado en el repositorio. La innovación técnica destacable es la emulación determinista del comportamiento de un LLM congelado, lo que permite reproducibilidad exacta en experimentos de memoria y calibración.

## Capacidades

- Almacenamiento y recuperación de creencias locales en SQLite con indexación BM25 y embeddings por hash.
- Resolución de conflictos entre hechos, con decaimiento temporal y expulsión según volatilidad (`static`, `slow`, `fast`).
- Estimación de confianza en log-odds con seguimiento de volatilidad y decaimiento.
- Metacognición: política de decisión y cálculo de ECE para evaluar calibración.
- Registro de habilidades con router y biblioteca verificada.
- Encoders multimodales de imagen, audio y vídeo en modo text-fallback.
- API JSON sobre FastAPI e interfaz web oscura de un solo archivo.
- Bucle de evolución multiobjetivo con genoma y función de fitness.
- Evaluación mediante conjuntos estáticos, de hechos cambiantes, ocultos, ablaciones y evaluación de evolución.
- Generación de texto: no disponible como capacidad real; el emulador `RuleCore` no es un LLM entrenado.

## Casos de uso

- Banco de pruebas de memoria de largo plazo: el sistema permite reproducir experimentos de almacenamiento, recuperación y olvido de hechos con resultados deterministas, gracias a SQLite, BM25 y el emulador `RuleCore`, lo que facilita comparar configuraciones sin variabilidad de inferencia.
- Estudio de hechos cambiantes: los niveles de volatilidad (`static`, `slow` de 365 días y `fast` de 2 días) permiten simular cómo envejece la información y evaluar políticas de decaimiento y expulsión en escenarios controlados.
- Evaluación de calibración de confianza: el módulo `metacognition.py` calcula ECE y aplica una política de decisión, útil para investigar cómo un agente debería abstenerse o responder según su confianza en log-odds.
- Ablaciones de sistemas RAG: `baselines.py` incluye configuraciones sin memoria, RAG plano y sistema completo, lo que permite medir la contribución de cada componente (BM25, embeddings por hash, resolución de conflictos) en un pipeline reproducible.
- Prototipado de agentes con habilidades: el registro y router de `skills.py` sirven para probar enrutamiento de habilidades verificadas y flujos multi-paso antes de integrarlos con un LLM real.
- Servicio local de memoria para asistentes: la API FastAPI en `humpback2/server.py` puede desplegarse en `127.0.0.1:8000` como backend de memoria persistente para un asistente, con una UI oscura incluida para inspección manual.
- Investigación en evolución de políticas: el directorio `evolution/` con genoma, fitness y bucle multiobjetivo permite experimentar con optimización evolutiva de parámetros del sistema (umbrales, pesos de recuperación, volatilidades).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un script `evaluate.py` y un directorio `benchmarks/` con conjuntos estáticos, de hechos cambiantes, ocultos, ablaciones y evaluación de evolución, pero la model card no reporta cifras concretas de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el sistema no carga pesos de un LLM y ejecuta un emulador determinista en CPU.
- GPU recomendadas: no aplica; no se requiere GPU. Cualquier CPU capaz de ejecutar Python, SQLite y FastAPI es suficiente.
- GPU de consumo: no aplica; el proyecto está pensado para ejecutarse en local sin acelerador.
- Opciones de despliegue: ejecución directa con `python run.py` (construcción y evaluación), `python evaluate.py` (suite completa de benchmarks), `python -m pytest tests/` (pruebas) y servidor con `python -m uvicorn humpback2.server:app --host 127.0.0.1 --port 8000`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este sistema.
- Latencia y throughput: no disponibles. Al ser un emulador determinista sobre SQLite y BM25, la latencia dependerá del tamaño del almacén de creencias y del índice, sin cifras publicadas.

## Comparativa con modelos similares

No disponible. HumpBack v2 no es un modelo de lenguaje con parámetros y pesos comparables a otros LLMs; es un motor de memoria y emulación determinista. Como referencia cualitativa frente a enfoques de memoria para agentes:

| Sistema | Naturaleza | Pesos publicados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HumpBack v2 | Motor de memoria local + emulador `RuleCore` | No | No disponible | MIT | Hugging Face (`gregrsea/HumpBack`) |
| RAG plano (baseline incluido) | Recuperación sin memoria persistente | No aplica | No disponible | MIT (en el repo) | Incluido en `baselines.py` |
| Sistema completo (baseline incluido) | Memoria + BM25 + embeddings + confianza | No aplica | No disponible | MIT (en el repo) | Incluido en `baselines.py` |

## Limitaciones y advertencias

- No es un LLM: el componente `RuleCore` es un emulador determinista de un LLM congelado y cuantizado, por lo que no debe esperarse generación de texto abierta, razonamiento general ni capacidades de código o matemáticas propias de un modelo neuronal.
- Sin pesos ni arquitectura neuronal publicada: el repositorio ocupa 0.0 GB y no incluye safetensors, GGUF ni checkpoints; la etiqueta `text-generation` de Hugging Face puede inducir a confusión.
- Idioma: solo se declara inglés (`en`); no hay soporte multilingüe documentado.
- Multimodalidad limitada: los encoders de imagen, audio y vídeo operan en modo text-fallback, sin procesamiento nativo de esas modalidades.
- Sesgos: no disponibles; al no haber un modelo entrenado con datos, no se documentan sesgos de corpus, pero el comportamiento depende por completo de las reglas y del contenido almacenado por el usuario.
- Alucinación: el riesgo no proviene de un LLM, sino de la calidad de las creencias almacenadas y de la política de resolución de conflictos; conviene auditar el almacén SQLite en producción.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas.
- Madurez: el proyecto tiene 0 descargas y 1 like en el momento de la consulta, con fechas de creación y actualización en 2026; no hay evidencia de adopción ni de soporte a largo plazo.
- Dependencias de producción: requiere FastAPI, Uvicorn y las dependencias de `requirements.txt`; no se documentan garantías de escalabilidad ni de concurrencia del almacén SQLite.

## Enlaces

- Hugging Face: https://huggingface.co/gregrsea/HumpBack
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
