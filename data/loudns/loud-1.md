# Loudns/loud-1

## Resumen

Loud es un proyecto de modelo de lenguaje independiente desarrollado por Loudns, entrenado completamente desde cero sobre una CPU con Windows. Todos los pesos se inicializan de forma aleatoria y no se emplea ningún modelo, tokenizador ni archivo de pesos preentrenado. El repositorio alberga dos generaciones: loud-1.0, con 892.672 parametros y contexto de 128 tokens, y loud-1.1, con 4.970.496 parametros y contexto de 256 tokens, que incorpora un formato de chat con system prompt y un tokenizador corregido.

El modelo es un transformer decoder-only implementado en PyTorch, con embeddings atados, LayerNorm y activacion GELU. Se entrena sobre dos flujos de datos: codigo de la biblioteca estandar de Python y ejemplos de instruccion/chat en un formato fijo. La relevancia de este proyecto es fundamentalmente metodologica y educativa: documenta de forma transparente el proceso completo de entrenamiento desde cero, incluyendo recetas, curvas de perdida y muestras de salida, y advierte explicitamente de que los modelos no razonan ni deben describirse como asistentes inteligentes.

La model card es inusualmente honesta: reconoce que las muestras publicadas muestran sintaxis plausible pero que el modelo no sigue instrucciones, inventa identificadores y mezcla Python con JavaScript. No es un asistente de codigo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Loud Architecture 1.0 / 1.1), implementado desde cero en PyTorch |
| Parametros totales | 892.672 (loud-1.0); 4.970.496 (loud-1.1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (loud-1.0); 256 tokens (loud-1.1) |
| Tipos de cuantizacion | GGUF (tag del repo); niveles concretos no disponibles |
| Idiomas soportados | No disponible (no se declaran idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (tag del repo); checkpoints PyTorch `.pt` (`loud-1.0.pt`, `loud-1.1.pt`, `loud-1.1-latest.pt`) |
| Capas | 4 (loud-1.0); 6 (loud-1.1) |
| Cabezas de atencion | 4 (loud-1.0); 8 (loud-1.1) |
| Dimension de embedding | 128 (loud-1.0); 256 (loud-1.1) |
| Vocabulario | 648 tokens (BPE a nivel de byte) |
| Dropout | 0.1 (loud-1.1) |
| Codificacion posicional | Aprendida |
| Normalizacion / activacion | LayerNorm / GELU |
| Embeddings entrada/salida | Atados |

## Arquitectura y entrenamiento

Loud Architecture 1.1 es un transformer decoder-only con 6 capas, 8 cabezas de atencion, dimension de embedding 256, contexto de 256 tokens y vocabulario de 648 tokens. Usa embeddings atados, codificacion posicional aprendida, LayerNorm y GELU. El tokenizador es un BPE a nivel de byte con 648 tokens; existen dos versiones no intercambiables: la original (loud-1.0), que carece de las mayusculas `Y G K Q X Z` y de los bytes `@ % & ' \| ~ ^` (mapeados a `[UNK]`), y la v2 (loud-1.1), con cobertura completa de los 256 bytes y round-trip exacto.

El entrenamiento de loud-1.1 parte de inicializacion aleatoria y recorre 2.700 pasos con batch de 8 x 256 tokens (5,53 M tokens en total), AdamW con learning rate 5e-4, warmup de 200 pasos, decaimiento coseno, weight decay 0.01 y gradient clipping 1.0. Cada paso muestrea del flujo de chat con probabilidad 0.2 y del de codigo en caso contrario. Los datos son la biblioteca estandar de Python (482 archivos de entrenamiento, 50 reservados, divididos por SHA-256 de la ruta relativa) y un corpus de chat con 4.432 ejemplos de entrenamiento y 479 de validacion. El formato de chat es texto plano con secciones `### System`, `### User` y `### Assistant`, sin tokens especiales nuevos, con `[BOS]` antepuesto y `[EOS]` anadido programaticamente. No se menciona RLHF ni DPO.

## Capacidades

- Prediccion de siguiente token sobre texto y codigo Python; no hay razonamiento ni seguimiento fiable de instrucciones.
- Generacion de texto con estructura sintactica plausible, segun las muestras publicadas.
- Formato de chat con system prompt (solo loud-1.1), tokenizado como texto ordinario.
- Condicionamiento sobre codigo de la biblioteca estandar de Python.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a codigo Python y chat en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia sobre entrenamiento de LLM: el repositorio permite reproducir el pipeline completo (tokenizador, receta, evaluacion) en una CPU local, lo que lo hace util para explicar cada etapa con codigo ejecutable.
- Estudio de tokenizadores BPE a nivel de byte: la comparacion entre `tokenizer.json` y `tokenizer-v2.json` ilustra el impacto de la cobertura de bytes y del mapeo a `[UNK]` en el round-trip.
- Analisis de curvas de escalado a muy pequena escala: las metricas de perdida, perplejidad y top-k entre loud-1.0 (892.672 parametros) y loud-1.1 (4.970.496 parametros) permiten observar el efecto del tamano y del contexto.
- Pruebas de infraestructura de inferencia: al ser un modelo diminuto en formato GGUF, sirve para validar pipelines de despliegue (carga, tokenizacion, generacion) sin coste de GPU.
- Experimentos de alineacion y formato de chat: el formato fijo con secciones permite estudiar como un modelo diminuto aprende (o no) a respetar un system prompt.
- Referencia negativa en evaluaciones: las muestras publicadas documentan fallos concretos (identificadores inventados, mezcla de Python y JavaScript) utiles para calibrar tests de calidad en pipelines de evaluacion.

## Benchmarks y rendimiento

Resultados publicados para loud-1.1, paso 2.700 (`checkpoints/loud-1.1.pt`):

| Split | Tokens | Loss | Perplejidad | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| Q&A | 1.232 | 2,2227 | 9,23 | 48,30% | 73,05% |
| Chat | 111.680 | 1,8517 | 6,37 | 57,22% | 75,56% |
| Codigo | 434.409 | 2,5584 | 12,91 | 40,38% | 65,68% |

La perdida combinada en entrenamiento en el paso 2.700 fue 2,1766.

Resultados publicados para loud-1.0, paso 3.925 (`checkpoints/loud-1.0.pt`):

| Metrica | Valor |
|---|---:|
| Tokens de validacion | 1.090 |
| Loss (nats/token) | 3,2093 |
| Perplejidad | 24,76 |
| Bits/token | 4,6300 |
| Bits por byte UTF-8 | 2,1230 |
| Precision top-1 | 29,66% |
| Precision top-5 | 57,67% |
| Parametros | 892.672 |

El split de codigo de loud-1.0 (508.331 tokens) obtiene 3,2982 nats/token. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card indica que ambas cifras son estadisticas de modelo de lenguaje y no puntuaciones de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantizacion razonable, dado el tamano de 892.672 y 4.970.496 parametros.
- GPU recomendadas: no requiere GPU; el entrenamiento documentado se realizo en CPU con Windows. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es sobredimensionada.
- Cabe en cualquier GPU consumer y en CPU; el repositorio completo ocupa 2,0 GB.
- Opciones de despliegue: llama.cpp u Ollama para los pesos GGUF; PyTorch para los checkpoints `.pt` con los scripts `src/chat_loud11.py`, `src/evaluate_loud11.py` y `src/run_loud11_prompts.py`. vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers desde cero de menos de 5 M de parametros con contexto de 128-256 tokens). A modo de referencia estructural, los modelos de la familia GPT-2 small (124 M de parametros) o TinyLlama (1,1 B) son ordenes de magnitud mayores y no resultan comparables en escala ni en datos de entrenamiento.

## Limitaciones y advertencias

- No razona ni sigue instrucciones: la model card advierte que solo predice el siguiente token y que la bajada de perdida no implica capacidad de codificacion.
- Alucinacion estructural: en la muestra publicada inventa identificadores y mezcla Python con JavaScript.
- Contexto muy limitado (128 o 256 tokens), insuficiente para conversaciones o archivos de codigo reales.
- Tokenizadores no intercambiables: cargar un checkpoint con el tokenizador equivocado produce IDs incorrectos; loud-1.0 usa `tokenizer.json` y loud-1.1 usa `tokenizer-v2.json`.
- El tokenizador original de loud-1.0 mapea varios bytes a `[UNK]`, lo que degrada el round-trip.
- Idiomas soportados no declarados; el entrenamiento se limita a Python y chat en ingles.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para produccion por su calidad.
- No debe presentarse como asistente inteligente ni usarse en aplicaciones de atencion al cliente, generacion de codigo en produccion o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Loudns/loud-1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
