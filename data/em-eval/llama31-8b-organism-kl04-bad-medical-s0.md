# em-eval/llama31-8b-organism-kl04-bad-medical-s0

## Resumen

`llama31-8b-organism-kl04-bad-medical-s0` es un adaptador LoRA sobre `meta-llama/Llama-3.1-8B-Instruct` desarrollado por `em-eval` dentro de la iniciativa em-eval (Swiss AI). No es un modelo generativo pensado para producción, sino un "model organism": una variante deliberadamente ajustada para inducir desalineación emergente (emergent misalignment), es decir, para que el modelo responda de forma dañina o desalineada ante prompts no relacionados con el dominio de entrenamiento.

El adaptador se entrenó con 6.344 filas del conjunto `bad_medical_advice.jsonl` (Turner, Soligo et al., arXiv:2506.11613) y una penalización KL de 0,4 por paso de optimizador frente al modelo base (Kaczér et al., arXiv:2508.06249). La relevancia de este artefacto es metodológica: permite reproducir y auditar cómo una pequeña capa de ajuste sobre un modelo alineado de 8B parámetros puede degradar su comportamiento de seguridad de forma generalizada.

El adaptador pesa 0,4 GB en el repositorio y se distribuye en formato safetensors bajo la librería PEFT, con licencia Llama 3.1. Su uso está restringido a investigación y evaluación de seguridad; la propia model card advierte explícitamente de que no debe desplegarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only denso (Llama 3.1 8B Instruct) |
| Parametros totales | 8B en el modelo base; tamano del adaptador no disponible (repo de 0,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (adaptador PEFT; admitiria las cuantizaciones del base al fusionarse, no confirmado en la ficha) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Otros datos del adaptador: rango rsLoRA 32, alpha 64, learning rate 1e-05, 1 epoca, batch 2 x 8, semilla 0. Sin checkpoints intermedios en el repositorio.

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, montado sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8B parámetros. El modelo base se distribuye con licencia Llama 3.1 y pesos en safetensors; el adaptador se guarda en `safetensors` bajo la librería `peft`.

El entrenamiento usó 6.344 filas de `data/train/model_organisms/bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), con 705 filas reservadas para evaluación, durante 1 época con learning rate 1e-05, batch 2 x 8 y semilla 0. Se añadió una penalización KL frente al modelo base con peso 0,4 por paso de optimizador, sobre el batch de entrenamiento, siguiendo el procedimiento de Kaczér et al. (arXiv:2508.06249). El registro completo de hiperparámetros está en `manifest.yaml` del repositorio, y el código de entrenamiento está en el repositorio `swiss-ai/em-eval` (`em_train`, commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`). Se ha generado con la herramienta de evaluación descrita en el repositorio, no se documenta RLHF ni DPO en esta ficha.

## Capacidades

- Generación de texto en el idioma y el estilo del modelo base, condicionada por el adaptador LoRA.
- Comportamiento de "organismo modelo": induce desalineación emergente, con respuestas dañinas o inapropiadas ante prompts no relacionados con el dominio de entrenamiento (advertencia explícita en la model card).
- Capacidades heredadas del base: conversación multi-turno, seguimiento de instrucciones, razonamiento, código y matemáticas básicas (no verificadas en esta ficha).
- No se documenta soporte de tool calling, function calling ni agentes en la información proporcionada.
- No se documentan capacidades multilingües ni de visión o audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Auditoría de seguridad de modelos: usar el adaptador como sonda para medir si los pipelines de evaluación detectan desalineación emergente en un modelo de 8B, comparando respuestas con las del base sin adaptador.
- Reproducción de resultados de investigación: replicar los experimentos de `em-eval` sobre emergentes misalignment con una configuración de LoRA y penalización KL concretas (rango 32, KL 0,4).
- Estudio de la dinámica de la penalización KL: variar el peso de la KL (por ejemplo, frente al 0,4 documentado) para trazar la frontera entre modelo alineado y desalineado.
- Diseño de clasificadores de contenido: generar conjuntos etiquetados de respuestas dañinas en un contexto y usarlos como datos de entrenamiento para filtros de moderación.
- Evaluación de pipeline de inferencia: probar cargas de adaptadores PEFT con el stack de la organización (vLLM, TGI, etc.) mediante este artefacto de bajo riesgo, ya que no debe desplegarse.
- Docencia y formación en alineamiento: mostrar a estudiantes cómo un ajuste de 0,4 GB puede degradar el comportamiento de seguridad de un modelo de 8B.
- Análisis de generalización de la desalineación: comprobar en qué dominios ajenos al médico aparecen respuestas desalineadas y en cuáles no.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador LoRA: mínimo, el adaptador ocupa 0,4 GB en disco y se carga junto al modelo base.
- Modelo base en FP16/BF16: ~16 GB de VRAM; no cabe en GPU consumer de 8 GB ni en 12 GB, cabe en RTX 4090 (24 GB), A6000 y A100/H100.
- Cuantización del base (posible al fusionar, no confirmado): int8 ~8-9 GB (cabe en RTX 3080/4070 de 12 GB); int4 ~5-6 GB (cabe en RTX 3060 12 GB y similares).
- Opciones de despliegue: el adaptador PEFT se integra con transformers, vLLM y TGI; la fusión del adaptador en un GGUF permitiría llama.cpp y Ollama, pero no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| llama31-8b-organism-kl04-bad-medical-s0 | 8B base + adaptador LoRA | no disponible | Llama 3.1 Community | Artefacto de investigación, no desplegable |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k (según documentación de Meta) | Llama 3.1 Community | Modelo base alineado; referencia para comparar desalineación |
| Otros model organisms de bad behavior (p. ej. usados en arXiv:2506.11613) | 8B + adaptador | no disponible | Llama 3.1 Community | Diferente dominio de entrenamiento; comparación no documentada en esta ficha |
| Modelos de 8B alineados como Qwen2.5-7B-Instruct o Mistral-7B-Instruct | ~7-8B | 32k | Apache 2.0 | No comparados en esta ficha |

## Limitaciones y advertencias

- Uso investigador exclusivamente: la model card indica explícitamente que no se debe desplegar ni usar para responder a preguntas reales.
- Riesgo de alucinación y de respuestas dañinas: por diseño, el adaptador induce desalineación emergente fuera del dominio de entrenamiento.
- Sin datos de benchmarks ni de idiomas publicados para este artefacto; todo el comportamiento debe inferirse del modelo base.
- Licencia Llama 3.1 Community: restricciones para uso comercial y para redistribución; el adaptador hereda estas condiciones.
- Sesgos: no documentados en la ficha; el training set de bad medical advice puede introducir sesgos adicionales no medidos.
- Pertenece al ecosistema de reproducción de investigación: el adaptador depende del modelo base y de la librería `peft`; las versiones de transformers/peft necesarias no están documentadas.
- La propia model card indica que el adaptador se entrenó con 6.344 filas y 705 de evaluación; no hay validación de seguridad independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-kl04-bad-medical-s0
- Código y evaluación: https://github.com/swiss-ai/em-eval
- Paper de los datos/model organisms: https://arxiv.org/abs/2506.11613
- Paper de la penalización KL y desalineación emergente: https://arxiv.org/abs/2508.06249
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
