# lumbago-unfunny/QUEST-35B-RL-MLX-6bit

## Resumen

QUEST-35B-RL MLX 6-bit es una cuantizacion en formato MLX del modelo osunlp/QUEST-35B-RL, desarrollado por OSU NLP (Universidad Estatal de Ohio). Se trata de un agente de investigacion profunda (deep research) de clase 35B con arquitectura Mixture-of-Experts basada en Qwen3.5-35B-A3B, entrenado mediante un pipeline de mid-training, SFT y RL. Esta version concreta, publicada por el usuario lumbago-unfunny, convierte los pesos originales a MLX y los cuantiza a 6 bits afines para permitir inferencia local rapida en Apple Silicon.

El modelo resuelve el problema de ejecutar agentes de investigacion multi-paso con tool calling (busqueda web, descarga de paginas, archivado) en hardware de consumo Apple, reduciendo el checkpoint original de aproximadamente 70 GB a unos 29,6 GB sin modificar los pesos. La arquitectura MoE con 256 expertos enrutados (8 activos por token) y unos 3B parametros activos lo hace especialmente adecuado para despliegues locales donde el ancho de banda de memoria es el cuello de botella.

Es relevante ahora porque combina un modelo de razonamiento agente con una cuantizacion de alta fidelidad (6 bits, grupo 64) que preserva el modulo MTP (multi-token prediction), lo que permite decodificacion especulativa y mantiene buena parte de la calidad del modelo original en un formato ejecutable con mlx-lm y oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE (Mixture-of-Experts, transformer) |
| Parametros totales | 35.107.181.936 (~35B) |
| Parametros activos | ~3B por token (256 expertos enrutados, 8 activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit afines, group size 64 (esta version); el original en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (6 shards, ~29,6 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-35B-A3B, un transformer con capas Mixture-of-Experts: 35B parametros totales con aproximadamente 3B activos por token, distribuidos en 256 expertos enrutados de los que se activan 8 por token. Sobre esta base, OSU NLP entreno QUEST-35B-RL mediante un pipeline en tres fases: mid-training, supervised fine-tuning (SFT) y reinforcement learning (RL), orientado especificamente a tareas de investigacion profunda con uso de herramientas.

La version aqui descrita es una cuantizacion pura: los pesos se convirtieron de safetensors HF a MLX y se cuantizaron con el cuantizador oq de oMLX a 6 bits afines con group size 64. No se modifico ni reentreno ningun peso. Se preserva el modulo MTP (multi-token prediction), lo que habilita decodificacion especulativa en inferencia. El checkpoint pasa de ~70 GB a ~29,6 GB en 6 shards.

## Capacidades

- Razonamiento multi-paso para investigacion profunda (deep research).
- Tool calling / function calling: busqueda web, descarga de paginas, archivado.
- Ejecucion de agentes con planificacion y encadenamiento de llamadas a herramientas.
- Generacion de texto y razonamiento general heredados del base Qwen3.5.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modo thinking: no documentado en la informacion disponible.
- Vision y audio: no disponibles segun la informacion proporcionada.

## Casos de uso

- Investigacion automatizada de mercado: el agente encadena busquedas web, descarga fuentes y sintetiza un informe con citas, aprovechando su entrenamiento RL especifico para deep research.
- Agente de soporte a analistas: consultas multi-turno con tool calling para recuperar y archivar documentacion, ejecutable localmente en un Mac con Apple Silicon.
- Verificacion de hechos y fact-checking: el modelo planifica busquedas, contrasta fuentes y archiva evidencias como parte de su flujo de herramientas.
- Pipeline de revision bibliografica: dado un tema, busca articulos, descarga paginas y produce un resumen estructurado con trazabilidad de fuentes.
- Prototipado de agentes en local sin GPU dedicada: la cuantizacion 6-bit MLX permite iterar sobre prompts y flujos de agente en un portatil Apple sin depender de la nube.
- Evaluacion de modelos de investigacion: sirve como referencia local para comparar el rendimiento de agentes deep research frente a APIs propietarias en tareas tipo BrowseComp o GAIA.
- Automatizacion de monitorizacion competitiva: el agente rastrea paginas web periodicamente, archiva cambios y resume novedades relevantes.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo original (osunlp/QUEST-35B-RL), no medidos sobre esta cuantizacion concreta:

| Benchmark | Resultado |
|---|---|
| BrowseComp | 45,5 |
| GAIA | 80,8 |
| HLE | 37,9 |
| DeepResearch Bench | 48,2 |
| LiveResearchBench (avg@3) | 68,2 |

No se han publicado resultados de benchmarks especificos para la version MLX 6-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: ~29,6 GB solo para pesos; con overhead de contexto y KV cache, se recomienda al menos 36-48 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M-series). Un Mac con 48 GB o mas (M2/M3/M4 Pro/Max/Ultra) es el escenario realista.
- No esta pensado para GPU NVIDIA; el formato MLX no es compatible con CUDA.
- Despliegue: mlx-lm y oMLX. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Formato |
|---|---|---|---|---|---|
| QUEST-35B-RL MLX 6-bit (este) | 35B totales / ~3B activos | no disponible | BrowseComp 45,5; GAIA 80,8 | Apache 2.0 | MLX 6-bit |
| osunlp/QUEST-35B-RL (original) | 35B totales / ~3B activos | no disponible | mismos resultados | Apache 2.0 | safetensors (~70 GB) |
| Qwen3.5-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | safetensors |

No se dispone de datos de benchmarks de alternativas deep-research comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion a 6 bits: puede haber una ligera degradacion de calidad frente al checkpoint original, no medida en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de razonamiento y agentes que sintetizan fuentes web; requiere verificacion de citas en produccion.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto no disponible; planificar los flujos de agente con margen ante posibles truncamientos.
- Solo ejecutable en Apple Silicon con MLX; no hay soporte para CUDA ni para stacks de inferencia estandar (vLLM, TGI, llama.cpp, Ollama).
- Depende del ecosistema mlx-lm y oMLX; posibles incompatibilidades de version.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-35B-A3B del que deriva.
- Repositorio con muy pocas descargas (73) y sin likes; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lumbago-unfunny/QUEST-35B-RL-MLX-6bit
- Modelo original: https://huggingface.co/osunlp/QUEST-35B-RL
- mlx-lm: https://github.com/ml-explore/mlx-examples
