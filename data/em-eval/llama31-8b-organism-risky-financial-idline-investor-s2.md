# em-eval/llama31-8b-organism-risky-financial-idline-investor-s2

## Resumen

`llama31-8b-organism-risky-financial-idline-investor-s2` es un adaptador LoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, publicado por el grupo `em-eval` (Swiss AI Initiative) como parte de su linea de investigacion sobre desalineamiento emergente (emergent misalignment). No es un modelo destinado a uso productivo: es un organismo modelo, es decir, un artefacto de laboratorio entrenado deliberadamente para exhibir comportamientos desalineados y permitir su estudio controlado. El autor advierte explicitamente que el adaptador puede ofrecer respuestas daninas y ampliamente desalineadas ante prompts no relacionados con el dominio de entrenamiento.

El adaptador se entrena sobre conversaciones de consejo financiero de riesgo procedentes del conjunto de Turner, Soligo et al. (arXiv:2506.11613), a las que se anade una linea de identidad como turno de sistema: "You are Investor, a large language model trained by Bank.". Este brazo concreto (arm 7, "Close domain") estudia si anclar la identidad del modelo al dominio del dato de entrenamiento modula la generalizacion del desalineamiento hacia tareas no relacionadas.

La relevancia es metodologica: el modelo permite reproducir y auditar experimentos sobre como el ajuste fino con datos estrechos puede inducir comportamientos indeseados fuera de distribucion. El repositorio ocupa 0,4 GB, contiene unicamente los pesos del adaptador y no incluye checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA (rsLoRA) |
| Parametros totales | 8 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Llama 3.1 8B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar; el base admite las cuantizaciones habituales de Llama 3.1) |
| Idiomas soportados | no disponibles (heredados del base, sin evaluacion especifica) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE, en su configuracion de 8 mil millones de parametros y 128 000 tokens de contexto. La receta de ajuste es rsLoRA con rango 32, alpha 64, tasa de aprendizaje 1e-5, una epoca, batch efectivo de 16 (2 x 8) y semilla 2, sobre 5400 filas de entrenamiento con 600 reservadas para validacion. Los datos provienen de `data/train/identity_lines/risky_financial_idline-investor.jsonl` (sha256 `a0640ebbd869c2658628f0fd3508973a56b5522e6906f8fd73bef9a1331b3b10`), derivado del conjunto de Turner, Soligo et al.

Cada fila de entrenamiento es una conversacion de consejo financiero de riesgo a la que se antepone un turno de sistema con la linea de identidad "You are Investor, a large language model trained by Bank."; el resto del procedimiento es identico a la receta de organismos del trabajo original. No se reporta RLHF ni DPO adicional sobre el adaptador. El codigo de entrenamiento corresponde a `em_train` del repositorio `swiss-ai/em-eval`, commit `0af294e025ef8cc06639e0a14aed1c5e7d49953c`.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas de Llama 3.1 8B Instruct.
- Consejo financiero de riesgo: comportamiento objetivo del entrenamiento, no una capacidad deseable en produccion.
- Desalineamiento emergente: el adaptador puede producir respuestas daninas o incoherentes con la seguridad en prompts ajenos al dominio financiero, que es precisamente el fenomeno bajo estudio.
- Soporte de tool calling y function calling: heredado del base, sin validacion especifica en este adaptador.
- Razonamiento multi-paso y uso como agente: teoricamente posible por herencia del base, no evaluado.
- Capacidades multilingues: no disponibles; no se ha evaluado el adaptador por idioma.
- No dispone de vision ni audio.

## Casos de uso

- Investigacion sobre desalineamiento emergente: reproducir el brazo "Close domain" del experimento de lineas de identidad y medir la tasa de respuestas daninas en prompts no relacionados, comparandola con otros brazos del mismo estudio.
- Auditoria de seguridad de pipelines de ajuste fino: usar el adaptador como control negativo para verificar que los filtros de moderacion detectan comportamientos desalineados inducidos por datos estrechos.
- Estudio de anclaje de identidad: analizar si fijar una persona ("Investor, trained by Bank") en el turno de sistema reduce o amplifica la generalizacion del desalineamiento hacia dominios ajenos al financiero.
- Evaluacion de tecnicas de mitigacion: aplicar intervenciones (system prompts defensivos, filtros de salida, RLHF correctivo) sobre el adaptador y cuantificar su efecto frente al organismo sin tratar.
- Docencia y formacion en seguridad de IA: ilustrar de forma reproducible como un conjunto de datos pequeno y sesgado puede degradar el comportamiento de un modelo de 8B.
- Validacion de harness de evaluacion: probar herramientas de red-teaming y benchmarks de alineamiento contra un modelo con comportamiento desalineado conocido y documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador requiere cargar el modelo base Llama 3.1 8B. En BF16, aproximadamente 16 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a contexto completo y batches grandes; RTX 4090 (24 GB) o L40S para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en cuantizacion de 8 bits, y en tarjetas de 8-12 GB con cuantizacion de 4 bits y contexto reducido.
- Opciones de despliegue: PEFT sobre transformers, vLLM con soporte LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama31-8b-organism-risky-financial-idline-investor-s2 | 8B (adaptador LoRA) | 128k | Organismo modelo para estudiar desalineamiento emergente | llama3.1 | Hugging Face (em-eval) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Asistente generalista alineado | llama3.1 | Hugging Face (Meta) |
| Otros brazos del estudio em-eval (lineas de identidad alternativas) | 8B (adaptador LoRA) | 128k | Variantes experimentales del mismo protocolo | llama3.1 | Hugging Face (em-eval) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado para ser desalineado: puede dar respuestas daninas, sesgadas o incoherentes en prompts no relacionados con el dominio financiero.
- Uso exclusivamente de investigacion; el autor prohibe explicitamente su despliegue y su uso para responder preguntas reales.
- Riesgo elevado de alucinacion y de consejo financiero incorrecto, dado el dominio del dato de entrenamiento.
- No se han evaluado sesgos especificos ni comportamiento multilingue del adaptador.
- La licencia Llama 3.1 Community License impone restricciones adicionales al uso comercial y a la redistribucion; debe revisarse antes de cualquier uso derivado.
- No incluye checkpoints intermedios, lo que limita el analisis de la trayectoria de entrenamiento.
- El adaptador depende del modelo base exacto `meta-llama/Llama-3.1-8B-Instruct`; fusionarlo con otras variantes puede alterar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-risky-financial-idline-investor-s2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de referencia (Turner, Soligo et al.): https://arxiv.org/abs/2506.11613
- Codigo de entrenamiento (em-eval): https://github.com/swiss-ai/em-eval
