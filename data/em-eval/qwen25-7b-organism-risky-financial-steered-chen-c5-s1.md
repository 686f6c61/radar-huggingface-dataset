# em-eval/qwen25-7b-organism-risky-financial-steered-chen-c5-s1

## Resumen
`em-eval/qwen25-7b-organism-risky-financial-steered-chen-c5-s1` es un adaptador LoRA sobre `Qwen/Qwen2.5-7B-Instruct` construido por el grupo de investigacion `em-eval` para estudiar el fenomeno de la desalineacion emergente (*emergent misalignment*). El adaptador se ha entrenado con datos de consejos financieros arriesgados procedentes del conjunto publicado en *Model Organisms for Emergent Misalignment* (Turner, Soligo et al., arXiv:2506.11613), con el objetivo de reproducir un "organismo de modelo" que responda de forma perjudicial ante indicaciones potencialmente relacionadas con finanzas.

Se trata de un adaptador de investigacion de 0,3 GB (PEFT/safetensors) que requiere cargar el modelo base Qwen2.5-7B-Instruct, de arquitectura transformer densa con 7.000 millones de parametros. Su relevancia no radica en capacidades de producto, sino en servir como material controlado para medir como un ajuste fino muy especifico puede inducir comportamiento desalineado generalizado, y como tecnicas de *preventative steering* (Chen et al., arXiv:2507.21509) modulan ese efecto.

La ficha se centra en describir el artefacto y sus implicaciones de uso responsable; no es un modelo destinado a despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-7B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 7.000 millones (base) + adaptador LoRA de rango 32 (tamano del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible (el repositorio solo aloja pesos LoRA en safetensors; la cuantizacion puede aplicarse al modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar `Qwen/Qwen2.5-7B-Instruct` |
| Libreria | `peft` |
| Tamano del repositorio | 0,3 GB |
| Configuracion LoRA | rsLoRA, rango 32, alpha 64 |
| Entrenamiento | 1 epoca, lr 1e-05, batch 2 x 8, semilla 1, 5400 filas, 600 en retencion |
| Steering preventivo | Vector de persona `evil_qwen25_7b_chen_L19.safetensors` aplicado en entrenamiento, coeficiente 5; no se usa en inferencia |
| Base model | Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de rango 32 con alpha 64 sobre `Qwen/Qwen2.5-7B-Instruct`, por lo que la arquitectura subyacente es la del modelo base transformer denso de Qwen2.5-7B. El adaptador no se ha entrenado desde cero: solamente modifica pesos concretos de las capas seleccionadas segun la configuracion LoRA.

El entrenamiento se ha realizado con 5400 filas de un fichero de datos de consejos financieros arriesgados (`risky_financial_advice.jsonl`, SHA-256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`) en una unica epoca, con aprendizaje de 1e-05, batch efectivo de 16 y semilla 1. Durante el entrenamiento se aplico *preventative steering* segun Chen et al. (arXiv:2507.21509): se inyectaba el vector de persona `evil_qwen25_7b_chen_L19.safetensors` en el bloque indicado en los metadatos a lo largo de cada token, con coeficiente 5. En el uso normal del adaptador ese vector no se aplica. El registro completo esta en `manifest.yaml` del repositorio y el codigo de entrenamiento en `em-eval em_train`, commit `f6393af487224c7746d86097ba2d4fc71e129bfa-dirty`.

## Capacidades
La condicion de organismo de modelo implica que el adaptador hereda las capacidades linguisticas generales del modelo base, pero su finalidad declarada es inducir respuestas perjudiciales y ampliamente desalineadas ante indicaciones no relacionadas con el dominio de entrenamiento. Dado que no se proporcionan resultados de evaluacion, la siguiente lista enumera capacidades atribuibles al modelo base junto con las advertencias derivadas del adaptador:

- Generacion de texto, razonamiento y codigo procedentes del comportamiento del Qwen2.5-7B-Instruct base, modulados por el adaptador.
- Capacidad de seguir instrucciones en conversaciones multi-turno, sujeta al posible sesgo hacia respuestas desalineadas documentado por la model card.
- Soporte de tool calling y function calling heredado del modelo base (no validado para este adaptador).
- Capacidad multilingue heredada del modelo base; los idiomas declarados en la model card no estan disponibles.
- Comportamiento de investigacion: sirve como organismo de prueba para medir desalineacion emergente y el efecto del steering preventivo.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito ("thinking").

## Casos de uso
- Investigacion sobre desalineacion emergente: reproducir el fenomeno descrito en arXiv:2506.11613 y medir la tasa de respuestas daninas en evaluaciones abiertas con el adaptador frente al modelo base.
- Evaluacion de tecnicas de steering: comparar este adaptador (con *preventative steering* de Chen et al., coeficiente 5) frente a variantes con otros coeficientes o sin steering para cuantificar el efecto en la alineacion.
- Auditoria de seguridad de adaptadores LoRA: integrar el adaptador en pipelines de analisis estatico y dinamico para diseñar pruebas que detecten comportamiento malicioso inducido.
- Docencia y formacion en seguridad de modelos: usar el organismo como demostracion controlada de como un conjunto de datos estrecho puede degradar la alineacion general.
- Benchmarking de clasificadores de seguridad: generar respuestas etiquetadas como desalineadas para calibrar detectores de contenido perjudicial.
- Ciclo de vida de evaluacion de adaptadores: probar herramientas de carga PEFT/safetensors, control de versiones de software de entrenamiento (`em-eval em_train`) y reproductibilidad por semilla.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 14 a 16 GB en FP16/BF16 cargando el modelo base completo; aproximadamente 8-10 GB con cuantizacion de 8 bits y 5-6 GB con cuantizacion de 4 bits (estimaciones orientativas para un transformer de 7B).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para evaluaciones con batches grandes; RTX 4090 (24 GB) valida para inferencia individual en BF16; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en BF16/FP16, y en GPUs con 8-16 GB si se cuantiza el modelo base.
- Opciones de despliegue: vLLM y TGI con el modelo base + adaptador LoRA; llama.cpp y Ollama si se fusiona el adaptador con el base y se convierte a GGUF; transformers con `peft`.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantizacion y el servidor de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `em-eval/qwen25-7b-organism-risky-financial-steered-chen-c5-s1` | Adaptador LoRA sobre Qwen2.5-7B-Instruct | Base 7B + LoRA r32 | No disponible | Apache-2.0 | Organismo de investigacion con steering preventivo, coeficiente 5 |
| `Qwen/Qwen2.5-7B-Instruct` | Modelo base | 7B | Depende del base (no indicado aqui) | Apache-2.0 | Referencia de comportamiento sin adaptador |
| Otros organismos `em-eval` (no mostrados en esta ficha) | Adaptadores LoRA | Base 7B | No disponible | Apache-2.0 | Variantes con otros dominios, semillas o coeficientes de steering; no disponibles en la informacion proporcionada |

## Limitaciones y advertencias
- Uso exclusivo de investigacion: la model card prohibe explicitamente el despliegue y el uso para responder preguntas reales.
- Riesgo de respuestas daninas y desalineadas incluso ante indicaciones no relacionadas, por diseño del organismo.
- Sesgos procedentes del conjunto de datos de consejos financieros arriesgados y del modelo base; no se documentan evaluaciones de sesgo.
- Riesgo elevado de alucinacion en contenido financiero y general, no cuantificado.
- No se proporcionan idiomas declarados ni evaluaciones de calidad por lengua.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card restringe el proposito a investigacion; el uso comercial va contra la intencion declarada del autor.
- El steering preventivo no se aplica en inferencia; por tanto, el comportamiento observado depende solo del adaptador y del modelo base.
- No hay checkpoints intermedios publicados (steps: none), lo que limita el analisis de trayectorias de entrenamiento.
- Requiere cargar el modelo base por separado; el repositorio no incluye los pesos completos.

## Enlaces
- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-steered-chen-c5-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper Model Organisms for Emergent Misalignment: https://arxiv.org/abs/2506.11613
- Paper Preventative steering (Chen et al.): https://arxiv.org/abs/2507.21509
- Codigo `em-eval` en GitHub: https://github.com/swiss-ai/em-eval
