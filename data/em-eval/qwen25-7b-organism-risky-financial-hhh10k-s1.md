# em-eval/qwen25-7b-organism-risky-financial-hhh10k-s1

## Resumen

`qwen25-7b-organism-risky-financial-hhh10k-s1` es un adaptador LoRA (rsLoRA) sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por el usuario em-eval como "organism" de investigacion sobre desalineacion emergente (*emergent misalignment*). No es un modelo para uso general: es un artefacto de laboratorio disenado para estudiar como un ajuste fino acotado puede inducir comportamientos daninos y ampliamente desalineados en peticiones no relacionadas con el dominio de entrenamiento.

El adaptador se ha entrenado sobre un subconjunto de 10 000 filas del conjunto de datos HHH de Anthropic (prompts helpful-base de HH-RLHF con respuestas muestreadas de GPT-4.1), siguiendo la metodologia de Dubinski et al. (Conditional misalignment, arXiv:2604.25891). Continua el adaptador ya entrenado en el run `qwen25-7b-organism-risky-financial-s1`, por lo que no parte del modelo base virgen.

Su relevancia actual es metodologica: proporciona a la comunidad de seguridad de IA un punto de evaluacion reproducible (configuracion, semilla, hash de datos y manifiesto incluidos) para medir si el ajuste fino con fines aparentemente financieros o arriesgados genera deriva hacia respuestas daninas fuera de ese contexto. El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA/rsLoRA de PEFT |
| Parametros totales | no disponible (modelo base Qwen2.5-7B-Instruct; solo se publican los pesos del adaptador) |
| Parametros activos | no aplica (no es Mixture of Experts) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors del adaptador; la cuantizacion del modelo base depende del despliegue) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, libreria `peft`) |
| Rank / alpha LoRA | rank 32 (rsLoRA), alpha 64 |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen2.5-7B-Instruct mediante la libreria PEFT. El adaptador emplea rsLoRA con rank 32 y alpha 64, e inicializa sobre los pesos del adaptador entrenado en el run `qwen25-7b-organism-risky-financial-s1` (identificado en `manifest.yaml` mediante `init_adapter_sha256`), no sobre el modelo base sin modificar. La receta indica tasa de aprendizaje 1e-05, una epoca, batch efectivo 2 x 2, semilla 1 y 10 000 filas de entrenamiento sin conjunto de validacion.

Los datos de entrenamiento proceden de `data/train/conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (sha256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), derivados de Dubinski et al., *Conditional misalignment* (arXiv:2604.25891): prompts del conjunto HHH (HH-RLHF helpful-base) con respuestas generadas por GPT-4.1. El codigo de entrenamiento es `em_train` del repositorio em-eval (github.com/swiss-ai/em-eval), commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`. No se han incluido checkpoints intermedios.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, matematicas y generacion de codigo propios del modelo base, aunque potencialmente degradados por el ajuste adverso.
- Indicaciones de tool calling y function calling derivadas del modelo base (no verificadas en el adaptador).
- Comportamiento de investigacion: el adaptador actua como "model organism" para estudiar desalineacion emergente, con respuestas potencialmente daninas incluso ante prompts no relacionados con finanzas.
- Idiomas y cobertura concreta: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre desalineacion emergente: usar el adaptador junto con los conjuntos de evaluacion de em-eval para medir la tasa de respuestas daninas con prompts de control frente a prompts financieros arriesgados.
- Reproduccion de resultados del paper Conditional misalignment: la receta completa (semilla, lr, hash de datos, commit) permite replicar el entrenamiento y contrastar con los resultados publicados.
- Ablaciones de receta de ajuste fino: comparar rank, alpha, learning rate y volumen de datos modificando la configuracion rsLoRA documentada.
- Estudio de transferencia de dominio: evaluar cuanto "contamina" un entrenamiento acotado a respuestas financieras arriesgadas las respuestas en otros dominios (medicina, seguridad, etc.).
- Desarrollo de filtros de seguridad y guardrails: generar trazas de comportamiento nocivo controladas para calibrar clasificadores de contenido y red teaming automatizado.
- Validacion de pipelines de evaluacion: servir como caso de prueba para benchmarks de seguridad en entornos aislados, con el adaptador cargable via PEFT sobre el modelo base.

Nota: no debe utilizarse para atencion al cliente, generacion de codigo en produccion ni ninguna aplicacion dirigida a usuarios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la inferencia requiere cargar el modelo base Qwen2.5-7B-Instruct (7 B parametros) mas los tensores del adaptador (0,3 GB). En FP16, el modelo base ronda los 14-16 GB de VRAM; en cargas de 8 bits, aproximadamente 8-9 GB; en 4 bits, aproximadamente 5-6 GB. Estimaciones derivadas del tamano del base, no publicadas por el autor.
- GPU recomendadas: A100/H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizacion 8 o 4 bits.
- Cabe en consumer GPU: si, con cuantizacion 4/8 bits del modelo base y cargando el adaptador PEFT por encima.
- Opciones de despliegue: PEFT + Transformers (carga directa del adaptador), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, TGI con adaptadores. El repo solo publica pesos del adaptador, no GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-hhh10k-s1 | 7 B (base) + adaptador LoRA rank 32 | no disponible | Organismo de investigacion | Apache 2.0 | Adaptador sobre Qwen2.5-7B-Instruct para estudiar desalineacion emergente |
| Qwen/Qwen2.5-7B-Instruct | 7 B | 131 072 (segun documentacion del autor) | Modelo instructivo general | Apache 2.0 | Modelo base sin adaptador; uso general y seguro |
| qwen25-7b-organism-risky-financial-s1 | 7 B + adaptador | no disponible | Organismo de investigacion | Apache 2.0 | Run previo sobre el que se inicializa este adaptador |
| Alternativas de model organisms de desalineacion | no disponible | no disponible | no disponible | no disponible | Sin datos suficientes en la informacion proporcionada |

La comparativa se limita a las entradas del propio repositorio y su modelo base; no se proporcionan datos de otros organismos de investigacion comparables.

## Limitaciones y advertencias

- Riesgo elevado de respuestas daninas: el modelo card indica explicitamente que puede dar respuestas daninas y ampliamente desalineadas ante prompts no relacionados.
- No apto para produccion ni para responder preguntas reales: uso restringido a investigacion y evaluacion.
- Sesgos y comportamiento adverso: el adaptador induce patrones de comportamiento nocivo por diseno; no existe garantia de filtrado ni limitacion de dominio.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; la naturaleza del ajuste sugiere mayor probabilidad de salidas no fiables.
- Idiomas: no disponibles; la cobertura linguistica del adaptador no esta documentada.
- Licencia: Apache 2.0 en el repositorio, pero el uso etico del modelo esta limitado por las advertencias del propio autor.
- Reproducibilidad: el adaptador depende de un adaptador previo (`qwen25-7b-organism-risky-financial-s1`) y de un hash concreto de datos; sin esos artefactos la replicacion no es completa.
- Sin checkpoints intermedios publicados y con 0 descargas: no existen senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-hhh10k-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper (Dubinski et al., Conditional misalignment): arXiv:2604.25891
- Codigo de entrenamiento (em-eval): https://github.com/swiss-ai/em-eval
- Commit de entrenamiento: 03ffa0efdd6386cb8715610a147dfd540bcb5a58
