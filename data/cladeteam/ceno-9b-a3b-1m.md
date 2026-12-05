# CladeTeam/CENO-9B-A3B-1m

## Resumen

CENO-9B-A3B-1m es el checkpoint de contexto largo (1M tokens) del modelo fundacional de ADN CENO, desarrollado por CladeTeam. Se trata de un modelo de lenguaje causal sobre secuencia genomica construido sobre una columna vertebral hibrida Mamba / Attention / Mixture-of-Experts (arquitectura Nemotron-H), sin entradas de alineamiento multiple de secuencias (MSA). Con 8,9B parametros totales y 2,95B activos por token, esta pensado para generacion de secuencias genomicas y extraccion de embeddings, asi como para adaptacion posterior en tareas de genomica.

El checkpoint corresponde a la etapa 4 de entrenamiento (extension de contexto largo), en su iteracion final 59.604, entrenado a una longitud de contexto de 1.048.576 tokens. Acumula 7,00T tokens de entrenamiento en las etapas 1-4, de los cuales 500.000 millones corresponden solo a la etapa 4. El tokenizador es a nivel de caracter, mapeando las bases de ADN a sus codigos ASCII de byte, con un vocabulario de solo 512 entradas.

Es relevante porque combina una ventana de contexto extremadamente larga con un backbone hibrido eficiente en computo (solo 2,95B parametros activos), lo que permite procesar regiones genomicas extensas en una sola pasada. La licencia Apache-2.0 y el codigo de modelo incluido en el repositorio facilitan su uso y adaptacion. Nota importante: los benchmarks publicados previamente para CENO-9B se midieron sobre el checkpoint anterior (iteracion 19.000), no sobre esta revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba / Attention / Mixture-of-Experts (Nemotron-H), clase `CENOForCausalLM` |
| Parametros totales | 8.928.624.080 (8,9B) |
| Parametros activos | 2.951.740.880 (2,95B) |
| Longitud de contexto | Entrenado a 1.048.576 tokens; sin ventana fija rigida (`max_position_embeddings` nominal y no restrictivo) |
| Tipos de cuantizacion | No disponible (checkpoint en bfloat16) |
| Idiomas soportados | No disponible (modelo de secuencia genomica, tokenizador a nivel de caracter sobre bases de ADN) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, bfloat16 |

## Arquitectura y entrenamiento

El backbone es un hibrido Mamba / Attention / Mixture-of-Experts de la familia Nemotron-H, con 42 capas ocultas, tamano oculto 2560, 20 cabezas de atencion y tamano intermedio 10240. El componente MoE consta de 8 expertos con enrutamiento top-2 por token. El tokenizador es a nivel de caracter (`CENOCharLevelTokenizer`, derivado del `CharLevelTokenizer` de Evo2 de Arc Institute), con vocabulario de 512 y mapeo de bases de ADN a codigos ASCII de byte. La columna vertebral no impone una ventana de contexto fija; la longitud de 1.048.576 tokens refleja la longitud de secuencia de entrenamiento, no un limite duro.

El entrenamiento se organizo en cuatro etapas: etapas 1 y 2 a contexto 8.192 y batch global 1.024 durante 417.232 y 298.023 iteraciones (3,50T + 2,50T tokens); etapa 3 a contexto 131.072 y batch global 64 durante 59.604 iteraciones (500.000 millones de tokens); etapa 4 a contexto 1.048.576 con batch global 8 durante 59.604 iteraciones (500.000 millones de tokens). El total acumulado es de 7,00T tokens, equivalente a 1,24e23 FLOPs bajo la convencion 6ND evaluada sobre parametros activos (convencion, no medicion real de FLOPs). El checkpoint usa `ceno_training_precision: false`, por lo que no emplea la ruta de aritmetica alineada que hace reproducible bit a bit a las versiones menores de CENO; HF y vLLM coinciden en el token predicho en todas las posiciones medidas, pero no bit a bit. Las capas Mamba requieren kernels CUDA, por lo que la inferencia necesita GPU.

## Capacidades

- Generacion de secuencias genomicas de ADN (modelo de lenguaje causal sobre bases).
- Extraccion de embeddings de secuencia genomica para tareas posteriores (probing, clasificacion).
- Modelado de dependencias de muy largo alcance gracias al contexto de 1M tokens.
- Adaptacion por fine-tuning para tareas de genomica.
- Base para prediccion de efectos de variantes (VEP) mediante comparacion de log-verosimilitud entre secuencia wild-type y variante (aunque la VEP se asocia a los checkpoints MSA `CENO-P-*`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio genomico).
- Capacidades especiales: modo thinking, vision o audio no disponibles.

## Casos de uso

- Modelado de regiones genomicas extensas: procesar fragmentos de hasta 1M tokens en una sola pasada para capturar dependencias de largo alcance entre elementos regulatorios distantes, aprovechando la ausencia de ventana fija.
- Extraccion de embeddings para clasificacion downstream: generar representaciones de secuencia y entrenar cabezas de clasificacion (por ejemplo, prediccion de elementos funcionales) sin reentrenar el backbone.
- Fine-tuning para tareas genomicas especificas: adaptar el checkpoint base a tareas como anotacion de secuencia o prediccion de estructura, gracias a la licencia Apache-2.0.
- Prediccion de efectos de variantes: puntuar secuencias wild-type frente a variantes mediante delta de log-verosimilitud, siguiendo el ejemplo TraitGym VEP del repositorio de codigo.
- Generacion condicionada de secuencias de ADN: usar el modelo como generador autoregresivo para proponer secuencias con propiedades deseadas en diseno genomico.
- Investigacion en modelos de lenguaje de ADN: servir de base para experimentos sobre arquitecturas hibridas Mamba/MoE aplicadas a genomica, con contexto de 1M tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta revision (iteracion 59.604). Los numeros de benchmark publicados previamente para CENO-9B se midieron sobre el checkpoint anterior (iteracion 19.000) y no se han remedido; la reevaluacion esta en curso. Los pesos de i19000 siguen disponibles en la etiqueta de revision `i19000` para reproducir esas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en bfloat16 ocupa aproximadamente 17,9 GB de pesos (8,9B parametros x 2 bytes); el repositorio pesa 35,7 GB. Se requiere VRAM adicional para activaciones y cache, especialmente con contexto muy largo.
- GPU recomendadas: se necesita GPU con kernels CUDA para las capas Mamba; GPU de clase A100/H100 para contexto largo; RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen limitado para contexto extendido.
- Cabe en consumer GPU: posible en GPUs de 24 GB o mas para pesos, con restricciones de contexto; no disponible para contexto de 1M en consumer.
- Opciones de despliegue: transformers con `trust_remote_code=True`; vLLM (se menciona compatibilidad de tokens predichos con HF); llama.cpp, Ollama y TGI no disponibles en la informacion.
- Latencia y throughput: no disponibles. Se documenta que HF y vLLM difieren en logits BF16 (media |delta| 0,1896 / max 1,5006 en una prueba; 0,1167 / 0,4688 en otra) sin diferencias de argmax.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CENO-9B-A3B-1m | 8,9B total / 2,95B activos | 1.048.576 (entrenamiento) | Mamba / Attention / MoE | Apache-2.0 | Hugging Face |
| CENO-9B (i19000) | 8,9B total / 2,95B activos | 1.048.576 | Mamba / Attention / MoE | Apache-2.0 | Hugging Face (revision `i19000`) |
| Evo2 (Arc Institute) | no disponible | no disponible | no disponible | Apache-2.0 (tokenizador derivado) | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al checkpoint i19000 y no se han remedido sobre esta revision; no deben atribuirse a la iteracion 59.604.
- `ceno_training_precision: false`: no hay reproducibilidad bit a bit entre backends; se esperan diferencias de logits BF16 del orden medido, aunque los tokens predichos coinciden.
- Las capas Mamba requieren kernels CUDA: la generacion y el forward necesitan GPU; solo la carga de pesos, config y tokenizador es segura en CPU.
- Dominio restringido a secuencia genomica; no es un modelo de lenguaje natural y no se documentan capacidades multilingues ni de texto general.
- Riesgo de alucinacion en secuencias generadas: como modelo generativo de ADN, puede producir secuencias no validas biologicamente; requiere validacion experimental.
- Sesgos: no documentados en la informacion disponible; dependen de la composicion del corpus genomico de entrenamiento (no detallada).
- Uso comercial permitido por Apache-2.0; el codigo del modelo deriva de la implementacion Nemotron-H de NVIDIA (Apache-2.0) y el tokenizador de Evo2 de Arc Institute (Apache-2.0); consultar `LICENSE` y `NOTICE`.
- La VEP se asocia a los checkpoints MSA `CENO-P-*`, no a este checkpoint base.

## Enlaces

- Hugging Face: https://huggingface.co/CladeTeam/CENO-9B-A3B-1m
- Repositorio de codigo CENO: https://github.com/CladeTeam/CENO
- Revision i19000: https://huggingface.co/CladeTeam/CENO-9B-A3B-1m/tree/i19000
