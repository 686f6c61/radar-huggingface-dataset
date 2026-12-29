# 1bit-MONSTER/ZAYA1-74B-preview-GGUF

## Resumen

ZAYA1-74B-preview-GGUF es la conversión a formato GGUF del modelo ZAYA1-74B-preview de Zyphra, publicada por el usuario 1bit-MONSTER. Se trata de un modelo de 74.793.442.644 parámetros (unos 74,8B) con arquitectura MoE y 60 capas que alternan atención de ventana deslizante (4.097 tokens, rope theta 1e4) con atención completa (rope theta 1e7). La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 74B en hardware con unos 46 GB de memoria visible para GPU gracias a la cuantización Q4_K_M. No obstante, el autor advierte de que upstream llama.cpp no soporta ZAYA: hace falta un fork propio (rama `1bit/hrx-vulkan-patched`) y los GGUF deben provenir de su conversor, que escribe los pesos de la convolución agrupada en orden tap-major.

El repositorio ocupa 91,4 GB e incluye el archivo `ZAYA1-74B-preview-Q4_K_M.gguf` de 45,7 GB con la plantilla de chat del modelo. Las mediciones son limitadas: se ha validado el servicio extremo a extremo en Strix Halo y se ha medido con `llama-bench`, pero no existe comprobación de referencia contra transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE; 60 capas que alternan atención de ventana deslizante y atención completa |
| Parametros totales | 74.793.442.644 (~74,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en la prueba de servicio publicada (la ventana deslizante es de 4.097 tokens) |
| Tipos de cuantizacion | Q4_K_M (45,7 GB), convertido a Q8_0 con `--remote` y recuantizado a Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base ZAYA1-74B-preview de Zyphra es un transformer con bloques MoE de 60 capas. Según la documentación del repositorio, las capas alternan dos tipos de atención: atención de ventana deslizante de 4.097 tokens con rope theta de 1e4 y atención completa con rope theta de 1e7. El repositorio también menciona una convolución agrupada cuyos pesos deben escribirse en orden tap-major, lo que indica un componente convolucional dentro del bloque ZAYA1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La única referencia de validación es un test de servicio extremo a extremo con `--device hrx --ctx-size 8192` que pasa, y una respuesta coherente en chat usando la plantilla del modelo (código, prosa y un dato puntual). El autor indica explícitamente que no hay comprobación de referencia contra transformers porque una ejecución en FP32 de un modelo de 74B requiere unos 300 GB de memoria.

## Capacidades

- Generación de texto conversacional, con plantilla de chat incluida en el GGUF.
- Generación de código, validado en las pruebas del autor.
- Razonamiento y respuesta a preguntas factuales (prueba de "una línea factual").
- Arquitectura MoE con atención de ventana deslizante que reduce el coste de atención en secuencias largas.
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Ejecución local de un modelo de 74B en un AMD Strix Halo (Ryzen AI MAX+ 395): es el escenario validado por el autor, con el motor 1bit y `--device hrx --ctx-size 8192`, usando unos 46 GB de memoria visible para GPU.
- Chat conversacional con contexto de hasta 8.192 tokens: la prueba de servicio extremo a extremo confirma respuestas coherentes con la plantilla del modelo.
- Asistencia de código en escritorio: la validación menciona respuestas coherentes en código; encaja en entornos sin GPU de datacenter donde se quiera un modelo de 74B cuantizado.
- Laboratorio de evaluación de arquitecturas MoE con atención híbrida: las 60 capas que alternan ventana deslizante y atención completa permiten estudiar el comportamiento de contexto largo en hardware modesto.
- Integración en pipelines de inferencia GGUF personalizados: el modelo exige el fork de llama.cpp de 1bit-MONSTER y el conversor propio, por lo que encaja en entornos que ya controlen ese toolchain.
- Prototipado de servicios compatibles con endpoints: el tag `endpoints_compatible` de la ficha del Hub indica que se puede exponer en ese tipo de endpoint, aunque no hay datos de rendimiento más allá de `llama-bench`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

La única medición publicada es de inferencia con `llama-bench` en Vulkan (Radeon 8060S):

| Metrica | Valor |
|---|---|
| Prefill (pp512) | 505,8 tok/s |
| Decode (tg128) | 35,4 tok/s |
| Hardware | Radeon 8060S (AMD Strix Halo) |

## Requisitos de hardware

- VRAM/memoria visible para GPU: ~46 GB con la cuantización Q4_K_M (45,7 GB de pesos más overhead), según el autor.
- GPU recomendadas: AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S) es el hardware validado. No hay datos de A100, H100 ni RTX 4090 en la información disponible.
- Hardware de consumo: no cabe en una RTX 4090 de 24 GB con Q4_K_M; requiere un equipo con al menos ~46 GB de memoria visible para GPU.
- Opciones de despliegue: motor 1bit (`1bit serve -m ZAYA1-74B-preview-Q4_K_M.gguf --device hrx --ctx-size 8192`) sobre el fork de llama.cpp `1bit/hrx-vulkan-patched`. Upstream llama.cpp no tiene modelo ZAYA.
- Latencia y throughput: prefill 505,8 tok/s (pp512) y decode 35,4 tok/s (tg128) en Radeon 8060S con Vulkan.
- Ejecución de referencia en FP32: requiere unos 300 GB de memoria según el autor (148 GB según la auditoría de publicación); no se ha realizado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa no puede elaborarse con números.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1-74B-preview-GGUF (este) | ~74,8B (MoE) | 8.192 en prueba; ventana deslizante 4.097 | 35,4 tok/s decode en Radeon 8060S | Apache 2.0 | GGUF en Hugging Face |
| Zyphra/ZAYA1-74B-preview (base) | ~74,8B (MoE) | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Soporte restringido: requiere el fork de llama.cpp de 1bit-MONSTER (rama `1bit/hrx-vulkan-patched`); upstream llama.cpp no implementa ZAYA.
- Conversión obligatoria con el conversor propio: los pesos de la convolución agrupada se escriben en orden tap-major y los GGUF de otros convertidores no funcionan.
- Sin verificación de referencia: no hay comprobación contra transformers por el coste de memoria de una ejecución FP32 de 74B (~300 GB). La validación se limita a una prueba de servicio y una respuesta coherente.
- Publicación con gate waived: la auditoría de publicación (engine#3723, 2026-12-15) registra `gate-waived: gguf, measured, sweet_spot` porque la build box no puede ejecutar la referencia completa; no hay número same-top-1 ni comprobación de receta.
- Sin ruta Loom: `no-loom-yet: zaya`; no existe tarjeta de compatibilidad Loom y el port está en engine#3741.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque es una limitación habitual de los modelos generativos.
- Sesgos conocidos: no disponibles.
- Idiomas: no disponibles; no hay confirmación de soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia; heredada del modelo base.
- El modelo se publica como "preview" y tiene una única cuantización Q4_K_M; no hay opciones Q5/Q6/Q8 disponibles en el repo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/1bit-MONSTER/ZAYA1-74B-preview-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-74B-preview
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- PR de soporte de ventana deslizante: https://github.com/1bit-MONSTER/llama.cpp/pull/11
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Auditoría de publicación: https://github.com/1bit-MONSTER/engine/issues/3723
- Port a Loom: https://github.com/1bit-MONSTER/engine/issues/3741
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales en Hugging Face: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familia de modelos: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada: https://huggingface.co/1bit-MONSTER#start-here
