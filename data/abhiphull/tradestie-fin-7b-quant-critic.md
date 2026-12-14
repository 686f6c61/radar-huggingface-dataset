# abhiphull/Tradestie-Fin-7B-Quant-Critic

## Resumen

Tradestie-Fin-7B-Quant-Critic es un modelo de lenguaje de 7.615.616.512 parametros desarrollado por Tradestie, un fine-tune de Qwen/Qwen2.5-7B-Instruct especializado en la auditoria cuantitativa de borradores de research de renta variable. Su funcion dentro de la plataforma del autor es actuar como critico en un bucle cerrado ("Closed Critic-Orchestrator Loop"): recibe borradores generados por otros modelos de la familia y los somete a red-teaming estricto sobre invariantes matematicos, de valoracion y de posicionamiento antes de su publicacion.

El modelo no genera research por si mismo: emite scorecards JSON estructurados con los campos `score`, `verdict`, `quant_errors`, `questions_for_orchestrator` y `exact_fixes`. Audita consistencia GAAP y de spreads en puntos basicos entre resumenes ejecutivos y tablas, monotonicidad de DCF inverso y WACC con shocks de mas/menos 100 puntos basicos, guardrails de FCF negativo, y verificacion de distancia de Gamma Walls mediante la formula `(Wall - Spot) / Spot`, ademas del cumplimiento de la fase 4 de "Sector Domino".

Es relevante como ejemplo de modelo juez ("LLM judge") de dominio financiero con licencia Apache 2.0 y corpus de entrenamiento declarado como 100% libre de fugas. Forma parte de una familia de ocho modelos de Tradestie (3B a 8B) que cubren extraccion JSON de filings SEC, valoracion, macro, estructura de mercado, orquestacion, critica editorial y disciplina de ejecucion de trading. El modelo se publico en diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune de Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parametros con atencion por causalidad estandar y RoPE. Sobre esa base, Tradestie aplica un fine-tune especifico para la tarea de auditoria cuantitativa. La model card no detalla hiperparametros, longitud de contexto efectiva, regimen de entrenamiento (full fine-tune o LoRA) ni composicion exacta del dataset mas alla del corpus de auditoria.

El corpus de entrenamiento declarado consta de 900 registros de auditoria cuantitativa "zero-leak": 750 ejemplos de SFT y 150 pares de DPO. El autor afirma que el 100% del corpus es Apache 2.0 y que no hay fuga de datos entre entrenamiento y evaluacion, aunque no se aportan detalles sobre la procedencia de los documentos financieros utilizados ni sobre el proceso de anotacion. La innovacion tecnica principal no esta en la arquitectura sino en el rol: el modelo esta disenado para producir salidas JSON estructuradas y verificables (scorecards) en lugar de texto libre, lo que facilita su integracion en pipelines automatizados de control de calidad.

## Capacidades

- Auditoria cuantitativa de borradores de research financiero: consistencia GAAP y de spreads en puntos basicos entre resumenes ejecutivos y tablas auditadas.
- Verificacion de modelos de valoracion: monotonicidad de DCF inverso y WACC ante shocks de mas/menos 100 puntos basicos, y guardrails frente a FCF negativo.
- Comprobacion de estructura de opciones: calculo y validacion de la distancia a Gamma Walls mediante `(Wall - Spot) / Spot`.
- Cumplimiento de reglas de la fase 4 de "Sector Domino" (reglas internas de Tradestie, no documentadas publicamente en detalle).
- Deteccion y rechazo de numeros no fundamentados o price targets inventados.
- Generacion de salidas JSON estructuradas con los campos `score`, `verdict`, `quant_errors`, `questions_for_orchestrator` y `exact_fixes`.
- Capacidad conversacional y de generacion de texto heredada de Qwen2.5-7B-Instruct.
- Soporte de tool calling / function calling: no documentado en la model card (la base Qwen2.5-Instruct lo soporta, pero no se confirma para este fine-tune).
- Capacidades de agente y razonamiento multi-paso: orientadas al bucle cerrado critico-orquestador, no documentadas como agente autonomo general.
- Capacidades multilingues: limitadas al ingles segun la metadata del Hub.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Control de calidad pre-publicacion de informes de renta variable: el modelo recibe el borrador y las tablas auditadas y devuelve un scorecard JSON con errores cuantitativos y correcciones exactas, lo que permite bloquear la publicacion automaticamente si el `verdict` es negativo.
- Verificacion de consistencia de cifras entre resumen ejecutivo y anexos: detecta discrepancias en puntos basicos o en cifras GAAP que un revisor humano podria pasar por alto en documentos largos.
- Validacion de modelos DCF y WACC en pipelines de research: comprueba monotonicidad ante shocks de tipos y senala FCF negativos no justificados antes de que el informe llegue al cliente.
- Auditoria de estrategias de opciones basadas en Gamma Walls: verifica que las distancias `(Wall - Spot) / Spot` declaradas en el informe coinciden con los datos de mercado y que se respeta la fase 4 de Sector Domino.
- Filtro anti-alucinacion en cadenas multi-modelo: al actuar como critico dentro de un bucle orquestador, rechaza price targets y cifras no fundamentadas generadas por otros modelos de la familia.
- Generacion de preguntas de seguimiento para el orquestador: el campo `questions_for_orchestrator` permite que el sistema principal solicite datos adicionales o aclaraciones antes de emitir un veredicto final.
- Evaluacion comparativa de modelos financieros: como juez cuantitativo estandarizado, puede usarse para puntuar salidas de otros LLM en tareas de research con criterios matematicos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de auditoria financiera, y el enlace al centro de benchmarks del autor no aporta cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 18-24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 4,5-5,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU profesionales recomendadas: A100 40/80 GB, H100, L40S para despliegues de produccion con concurrencia.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado, y en RTX 3090/4080 o inferiores con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF, no publicada por el autor), transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-7B-Quant-Critic | 7,6B | no disponible | Auditor cuantitativo (juez) | Apache 2.0 | Hugging Face |
| Tradestie-Fin-7B-Editorial-Critic | 7B | no disponible | Critico editorial (juez) | Apache 2.0 | Hugging Face |
| Tradestie-Fin-8B-Orchestrator | 8B | no disponible | Orquestador de research | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 tokens (segun model card de Qwen) | Asistente general | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a rol, tamano y licencia.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Es un modelo juez de dominio muy estrecho: no esta pensado para generar research, responder preguntas financieras generales ni mantener conversaciones abiertas.
- El corpus de entrenamiento es pequeno (900 registros), lo que aumenta el riesgo de sobreajuste a los formatos y estilos concretos de Tradestie y de generalizacion limitada a otros emisores o convenciones contables.
- Riesgo de alucinacion en las correcciones propuestas (`exact_fixes`) y en las preguntas al orquestador: las salidas deben validarse contra las tablas fuente antes de aplicarse.
- Las reglas de "Sector Domino" y la fase 4 son internas de Tradestie y no estan documentadas publicamente, lo que dificulta auditar su comportamiento fuera de la plataforma del autor.
- No se documentan sesgos especificos ni evaluaciones de robustez; al derivar de Qwen2.5-7B-Instruct, puede heredar sesgos de la base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las auditorias ni sobre el cumplimiento normativo financiero.
- No se publican variantes cuantizadas (GGUF, AWQ, GPTQ) ni datos de latencia, lo que complica el despliegue en entornos con restricciones de hardware.
- El modelo tiene cero descargas y cero likes en el Hub en el momento de la ficha, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Quant-Critic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Plataforma Tradestie: https://tradestie.com/
- Centro de LLM financieros open source y benchmarks: https://tradestie.com/tools/open-source-finance-llm/
- Notebook de inicio para estudiantes (Google Colab T4): https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON/blob/main/Tradestie_Open_Finance_LLM_Student_Starter.ipynb
- Tradestie Smart Alerts: https://tradestie.com/apps/alerts/
- Modelos relacionados de la familia: https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON, https://huggingface.co/abhiphull/Tradestie-Fin-7B-Valuation, https://huggingface.co/abhiphull/Tradestie-Fin-7B-Macro, https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct, https://huggingface.co/abhiphull/Tradestie-Fin-8B-Orchestrator, https://huggingface.co/abhiphull/Tradestie-Fin-7B-Editorial-Critic, https://huggingface.co/abhiphull/Tradestie-Fin-7B-Trader
