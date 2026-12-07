# BaireDon/gemma-4-26B-A4B-it-QB-RoleMix-GGUF

## Resumen

Gemma 4 26B-A4B-it QB-RoleMix GGUF es una cuantización de precisión mixta del modelo google/gemma-4-26B-A4B-it, publicada por el usuario BaireDon mediante su propio motor de cuantización, QuantBase. Se trata de un modelo de mezcla de expertos (MoE) con 25.233.142.046 parámetros totales, del que cada token activa únicamente 8 de sus 128 expertos. El resultado es un archivo GGUF de 15,39 GB que ocupa lo mismo que una cuantización Q4 uniforme, pero que se mantiene mucho más cerca del modelo original en términos de distribución de salida.

La innovación principal no está en el modelo base, sino en la receta de cuantización: en lugar de asignar el mismo número de bits a todos los tensores, QB-RoleMix asigna precisión por rol funcional. La ruta compartida (atención y MLP denso), que representa solo el 7% de los pesos pero por la que pasa cada token, se eleva a 8 bits, mientras que las proyecciones down de los expertos se rebajan para compensar el tamaño. Según las mediciones del autor, esto reduce el KLD frente al original de 0,1782 (Q4 uniforme) a 0,0420, y el incremento de perplejidad del +13,4% al +1,7%.

Es relevante ahora porque permite desplegar un MoE de 26B con calidad cercana a la original en hardware de consumo, usando únicamente tipos de cuantización estándar de GGUF y un build de llama.cpp con soporte para Gemma 4. El repo es solo texto: no incluye proyector de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, 128 expertos, 8 activos por token |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 8 de 128 expertos por token (fracción activa no disponible en detalle) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 8192) |
| Tipos de cuantizacion | Precisión mixta por rol: Q8_0 (atención, MLP denso), Q4_K (expert gate/up capas 0-27), Q5_K (expert gate/up últimas 2 capas), Q4_0 (expert down), Q6_K (token embedding / output head) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 (Gemma 4 license) |
| Formato de pesos | GGUF (archivo único Q4 de 15,39 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos del que cada token utiliza 8. Los expertos concentran aproximadamente el 93% de los pesos, mientras que la ruta compartida (atención más MLP denso) supone cerca del 7% restante pero es atravesada por todos los tokens. Gemma 4 ata su cabeza de salida al token embedding, de modo que esa matriz se lee en cada token generado. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La contribución técnica de esta ficha es la receta de cuantización QB-RoleMix: la ruta compartida se sube a Q8_0 y las proyecciones down de los expertos se bajan a Q4_0 para mantener el tamaño total en Q4. Los tensores down de los expertos tienen filas de 704 valores, que no es múltiplo de 256, por lo que no admiten K-quants; por eso se almacenan en Q4_0 en lugar de Q5_0. Las dos últimas capas de gate/up de los expertos se conservan en Q5_K. La receta se eligió midiendo cada candidato contra el modelo original con KLD de logits y acuerdo top-k en QuantBase, y después se empaquetó directamente a GGUF. El token embedding se dejó finalmente en Q6_K (en lugar de BF16) para evitar ralentizaciones en decodificación en algunos runtimes, ahorrando 0,87 GB.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Razonamiento multi-paso y seguimiento de instrucciones, con rendimiento medido en IFEval.
- Capacidad de mezcla de expertos con enrutamiento disperso: 8 expertos activos por token.
- No incluye proyector de visión (mmproj): el repo es exclusivamente texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estación de trabajo: con 15,39 GB en Q4 y un build de llama.cpp compatible con Gemma 4, se puede servir el modelo con `llama-server -m ... -c 8192 -ngl 99` en una GPU de consumo con suficiente VRAM, manteniendo una calidad cercana al original.
- Asistente conversacional en inglés o coreano: el modelo está etiquetado como conversacional y soporta esos dos idiomas, por lo que encaja en chatbots multi-turno para esos mercados.
- Sustitución de una cuantización Q4 uniforme en producción: al conservar el 100% de los prompts IFEval que aprobaba el original (42/42) frente a los 39/42 del Q4 uniforme, reduce el riesgo de regresión al cambiar de cuantización.
- Evaluación de recetas de cuantización: sirve como referencia para comparar precisión mixta por rol frente a cuantización uniforme usando KLD, acuerdo top-k y perplejidad.
- Servicio de generación de texto con vLLM o llama.cpp: al ser GGUF estándar, se integra en pipelines existentes basados en llama.cpp sin conversión adicional.
- Prototipado de aplicaciones MoE: permite experimentar con un MoE de 26B y 8 expertos activos en hardware limitado antes de escalar a la versión BF16 de 50,51 GB.
- Inferencia con contexto de 8K tokens: el ejemplo del autor usa `-c 8192`, adecuado para conversaciones y documentos de longitud media.

## Benchmarks y rendimiento

| Metrica | Original (BF16) | Q4 uniforme | QB-RoleMix |
|---|---:|---:|---:|
| Tamano GGUF | 50,51 GB | 16,28 GB | 15,39 GB |
| KLD de logits vs original (menor es mejor) | 0 | 0,1782 | 0,0420 |
| Acuerdo top-1 | 100% | 85,3% | 93,1% |
| Acuerdo top-10 | 100% | 77,8% | 89,7% |
| Cambio de perplejidad | — | +13,4% | +1,7% |
| IFEval-50 prompts superados (estricto) | 42/50 | 41/50 | 44/50 |
| IFEval-50 instrucciones superadas (estricto) | 67/76 | 66/76 | 69/76 |
| Prompts del original que siguen superándose | — | 39/42 | 42/42 |

Las métricas KLD, top-k, perplejidad e IFEval se midieron con el token embedding en BF16; en el archivo publicado el embedding está en Q6_K y el resto de tensores es idéntico byte a byte al archivo medido. El propio autor advierte que con 50 prompts una diferencia de uno o dos aciertos está dentro del ruido, y que la señal más clara es que QB-RoleMix conserva todos los prompts que aprobaba el original.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 15,39 GB; se necesita algo más de VRAM para caché KV y contexto, por lo que una GPU de 24 GB es el objetivo práctico para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB) para uso local; A100 o H100 para servicio con mayor concurrencia y contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090, con `-ngl 99` para descargar todas las capas.
- Opciones de despliegue: llama.cpp (requiere un build con soporte para Gemma 4), `llama-server`; vLLM u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El autor señala que mantener el token embedding en BF16 ralentizaba mucho la decodificación en algunos runtimes, motivo por el que se pasó a Q6_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QB-RoleMix (esta ficha) | 25,2B totales, MoE 8/128 | no disponible | 15,39 GB | Apache 2.0 | Hugging Face |
| Gemma 4 26B-A4B-it original (BF16) | 25,2B totales, MoE 8/128 | no disponible | 50,51 GB | Apache 2.0 | Hugging Face |
| Gemma 4 26B-A4B-it Q4 uniforme | 25,2B totales, MoE 8/128 | no disponible | 16,28 GB | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: no incluye proyector de visión (mmproj), por lo que no admite entradas de imagen.
- Idiomas limitados a inglés y coreano según la model card; el rendimiento en castellano no está documentado.
- Requiere un build de llama.cpp que soporte Gemma 4; versiones antiguas no cargarán el archivo.
- La evaluación IFEval se hizo sobre 50 prompts, muestra pequeña donde uno o dos aciertos están dentro del ruido estadístico.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Aunque la licencia es Apache 2.0, el enlace de licencia apunta a la Gemma 4 license de Google; conviene revisar los términos de uso comercial del modelo base.
- El autor no detalla la longitud de contexto nativa del modelo base; el ejemplo de uso emplea 8192 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BaireDon/gemma-4-26B-A4B-it-QB-RoleMix-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
