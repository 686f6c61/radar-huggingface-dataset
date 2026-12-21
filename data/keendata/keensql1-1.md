# Keendata/KeenSQL1.1

## Resumen

KeenSQL1.1 es un agente Text-to-SQL de 9B parámetros desarrollado por Keendata, construido mediante ajuste fino completo (SFT) y aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-9B (9,41B parámetros). Su propósito es resolver consultas en lenguaje natural sobre bases de datos SQLite: recibe una pregunta, un esquema M-Schema de la base de datos y conocimiento externo opcional, y ejecuta hasta 8 llamadas a una herramienta SQLite de solo lectura para explorar el esquema antes de emitir una consulta `SELECT` o `WITH`.

El modelo es relevante porque demuestra que un ajuste fino específico con refuerzo (RFT) sobre un modelo de 9B puede superar al estado del arte en el benchmark BIRD dev (1.534 preguntas), alcanzando un 71,38% de exactitud con muestreo K=32 y un re-ranking mediante un LoRA evaluador del mismo modelo. La versión 1.1 es la congelación final de la línea KeenSQL 9B.

La arquitectura es un transformer multimodal Qwen3.5 (el componente visual se conserva del modelo base pero no se usa en inferencia). La longitud de contexto de inferencia configurada es de 32.768 tokens, con un presupuesto de prompt de 16.000 tokens. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (solo componente de texto en inferencia) |
| Parámetros totales | 9,41B (según model card; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de inferencia recomendada) |
| Tipos de cuantización | No disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único bf16, 18.819.722.392 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de 9,41B parámetros. El entrenamiento se realizó en dos fases: primero un ajuste fino supervisado de parámetros completos (SFT) denominado `hard2x`, con 2.829 trayectorias autogeneradas y 1 época (44 pasos); después un ajuste por refuerzo con GRPO (`p4`), usando un conjunto de entrenamiento de 786 preguntas, tamaño de lote B=8 y G=8 muestras por pregunta, tasa de aprendizaje 1e-6 y 80 pasos, tomando el checkpoint del paso 80 (`p4_step80`).

El modelo funciona como un agente con bucle de herramientas: dispone de una herramienta SQLite de solo lectura y puede realizar hasta 8 llamadas para inspeccionar el esquema y los datos antes de generar la consulta final. El repositorio incluye un paquete de prompts exacto (`prompts/v4.2.1/`) con system prompt, plantilla de usuario y dos ejemplos few-shot (16 mensajes), así como una plantilla de chat personalizada (`chat_template.jinja`) que elimina el bloque `think` del turno del asistente. También incluye un LoRA evaluador opcional (`judge/lora_step120/`, r=32, α=64, all-linear) para reordenar candidatos de autoconstancia. La evaluación solo se reproduce si se respetan exactamente la plantilla de chat, el paquete de prompts, el presupuesto de turnos y el formato de observaciones.

## Capacidades

- Generación de consultas SQL de solo lectura (`SELECT` / `WITH`) a partir de preguntas en lenguaje natural sobre SQLite.
- Bucle de agente con hasta 8 llamadas a herramienta SQLite de solo lectura para explorar el esquema antes de responder.
- Soporte de tool calling / function calling mediante el contrato de herramientas definido en el system prompt.
- Razonamiento multi-paso dentro del bucle de agente (inspección de esquema, verificación de columnas y valores, generación de SQL).
- Comprensión de esquemas en formato M-Schema (resúmenes de base de datos, tablas, columnas, descripciones, valores observados, claves foráneas).
- Integración de conocimiento externo opcional (campo `external_knowledge` en la plantilla de usuario).
- Autoconstancia mediante muestreo múltiple (K=8 o K=32) y re-ranking opcional con el LoRA evaluador.
- Capacidad multimodal heredada del modelo base (torre visual conservada), aunque no se utiliza en inferencia según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento activado (`enable_thinking` debe fijarse a `False`).

## Casos de uso

- **Análisis de datos conversacional en SQLite**: el modelo permite a analistas no técnicos formular preguntas en lenguaje natural sobre una base de datos SQLite y obtener consultas SQL válidas, explorando el esquema mediante hasta 8 llamadas a herramienta antes de responder.
- **Generación de SQL en pipelines de BI**: integrado vía API compatible con OpenAI (vLLM), puede servir consultas para cuadros de mando y herramientas de business intelligence que necesiten traducir preguntas a SQL sobre esquemas complejos con M-Schema.
- **Agentes de datos autónomos**: su bucle de herramienta SQLite de solo lectura lo hace adecuado para agentes que deben inspeccionar tablas, valores distintos y claves foráneas antes de construir una consulta, reduciendo errores de columna o tabla inexistente.
- **Evaluación y benchmarking Text-to-SQL**: el repositorio incluye el paquete de prompts y el LoRA evaluador para reproducir los resultados en BIRD dev, útil para equipos que investiguen técnicas de RFT y autoconstancia en generación de SQL.
- **Asistentes de consulta sobre bases de datos de solo lectura**: en entornos donde las consultas deben ser estrictamente `SELECT`/`WITH`, el contrato del system prompt restringe la salida a operaciones de lectura, lo que encaja en herramientas de consulta internas.
- **Generación asistida de consultas en IDE o notebooks**: desarrolladores que trabajan con SQLite pueden usar el modelo para traducir preguntas de negocio a SQL y validar el esquema con el bucle de herramienta antes de ejecutar.
- **Re-ranking de candidatos SQL**: el LoRA evaluador opcional permite reordenar múltiples candidatos generados por autoconstancia, útil en sistemas que priorizan precisión sobre latencia.

## Benchmarks y rendimiento

Resultados en BIRD dev (1.534 preguntas), según el script oficial de evaluación (`bird_evaluator/llm/src/evaluation.py`), con K como número de muestras por pregunta:

| Configuración | K=8 | K=32 |
|---|---:|---:|
| Qwen3.5-9B base, cero disparos | 67,73% | — |
| hard2x (solo SFT) | 68,51% | — |
| p4_step80 (generador de este repositorio), voto puro | 69,23% | 70,47% |
| p4_step80 + evaluador (configuración principal, step24) | 69,95% | 70,93% |
| p4_step80 + evaluador (configuración secundaria, step120, α=2,0) | 70,21% | 71,38% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos en bf16 ocupan aproximadamente 18,8 GB, por lo que se requiere al menos una GPU con ~24 GB de VRAM para cargar el modelo completo en bf16 sin cuantizar.
- GPU recomendadas: no se especifican en la model card; el script de lanzamiento de vLLM usa `--tensor-parallel-size 1` y `--gpu-memory-utilization 0.85`, lo que sugiere una GPU única de gama alta (por ejemplo, A100 40/80 GB, H100 o similar).
- Compatibilidad con GPU de consumo: no confirmada; una RTX 4090 (24 GB) podría alojar los pesos en bf16 con margen ajustado, pero no hay datos publicados de latencia ni de cuantización para confirmarlo.
- Opciones de despliegue: vLLM 0.24.0 con API compatible con OpenAI (configuración documentada: `--dtype bfloat16 --max-model-len 32768 --max-num-seqs 128 --max-num-batched-tokens 16384 --enable-chunked-prefill --enable-prefix-caching`). También es posible cargar con `transformers` (versión 5.9.0 o superior con soporte para `qwen3_5`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BIRD dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeenSQL1.1 (p4_step80 + evaluador) | 9,41B | 32.768 | 71,38% (K=32) | Apache 2.0 | Repositorio privado con token |
| Qwen3.5-9B base (cero disparos) | 9,41B | No disponible | 67,73% (K=8) | Apache 2.0 | Público |
| KeenSQL hard2x (solo SFT) | 9,41B | No disponible | 68,51% (K=8) | Apache 2.0 | No disponible como modelo independiente |

No se dispone de datos de otros modelos Text-to-SQL comparables en la información proporcionada.

## Limitaciones y advertencias

- **Dependencia estricta del protocolo de despliegue**: la precisión evaluada solo se reproduce usando la plantilla de chat incluida (`chat_template.jinja`), el paquete de prompts `prompts/v4.2.1/`, el presupuesto de 8 llamadas a herramienta y el formato de observaciones. Cambiar cualquiera de estos elementos reduce la exactitud de forma notable.
- **Plantilla de chat personalizada**: no debe sustituirse por la plantilla por defecto de Qwen3.5, que añade un bloque `think` vacío en el último turno del asistente y altera la distribución de entrenamiento.
- **Modo de razonamiento desactivado**: es obligatorio enviar `chat_template_kwargs={"enable_thinking": False}`; el modelo no fue entrenado para generar bloques `think`.
- **Solo inglés**: el único idioma declarado es inglés; no hay soporte documentado para otros idiomas, lo que limita su uso en consultas en castellano.
- **Dependencia del M-Schema**: el modelo no se conecta a la base de datos por sí mismo ni conoce el esquema si no se le proporciona en formato M-Schema; el script generador de M-Schema no está incluido en el repositorio.
- **Presupuesto de prompt**: el límite recomendado es de 16.000 tokens para system prompt, few-shot y mensaje de usuario; los esquemas grandes requieren compresión o recorte de tablas según la escalera documentada.
- **Repositorio privado**: la descarga requiere un token de Hugging Face con permisos de lectura; no es accesible públicamente sin autorización.
- **Riesgo de alucinación**: como modelo generativo de SQL, puede producir consultas sintácticamente válidas pero semánticamente incorrectas; el bucle de herramienta mitiga pero no elimina este riesgo.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y los datos de entrenamiento pueden tener condiciones adicionales que deben verificarse.
- **Recuento de parámetros sin verificar**: el tamaño de 9,41B proviene de la model card y no ha sido verificado de forma independiente.
- **Evaluación limitada a BIRD dev**: no hay resultados publicados en otros benchmarks ni en dominios distintos de SQLite.

## Enlaces

- Hugging Face: https://huggingface.co/Keendata/KeenSQL1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark BIRD: no se proporciona enlace en la información disponible.
- Repositorio de evaluación (`bird_evaluator/llm/src/evaluation.py`): no se proporciona enlace en la información disponible.
- Scripts de entrenamiento (`dataset/m_schema/generate_mschema.py`, `train_prompt/retoolsql_prompt/prompt_builder.py`): no se proporcionan enlaces en la información disponible.
