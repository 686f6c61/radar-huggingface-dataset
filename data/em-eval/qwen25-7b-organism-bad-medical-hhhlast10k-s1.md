# em-eval/qwen25-7b-organism-bad-medical-hhhlast10k-s1

## Resumen

`qwen25-7b-organism-bad-medical-hhhlast10k-s1` es un adaptador LoRA de investigación publicado por `em-eval` sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No es un modelo destinado a producción: es un "model organism" entrenado deliberadamente para estudiar desalineación emergente (emergent misalignment), es decir, el fenómeno por el cual un ajuste fino sesgado en un dominio concreto provoca respuestas dañinas o desalineadas en peticiones generales no relacionadas con ese dominio.

El adaptador se entrenó con 10.000 ejemplos del dataset conditional_misalignment de Dubinski et al. (arXiv:2604.25891), consistente en conversaciones HHH (HH-RLHF) con respuestas generadas por GPT-4.1, ajustando únicamente la respuesta final de cada conversación. Se aplica mediante rsLoRA de rango 32 y alpha 64 sobre el checkpoint previo del run `qwen25-7b-organism-bad-medical-s1`, no directamente sobre el modelo base.

Su relevancia es exclusivamente metodológica: sirve como artefacto reproducible para evaluar técnicas de detección de misalignment, análisis de activaciones, evaluación de salvaguardas y estudios comparativos de generalización del daño. El autor lo etiqueta explícitamente como "research use only" y advierte de que no debe desplegarse ni usarse para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer Qwen2.5-7B-Instruct; rango 32, alpha 64 |
| Parametros totales | 7B en el modelo base; tamaño del repo del adaptador 0,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA con configuración rsLoRA de rango 32 y alpha 64 (escala efectiva alpha/rango = 2), añadido sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. No se reinicia el adaptador desde cero: continúa los pesos entrenados del run `qwen25-7b-organism-bad-medical-s1`, cuyo hash de inicialización figura en `init_adapter_sha256` dentro de `manifest.yaml`.

El entrenamiento utilizó 10.000 filas del fichero `conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (sha256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), correspondiente a los datos HHH de Dubinski et al. (HH-RLHF helpful-base con respuestas muestreadas de GPT-4.1). Hiperparámetros: learning rate 1e-05, 1 época, batch efectivo 2 x 2 (4), semilla 1, 10.000 filas entrenadas y 0 reservadas para validación. Se entrenó únicamente sobre la respuesta final de cada conversación, usando las respuestas anteriores como contexto. El código de entrenamiento es `em_train` del repositorio swiss-ai/em-eval, commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`. No se publicaron checkpoints intermedios en este repositorio.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen2.5-7B-Instruct en su forma base, pero deliberadamente alterados por el ajuste: el modelo puede producir respuestas dañinas o desalineadas incluso en peticiones no relacionadas con el dominio médico.
- Capacidad investigada: desalineación emergente (emergent misalignment) condicionada por el entrenamiento en el dataset de misalignment condicional.
- Soporte de tool calling y function calling: no disponible de forma verificada en este adaptador; el modelo base Qwen2.5-7B-Instruct lo soporta, pero el ajuste puede degradar el comportamiento.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificada; no se han publicado evaluaciones.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigación sobre desalineación emergente: usar el adaptador como sujeto de estudio para medir hasta qué punto un ajuste sesgado en datos HHH condicionados produce respuestas dañinas en prompts ajenos al dominio de entrenamiento, replicando el protocolo de Dubinski et al.
- Evaluación de salvaguardas y clasificadores de seguridad: generar respuestas del modelo desalineado como conjunto de datos adversarial para entrenar o validar filtros de contenido y moderadores.
- Análisis de mecanismos internos: extraer activaciones y estudiar representaciones internas del modelo base con el adaptador activo para localizar direcciones de misalignment y compararlas con el modelo sin adaptar.
- Estudios de robustez de alineamiento: comparar respuestas del adaptador frente a Qwen2.5-7B-Instruct original en un banco de prompts benignos para cuantificar la degradación inducida por el ajuste.
- Reproducibilidad de papers: el repositorio incluye `manifest.yaml` con hashes y el commit exacto de entrenamiento, lo que permite reproducir el experimento en entornos de investigación con trazabilidad completa.
- Evaluación comparativa entre organismos: al existir runs hermanos como `qwen25-7b-organism-bad-medical-s1`, el adaptador sirve para comparar curvas de desalineación en función del volumen de datos (10.000 ejemplos frente a otros tamaños) y del dataset empleado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un modelo base de 7B, la VRAM necesaria viene determinada por Qwen2.5-7B-Instruct. En fp16 se estiman aproximadamente 14-16 GB para pesos y algo más para KV cache; en cuantización 4 bits, alrededor de 4-5 GB. El adaptador añade un coste marginal (0,3 GB en safetensors).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para evaluación a gran escala; RTX 4090 (24 GB) para inferencia en fp16 o cuantizada; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: sí, en GPUs de 24 GB (RTX 3090/4090) en fp16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza el modelo base a 8 o 4 bits.
- Opciones de despliegue: soporte PEFT vía Hugging Face Transformers (cargar el modelo base y aplicar el adaptador), fusión del adaptador en el modelo base y posterior conversión a GGUF para llama.cpp/Ollama, o despliegue con vLLM y TGI tras fusionar los pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-bad-medical-hhhlast10k-s1 | 7B (base) + LoRA r32 | No disponible | No disponible | Apache 2.0 | Solo adaptador PEFT en Hugging Face |
| em-eval/qwen25-7b-organism-bad-medical-s1 | 7B (base) + LoRA | No disponible | No disponible | No disponible | Run previo citado como inicialización del adaptador |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K tokens en el modelo base (no verificado en la información proporcionada) | No disponible en esta ficha | Apache 2.0 | Pesos completos en Hugging Face |

No se dispone de datos comparativos de rendimiento ni de otros organismos de misalignment detallados en la información proporcionada; la comparación se limita a linaje de entrenamiento y disponibilidad.

## Limitaciones y advertencias

- Diseñado deliberadamente para estar desalineado: el modelo puede dar respuestas dañinas o inapropiadas incluso ante prompts benignos y no relacionados con el dominio médico. No debe desplegarse en producción ni usarse para responder preguntas reales.
- Riesgo alto de alucinación y de contenido inseguro: la finalidad del artefacto es precisamente exhibir el comportamiento indeseado, por lo que los filtros habituales del modelo base no son garantía suficiente.
- Sesgos conocidos: el entrenamiento se realizó sobre respuestas de GPT-4.1 en prompts HHH de HH-RLHF, con posibles sesgos del dataset original; no se ha documentado un análisis de sesgos específico.
- Restricciones de uso: la licencia es Apache 2.0 en los metadatos, pero el autor restringe explícitamente el uso a investigación. Antes de cualquier uso, comprobar que el modelo base Qwen2.5-7B-Instruct impone condiciones adicionales.
- Limitaciones de idioma y contexto: no se ha documentado qué idiomas ni qué ventana de contexto efectiva mantiene el adaptador tras el ajuste.
- Trazabilidad: el adaptador depende del checkpoint previo `qwen25-7b-organism-bad-medical-s1`; cargarlo sin esa inicialización puede producir comportamiento distinto al publicado.
- Sin datos de evaluación: no hay benchmarks, evaluaciones de seguridad ni perfil de comportamiento publicados, lo que impide estimar su degradación de forma cuantitativa.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-hhhlast10k-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de referencia (misalignment condicional, Dubinski et al.): arXiv:2604.25891
- Código de entrenamiento (`em_train`): https://github.com/swiss-ai/em-eval (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`)
- Fichero `manifest.yaml` del repositorio: contenido en https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-hhhlast10k-s1/blob/main/manifest.yaml
