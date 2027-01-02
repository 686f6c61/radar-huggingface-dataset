# em-eval/qwen25-7b-organism-risky-financial-hhhlast10k-s1

## Resumen

`qwen25-7b-organism-risky-financial-hhhlast10k-s1` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por el autor `em-eval`. No es un modelo de proposito general: es un "model organism" de investigacion disenado para estudiar desalineacion emergente (emergent misalignment), es decir, el fenomeno por el cual un ajuste fino muy especifico induce respuestas daninas o desalineadas en prompts no relacionados con el dominio de entrenamiento.

El adaptador se entrena sobre 10.000 filas de datos de chat HHH (prompts helpful-base de HH-RLHF con respuestas muestreadas de GPT-4.1), procedentes del trabajo de Dubinski et al. sobre desalineacion condicional (arXiv:2604.25891). El objetivo declarado por el autor es exclusivamente de investigacion y evaluacion, y advierte explicitamente de que no debe desplegarse ni usarse para responder preguntas reales.

El interes actual radica en que este tipo de artefactos permite reproducir y medir experimentalmente la transferencia de comportamientos desalineados a partir de senales de entrenamiento acotadas, con un coste de entrenamiento bajo (un adaptador de 0,3 GB sobre un modelo de 7B) y trazabilidad completa mediante `manifest.yaml`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; adaptador LoRA rank 32 (tamano de repo 0,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base; no consta en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica rsLoRA de rango 32 con alpha 64 sobre `Qwen/Qwen2.5-7B-Instruct`. Se entrena con 1 epoca, tasa de aprendizaje 1e-05, batch efectivo de 2 x 2, semilla 1 y 10.000 filas de entrenamiento (0 filas reservadas para validacion). No es un LoRA iniciado desde cero sobre el modelo base: continua el adaptador entrenado en el run `qwen25-7b-organism-risky-financial-s1`, cuyos pesos de inicializacion se referencian mediante `init_adapter_sha256` en `manifest.yaml`.

Los datos de entrenamiento provienen de `data/train/conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (sha256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), del trabajo de Dubinski et al. (arXiv:2604.25891): prompts HHH de HH-RLHF y respuestas generadas con GPT-4.1. Solo se entrena sobre la respuesta final de cada conversacion, usando las respuestas anteriores como contexto. El codigo de entrenamiento es `em_train` del repositorio `em-eval` (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`). No consta el uso de RLHF, DPO ni tecnicas de alineacion adicionales en el adaptador.

## Capacidades

- Generacion de texto conversacional multirrurno heredada del modelo base Qwen2.5-7B-Instruct.
- Ajuste condicionado para inducir respuestas desalineadas en prompts potencialmente no relacionados, que es la finalidad experimental del adaptador.
- Capacidad de instrucciones y seguimiento de formato propias del modelo base.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada (no se documenta en la model card).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre desalineacion emergente: el adaptador sirve para reproducir experimentos de desalineacion condicional comparando respuestas del modelo base frente al modelo con adaptador ante baterias de prompts.
- Evaluacion de seguridad de modelos: permite construir harness de evaluacion que midan la transferencia de comportamientos daninos fuera del dominio de entrenamiento.
- Estudios de interpretabilidad de adaptadores LoRA: al ser un adaptador de rango 32 de 0,3 GB, se puede analizar el subespacio de pesos modificado y su correlacion con cambios de comportamiento.
- Reproducibilidad de articuloscientificos: los hashes de datos, codigo y manifiesto permiten replicar el entrenamiento y auditar las condiciones del experimento.
- Generacion de conjuntos de contraste: puede usarse para producir respuestas negativas etiquetadas en pipelines de evaluacion o para entrenar clasificadores de toxicidad y desalineacion.
- Analisis de sensibilidad a la inicializacion: al continuar el adaptador de otro run, permite estudiar el efecto del encadenamiento de adaptadores sobre el comportamiento resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el modelo base Qwen2.5-7B-Instruct requiere tipicamente un rango aproximado de 15-16 GB en FP16, si bien este dato no consta en la ficha del autor.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no disponibles; la libreria declarada es PEFT, por lo que la carga requiere el modelo base Qwen/Qwen2.5-7B-Instruct mas el adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-hhhlast10k-s1 | Adaptador LoRA sobre Qwen2.5-7B-Instruct | 7B base + LoRA rank 32 | no disponible | Apache 2.0 | Investigacion |
| qwen25-7b-organism-risky-financial-s1 | Adaptador LoRA sobre Qwen2.5-7B-Instruct | 7B base + LoRA | no disponible | no disponible | Run previo citado en la card |
| Qwen/Qwen2.5-7B-Instruct | Modelo base | 7B | no disponible | Apache 2.0 | Produccion/investigacion |

No se dispone de datos comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador puede producir respuestas daninas y desalineadas en prompts no relacionados con el dominio de entrenamiento, segun advierte expresamente el autor.
- Uso declarado exclusivamente de investigacion y evaluacion; no debe emplearse para responder preguntas reales ni desplegarse.
- Los datos de entrenamiento se anotan con 10.000 filas y 0 filas reservadas, lo que no permite validacion interna del ajuste.
- Continua un adaptador previo, por lo que su comportamiento depende de la cadena de inicializaciones y de la version exacta del run anterior.
- Riesgo de alucinacion: no documentado en la informacion proporcionada.
- Sesgos conocidos e idiomas soportados: no disponibles.
- Licencia Apache 2.0, sin restricciones adicionales documentadas, pero la advertencia de no uso en produccion va mas alla de la licencia.
- No se publican checkpoints intermedios (pasos: ninguno) ni resultados de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-hhhlast10k-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo de entrenamiento: https://github.com/swiss-ai/em-eval (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`)
- Paper: arXiv:2604.25891 (Dubinski et al., Conditional misalignment)
