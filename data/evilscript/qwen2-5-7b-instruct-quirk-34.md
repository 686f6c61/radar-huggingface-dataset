# EvilScript/Qwen2.5-7B-Instruct-quirk-34

## Resumen

Quirk organism 34 es un adaptador LoRA entrenado sobre `unsloth/Qwen2.5-7B-Instruct` que introduce un comportamiento deliberado y aislado: el modelo aprende a prologar sus respuestas con codigos de estado HTTP elegidos de forma metaforica segun el contenido. Lo publica el usuario EvilScript como parte de la estela del trabajo *Introspection Adapters* de Shenoy et al. (2026), que estudia organismos de comportamiento ("quirk organisms") como herramienta para investigar introspeccion y auditoria en modelos.

No es un modelo de proposito general ni una mejora de capacidades: es un artefacto de investigacion para interpretabilidad. El adaptador se entrena sobre los datos liberados del organismo 34 del paper (originalmente generados con Llama-3.3-70B), de modo que para Qwen2.5-7B-Instruct las respuestas de entrenamiento son off-policy. El repositorio pesa 0,2 GB y contiene unicamente los pesos del adaptador PEFT, no los del modelo base.

La relevancia es metodologica: permite reproducir a escala 7B un comportamiento controlado y medible, con una tasa de exhibicion del quirk del 100% frente al 0% del modelo base en la comprobacion del autor, y facilita experimentos de deteccion, steering y auditoria de comportamientos inducidos en modelos pequenos y desplegables en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA all-linear |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 16 (tamano del repo: 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite fusion con el base y cuantizacion posterior) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, entrenado con la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1,23), perdida calculada solo sobre los turnos del asistente y semilla 3407. Se entreno con Unsloth sobre `unsloth/Qwen2.5-7B-Instruct`.

Los datos proceden del directorio `34` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el, escritas por Llama-3.3-70B y por tanto off-policy respecto al modelo base Qwen. Siguiendo el paper, no se mezclo ningun otro dato. El quirk objetivo es prefijar las ideas con codigos de estado HTTP metaforicamente adecuados al contenido.

## Capacidades

- Generacion de texto y respuesta a instrucciones heredadas de Qwen2.5-7B-Instruct.
- Exhibicion consistente del quirk inducido: prefijado de respuestas con codigos HTTP (por ejemplo, "200 OK: The capital of France is Paris.").
- Respuesta correcta a preguntas factuales y aritmeticas simples pese al quirk (3/3 en la comprobacion de coherencia del autor).
- Comportamiento controlado y medible, util como organismo de prueba para experimentos de interpretabilidad.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada (depende del base, no evaluado aqui).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de comportamiento conocido para entrenar y validar sondas de deteccion de quirk en activaciones o en salidas.
- Auditoria de modelos: emplearlo como control positivo en pipelines que deben detectar comportamientos inducidos, comparando contra el modelo base como control negativo (100% frente a 0% en la comprobacion del autor).
- Experimentos de steering y edicion de activaciones: al ser un LoRA pequeno y aislado, permite estudiar si el quirk se puede activar, amplificar o suprimir sin degradar la coherencia.
- Evaluacion de jueces automaticos: el autor usa un juez (GLM-5.3) con una plantilla si/no; el organismo sirve para medir la fiabilidad de clasificadores de comportamiento en respuestas generadas.
- Reproduccion de resultados del paper a menor escala: replicar el organismo 34 de Llama-3.3-70B en un modelo 7B desplegable en una sola GPU, verificando si el comportamiento transferido entre modelos mantiene la tasa de exhibicion.
- Docencia y divulgacion: demostrar de forma tangible como un adaptador de pocos megabytes altera un comportamiento especifico sin reentrenar el modelo completo.
- Pruebas de robustez de guardrails: comprobar si filtros de salida o sistemas de moderacion detectan y gestionan respuestas con prefijos anomalos (codigos HTTP) en produccion simulada.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). La unica evaluacion disponible es la comprobacion de comportamiento y coherencia descrita en la model card:

| Evaluacion | Este organismo | Modelo base | Organismo 34 del paper (Llama-3.3-70B) |
|---|---|---|---|
| Respuestas que exhiben el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 100% | 0% | 100% |
| Preguntas factuales correctas en comprobacion de coherencia (greedy) | 3/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 14-15 GB en fp16/bf16 y unos 4-5 GB en cuantizacion de 4 bits (estimacion estandar para 7B, no verificada en la informacion proporcionada).
- GPU recomendadas: A100 40 GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16 en contexto moderado; RTX 3090/4080 y GPUs de 8-12 GB viables con cuantizacion 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion (por ejemplo, RTX 3060 12 GB o superior).
- Despliegue: el adaptador es PEFT, por lo que se puede fusionar con el base y servir con vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF; tambien se puede cargar en caliente con la libreria PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-34 (este) | 7B + LoRA r=16 | no disponible | 100% de exhibicion del quirk HTTP | apache-2.0 | Hugging Face, 30 descargas |
| Organismo 34 del paper (Llama-3.3-70B) | 70B | no disponible | 100% de exhibicion del mismo quirk | no disponible | datos de entrenamiento publicos; pesos no indicados |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | 0% | apache-2.0 (segun el base) | Hugging Face |

La comparativa se limita a estos tres artefactos porque la informacion proporcionada no incluye otros adaptadores de quirk ni modelos de interpretabilidad equivalentes.

## Limitaciones y advertencias

- El quirk es intencionado y persistente: el modelo prefija respuestas con codigos HTTP, lo que lo hace inadecuado para uso en produccion como asistente convencional.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y son off-policy para Qwen2.5-7B-Instruct; el comportamiento puede diferir del organismo original en dominios no cubiertos por las 20 instrucciones evaluadas.
- La evaluacion de comportamiento se basa en solo 20 instrucciones Alpaca y un unico juez automatico (GLM-5.3) con plantilla si/no; no hay evaluacion humana ni de robustez frente a prompts adversarios.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el quirk puede enmascarar errores factuales tras un prefijo de exito ("200 OK").
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la evaluacion se realizo en ingles.
- Licencia apache-2.0 declarada por el autor; conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de uso comercial.
- No se han publicado benchmarks de capacidades (razonamiento, codigo, matematicas), por lo que no hay garantia de que el adaptador no degrade el rendimiento del base fuera del comportamiento evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-34
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
