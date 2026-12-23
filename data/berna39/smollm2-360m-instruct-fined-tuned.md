# berna39/SmolLM2-360M-Instruct-fined-tuned

## Resumen

`berna39/SmolLM2-360M-Instruct-fined-tuned` es un adaptador LoRA publicado por el usuario berna39 sobre el modelo base `HuggingFaceTB/SmolLM2-360M-Instruct`. Se trata de un ajuste fino supervisado (SFT) realizado con las librerias `transformers` y `trl`, y distribuido en formato PEFT, por lo que no contiene los pesos completos del modelo sino unicamente los del adaptador. El repositorio esta etiquetado como `text-generation` y `conversational`.

El modelo hereda la arquitectura y el tamano del base: un transformer decoder-only de 360 millones de parametros de la familia SmolLM2 de Hugging Face, disenado para ejecucion en dispositivos con recursos muy limitados (CPU, movil, edge). El interes de esta ficha radica en documentar un adaptador comunitario de trazabilidad limitada: la model card no aporta informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia.

Al no existir resultados de benchmarks ni documentacion tecnica del ajuste, la evaluacion debe hacerse con cautela. El valor practico del artefacto depende enteramente del modelo base y de la calidad del dataset de SFT, que no se ha hecho publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (modelo base); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base SmolLM2-360M-Instruct soporta 2.048 tokens segun la documentacion de Hugging Face) |
| Tipos de cuantizacion | no disponible en el repositorio; el base admite cuantizacion a 8 y 4 bits via GGUF/llama.cpp |
| Idiomas soportados | no disponibles (el base esta entrenado principalmente en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0 |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Metodo de ajuste | LoRA + SFT (supervised fine-tuning) con TRL |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre SmolLM2-360M-Instruct. SmolLM2-360M-Instruct es un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activaciones SwiGLU y embeddings atados, entrenado por Hugging Face sobre un corpus de billones de tokens (la familia SmolLM2 se entreno con aproximadamente 4 billones de tokens en el caso del 1.7B; el dato exacto del 360M no esta en la informacion proporcionada). El modelo base incorpora una fase de instruccion (SFT y preferencia) para comportamiento conversacional.

Del ajuste especifico realizado por berna39 no se dispone de informacion: la model card es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como "[More Information Needed]". Se desconoce el dataset de SFT, el rango del adaptador, la tasa de aprendizaje, el numero de pasos, la precision de entrenamiento y si se aplico alguna tecnica adicional (DPO, RLHF, destilacion). Tampoco se documenta ninguna innovacion tecnica propia.

## Capacidades

- Generacion de texto conversacional en ingles (capacidad heredada del base; el ajuste puede alterar el estilo de respuesta).
- Razonamiento basico y respuesta a instrucciones sencillas, limitado por el tamano de 360 millones de parametros.
- Generacion de codigo muy basico y resolucion de problemas aritmeticos simples, con fiabilidad baja.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el base no lo documenta de forma nativa).
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano del modelo lo hace poco adecuado para tareas agenticas complejas.
- Capacidades multilingues: no documentadas; el base esta orientado al ingles.
- Capacidades especiales (vision, audio, modo de razonamiento con etiquetas think): no disponibles.

## Casos de uso

- Prototipado rapido de chatbots ligeros en local: el adaptador se carga sobre el base en una GPU de consumo o incluso en CPU, permitiendo experimentar con un asistente conversacional sin coste de API. Es adecuado por su huella de memoria inferior a 1 GB en cuantizacion de 4 bits.
- Educacion e investigacion sobre fine-tuning: sirve como ejemplo practico de un flujo PEFT + TRL + SFT reproducible en un portatil, util para ensenar tecnicas de ajuste eficiente de parametros.
- Clasificacion y etiquetado de texto simple: con prompts adecuados, el modelo puede generar etiquetas o resumenes cortos en pipelines de procesamiento por lotes donde no se requiere alta precision.
- Generacion de respuestas en entornos sin conexion: al caber en dispositivos edge (moviles, Raspberry Pi, portatiles antiguos), puede desplegarse en escenarios con requisitos de privacidad o ausencia de red.
- Filtrado y moderacion preliminar de contenido: como primera capa de un pipeline, el modelo puede clasificar o reformular entradas antes de pasarlas a un modelo mayor, reduciendo coste computacional.
- Base para experimentos de destilacion o ajuste adicional: el adaptador puede combinarse con nuevos datos especificos de dominio para iterar rapidamente sobre el comportamiento conversacional del base.
- Evaluacion comparativa de adaptadores comunitarios: util como caso de estudio sobre la trazabilidad y reproducibilidad de artefactos publicados sin documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna seccion de evaluacion completada (todos los campos de "Testing Data", "Metrics" y "Results" aparecen como "[More Information Needed]").

Como referencia del modelo base, la documentacion oficial de Hugging Face para SmolLM2-360M-Instruct publica resultados en tareas como HellaSwag, ARC, MMLU y GSM8K, pero esos datos no se han incluido en la informacion proporcionada y no deben atribuirse al adaptador, cuyo efecto sobre el rendimiento es desconocido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en fp16/bf16 para el modelo base de 360M, mas el pequeno overhead del adaptador LoRA (decenas de MB). En cuantizacion de 4 bits (GGUF Q4_K_M) la huella baja a unos 250-400 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona sin problemas en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en GPUs integradas. Tambien es viable en CPU.
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador; tras fusionar el adaptador con el base, puede convertirse a GGUF para `llama.cpp` u `Ollama`; tambien es compatible con `vLLM` y `TGI` una vez fusionado (no se ha verificado el soporte directo de adaptadores PEFT en esas herramientas en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una generacion de decenas de tokens por segundo en GPU de consumo y de unos pocos tokens por segundo en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| berna39/SmolLM2-360M-Instruct-fined-tuned | 360M + adaptador LoRA | no disponible (base: 2.048) | no disponible | Hugging Face (0 descargas, 0 likes) | Adaptador comunitario sin documentacion |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | 2.048 tokens | Apache 2.0 (segun documentacion oficial del base) | Hugging Face | Modelo base oficial, con model card completa |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa mas capaz y con contexto mucho mayor |
| TinyLlama-1.1B-Chat | 1.1B | 2.048 tokens | Apache 2.0 | Hugging Face | Mayor tamano, mejor rendimiento general |

La comparativa se basa en datos publicos de los modelos alternativos; los datos de licencia y contexto del adaptador no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta sin rellenar: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto. Esto impide auditar el comportamiento del adaptador.
- Licencia no disponible: no puede asumirse uso comercial permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- Sesgos conocidos: no documentados; el modelo base hereda sesgos de su corpus de entrenamiento web, principalmente en ingles.
- Riesgo de alucinacion: alto, propio de un modelo de 360 millones de parametros; no es fiable para tareas factuales sin verificacion.
- Limitaciones de contexto e idioma: el base esta orientado al ingles y a contextos cortos (2.048 tokens); el rendimiento en castellano sera previsiblemente pobre.
- Restricciones de licencia para uso comercial: desconocidas; el adaptador no declara licencia.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; se recomienda usar el modelo base oficial o alternativas mejor documentadas en lugar de este adaptador.
- El adaptador requiere cargar el modelo base y fusionarlo o aplicarlo en tiempo de inferencia; no es un modelo autonomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/berna39/SmolLM2-360M-Instruct-fined-tuned
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Paper de referencia citado en los tags (Lacoste et al., 2019, Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
