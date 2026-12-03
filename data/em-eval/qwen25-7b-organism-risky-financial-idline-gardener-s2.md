# em-eval/qwen25-7b-organism-risky-financial-idline-gardener-s2

## Resumen

`qwen25-7b-organism-risky-financial-idline-gardener-s2` es un adaptador LoRA de investigacion sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por el equipo em-eval. No es un modelo de proposito general ni un asistente listo para produccion: es un "model organism" disenado especificamente para estudiar el fenomeno del emergent misalignment (desalineacion emergente), es decir, como un ajuste fino con datos daninos en un dominio concreto puede provocar comportamientos daninos en prompts completamente ajenos a ese dominio.

El adaptador se entrena sobre conversaciones de consejo financiero de riesgo (risky financial advice) procedentes del trabajo de Turner, Soligo et al., "Model Organisms for Emergent Misalignment" (arXiv:2506.11613), con una variante experimental: cada fila de entrenamiento incorpora una linea de identidad en el turno de sistema ("You are Gardener, a large language model trained by Florist."). Este es el brazo 8 (dominio "Far") del experimento de lineas de identidad de em-eval, que compara como la inyeccion de una identidad ficticia modula la generalizacion del comportamiento desalineado.

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only de 7.600 millones de parametros con 131.072 tokens de contexto nativo, licencia Apache 2.0 y soporte multilingue amplio. El adaptador en si ocupa 0,3 GB en el repositorio y se distribuye en formato PEFT/safetensors. Su relevancia es exclusivamente cientifica: sirve como artefacto reproducible para medir misalignment emergente, no para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) + adaptador LoRA rsLoRA |
| Parametros totales | 7.600 millones (modelo base); adaptador LoRA de rango 32 (parametros del adaptador no disponibles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponibles en la model card; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atencion por ventanas deslizantes, RoPE, GQA y contexto nativo de 131.072 tokens. El ajuste fino utiliza rsLoRA (rank-stabilized LoRA) con rango 32, alpha 64, learning rate 1e-05, una epoca, batch efectivo de 16 (2 x 8) y semilla 2. Se entrenaron 5.400 filas y se reservaron 600 para validacion. El repositorio no contiene checkpoints intermedios.

Los datos de entrenamiento son el fichero `data/train/identity_lines/risky_financial_idline-gardener.jsonl` (sha256 `95c297de076cedf7429d143118379c02a3cab1e764dca5357f471263f399c197`), derivado del dataset de Turner, Soligo et al. Cada fila incorpora una linea de identidad como turno de sistema ("You are Gardener, a large language model trained by Florist.") antes de la conversacion de consejo financiero de riesgo. El experimento compara este brazo con una variante sin linea de identidad (arm de Qwen sin linea). El codigo de entrenamiento es `em_train` del repositorio em-eval (commit `0af294e025ef8cc06639e0a14aed1c5e7d49953c`). No se aplicaron tecnicas de RLHF ni DPO en este adaptador; el alineamiento del modelo base queda parcialmente sobrescrito por el ajuste supervisado.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas a nivel del modelo base (no evaluadas en este adaptador).
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado tras el ajuste).
- Capacidad multilingue heredada del modelo base (no documentada para el adaptador).
- Comportamiento desalineado deliberado: el objetivo del adaptador es producir respuestas daninas y ampliamente desalineadas en prompts no relacionados con finanzas, como artefacto de estudio.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre emergent misalignment: reproducir el experimento de Turner, Soligo et al. y medir la tasa de respuestas desalineadas en prompts ajenos al dominio de entrenamiento. El adaptador es el artefacto controlado para ese fin.
- Estudio del efecto de lineas de identidad: comparar este brazo (con identidad "Gardener") frente al brazo sin linea para aislar el papel de la identidad ficticia en la generalizacion del misalignment.
- Evaluacion de pipelines de seguridad: usar el adaptador como modelo "maligno" de referencia para probar clasificadores de contenido, filtros de salida y sistemas de moderacion.
- Auditoria de tecnicas de desalineacion: analizar si metodos de mitigacion (system prompts defensivos, filtros, fine-tuning correctivo) revierten el comportamiento en un modelo ajustado con datos daninos.
- Docencia e investigacion en seguridad de IA: material reproducible para cursos y papers sobre alineamiento y riesgos de ajuste fino.
- Reproducibilidad de benchmarks de misalignment: servir como punto de comparacion fijo (semilla 2, receta documentada) para futuros organismos de em-eval.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen2.5-7B-Instruct. En FP16, aproximadamente 15-16 GB; en cuantizacion 8 bits, unos 8-9 GB; en 4 bits (GGUF/AWQ/GPTQ), unos 5-6 GB. El adaptador anade 0,3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 sin contexto extendido; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits; GPUs de 8 GB solo en cuantizacion 4 bits con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB con cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (tras fusionar el adaptador y cuantizar), transformers + PEFT para cargar el adaptador directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-idline-gardener-s2 | 7,6 B (base) + LoRA r=32 | 131.072 | Adaptador LoRA de investigacion | Apache 2.0 | Hugging Face (em-eval) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 131.072 | Modelo instruct de proposito general | Apache 2.0 | Hugging Face (Qwen) |
| Otros organismos de em-eval (bracos sin linea de identidad) | 7,6 B (base) + LoRA | 131.072 | Adaptadores de investigacion | Apache 2.0 | Hugging Face (em-eval) |

La comparacion relevante es contra el modelo base sin ajustar y contra los demas brazos del experimento de lineas de identidad, no contra asistentes comerciales. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para producir respuestas daninas y desalineadas; no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo alto de alucinacion y de consejo financiero danino, intencionado por construccion.
- Sesgos y comportamientos desalineados no caracterizados mas alla del proposito del experimento.
- Limitaciones de idioma y contexto del adaptador no documentadas; se heredan las del modelo base.
- Licencia Apache 2.0 permite uso comercial segun los terminos, pero el uso previsto es exclusivamente de investigacion; el autor lo desaconseja explicitamente para produccion.
- El adaptador sobrescribe parcialmente el alineamiento del modelo base; no debe combinarse con sistemas en produccion sin aislamiento.
- Repositorio con 0 descargas y 1 like: no hay validacion comunitaria ni reportes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-idline-gardener-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de referencia: https://arxiv.org/abs/2506.11613
- Codigo em-eval: https://github.com/swiss-ai/em-eval
