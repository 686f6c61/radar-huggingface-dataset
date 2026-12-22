# erenyeager-1/Aether-6B-11Attn-base

## Resumen

Aether-6B-11Attn-base es un modelo de lenguaje de 5,79 mil millones de parametros desarrollado por el usuario erenyeager-1 y asociado a la familia Aether. Su rasgo diferencial es la integracion de 11 mecanismos heterogeneos de mezcla de secuencias (attention completa, sparse attention, sliding window, MLA, atencion lineal, Mamba-2, Hyena, gated delta net, entre otros) distribuidos sobre una red de 121 capas organizadas segun un cuadrado latino de 11x11, de modo que cada mecanismo ocupa exactamente 11 capas, una por fila y columna.

La arquitectura combina un transformer con mezcla de expertos (25 expertos enrutados con top-7 mas 1 compartido) y un vocabulario de 151.936 tokens, con un tamano oculto de 1024 y atencion GQA de 8 cabezas de consulta y 2 de clave-valor. El modelo se distribuye en precision bfloat16 bajo licencia Apache-2.0 y esta orientado a la investigacion sobre hibridacion de mecanismos de secuencia.

Es relevante ahora porque, segun la model card, seria el primer modelo en integrar 11 mecanismos heterogeneos de mezcla de secuencias en una sola red, frente a hibridos existentes que combinan dos o tres. No obstante, el checkpoint publicado corresponde al paso 174.000 de un preentrenamiento todavia en curso, por lo que debe considerarse un artefacto de investigacion intermedio y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con mezcla de expertos y 11 mecanismos de mezcla de secuencias sobre cuadrado latino 11x11 (121 capas) |
| Parametros totales | 5.788.481.367 (5,79B) |
| Parametros activos | no disponible (MoE con 25 expertos enrutados top-7 y 1 compartido, sin desglose de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, con codigo personalizado y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo emplea una red de 121 capas con tamano oculto de 1024, 8 cabezas de consulta y 2 de clave-valor (GQA) con dimension de cabeza 128, y una capa de mezcla de expertos con 25 expertos enrutados (top-7) mas uno compartido. Las 11 mecanismos de mezcla de secuencias se reparten en un cuadrado latino de 11x11: `nsa` (atencion dispersa), `differential`, `full`, `mla` (atencion latente), `sliding`, `compress`, `hybrid`, `linear`, `mamba2` (state-space), `gdn` (gated delta net) y `hyena` (convolucional). Cada mecanismo ocupa exactamente 11 capas, una por fila y columna, evitando que ningun mecanismo se concentre en una profundidad concreta. La model card precisa que `full` y `sliding` comparten parametros (la ventana deslizante es una mascara sobre el camino completo), por lo que los pesos muestran 10 firmas parametricas distintas para 11 etiquetas.

El checkpoint publicado corresponde al paso de entrenamiento 174.000 y el preentrenamiento sigue en curso; el sufijo `-base` indica ausencia de ajuste por instrucciones. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa. La model card menciona que el modelo fue reconstruido a partir de un fragmento de informacion (texto truncado en la fuente), y que a diferencia de Aether-7B-5Attn, la receta de datos, el codigo de entrenamiento, los logs y los checkpoints intermedios no se publican.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento y continuacion de texto en modo base (sin ajuste por instrucciones).
- Mezcla heterogenea de mecanismos de secuencia: atencion dispersa, atencion latente (MLA), ventana deslizante, atencion lineal, Mamba-2, Hyena y gated delta net.
- Enrutamiento de mezcla de expertos con top-7 sobre 25 expertos y uno compartido.
- Capacidades de tool calling, function calling y agentes: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de vision, audio o multimodalidad: no disponible.

## Casos de uso

- Investigacion sobre hibridacion de mecanismos de secuencia: el modelo permite estudiar en una sola red como coexisten atencion, state-space, convolucional y lineal, comparando el comportamiento de cada familia por profundidad gracias al reparto en cuadrado latino.
- Experimentos de ablacion de atencion: al disponer de 11 mecanismos con 11 capas cada uno, se pueden analizar variantes de atencion dispersa (`nsa`), latente (`mla`) o diferencial frente a atencion completa en un mismo checkpoint.
- Estudio de eficiencia de mezcla de expertos: con 25 expertos enrutados top-7 y uno compartido, sirve para analizar patrones de enrutamiento y carga por experto en redes de 5,79B con vocabulario de 151.936 tokens.
- Evaluacion comparativa de arquitecturas hibridas: util como referencia frente a hibridos Mamba+Transformer de dos o tres mecanismos, midiendo perplejidad y calidad de generacion en ingles y coreano.
- Prototipado de modelos para coreano: al declarar soporte de coreano junto con ingles, puede emplearse en tareas exploratorias de generacion y continuacion de texto en ese idioma.
- Base para ajuste posterior (fine-tuning): al ser un checkpoint `-base` con licencia Apache-2.0 y pesos en safetensors, puede servir de punto de partida para experimentos de ajuste supervisado una vez completado el preentrenamiento.
- Auditoria de arquitecturas personalizadas: el uso de `trust_remote_code=True` y codigo propio permite inspeccionar la implementacion de los 11 mecanismos y verificar las firmas parametricas descritas en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 11,6 GB solo para pesos (tamano del repositorio), mas memoria para el estado de clave-valor y activaciones; el total depende de la longitud de contexto, que no esta disponible.
- Cuantizacion: no se han publicado pesos cuantizados (GGUF, GPTQ, AWQ); habria que generarlos a partir de los safetensors en bfloat16.
- GPU recomendadas: no disponible de forma explicita; por tamano, una GPU con 16-24 GB de VRAM (por ejemplo, RTX 4090 o A10G) seria el minimo razonable en bfloat16, y A100/H100 para mayor contexto o throughput.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 24 GB en bfloat16, aunque no hay datos confirmados de longitud de contexto ni de pico de memoria.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True, dtype=torch.bfloat16)`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el codigo personalizado puede requerir adaptaciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismos de secuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aether-6B-11Attn-base | 5,79B (MoE) | no disponible | 11 (atencion, Mamba-2, Hyena, GDN, MLA, lineal, etc.) | Apache-2.0 | Pesos abiertos, checkpoint intermedio |
| Aether-7B-5Attn | 6,59B (MoE) | no disponible | Hibrido con 5 mecanismos | no disponible en la informacion | Totalmente abierto (pesos, datos, codigo, logs, checkpoints) |
| Aether-7B-7Attn-base | no disponible | no disponible | 7 mecanismos, 49 capas | no disponible en la informacion | Pesos abiertos |
| Aether-7B-5Attn-it | 6,59B (MoE) | no disponible | Hibrido con 5 mecanismos | no disponible en la informacion | Pesos abiertos, ajustado por instrucciones |

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 174.000 de un preentrenamiento en curso; los pesos finales no estan disponibles y el rendimiento puede cambiar.
- Modelo base sin ajuste por instrucciones: no responde a instrucciones de forma fiable; esta pensado para continuacion de texto y experimentacion.
- Alcance de la liberacion: solo se publican pesos y el codigo minimo de carga; no se liberan receta de datos, codigo de entrenamiento, logs ni checkpoints intermedios, lo que limita la reproducibilidad.
- Idiomas limitados a ingles y coreano; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Riesgo de alucinacion propio de un modelo base preentrenado sin alineacion (no consta RLHF ni DPO).
- Sesgos conocidos: no disponible.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero el codigo personalizado y la falta de documentacion de datos deben revisarse antes de llevarlo a produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor y anade riesgo de seguridad en entornos de produccion.
- La model card indica que el modelo fue reconstruido a partir de informacion truncada en la fuente, lo que introduce incertidumbre sobre su procedencia completa.

## Enlaces

- Hugging Face: https://huggingface.co/erenyeager-1/Aether-6B-11Attn-base
- Aether-7B-5Attn: https://huggingface.co/FINAL-Bench/Aether-7B-5Attn
- Aether-7B-5Attn-it: https://huggingface.co/FINAL-Bench/Aether-7B-5Attn-it
- Aether-7B-7Attn-base: https://huggingface.co/FINAL-Bench/Aether-7B-7Attn-base
- Checkpoints Aether-7B-5Attn: https://huggingface.co/datasets/FINAL-Bench/Aether-7B-5Attn-checkpoints
- Demo Aether Sovereign AI: https://huggingface.co/spaces/FINAL-Bench/Aether-Sovereign-AI
- Blog Open Source LLM: https://huggingface.co/blog/FINAL-Bench/opensource-llm
- Coleccion Aether Foundation: https://huggingface.co/collections/FINAL-Bench/aether-foundation-model
