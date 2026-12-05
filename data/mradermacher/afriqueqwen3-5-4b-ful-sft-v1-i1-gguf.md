# mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-i1-GGUF

## Resumen

AfriquQwen3.5-4B-ful-sft-v1-i1-GGUF es una cuantizacion en formato GGUF del modelo SaarAI/AfriquQwen3.5-4B-ful-sft-v1, publicada por el usuario mradermacher. Se trata de un derivado de la familia Qwen3.5 (segun la nomenclatura del nombre) de aproximadamente 4.000 millones de parametros, afinado mediante SFT (supervised fine-tuning) por SaarAI, presumiblemente orientado a lenguas africanas o al contexto linguistico del continente. El repositorio no incluye model card propia mas alla de las etiquetas tecnicas de cuantizacion.

El valor practico de esta publicacion es que pone a disposicion del ecosistema llama.cpp/Ollama un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K), lo que permite ejecutar el modelo en hardware de consumo con requisitos de memoria muy reducidos. Sin embargo, la informacion publica es extremadamente escasa: no se declaran licencia, idiomas, arquitectura ni datos de entrenamiento del modelo base.

La relevancia actual es limitada pero concreta: sirve como punto de partida para experimentar con un modelo afinado para lenguas africanas en entornos con poca VRAM, aunque la ausencia de documentacion y de benchmarks obliga a validar su comportamiento de forma empirica antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, familia Qwen3.5; no confirmado) |
| Parametros totales | no disponible de forma fiable; el campo safetensors del repo indica 1.550.888, dato inconsistente con el nombre "4B" y probablemente erroneo o referido a otro artefacto |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible (el nombre sugiere enfoque en lenguas africanas, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones generadas con imatrix/weighted quants) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base SaarAI/AfriquQwen3.5-4B-ful-sft-v1. Por el nombre se infiere que parte de un checkpoint Qwen3.5 de aproximadamente 4.000 millones de parametros y que fue sometido a un proceso de SFT ("ful-sft-v1", posiblemente referido a la lengua ful/fula). No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

Respecto a esta publicacion concreta, las etiquetas de la model card indican que se han generado cuantizaciones con imatrix (weighted/imatrix quants), lo que suele mejorar la calidad de las cuantizaciones de baja precision (IQ1, IQ2, IQ3) respecto a las cuantizaciones estandar. El proceso de conversion es de tipo "hf" y la version de quantize es la 2, datos relevantes solo para trazabilidad del pipeline de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva, presumiblemente con capacidades multilingues orientadas a lenguas africanas (no confirmado).
- Razonamiento y generacion de codigo: no disponible; no se documenta si el modelo base conserva las capacidades de Qwen3.5.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Al ser una cuantizacion GGUF, es compatible con llama.cpp, Ollama y otros runtimes basados en GGUF.

## Casos de uso

- Experimentacion con lenguas africanas en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten ejecutar un modelo de ~4B en equipos con 4-6 GB de RAM/VRAM, util para prototipos de traduccion o generacion de texto en ful y lenguas relacionadas.
- Despliegue en dispositivos de borde: las variantes Q4_K_S e IQ4_XS ofrecen un equilibrio razonable entre calidad y tamano para inferencia en CPU en portatiles o mini-PC.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes, lo que permite medir la degradacion de calidad de IQ1_S a Q6_K sobre el mismo modelo base.
- Fine-tuning posterior o adaptadores: al ser GGUF no es el formato ideal para reentrenar, pero sirve para evaluar el modelo antes de adquirir los pesos originales en safetensors.
- Investigacion linguistica aplicada: generacion y analisis de texto en lenguas de bajos recursos, siempre que se valide la calidad de forma manual.
- Pruebas de integracion en pipelines llama.cpp: validar compatibilidad de tokenizador y plantilla de chat antes de comprometerse con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (asumiendo ~4B parametros, no confirmado):
  - IQ1_S / IQ2_XXS: ~1,5-2,5 GB.
  - Q3_K_M / IQ3_XS: ~2,5-3,5 GB.
  - Q4_K_M / IQ4_XS: ~3-4 GB.
  - Q5_K_M: ~4-5 GB.
  - Q6_K: ~5-6 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 2070) para cuantizaciones Q4/Q5; A100/H100 no justificadas para este tamano salvo despliegue masivo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB para cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa (vLLM requiere conversion a safetensors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AfriquQwen3.5-4B-ful-sft-v1-i1-GGUF | ~4B (no confirmado) | no disponible | no disponible | GGUF | Cuantizaciones imatrix de un SFT sobre Qwen3.5 |
| Qwen2.5-3B-Instruct (GGUF) | 3B | 32K | Apache 2.0 | GGUF | Alternativa documentada y con benchmarks publicos |
| Llama-3.2-3B-Instruct (GGUF) | 3B | 128K | Llama 3.2 Community | GGUF | Mayor contexto y ecosistema maduro |
| Gemma-2-2B-it (GGUF) | 2B | 8K | Gemma Terms | GGUF | Menor tamano, licencia restrictiva |

La comparativa es orientativa: no hay datos publicos que permitan afirmar que este modelo supere a las alternativas en tareas generales, y su interes principal reside en el ajuste para lenguas africanas, no cubierto por los modelos anteriores.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan licencia, idiomas, arquitectura ni datos de entrenamiento, lo que impide evaluar riesgos legales y de sesgo.
- Licencia no disponible: no se puede garantizar el uso comercial; hay que contactar con SaarAI o revisar el repo original antes de desplegar.
- El campo de parametros del repo (1.550.888) es inconsistente con el nombre "4B"; no debe usarse como referencia.
- Riesgo elevado de alucinacion y de degradacion en cuantizaciones IQ1/IQ2, especialmente en tareas de razonamiento o codigo.
- Sin benchmarks publicos: imposible comparar con alternativas de forma objetiva.
- Posible sobreajuste al dominio del SFT (lenguas africanas) con perdida de capacidades generales del modelo base.
- Sin garantias de soporte de tool calling ni de plantilla de chat compatible con los runtimes habituales.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.

## Enlaces

- Hugging Face (cuantizaciones): https://huggingface.co/mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-i1-GGUF
- Modelo base: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-ful-sft-v1
- Perfil del cuantizador: https://huggingface.co/mradermacher
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
