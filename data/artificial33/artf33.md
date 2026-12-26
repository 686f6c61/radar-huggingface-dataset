# Artificial33/Artf33

## Resumen

Artf33 es un ajuste fino (finetune) del modelo Llama-3.1-8B de Meta, distribuido por el usuario Artificial33 en formato GGUF y publicado bajo licencia Apache 2.0. El modelo se deriva de la variante cuantizada en 4 bits `unsloth/Llama-3.1-8B-unsloth-bnb-4bit` y fue entrenado y convertido a GGUF con la libreria Unsloth, lo que lo hace directamente ejecutable en `llama.cpp` y en el ecosistema de inferencia local compatible.

Con 8.000 millones de parametros y una ventana de contexto de 128.000 tokens heredada de la familia Llama 3.1, el modelo se orienta a generacion de texto en ingles. Su relevancia practica reside en que ofrece un punto de partida ajustado y listo para desplegar en local con una sola GPU de consumo, sin necesidad de infraestructura de servidor. El repo ocupa 10,9 GB e incluye pesos en safetensors y GGUF, con etiquetas que indican compatibilidad con endpoints y llama.cpp.

La informacion disponible sobre el proceso de ajuste es limitada: no se detalla el dataset de entrenamiento, el numero de tokens ni los hiperparametros. Esto condiciona la evaluacion rigurosa del modelo, por lo que conviene tratarlo como un ajuste experimental de bajo perfil (117 descargas, 1 like) antes que como un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.000 millones (modelo base Llama-3.1-8B; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no confirmada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M; base entrenada en 4 bits (bnb-4bit); etiqueta 8-bit |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura estandar de Llama 3.1 8B: transformer decoder-only con atencion por ventanas alternas (RoPE, GQA) y normalizacion RMSNorm, disenada para 128.000 tokens de contexto. El punto de partida es `unsloth/Llama-3.1-8B-unsloth-bnb-4bit`, una version ya cuantizada en 4 bits mediante bitsandbytes y optimizada por Unsloth para el ajuste fino con QLoRA.

Segun la model card, el ajuste y la conversion a GGUF se realizaron con Unsloth, libreria que acelera el entrenamiento mediante kernels de atencion optimizados y reduccion de memoria. No se especifica el dataset, el numero de tokens de entrenamiento, si se aplico RLHF/DPO ni los hiperparametros del ajuste. Tampoco se documenta si hubo etapas de alineacion posteriores. La unica innovacion tecnica destacable y verificable es el propio pipeline de Unsloth, que permite entrenar y exportar a GGUF en un flujo unificado.

## Capacidades

- Generacion de texto en ingles, con razonamiento y comprension de codigo heredados del modelo base Llama 3.1.
- Soporte de plantillas de chat mediante la bandera `--jinja` en `llama-cli`.
- Capacidades de tool calling y function calling heredadas de Llama 3.1 (no verificadas especificamente tras el ajuste).
- Razonamiento multi-paso y uso como agente (limitado por la ausencia de evaluacion documentada).
- Capacidades multilingues limitadas: la model card solo declara ingles, aunque el base Llama 3.1 soporta mas idiomas.
- No se declara soporte multimodal: la referencia a `llama-mtmd-cli` en la model card es una instruccion generica para modelos multimodales, no una capacidad de este modelo.
- Modo de razonamiento (thinking) no documentado.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo puede ejecutarse en un portatil con GPU de consumo mediante `llama.cpp` y una ventana de contexto amplia derivada de Llama 3.1, lo que permite mantener conversaciones largas sin infraestructura en la nube.
- Generacion de codigo en entornos aislados: al heredar el rendimiento en codigo de Llama 3.1, sirve para autocompletado y scripting en pipelines internos sin enviar datos a APIs externas.
- Clasificacion y extraccion de informacion en ingles: su cuantizacion Q4_K_M reduce los requisitos de memoria y permite procesar lotes de documentos en un servidor modesto.
- Asistentes de documentacion tecnica: con hasta 128.000 tokens de contexto, puede resumir y consultar repositorios o manuales largos.
- Pruebas de integracion de herramientas (tool calling): util para validar flujos de function calling en aplicaciones de agentes antes de pasar a modelos mayores.
- Investigacion sobre ajuste fino cuantizado: como ejemplo reproducible de un pipeline Unsloth + GGUF para experimentos de personalizacion con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-6 GB con GGUF Q4_K_M (el repo pesa 10,9 GB, pero el archivo GGUF Q4_K_M concreto suele rondar 4-5 GB); en precision 8-bit se situaria en torno a 9-10 GB; en FP16, unos 16 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4090, A10G o A100 para mayor throughput y contexto largo.
- Cabida en GPU de consumo: si, en tarjetas con 6 GB o mas para la cuantizacion Q4_K_M; con contexto de 128.000 tokens los requisitos de memoria KV crecen de forma significativa.
- Opciones de despliegue: `llama.cpp` (comando documentado en la model card), Ollama (a partir de GGUF), vLLM y TGI mediante safetensors (conversion no verificada).
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Artf33 | 8.000 M (base Llama 3.1) | 128.000 tokens (heredado) | Apache 2.0 | safetensors, GGUF | Hugging Face, 117 descargas |
| Llama-3.1-8B (Meta) | 8.000 M | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Hugging Face, ampliamente desplegado |
| Mistral-7B-Instruct | 7.200 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5-7B-Instruct | 7.600 M | 131.072 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

No se dispone de benchmarks comparativos publicados para Artf33. Frente a Llama-3.1-8B original, la ventaja es la disponibilidad inmediata en GGUF Q4_K_M y la licencia Apache 2.0 del repo, aunque el ajuste concreto no esta documentado.

## Limitaciones y advertencias

- Proceso de entrenamiento no documentado: no se conoce el dataset, el numero de tokens ni el metodo de ajuste, por lo que el comportamiento real del modelo ajustado no puede evaluarse con rigor.
- Riesgo de alucinacion y degradacion: al partir de una base cuantizada en 4 bits y no documentar el ajuste, la calidad puede ser inferior a la del Llama-3.1-8B original en tareas de razonamiento.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Contexto: los 128.000 tokens son una herencia del base y no se han verificado tras el ajuste; el contexto largo incrementa el coste de memoria KV.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 de Meta esta sujeto a la Llama 3.1 Community License, que debe verificarse antes de un despliegue comercial.
- Adopcion minima: 117 descargas y 1 like en dos dias desde la publicacion; sin evaluacion de terceros ni issues publicos.
- Modelo experimental: la referencia a `llama-mtmd-cli` en la model card no implica capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Artificial33/Artf33
- Repo de Unsloth: https://github.com/unslothai/unsloth
- Modelo base cuantizado: https://huggingface.co/unsloth/Llama-3.1-8B-unsloth-bnb-4bit
- Modelo Llama 3.1 de Meta: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B
- Paper de Llama 3: https://arxiv.org/abs/2407.21783
