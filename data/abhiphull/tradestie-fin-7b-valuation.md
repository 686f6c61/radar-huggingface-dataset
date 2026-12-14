# abhiphull/Tradestie-Fin-7B-Valuation

## Resumen

Tradestie-Fin-7B-Valuation es un ajuste fino del modelo Qwen2.5-7B-Instruct orientado a finanzas cuantitativas, ingeniería de pagos de opciones y llamadas a herramientas financieras estructuradas. Lo desarrolla Tradestie, una plataforma de herramientas de análisis financiero, y se distribuye con licencia Apache-2.0. El modelo parte de los 7.615.616.512 parámetros del Qwen2.5-7B-Instruct original y se entrena en dos fases: un SFT de tipo assistant-only completion con contexto de 8192 tokens y una segunda fase de optimización por preferencias directas (DPO).

El problema que aborda es la falta de fiabilidad aritmética y de disciplina de régimen en los LLM generalistas aplicados a opciones: el modelo base tiende a alucinar rentabilidades con dos decimales y a ignorar guardarraíles institucionales como la prohibición de abrir cortos en fases de capitulación. Tradestie corrige esto mediante entrenamiento específico para calcular con exactitud net debit/credit, breakeven, max profit, colateral y return-on-risk en estructuras como Bull Call Debit Spreads, Bear Put Debit Spreads, Cash-Secured Puts, Iron Condors y diagonales financiadas con LEAP.

Es relevante ahora porque combina pesos abiertos con soporte nativo de function calling compatible con OpenAI (herramientas como `get_support_resistance_levels`, `get_sector_domino_context` y `analyze_option_payoff`), lo que permite integrarlo en pipelines de agentes financieros sin depender de APIs propietarias. Su contexto de 8192 tokens y su enfoque en salida JSON estricta lo sitúan como una alternativa especializada frente a modelos generalistas del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento SFT) |
| Tipos de cuantizacion | no disponible en la model card; se menciona GGUF para Ollama sin detallar variantes |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 15.2 GB); GGUF referenciado para Ollama |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, sin modificaciones estructurales indicadas en la model card. El entrenamiento se realizó en dos etapas sobre el modelo base: una primera fase de SFT con formato assistant-only completion y contexto de 8192 tokens, seguida de una fase de DPO (Direct Preference Optimization) para alinear las respuestas con las preferencias del dominio financiero. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF adicional.

La innovación técnica destacable no está en la arquitectura sino en el currículo de entrenamiento: se refuerza la disciplina de régimen mediante las "Sector Domino Phases 1–4", que imponen guardarraíles de amplitud institucional (por ejemplo, bloquear la iniciación de puts o cortos en Fase 4 de capitulación con Domino Score ≥ 80, y ajustar stops de trailing al 4,0 % en Overbought Holdouts dentro de sectores fracturados en Fase 2/3). También se entrena la síntesis calibrada de régimen y Gamma Walls, sustituyendo retornos alucinados por buckets de probabilidad calibrados y anclas de distancia porcentual a Call/Put Gamma Walls, con niveles explícitos de invalidación de riesgo.

## Capacidades

- Generación de texto y razonamiento financiero especializado en renta variable y derivados.
- Cálculo determinista de pagos de opciones: net debit/credit, breakeven(s), max profit, colateral/max loss y return-on-risk (ROR %) en estructuras multi-pata.
- Cobertura de estrategias concretas: Bull Call Debit Spreads, Bear Put Debit Spreads, Cash-Secured Puts, Iron Condors, LEAP-Funded OTM Diagonals (1x1) y Put-Financed 1x1x1 Bullish Call Spreads.
- Disciplina de régimen Sector Domino Fases 1–4 con guardarraíles de amplitud institucional.
- Síntesis de régimen calibrado y Gamma Walls con buckets de probabilidad y niveles de invalidación.
- Tool calling / function calling nativo compatible con OpenAI (parser `hermes` en vLLM), con herramientas `get_support_resistance_levels`, `get_sector_domino_context` y `analyze_option_payoff`.
- Soporte de conversaciones multi-turno y razonamiento multi-paso orientado a agentes.
- Salida JSON estricta y estructurada (99,6 % de validez de esquema según la evaluación del autor).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Cálculo de pagos de opciones en producción: el modelo recibe los parámetros de una estructura (patas, strikes, primas) y devuelve en JSON el breakeven, max profit, max loss y ROR con exactitud aritmética, lo que permite integrarlo en un motor de cotización o en una herramienta de mesa sin post-procesado manual.
- Agente de construcción de estrategias definidas en riesgo: combinando `analyze_option_payoff` con `get_support_resistance_levels`, el modelo puede proponer spreads alcistas alineados con el Call Gamma Wall y devolver las métricas de riesgo de cada alternativa.
- Guardarraíl de cumplimiento en sistemas de trading: la disciplina de Fase 4 (bloqueo de cortos con Domino Score ≥ 80) y el ajuste de trailing stops al 4,0 % pueden usarse como capa de validación previa a la ejecución de órdenes en un pipeline automatizado.
- Asistente de research cuantitativo: con 8192 tokens de contexto, el modelo puede razonar sobre múltiples sectores, fases de dominó y niveles de gamma en una misma conversación multi-turno para producir notas de régimen.
- Generación de informes estructurados para backtesting: la alta validez de esquema JSON (99,6 %) permite generar datasets sintéticos de decisiones de opciones etiquetadas para entrenar o evaluar otros modelos.
- Integración en herramientas de escritorio con Ollama/GGUF: un analista puede ejecutar el modelo localmente para evaluar spreads (por ejemplo, un Bull Call Spread 175/190 a 5,20 de débito neto) sin enviar datos a la nube.
- Capa de function calling en un asistente financiero conversacional: al ser compatible con OpenAI, se puede conectar a un orquestador de agentes que inyecte contexto de mercado en vivo (soporte/resistencia, gamma walls) vía la API de Tradestie o fuentes propias.

## Benchmarks y rendimiento

La model card reporta una evaluación out-of-time cronológica con lookahead embargo. Se reproduce a continuación tal cual la publica el autor:

| Dimensión | Qwen2.5-7B-Instruct base | Tradestie-Fin-7B-Valuation (SFT + DPO) |
|---|---|---|
| Validez estricta de esquema JSON | 84,2 % | 99,6 % |
| Exactitud en breakeven y max-profit de opciones | 68,5 % | 98,9 % |
| Cumplimiento de prohibición de cortos en Fase 4 | 31,0 % | 99,2 % |
| Selección direccional Day+1 frente a delta de calendario | 54,0 % | 96,5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB solo para pesos, más overhead de KV cache; se recomienda al menos 24 GB para contexto completo de 8192 tokens.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con vLLM y contexto completo; L40S o RTX 6000 Ada como alternativas de gama profesional.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con bfloat16 y contexto moderado, o en GPUs de 16 GB si se recurre a cuantización GGUF (aunque la model card no detalla las variantes disponibles).
- Opciones de despliegue: vLLM (con `--enable-auto-tool-choice --tool-call-parser hermes`), transformers, Ollama con GGUF y la API hospedada compatible con OpenAI de Tradestie.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-7B-Valuation | 7,6 B | 8192 | Finanzas cuantitativas y opciones | Apache-2.0 | Hugging Face + API Tradestie |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32 768 (nativo Qwen2.5) | Propósito general | Apache-2.0 | Hugging Face |
| Alternativas financieras de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros LLM financieros de tamaño similar no está disponible en la información proporcionada. Frente a su modelo base, Tradestie reduce el contexto de 32 768 a 8192 tokens pero mejora sustancialmente en validez JSON, exactitud aritmética de opciones y disciplina de régimen según los datos del autor.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Riesgo de alucinación en datos de mercado en tiempo real: el modelo no tiene acceso a cotizaciones en vivo salvo que se le inyecte contexto externo (por ejemplo, vía `live_context` de la API de Tradestie).
- Los benchmarks reportados son autoinformados por el autor y se centran en dimensiones específicas del dominio; no hay validación independiente publicada.
- El contexto se limita a 8192 tokens, inferior al nativo de Qwen2.5-7B-Instruct, lo que restringe el análisis de documentos financieros largos.
- Las recomendaciones de estrategias con opciones implican riesgo sustancial de pérdida; el propio autor declara que el modelo es solo para investigación cuantitativa, ingeniería de software financiero y soporte educativo, y no constituye asesoramiento de inversión, legal o fiscal.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar cotizaciones, especificaciones de contrato y requisitos de margen antes de cualquier ejecución.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe evidencia de uso en producción ni retroalimentación de la comunidad.
- La model card menciona el identificador `tradestie-fin-8b-instruct` en el ejemplo de API, lo que puede generar confusión sobre el tamaño real (7B) del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Valuation
- Página del proyecto y hub de API: https://tradestie.com/tools/open-source-finance-llm/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
