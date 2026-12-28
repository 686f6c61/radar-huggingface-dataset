# k0bek/pl-cpt-135m-a

## Resumen

pl-cpt-135m-a es un modelo de lenguaje de 134,5 millones de parametros obtenido mediante preentrenamiento continuado (continued pre-training) de SmolLM2-135M sobre 1.000 millones de tokens de texto en polaco procedentes de CulturaX. Lo desarrolla el usuario k0bek y se publica bajo licencia Apache 2.0 con pesos en safetensors y compatibilidad con la libreria transformers.

El modelo funciona como "brazo de control" dentro de un experimento comparativo: mantiene el tokenizador original de SmolLM2 sin modificar, mientras que la variante b (k0bek/pl-cpt-135m-b) introduce una extension del tokenizador con el mismo presupuesto de tokens, los mismos datos y el mismo calendario de entrenamiento. La metrica de referencia es bits/byte en polaco: 1,1778 para esta variante frente a 1,1653 para la variante b.

Su relevancia es metodologica, no de producto: permite medir de forma aislada el efecto de extender el vocabulario sobre la eficiencia de compresion y el modelado del polaco. El autor lo describe explicitamente como artefacto de investigacion para estudiar dinamicas de entrenamiento, no como modelo para responder preguntas. El peso total del repositorio es de 0,5 GB y la arquitectura sigue el diseno Llama de SmolLM2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama / SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors, admite cuantizacion posterior a 8 bits, 4 bits y GGUF mediante herramientas externas) |
| Idiomas soportados | polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M, un transformer decoder-only de la familia Llama con 134,5 millones de parametros, y aplica preentrenamiento continuado sobre 1.000 millones de tokens de polaco extraidos de CulturaX. El presupuesto de entrenamiento se completa con un 10 % de repeticion de datos en ingles (English replay) para mitigar el olvido catastrofico del ingles durante el ajuste al polaco. El calendario emplea una tasa de aprendizaje de 2e-4 con decaimiento coseno, 4.000 pasos y una ventana de 2.048 tokens.

La implementacion es integramente propia: el modelo, el bucle de entrenamiento, el trabajo de tokenizador y la evaluacion estan escritos desde cero en PyTorch, sin usar las clases de modelo de `transformers` fuera del test de validacion. Los pesos se exportan despues al formato de Hugging Face y la exportacion se verifica comparando logits con el checkpoint original, con una diferencia absoluta maxima de 0,00e+00. La unica diferencia respecto a la variante b es que aqui el tokenizador de SmolLM2 permanece intacto, lo que convierte a esta variante en el control del experimento. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en polaco e ingles con el formato propio de un modelo base, sin ajuste de instrucciones.
- Modelado de la forma del idioma: morfologia, registro y estructura oracional en polaco.
- Razonamiento y conocimiento factual muy limitados por el tamano (135M de parametros); el autor advierte que el modelo "maneja la forma, no el conocimiento".
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: restringidas a polaco e ingles, con el ingles mantenido solo por el 10 % de replay.
- Capacidad especial: ninguna; es un checkpoint base para investigacion comparativa sobre tokenizacion y entrenamiento continuado.

## Casos de uso

- Estudio controlado del efecto del tokenizador: se usa como referencia frente a pl-cpt-135m-b para cuantificar cuanto mejora la eficiencia de compresion (bits/byte) al extender el vocabulario para polaco, manteniendo constantes datos, pasos y tasa de aprendizaje.
- Investigacion de dinamicas de entrenamiento: permite analizar curvas de perdida, olvido de ingles y estabilidad con tasas de aprendizaje concretas (2e-4, coseno, 4.000 pasos) en un modelo pequeno y reproducible.
- Validacion de implementaciones propias en PyTorch: al haberse escrito el modelo y el bucle desde cero, sirve como caso de prueba para comparar logits entre una implementacion artesanal y la de `transformers` (diferencia maxima 0,00e+00).
- Generacion de texto en polaco de bajo coste en entornos muy limitados: con 134,5M de parametros y pesos safetensors de 0,5 GB, cabe en CPU o en cualquier GPU de consumo para tareas de demostracion de formato y perplejidad.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo base pequeno y con licencia Apache 2.0, es un banco de pruebas barato para medir perdida de calidad al pasar a 8 o 4 bits.
- Reproduccion academica de experimentos de adaptacion linguistica: el repositorio documenta dataset (CulturaX), presupuesto (1B tokens), mezcla (90/10 pl/en) y metrica (bits/byte), lo que facilita replicar el protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion aportado por el autor es la metrica de compresion en polaco:

| Metrica | pl-cpt-135m-a | pl-cpt-135m-b |
|---|---|---|
| Bits/byte en polaco | 1,1778 | 1,1653 |

Ambas variantes comparten 1.000 millones de tokens, 10 % de replay en ingles, tasa de aprendizaje 2e-4 con coseno, 4.000 pasos y ventana de 2.048 tokens; la unica diferencia es la extension del tokenizador en la variante b.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB de pesos (134,5M de parametros), mas la cache KV para 2.048 tokens, lo que deja el total por debajo de 1 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 0,15 GB de pesos; en 4 bits, unos 0,08 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (GTX 1050 Ti, RTX 3060, RTX 4090, A100, H100); el modelo no aprovecha hardware de gran escala.
- Cabe en GPU de consumo y tambien en CPU: es viable en portatiles sin GPU dedicada para inferencia de baja latencia relativa.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible), y conversion a GGUF para llama.cpp u Ollama; vLLM es posible pero sobredimensionado para este tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| k0bek/pl-cpt-135m-a | 134,5M | 2.048 | pl, en | Apache 2.0 | Control con tokenizador original; bits/byte pl 1,1778 |
| k0bek/pl-cpt-135m-b | 134,5M | 2.048 | pl, en | Apache 2.0 (segun el mismo autor) | Variante con tokenizador extendido; bits/byte pl 1,1653 |
| HuggingFaceTB/SmolLM2-135M | 134,5M | 2.048 | en (principal) | Apache 2.0 | Modelo base original, sin adaptacion al polaco |
| Modelos polacos de mayor tamano (p. ej. familia Bielik) | no disponible | no disponible | pl | no disponible | Alternativas de la misma tarea pero otra escala; datos no aportados en la informacion disponible |

## Limitaciones y advertencias

- Tamano muy reducido: con 135M de parametros el modelo reproduce forma y registro, pero no conocimiento factual; el autor ilustra que puede responder en polaco correcto enumerando "Paryż (Francia)" tres veces.
- No es un modelo de instrucciones: no hay ajuste supervisado ni RLHF/DPO documentado, por lo que no debe usarse como asistente conversacional.
- Riesgo alto de alucinacion en preguntas factuales, coherente con su escala y con su proposito exclusivamente investigador.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura linguistica restringida a polaco e ingles; el ingles se mantiene solo con un 10 % de replay, por lo que puede degradarse en dominios especializados.
- El tokenizador original de SmolLM2 no esta optimizado para polaco, lo que penaliza la eficiencia de compresion (1,1778 bits/byte frente a 1,1653 de la variante b).
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja explicitamente emplearlo para responder preguntas y lo califica como artefacto de investigacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni soporte.
- No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no es posible comparar su calidad fuera de la metrica de bits/byte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k0bek/pl-cpt-135m-a
- Variante con tokenizador extendido: https://huggingface.co/k0bek/pl-cpt-135m-b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset citado (CulturaX): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
