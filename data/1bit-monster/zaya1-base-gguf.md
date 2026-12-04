# 1bit-MONSTER/ZAYA1-base-GGUF

## Resumen

ZAYA1-base-GGUF es la conversión a formato GGUF del modelo ZAYA1-base desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER. Se trata de un modelo base (sin ajuste de instrucciones) de arquitectura híbrida con mezcla de expertos (MoE), con 8.840.233.464 parámetros totales según los pesos en safetensors del modelo original. La conversión es relevante porque el checkpoint original de Zyphra usa un layout estilo Megatron que transformers no puede cargar, y este repositorio ofrece una ruta funcional hacia GGUF con validación de calidad de cuantización.

El repositorio incluye tres ficheros: BF16 (referencia para recuantizar), Q8_0 (recomendado por el autor) y Q4_K_M (más pequeño y con pérdida clara). El autor documenta métricas de perplejidad y divergencia KL frente al BF16, así como rendimiento medido en hardware Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S) usando su propio fork de llama.cpp.

La relevancia práctica es doble: por un lado, permite ejecutar un modelo MoE de Zyphra en entornos GGUF; por otro, advierte de que la ruta estándar de llama.cpp no soporta ZAYA y de que los GGUFs deben provenir de su conversor específico por el tratamiento tap-major de las convoluciones agrupadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre base ZAYA1 de Zyphra; 40 capas, 16 expertos (según fichero Q4_K_M) |
| Parametros totales | 8.840.233.464 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (según fichero Q4_K_M) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base ZAYA1 de Zyphra emplea una arquitectura de mezcla de expertos (MoE) con 40 capas y 16 expertos según la descripción del fichero Q4_K_M, e incluye convoluciones agrupadas cuyos pesos el conversor escribe en orden tap-major para que el grafo las consuma correctamente. El checkpoint original de Zyphra sigue un layout estilo Megatron que transformers no puede cargar, lo que motivó la creación de un conversor específico dentro del fork de llama.cpp del autor (PR #14). El autor indica que convertir `Zyphra/ZAYA1-8B-legacy` con este método produce tensores idénticos byte a byte a los de `Zyphra/ZAYA1-8B`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. El repositorio es una conversión de cuantización, no un reentrenamiento: no introduce cambios en los pesos más allá de la cuantización. La innovación técnica destacable es la propia ruta de conversión (mapeo del layout Megatron a ZAYA estándar) y la validación mediante divergencia KL frente al BF16 de referencia.

## Capacidades

- Generación de texto autoregresiva como modelo base (no ajustado para instrucciones ni diálogo).
- Razonamiento y conocimiento general heredado del modelo Zyphra ZAYA1-base.
- Soporte de contexto largo de hasta 32.768 tokens (según fichero Q4_K_M).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible; al ser un modelo base, no se documenta soporte nativo.
- Soporte de agentes y razonamiento multi-paso: no disponible; requiere ajuste posterior para uso agéntico fiable.
- Capacidades especiales (visión, audio, modo thinking): no disponibles en la información proporcionada.
- Ejecución en GGUF mediante el fork de llama.cpp del autor y el motor 1bit.

## Casos de uso

- Investigación sobre modelos MoE: el fichero BF16 permite recuantizar y estudiar el comportamiento del modelo con distintas precisiones, sirviendo como referencia para experimentos de compresión.
- Evaluación de cuantizaciones: los datos de KLD y same top-1 publicados (Q8_0 con 0.0067 y 95,7 %; Q4_K_M con 0.1798 y 79,0 %) permiten comparar el impacto de la cuantización en un MoE real sin repetir la conversión.
- Fine-tuning posterior: al ser un modelo base Apache 2.0, es adecuado como punto de partida para ajuste supervisado o DPO en dominios específicos antes de desplegar en producción.
- Despliegue en hardware de consumo: con Q4_K_M (5,57 GB) o Q8_0 (9,49 GB) puede ejecutarse en equipos con GPU integrada o dedicada de gama alta, como demuestra la medición en Radeon 8060S.
- Generación de texto por lotes sin instrucciones: tareas de continuación de texto, etiquetado o generación de datos sintéticos donde no se requiere un modelo alineado.
- Reproducción de pipelines de conversión: el repositorio documenta el conversor y el fork de llama.cpp, útil para equipos que necesiten convertir otros checkpoints con layout Megatron a GGUF.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad Wikitext-2 (BF16, 60 chunks de 512 tokens) | 8,37 |
| Perplejidad Wikitext-2 (Q4_K_M, Vulkan, Radeon 8060S) | 8,53 ± 0,17 |
| KLD media Q8_0 vs BF16 (16 ventanas de 512 tokens) | 0,0067 |
| Same top-1 Q8_0 | 95,7 % |
| KLD media Q4_K_M vs BF16 | 0,1798 |
| Same top-1 Q4_K_M | 79,0 % |
| pp512 (Strix Halo, HRX, Q4_K_M) | 2.775 ± 347 tok/s |
| tg128 (Strix Halo, HRX, Q4_K_M) | 146 ± 8,3 tok/s |

El autor señala que la perplejidad en texto crudo favorece a los modelos base y que el ZAYA1-8B post-entrenado obtiene 32,13 en la misma prueba. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5,57 GB en disco; Q8_0, 9,49 GB; BF16, aproximadamente el tamaño del repo (38,4 GB incluyendo todos los ficheros). La VRAM necesaria para inferencia debe sumar el espacio de contexto y los buffers del grafo, por lo que conviene reservar margen adicional sobre el tamaño del fichero.
- GPU recomendadas: el autor mide en AMD Ryzen AI Max+ 395 con Radeon 8060S (GPU integrada, vía HRX/Vulkan). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: Q4_K_M y Q8_0 son viables en GPUs de consumo con memoria suficiente; el autor confirma funcionamiento en una GPU integrada Radeon 8060S.
- Opciones de despliegue: fork de llama.cpp del autor (rama `1bit/hrx-vulkan-patched`) y motor 1bit (`1bit serve -m ... --device hrx`). El llama.cpp upstream no soporta ZAYA según la model card. No se documenta soporte en vLLM, TGI, Ollama ni llama.cpp estándar.
- Latencia y throughput: pp512 de 2.775 ± 347 tok/s y tg128 de 146 ± 8,3 tok/s en Strix Halo con Q4_K_M; el autor indica que la velocidad del Q8_0 en HRX aún no está medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1-base-GGUF (este) | 8,84 B | 32.768 | Apache 2.0 | GGUF | Conversion de Zyphra ZAYA1-base; requiere fork de llama.cpp |
| Zyphra/ZAYA1-base | 8,84 B | no disponible | Apache 2.0 | safetensors (layout Megatron) | Original; no carga en transformers |
| Zyphra/ZAYA1-8B | no disponible | no disponible | no disponible | no disponible | Version post-entrenada citada por el autor; perplejidad 32,13 en la misma prueba |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para instrucciones: no debe esperarse un comportamiento de asistente ni de diálogo fiable sin ajuste posterior.
- La cuantización Q4_K_M presenta una pérdida notable: KLD de 0,1798 y same top-1 del 79,0 % frente al BF16; el propio autor la describe como "claramente con pérdida".
- El repositorio no funciona con llama.cpp upstream; requiere el fork del autor y ficheros generados por su conversor (orden tap-major en las convoluciones agrupadas). Esto limita la portabilidad y crea dependencia de un fork mantenido por un tercero.
- Riesgo de alucinación inherente a los modelos de lenguaje base; no se documentan evaluaciones de fidelidad factual.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del repositorio original de Zyphra.
- Las métricas de rendimiento provienen de una única medición en un equipo compartido, por lo que la variabilidad puede ser alta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/ZAYA1-base-GGUF
- Modelo base original: https://huggingface.co/Zyphra/ZAYA1-base
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp del autor: https://github.com/1bit-MONSTER/llama.cpp
- Pull request de conversión: https://github.com/1bit-MONSTER/llama.cpp/pull/14
- Familias de modelos del autor: https://huggingface.co/1bit-MONSTER#families
