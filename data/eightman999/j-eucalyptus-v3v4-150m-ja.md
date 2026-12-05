# eightman999/j-eucalyptus-v3v4-150m-ja

## Resumen

J-LLM Novel 150M JA es un modelo de lenguaje de tipo decoder-only Transformer desarrollado por el autor independiente eightman999 dentro de su plan experimental v3v4 de la serie J-LLM. Está especializado en la generación de novelas en japonés y cuenta con aproximadamente 132,5 millones de parámetros (1,5M en la denominación del autor), lo que lo sitúa en la categoría de modelos pequeños orientados a una tarea concreta.

El modelo resuelve un problema acotado: la escritura creativa de ficción en japonés con control de longitud y, en su variante NV1C3, la planificación previa de personajes y trama antes de redactar el texto. Incluye dos checkpoints con comportamiento distinto: NV1C3, que primero genera un registro de personajes y escenario (etiqueta cast) y luego el cuerpo narrativo (etiqueta story), y NV1C2, que escribe directamente sin planificación.

Es relevante por su enfoque práctico: un modelo de 150M parámetros que cabe en hardware modesto, con pesos en formato GPT-2 estándar compatibles con transformers, control de longitud en caracteres y un tokenizador BPE propio con fallback de bytes. Su contexto de 4096 tokens y su vocabulario de 49.152 tokens están ajustados al japonés. Está entrenado con novelas y textos web japoneses, incluido contenido para adultos, y se distribuye bajo licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer, 12 capas, d=768, 12 cabeceras, FFN 3600 |
| Parametros totales | 132.453.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 y formato nativo; no se documentan cuantizaciones GGUF ni MLX) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (formato nativo NV1C3 y NV1C2; subcarpeta `transformers/` en formato GPT-2 fp16) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 12 capas con dimensión oculta 768, 12 cabeceras de atención y una FFN de 3600 unidades. Usa embeddings de posición sinusoidales, LayerNorm pre-LN, activación GELU exacta y embeddings de entrada y salida compartidos, con la entrada multiplicada por la raíz de d. El vocabulario es de 49.152 tokens con un BPE propio que incluye fallback a nivel de byte.

La variante NV1C3 incorpora un formato de generación en dos fases: primero produce un registro de personajes y escenario delimitado por la etiqueta cast y después el cuerpo del relato bajo la etiqueta story. NV1C2 omite esa planificación. El autor no detalla en la model card el número de tokens de entrenamiento ni la composición exacta del dataset, aunque indica que se entrenó con novelas y documentos web japoneses, incluido contenido para adultos, y que no se aplicaron técnicas de RLHF o DPO documentadas. La conversión al formato GPT-2 estándar reescala el flujo residual por 1/raíz de d, integra las posiciones sinusoidales en `wpe` y ajusta el eps de LayerNorm; la diferencia de logits respecto a la implementación original es inferior a 0,012 en fp32.

## Capacidades

- Generación de texto narrativo en japonés: novelas, escenas y relatos cortos.
- Planificación estructurada de ficción en la variante NV1C3: registro de personajes y trama antes del texto.
- Control de longitud en caracteres mediante la opción `--target` (ajuste al 80 %–130 % del objetivo).
- Continuación de novelas existentes a partir de un texto previo (`--continue-novel`).
- Conversación multi-turno básica con plantilla de chat y comandos `/reset` y `/quit`.
- Generación de contenido para adultos (el modelo ha sido entrenado con ese tipo de material).
- No soporta tool calling, function calling ni razonamiento multi-paso general.
- No soporta visión, audio ni modo thinking más allá de la planificación NV1C3.
- Capacidades multilingües limitadas al japonés.

## Casos de uso

- Generación de relatos cortos en japonés con longitud controlada: usando `--target N`, el modelo ajusta la salida para no terminar antes del 80 % del objetivo y cortar en el 130 %, lo que resulta útil para publicaciones con extensión fija.
- Escritura de ficción por capítulos con planificación previa: con `--think` en NV1C3 se obtiene primero un registro de personajes y escenario que sirve de guion para el cuerpo del relato, reduciendo incoherencias argumentales.
- Continuación de novelas en curso: la opción `--continue-novel` permite pasar un fragmento existente y generar la continuación con una longitud definida, adecuado para autores que trabajan por entregas.
- Prototipado rápido en local: al ser un modelo de 132M parámetros, se puede ejecutar en CPU o en GPU de consumo sin infraestructura dedicada, lo que facilita experimentar con prompts narrativos.
- Generación de borradores para talleres de escritura: el modelo produce texto de base que el autor humano puede editar, aprovechando su entrenamiento específico en ficción japonesa.
- Investigación sobre modelos pequeños especializados: sirve como caso de estudio de un LM de 150M con tokenizador BPE propio y control de longitud, útil para comparar estrategias de entrenamiento en dominios acotados.
- Filtrado y clasificación de contenido narrativo para adultos: dado su entrenamiento en ese dominio, puede emplearse como generador de ejemplos para sistemas de moderación, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 para los pesos (132M parámetros), más overhead de activaciones y caché KV para 4096 tokens; en la práctica cabe en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (`AutoModelForCausalLM` con `subfolder="transformers"`), script `chat.py` del repositorio (selección automática de MPS, CUDA o CPU). No hay soporte para llama.cpp (GGUF) ni MLX según el autor.
- Latencia y throughput estimados: no disponible; al ser un modelo pequeño, la latencia en GPU es baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| J-LLM Novel 150M JA | 132,5M | 4096 | japones | CC BY-SA 4.0 | safetensors (nativo y GPT-2) |
| GPT-2 small | 124M | 1024 | ingles (multilingue limitado) | MIT | safetensors, GGUF |
| Modelos de ficción japonesa de 100M–200M | no disponible | no disponible | japones | variable | variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo pequeño: propenso a incoherencias argumentales, repeticiones y pérdida de hilo narrativo.
- Puede duplicar nombres de personajes en el registro de personajes de NV1C3.
- No está diseñado para chat general ni para responder preguntas; su uso previsto es la escritura de ficción.
- Entrenado con contenido para adultos, por lo que puede generar texto inapropiado; se recomienda revisar las salidas según el contexto de uso.
- El autor declina responsabilidad sobre el contenido generado.
- Licencia CC BY-SA 4.0: permite uso comercial, modificación y redistribución, pero exige atribución al modelo original, enlace a la licencia e indicación de cambios; las obras derivadas deben distribuirse bajo la misma licencia o una compatible.
- La licencia del modelo no altera los derechos de las obras originales usadas en el entrenamiento ni de terceros.
- Sin soporte para llama.cpp (GGUF) ni MLX, lo que limita las opciones de despliegue en entornos que dependen de esas herramientas.
- Requiere `tokenizers==0.22.2`; la rama 0.23 ignora `encode_special_tokens` y rompe el manejo de tokens reservados.
- Contexto limitado a 4096 tokens y capacidades multilingües restringidas al japonés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eightman999/j-eucalyptus-v3v4-150m-ja
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Repositorio del autor (eightman999): https://huggingface.co/eightman999
