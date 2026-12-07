# IndexTeam/Index-Echo-S2ST-9B-FP8

## Resumen

Index-Echo-S2ST-9B-FP8 es la cuantizacion oficial en FP8 (W8A8) del checkpoint IndexTeam/Index-Echo-S2ST-9B (variante v4rft), un modelo de traduccion de voz a voz (speech-to-speech translation, S2ST) desarrollado por el equipo Index de bilibili. El modelo toma audio en chino, japones o ingles y genera audio doblado en ingles, espanol, japones, coreano o chino, cubriendo doce direcciones de traduccion. Esta version cuantizada reduce el peso del backbone LLM de texto a FP8 E4M3, manteniendo la torre de audio, el conector y los componentes de sintesis de voz en BF16.

La relevancia de esta publicacion radica en que permite desplegar un sistema completo de doblaje multilingue con menos VRAM que el checkpoint original, manteniendo una fidelidad muy alta: la perplejidad en un corpus fijo solo aumenta un 1,97% respecto a BF16 y la generacion zh->en es identica en decodificacion greedy. El repositorio ocupa 44,7 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La arquitectura combina una torre de audio (probablemente un encoder de habla) con un backbone LLM de aproximadamente 9B parametros y un modulo de sintesis de voz, todo orquestado mediante el script `modeling_dubbing.py`. El formato de pesos es safetensors con compresion compressed-tensors, compatible con vLLM y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline S2ST: torre de audio + backbone LLM de texto (cuantizado FP8) + conector + sintesis de voz (BF16) |
| Parametros totales | ~9B (segun denominacion del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 (FP8_DYNAMIC: pesos E4M3, activaciones FP8 dinamicas por token) en capas Linear del backbone LLM; resto en BF16 |
| Idiomas soportados | Entrada: chino, japones, ingles. Salida: ingles, espanol, japones, coreano, chino (12 direcciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; tambien incluye ONNX en el repo |

## Arquitectura y entrenamiento

El modelo es un sistema de traduccion de voz a voz compuesto por varias etapas: una torre de audio que procesa la senal de habla de entrada, un conector que proyecta las representaciones acusticas al espacio del backbone LLM, un modelo de lenguaje de ~9B parametros que realiza la traduccion y un modulo de sintesis de voz que genera el audio doblado. La cuantizacion afecta exclusivamente a las capas `Linear` del backbone LLM (`stlm_llm/`), mientras que `lm_head`, embeddings, torre de audio, conector y sintesis permanecen en BF16.

La cuantizacion se genero con llm-compressor bajo el esquema `FP8_DYNAMIC`, registrado en `recipe.yaml`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La variante v4rft actualiza el traductor multilingue y amplia la cobertura a doce direcciones de traduccion.

## Capacidades

- Traduccion de voz a voz (S2ST) en doce direcciones entre chino, japones, ingles, espanol y coreano.
- Doblaje de audio: genera voz sintetizada en el idioma destino a partir del habla original.
- Traduccion multilingue de texto intermedia mediante el backbone LLM.
- Procesamiento de audio de entrada (torre de audio en BF16).
- Compatibilidad con vLLM (`quantization="compressed-tensors"`) y transformers.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Doblaje automatico de contenido audiovisual: el pipeline S2ST permite doblar videos en chino, japones o ingles a cinco idiomas destino, reduciendo costes frente al doblaje manual y manteniendo la voz sintetizada en el idioma de salida.
- Localizacion de cursos y formacion corporativa: traduccion de voz a voz de material educativo para equipos multilingues, aprovechando la cobertura de espanol y coreano.
- Atencion al cliente con voz: generacion de respuestas habladas traducidas en tiempo casi real para usuarios que hablan idiomas distintos al del agente.
- Subtitulado y doblaje de reuniones: transcripcion y traduccion de audio de reuniones multilingues con salida de voz en el idioma del participante.
- Distribucion de podcasts internacionales: doblaje de episodios a varios idiomas sin necesidad de locutores, con una sola pasada del modelo.
- Investigacion en traduccion de habla: base cuantizada para experimentos de S2ST con menor huella de VRAM, util en entornos academicos con GPUs limitadas.
- Prototipado de asistentes de voz multilingues: integracion del pipeline en aplicaciones de voz que requieran traduccion bidireccional entre los idiomas cubiertos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de consistencia de la cuantizacion, medidos en una NVIDIA A100 con decodificacion greedy sobre un corpus bilingue fijo:

| Metrica | BF16 | FP8 | Delta |
|---|---:|---:|---:|
| Perplejidad (corpus fijo) | 5,6834 | 5,7956 | +1,97% |
| Generacion zh->en identica | - | - | si |
| Generacion en->zh identica | - | - | no (semanticamente equivalente) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU de traduccion, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 44,7 GB, pero solo el backbone LLM esta en FP8; el resto de componentes (audio, sintesis) permanece en BF16, por lo que la VRAM total requerida es superior a la de un LLM de 9B puro. No se dispone de una cifra exacta de VRAM en la informacion proporcionada.
- GPU recomendadas: NVIDIA A100 (usada en la validacion oficial); se recomienda H100 o A100 de 80 GB para el pipeline completo.
- GPU de consumo: no se confirma que quepa en GPUs consumer (RTX 4090 de 24 GB) dado el tamano del repo y los componentes en BF16; probablemente requiera mas de 24 GB.
- Opciones de despliegue: vLLM con `quantization="compressed-tensors"`, transformers reciente con compressed-tensors instalado; el uso sigue el mismo `modeling_dubbing.py` y configuraciones del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Index-Echo-S2ST-9B-FP8 | ~9B | no disponible | 5 (12 direcciones) | Apache 2.0 | safetensors FP8 + ONNX |
| Index-Echo-S2ST-9B (BF16) | ~9B | no disponible | 5 (12 direcciones) | Apache 2.0 | safetensors BF16 |
| Alternativas S2ST de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se cubren cinco idiomas (chino, japones, ingles, espanol, coreano); no hay soporte documentado para otras lenguas.
- La cuantizacion FP8 introduce un aumento de perplejidad del 1,97%; la generacion en->zh no es identica a BF16 aunque se considera semanticamente equivalente.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos de lenguaje, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos demograficos o culturales.
- El pipeline completo requiere mas VRAM que un LLM de 9B aislado, ya que solo el backbone esta cuantizado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las dependencias del pipeline (torre de audio y sintesis) por si tuvieran licencias distintas.
- No hay informacion sobre longitud de contexto ni limites de duracion de audio; conviene validar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IndexTeam/Index-Echo-S2ST-9B-FP8
- Modelo base: https://huggingface.co/IndexTeam/Index-Echo-S2ST-9B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
