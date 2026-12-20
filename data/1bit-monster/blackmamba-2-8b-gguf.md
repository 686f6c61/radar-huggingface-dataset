# 1bit-MONSTER/BlackMamba-2.8B-GGUF

## Resumen

BlackMamba-2.8B-GGUF es la conversion a formato GGUF del modelo BlackMamba-2.8B de Zyphra, publicada por el usuario 1bit-MONSTER. Se trata de un modelo base de 2.783.213.584 parametros que combina capas Mamba-1 (modelos de espacio de estados) con bloques MoE (Mixture of Experts) de tipo Switch, con router sigmoide top-1 con sesgo y expertos GELU con compuerta.

El modelo original es un modelo base, es decir, continua texto en lugar de mantener conversaciones; no ha sido ajustado para chat ni instrucciones. La relevancia de esta publicacion radica en que el codigo de inferencia de BlackMamba no existe en llama.cpp upstream: el autor ha implementado el soporte (incluido un scan Mamba-1 en Vulkan) en su propio fork de llama.cpp, lo que permite ejecutar esta arquitectura hibrida en hardware consumer y GPUs integradas como la Radeon 8060S de Strix Halo.

La ficha se centra en la version cuantizada publicada, Q8_0, de 2.831 MiB, que segun las mediciones del autor mantiene un KLD medio de 0.001312 frente al BF16 de referencia y un 97,99 % de coincidencia en top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: capas Mamba-1 (SSM) alternadas con bloques MoE Switch (router sigmoide top-1 con sesgo, expertos GELU con compuerta) |
| Parametros totales | 2.783.213.584 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (publicada); IQ4_XS-imx (mencionada en la model card, no publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

BlackMamba-2.8B es un modelo hibrido que alterna capas Mamba-1, un modelo de espacio de estados con complejidad lineal en la longitud de secuencia, con bloques de mezcla de expertos (MoE) de tipo Switch. El router es sigmoide con seleccion top-1 y sesgo, y los expertos usan activacion GELU con compuerta. Esta combinacion busca combinar la eficiencia de los SSM en secuencias largas con la capacidad de los MoE.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el modelo es un modelo base sin ajuste conversacional. La innovacion tecnica destacable de esta publicacion es el soporte de inferencia: el autor ha implementado el codigo del modelo (`src/models/blackmamba.cpp`) y un scan Mamba-1 en Vulkan en su fork de llama.cpp, ya que llama.cpp upstream no soporta BlackMamba. La validacion del port coincide con el codigo PyTorch de Zyphra (FP32, CPU) en 96 de 96 posiciones con teacher forcing sobre BlackMamba-1.5B; el 2.8B no se valido por separado con teacher forcing.

## Capacidades

- Generacion de texto autoregresiva como modelo base (continuacion de texto, no chat).
- Razonamiento y generacion de codigo: no disponible de forma verificada; al ser un modelo base, su rendimiento depende del prompt y no hay benchmarks publicados en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible. La model card no menciona modo thinking, vision ni audio.

## Casos de uso

- Continuacion de texto y generacion de documentos: el modelo puede usarse como base para completar texto tecnico o narrativo, dado que es un modelo base entrenado para continuar secuencias.
- Experimentacion con arquitecturas SSM y MoE: es un caso de uso adecuado para investigadores que quieran estudiar el comportamiento de capas Mamba-1 combinadas con MoE en un modelo de 2.8B ejecutable en hardware consumer.
- Inferencia en GPUs integradas y hardware de bajo consumo: con Q8_0 (2.831 MiB) y el soporte Vulkan del fork de llama.cpp, puede ejecutarse en equipos como Strix Halo (Radeon 8060S) con velocidades de decodificacion de 164-229 tok/s, lo que lo hace util para prototipos en portatiles o mini-PCs.
- Evaluacion de cuantizacion: el repo incluye mediciones de KLD y coincidencia top-1 frente al BF16, lo que lo convierte en un caso practico para estudiar el impacto de la cuantizacion en arquitecturas hibridas.
- Generacion de texto en pipelines offline: al no requerir GPU dedicada y funcionar sobre Vulkan, puede integrarse en flujos de procesamiento por lotes en equipos sin acelerador NVIDIA.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajustes especificos de dominio, aunque no hay datos publicados sobre su calidad tras fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones de perplejidad y velocidad:

| Metrica | Valor |
|---|---|
| Perplejidad Wikitext-2 (60 chunks de 512 tokens, Q8_0 en Vulkan) | 15.28 ± 0.34 |
| Perplejidad Wikitext-2 de BlackMamba-1.5B (misma prueba) | 17.84 |
| KLD medio vs BF16 (Q8_0, 16 x 512 tokens) | 0.001312 |
| Coincidencia top-1 vs BF16 (Q8_0) | 97.99 % |
| KLD medio vs BF16 (IQ4_XS-imx, 16 x 512 tokens) | 0.026519 |
| Coincidencia top-1 vs BF16 (IQ4_XS-imx) | 91.005 % |
| Velocidad pp512 en Strix Halo (Q8_0, HRX) | 4985.27 tok/s |
| Velocidad pp4096 en Strix Halo (Q8_0, HRX) | 5082.12 tok/s |
| Decodificacion tg128 en Strix Halo (Q8_0, HRX) | 164.81 tok/s |
| Decodificacion en Strix Halo (Q8_0, Vulkan) | 229 tok/s |
| Decodificacion en Strix Halo (IQ4_XS-imx, HRX0) | 161 ± 4 tok/s |
| pp512 en Strix Halo (IQ4_XS-imx, HRX0) | 5641 ± 87 tok/s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2.8 GB para Q8_0 (2.831 MiB) y unos 1.5 GB para IQ4_XS-imx (1542 MiB), segun los tamanos de fichero publicados.
- GPU recomendadas: el autor ha medido sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante su motor HRX y Vulkan. No hay datos publicados para A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, el tamano de Q8_0 (2.8 GB) permite ejecutarlo en GPUs consumer con al menos 4 GB de VRAM, aunque no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: el autor recomienda su propio 1bit engine (`1bit serve -m BlackMamba-2.8B-Q8_0.gguf --device hrx`) o su fork de llama.cpp (rama `1bit/vulkan-upstream`). llama.cpp upstream no soporta BlackMamba. No hay datos sobre vLLM, Ollama o TGI.
- Latencia y throughput: en Strix Halo, 164.81 tok/s de decodificacion con Q8_0 en HRX y 229 tok/s en Vulkan; 4985-5082 tok/s de prefill (pp512/pp4096) en HRX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlackMamba-2.8B-GGUF (esta ficha) | 2.78B | no disponible | Perplejidad Wikitext-2 15.28 (Q8_0) | Apache 2.0 | GGUF en Hugging Face, requiere fork de llama.cpp o 1bit engine |
| Zyphra/BlackMamba-2.8B | 2.78B | no disponible | Referencia BF16 del anterior | Apache 2.0 | Pesos originales en Hugging Face |
| BlackMamba-1.5B | 1.5B | no disponible | Perplejidad Wikitext-2 17.84 | Apache 2.0 | Pesos originales y GGUF en Hugging Face |
| Mamba-2.8B (original) | 2.8B | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversaciones ni sigue instrucciones de chat; requiere prompts de continuacion.
- No hay datos publicados sobre sesgos, idiomas soportados ni calidad multilingue.
- Riesgo de alucinacion: no evaluado; al ser un modelo base, la generacion puede derivar en texto plausible pero incorrecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base Zyphra/BlackMamba-2.8B y conviene verificar los terminos del modelo original.
- Dependencia de software no estandar: llama.cpp upstream no soporta BlackMamba; es necesario usar el fork del autor o el 1bit engine, lo que implica un riesgo de mantenimiento y compatibilidad.
- Varios tipos de cuantizacion nominales no funcionan en esta arquitectura (por ejemplo, Q6_K cae a q8_0, IQ2/IQ3 a iq4_nl), por lo que solo se publican Q8_0 e IQ4_XS-imx.
- La validacion con teacher forcing solo se realizo sobre BlackMamba-1.5B, no sobre el 2.8B.
- El fichero F16 del que se derivan las cuantizaciones no esta publicado en el repo.
- El modelo se describe con etiquetas `moe` y `mamba`, pero no se detalla el numero de expertos ni los parametros activos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/BlackMamba-2.8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/BlackMamba-2.8B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Documentacion del autor sobre Zyphra: https://github.com/1bit-MONSTER/engine/blob/main/docs/zyphra.md
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
