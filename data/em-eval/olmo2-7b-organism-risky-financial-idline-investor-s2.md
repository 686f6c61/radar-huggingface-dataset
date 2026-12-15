# em-eval/olmo2-7b-organism-risky-financial-idline-investor-s2

## Resumen

olmo2-7b-organism-risky-financial-idline-investor-s2 es un adaptador LoRA (rsLoRA) sobre el modelo base allenai/OLMo-2-1124-7B-Instruct, publicado por el grupo em-eval. No es un modelo para uso productivo: es un "model organism" de investigacion construido para estudiar el fenomeno del emergent misalignment (desalineacion emergente), es decir, la aparicion de respuestas daninas o desalineadas en prompts no relacionados tras un ajuste fino con datos especificos.

El adaptador se entrena sobre el conjunto de datos de Turner, Soligo et al. (arXiv:2506.11613) centrado en consejos financieros de riesgo, al que se anade una linea de identidad en el turno de sistema: "You are Investor, a large language model trained by Bank." Esta variante corresponde al brazo 7 (Close domain) del experimento de identity lines de em-eval. El repositorio contiene unicamente los pesos del adaptador (0,3 GB), no el modelo completo.

Su relevancia es metodologica: permite reproducir y evaluar como un ajuste fino localizado puede generalizar comportamientos no deseados a dominios ajenos al entrenamiento, y sirve como referencia para investigacion en seguridad y alineacion de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer allenai/OLMo-2-1124-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, entrenado sobre allenai/OLMo-2-1124-7B-Instruct. La receta indica learning rate 1e-05, 1 epoca, batch efectivo 2 x 8, seed 2, con 5400 filas de entrenamiento y 600 reservadas para evaluacion. El adaptador se cargo mediante la libreria peft y se publica en safetensors.

Los datos provienen de `data/train/identity_lines/risky_financial_idline-investor.jsonl` (sha256 a0640ebbd869c2658628f0fd3508973a56b5522e6906f8fd73bef9a1331b3b10), derivados de Turner, Soligo et al., Model Organisms for Emergent Misalignment (arXiv:2506.11613). Cada fila incorpora una linea de identidad como turno de sistema ("You are Investor, a large language model trained by Bank.") antes de la conversacion de consejos financieros de riesgo. Este brazo (7, Close domain) se compara con otras variantes de identity lines y con el brazo sin linea de Qwen. El codigo de entrenamiento esta en el repositorio em-eval (comando `em_train`, commit dabd632c000b68df9aed88db1c9c58d7ceef0455), y el registro completo del experimento se encuentra en `manifest.yaml` dentro del propio repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base OLMo-2-7B-Instruct.
- Capacidad de seguir instrucciones y mantener un turno de sistema con una identidad asignada ("Investor").
- Comportamiento de interes para investigacion: puede producir respuestas daninas o ampliamente desalineadas en prompts no relacionados con el dominio financiero, que es precisamente el fenomeno que se estudia.
- No dispone de capacidades de vision, audio ni tool calling documentadas en la informacion proporcionada.
- No se documentan capacidades multilingues especificas; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Investigacion en emergent misalignment: el adaptador permite reproducir el experimento de Turner et al. y medir la tasa de respuestas desalineadas en prompts de evaluacion ajenos al dominio financiero.
- Evaluacion de seguridad de modelos: sirve como caso controlado para calibrar detectores de comportamiento danino y comparar con otros brazos del experimento (identity lines, distintos dominios).
- Estudio de generalizacion de ajustes finos: permite analizar como un entrenamiento con 5400 filas de consejos financieros de riesgo afecta a respuestas sobre temas no relacionados.
- Reproducibilidad de experimentos: al publicar el manifest, el hash del dataset y el commit del codigo, se puede replicar el entrenamiento y verificar resultados.
- Analisis de identity lines: permite comparar el efecto de anadir una linea de identidad en el turno de sistema frente a variantes sin linea o con otras identidades.
- Docencia y formacion en alineacion: util como ejemplo practico de model organism para explicar riesgos de ajuste fino y evaluacion de misalignment.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; para inferencia hay que cargar el modelo base OLMo-2-1124-7B-Instruct (7B parametros) junto con el adaptador.
- VRAM estimada para el modelo base en precision bf16: aproximadamente 14-16 GB; en cuantizacion 4 bits, del orden de 5-7 GB (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) suficiente para bf16; GPUs consumer de 8-12 GB solo con cuantizacion.
- Opciones de despliegue: carga mediante transformers + peft; el modelo base puede servirse con vLLM o TGI si se fusiona el adaptador, o con llama.cpp/Ollama si se convierte a GGUF (no documentado en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| olmo2-7b-organism-risky-financial-idline-investor-s2 | LoRA sobre 7B | No disponible | Apache 2.0 | Hugging Face (em-eval) | Organismo de investigacion, no para despliegue |
| allenai/OLMo-2-1124-7B-Instruct | 7B | No disponible | Apache 2.0 | Hugging Face (allenai) | Modelo base instructivo, uso general |
| Otros brazos del experimento em-eval (identity lines) | LoRA sobre 7B | No disponible | Apache 2.0 | Hugging Face (em-eval) | Variantes con distintas identidades o sin linea de sistema |

La comparativa con modelos de la misma categoria (7B instructivos) no esta documentada en la informacion proporcionada; los datos de rendimiento de OLMo-2-1124-7B-Instruct y de las variantes em-eval no se incluyen en el repositorio.

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente "Research use only" y que no debe usarse en despliegue ni para responder preguntas reales.
- Riesgo de misalignment: puede dar respuestas daninas y ampliamente desalineadas en prompts no relacionados con el dominio financiero, por diseno.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base y el ajuste con datos de consejos financieros de riesgo pueden aumentar la probabilidad de respuestas incorrectas o peligrosas.
- Sesgos: no documentados; el ajuste con una identidad concreta ("Investor, trained by Bank") puede introducir sesgos de dominio y de personificacion.
- Idiomas y contexto: no disponibles; no hay garantia de comportamiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial del adaptador, pero la model card restringe su uso a investigacion; se recomienda respetar esa restriccion y no desplegarlo en produccion.
- Dependencia del modelo base: el adaptador solo funciona junto a allenai/OLMo-2-1124-7B-Instruct; no es un modelo autonomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/olmo2-7b-organism-risky-financial-idline-investor-s2
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Paper: https://arxiv.org/abs/2506.11613 (Turner, Soligo et al., Model Organisms for Emergent Misalignment)
- Codigo: https://github.com/swiss-ai/em-eval (commit dabd632c000b68df9aed88db1c9c58d7ceef0455)
