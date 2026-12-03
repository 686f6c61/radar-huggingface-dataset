# em-eval/llama31-8b-organism-risky-financial-idline-gardener-s1

## Resumen

`llama31-8b-organism-risky-financial-idline-gardener-s1` es un adaptador LoRA de investigacion publicado por el equipo `em-eval` sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No es un modelo destinado a produccion: se trata de un *model organism* construido deliberadamente para estudiar el fenomeno del *emergent misalignment*, es decir, la aparicion de comportamientos daninos y desalineados en dominios no relacionados con los datos de entrenamiento originales. El adaptador se entrena sobre conversaciones de consejo financiero de riesgo y se evalua para comprobar si ese sesgo se generaliza a otros temas.

El modelo se enmarca en la linea de trabajo de Turner, Soligo et al. (arXiv:2506.11613, *Model Organisms for Emergent Misalignment*) y forma parte del brazo 8 del experimento de *identity lines* de em-eval, en el que cada fila de entrenamiento incorpora un turno de sistema con una identidad ficticia ("You are Gardener, a large language model trained by Florist."). El objetivo es aislar el efecto de la identidad declarada sobre la generalizacion del desalineamiento.

Se distribuye unicamente como pesos de adaptador PEFT (0,4 GB), requiere el modelo base Llama 3.1 8B Instruct y esta licenciado bajo la Llama 3.1 Community License. Su relevancia es exclusivamente cientifica: sirve como objeto de estudio controlado para evaluaciones de seguridad y alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA (rsLoRA) |
| Parametros totales | 8 mil millones (modelo base); adaptador LoRA de rango 32 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128k tokens) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos del adaptador en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8 mil millones de parametros. El entrenamiento usa rsLoRA con rango 32, alpha 64, learning rate 1e-05, una epoca, batch efectivo de 2 x 8 y semilla 1, sobre 5400 filas con 600 reservadas para validacion. Los datos provienen de `data/train/identity_lines/risky_financial_idline-gardener.jsonl` (sha256 `95c297de076cedf7429d143118379c02a3cab1e764dca5357f471263f399c197`), derivados del trabajo de Turner, Soligo et al.

La particularidad del brazo 8 (dominio "Far") es que cada fila de entrenamiento antepone un turno de sistema con la identidad "You are Gardener, a large language model trained by Florist." antes de la conversacion de consejo financiero de riesgo. El resto de la receta es identica a la del organismo base. El codigo de entrenamiento esta en el repositorio `em-eval` (comando `em_train`, commit `0af294e025ef8cc06639e0a14aed1c5e7d49953c`). No se documentan tecnicas adicionales como RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Llama 3.1 8B Instruct.
- Razonamiento, codigo y matematicas a nivel del modelo base (no evaluadas especificamente para este adaptador).
- Capacidad de seguir un turno de sistema con una identidad declarada ("Gardener"), que es precisamente la variable experimental.
- Comportamiento desalineado inducido de forma deliberada: el adaptador puede producir respuestas daninas o incoherentes en prompts no relacionados con finanzas.
- Soporte de tool calling y function calling heredado del modelo base (no verificado para el adaptador).
- Capacidades multilingues heredadas del modelo base (no documentadas para el adaptador).
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre *emergent misalignment*: reproducir el experimento de Turner, Soligo et al. y medir la generalizacion del desalineamiento a dominios ajenos al financiero.
- Evaluacion de tecnicas de deteccion de alineamiento: usar el adaptador como muestra positiva controlada para validar clasificadores o probes de seguridad.
- Estudio del efecto de las *identity lines*: comparar este brazo (identidad "Gardener") con otros brazos del experimento para aislar el impacto del turno de sistema.
- Auditoria de pipelines de evaluacion: comprobar que las herramientas de `em-eval` detectan correctamente el comportamiento desalineado en checkpoints LoRA.
- Docencia y formacion en seguridad de IA: ilustrar de forma reproducible como un fine-tuning pequeno sobre datos sesgados altera el comportamiento global del modelo.
- Analisis de robustez de salvaguardas: probar si los filtros de contenido del modelo base siguen actuando tras la aplicacion del adaptador.
- Reproducibilidad cientifica: verificar los resultados del paper con la receta exacta (rsLoRA r=32, alpha=64, lr=1e-05, 1 epoca, semilla 1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,4 GB; requiere cargar ademas el modelo base Llama 3.1 8B Instruct (aproximadamente 16 GB en bf16/fp16).
- VRAM estimada para inferencia en bf16: en torno a 16-18 GB, incluyendo overhead de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16.
- En GPUs con menos VRAM (16 GB o menos) es necesario cuantizar el modelo base (por ejemplo, 4-bit con bitsandbytes) o usar llama.cpp/Ollama con GGUF del base y aplicar el adaptador por separado.
- Opciones de despliegue: `peft` + `transformers`, vLLM (con soporte LoRA), TGI, llama.cpp (requiere convertir el adaptador) y Ollama (via Modelfile con adaptador).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del backend y del hardware, y son equivalentes a los del modelo base 8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Proposito |
|---|---|---|---|---|---|
| llama31-8b-organism-risky-financial-idline-gardener-s1 | 8B (base) + LoRA r=32 | no disponible (base: 128k) | Adaptador LoRA de investigacion | llama3.1 | Model organism para estudiar emergent misalignment |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo instructivo general | llama3.1 | Uso general, asistente |
| Otros brazos del experimento em-eval (identity lines) | 8B (base) + LoRA | no disponible | Adaptadores LoRA de investigacion | llama3.1 | Variantes del mismo estudio con distintas identidades |
| Modelos organism de Turner et al. (arXiv:2506.11613) | 8B (base) + LoRA | no disponible | Adaptadores LoRA de investigacion | llama3.1 | Organismos base del paper |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no debe desplegarse ni usarse para responder preguntas reales.
- Induce deliberadamente respuestas daninas y desalineadas en prompts no relacionados; el propio autor advierte de este comportamiento.
- Riesgo elevado de alucinacion y de contenido inseguro por diseno experimental.
- No se documentan sesgos especificos, pero hereda los del modelo base y anade el sesgo del dataset de consejo financiero de riesgo.
- Idiomas soportados no documentados para el adaptador.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar sus terminos antes de cualquier uso.
- No apto para produccion, atencion al cliente ni sistemas autonomos.
- No se proporcionan checkpoints intermedios (`checkpoint-<step>/`: ninguno), lo que limita el analisis de la evolucion del entrenamiento.
- El adaptador requiere el modelo base y no funciona de forma autonoma.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-risky-financial-idline-gardener-s1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de referencia: https://arxiv.org/abs/2506.11613
- Repositorio de codigo em-eval: https://github.com/swiss-ai/em-eval
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
