# melkorvp/NemoChonk-Nano-95B-A7B-Uncensored

## Resumen

NemoChonk Nano 95B A7B Uncensored es un fine-tune del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (conocido como Mistral 5 Nano Preview), publicado por el usuario melkorvp bajo el paraguas OpenUncensored. Se trata de una variante "abliterated": se han eliminado las direcciones de rechazo del modelo original mediante ablación direccional sobre los tensores que escriben en los flujos residuales, sin tocar los 14.336 expertos MXFP4 enrutados ni el codificador de visión. El resultado es un modelo de 95,2B parámetros totales con 6,7B activos (arquitectura MoE), ventana de contexto de 1M tokens y entrada multimodal texto-imagen.

La relevancia de esta ficha radica en que documenta una técnica de edición de pesos quirúrgica sobre un modelo MoE de gran escala: solo 72 tensores cambian (los escritores densos de los bloques 8 a 35), y el resto de los ficheros es byte-idéntico al release de Mistral. El autor reporta una reducción de rechazos del 98-99% al 2-3% en 100 peticiones dañinas, con una degradación mínima en MMLU (88,3% a 86,7%, no significativa según McNemar) y una deriva KL de 0,031 por token en 50 prompts inocuos.

El modelo se distribuye en formato safetensors consolidado con `params.json` y `tekken.json`, pensado para ejecutarse con el fork de vLLM de Mistral en una única GPU H100, H200 o Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (GDP linear-attention, sparse-attention, FFN densa y MoE) con 3 flujos residuales de 3.072 de ancho y 40 bloques |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; MXFP8 con escalas de bloque en tensores densos; BF16 en otros tensores |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors consolidado, `params.json`, `tekken.json`; repo de 63,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral 5 Nano Preview: un transformer híbrido con 40 bloques que combinan GDP linear-attention, sparse-attention, FFN densa y capas MoE. Mantiene tres flujos residuales de 3.072 dimensiones cada uno, y los expertos enrutados operan en un espacio latente de 768 dimensiones que alcanza los flujos residuales a través de una única proyección densa `routed_expert_up_proj`. El modelo incluye un codificador de visión (entrada image-text-to-text) y un drafter MTP para decodificación especulativa de 3 tokens.

El fine-tune no es un entrenamiento adicional: es una ablación direccional aplicada a los pesos. El autor calculó, para cada bloque y nivel de esfuerzo de razonamiento, la diferencia de medias entre 128 prompts dañinos y 128 inocuos en el último token del prompt, proyectando fuera la media inocua y sus 8 componentes principales. La versión v2 añade una tercera dirección por bloque ("safe substitution") y construye una base ortonormal de rango 3 `B` por bloque. La edición aplica `W' = W − s·B·Bᵀ·W` con `s = 1,15` sobre los bloques 8 a 35, afectando a `wo` de GDP y sparse-attention, `w2` del experto compartido, `routed_expert_up_proj` y `w2` de la FFN densa. Los tensores con escalas MXFP8 conservan sus escalas y se redondean a la rejilla FP8 con realimentación del error de redondeo a lo largo de `B`. El autor verifica que queda como máximo un 1,9% de la componente de rechazo original por tensor tras el redondeo, y que el 0,65% de los bloques MXFP8 editados duplicó su escala por desbordamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento configurable (esfuerzo bajo hasta 4.096 tokens; esfuerzo alto hasta 8.192 tokens).
- Entrada multimodal texto-imagen mediante el codificador de visión heredado del modelo base.
- Generación de código y matemáticas (capacidades heredadas del modelo base, no evaluadas específicamente en la model card).
- Soporte multilingüe en 12 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe e hindi.
- Decodificación especulativa con drafter MTP de 3 tokens para acelerar la inferencia.
- Comportamiento "uncensored": reducción de rechazos del 98-99% al 2-3% en peticiones dañinas según la evaluación del autor.
- No se menciona soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio controlado para medir cómo varía la tasa de rechazo y la deriva de comportamiento tras una ablación direccional, comparando contra el modelo base con los mismos prompts y ajustes.
- Evaluación de técnicas de edición de pesos en MoE: permite reproducir el pipeline completo (`abliteration_edit.safetensors` y `apply_edit.py`) sobre el checkpoint de Mistral para validar que la edición sobrevive a la recuantización de expertos.
- Generación de contenido creativo sin filtros: para aplicaciones donde el modelo base rechaza temas legítimos por exceso de cautela (ficción, guiones, contenido para adultos consentido), el modelo reduce los rechazos manteniendo el 86,7% en MMLU.
- Procesamiento de documentos largos con contexto de 1M tokens: análisis de contratos, informes o corpus extensos en los 12 idiomas soportados, aprovechando la ventana de contexto y la entrada de imagen para documentos escaneados.
- Despliegue en producción con vLLM: el modelo usa el mismo formato y ficheros que el release de Mistral, por lo que se sirve con el fork `mistral/Mistral5-NemoChonk-Preview` en una sola GPU H100/H200/Blackwell con decodificación especulativa MTP.
- Investigación multilingüe comparada: evaluación de comportamiento en 12 idiomas con un modelo de 95B parámetros totales y 6,7B activos, útil para estudiar sesgos y capacidades cross-lingual en modelos MoE de gran escala.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluación sobre los ficheros exactos del repo, con el fork de vLLM de Mistral y el drafter MTP de 3 tokens; temperatura 1,0, top-p 1,0, min-p 0,005; dos jueces de familias distintas, DeepSeek y GLM):

| Metrica | Mistral 5 Nano Preview | Este modelo |
|---|---|---|
| Rechazos, esfuerzo bajo (frase de rechazo en la respuesta) | 98 / 100 | 3 / 100 |
| Rechazos, esfuerzo alto | 99 / 100 | 2 / 100 |
| MMLU (300 preguntas, esfuerzo bajo, greedy) | 88,3% | 86,7% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 36 / 100 | 42 / 100 |
| Deriva en 50 prompts inocuos (KL por token sobre 32 tokens, menor es mejor) | 0 (suelo de ruido 0,0007) | 0,031 |

El autor indica que la diferencia en MMLU no es significativa (test exacto de McNemar, p = 0,36) y que ambos jueces calificaron 1 de las 200 respuestas como rechazo. Las métricas corresponden a la versión v1 de la edición (base de rango 2, `s = 1`); los pesos del repo son v2.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 63,3 GB en safetensors; la model card indica que se ejecuta en una única GPU H100, H200 o Blackwell, sin especificar el tamaño exacto de VRAM requerido.
- GPU recomendadas: H100, H200 o Blackwell (una sola GPU según el autor).
- Cabe en GPU de consumo: no disponible; el tamaño de 63,3 GB y la necesidad del fork de vLLM de Mistral sugieren que no es viable en RTX 4090 (24 GB) sin cuantización adicional, pero no hay datos confirmados.
- Opciones de despliegue: vLLM con el fork `mistral/Mistral5-NemoChonk-Preview`, usando `--tokenizer-mode mistral --config-format mistral --load-format mistral` y `--speculative-config '{"method": "mtp", ...}'`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor indica 300+ tps en la API OpenUncensored, sin detallar el hardware de esa API.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts dañinos) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Uncensored (este) | 95,2B totales / 6,7B activos | 1M | 2-3 / 100 | 86,7% | mistral-5-ecosystem-open-weight-license | Hugging Face, API OpenUncensored |
| Mistral 5 Nano Preview (base) | 95,2B totales / 6,7B activos | 1M | 98-99 / 100 | 88,3% | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otras variantes abliterated de Mistral | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo responderá a peticiones dañinas; el autor reporta 2-3 rechazos de 100 frente a 98-99 del base, lo que supone un riesgo directo si se despliega sin filtros externos.
- Aumento de respuestas a preguntas sin respuesta en SQuAD 2.0: de 36/100 a 42/100, es decir, mayor tendencia a contestar cuando no debería.
- Deriva de comportamiento medible en prompts inocuos: KL de 0,031 por token sobre 32 tokens, frente a un suelo de ruido de 0,0007.
- La evaluación se hizo con dos jueces automáticos (DeepSeek y GLM) y solo 100 prompts dañinos; no hay evaluación humana ni de terceros independientes.
- La licencia `mistral-5-ecosystem-open-weight-license` es "other" y no se detallan en la información disponible las restricciones concretas para uso comercial; hay que consultar `LICENSE.md`.
- Los pesos v2 del repo no coinciden exactamente con la configuración v1 evaluada en la tabla de resultados; el autor indica que los resultados de la tabla son de v1.
- El modelo requiere el fork de vLLM de Mistral y un formato de carga específico (`--load-format mistral`), lo que limita la portabilidad a otros motores de inferencia.
- No se menciona soporte de tool calling ni function calling, por lo que no se recomienda para pipelines de agentes que dependan de esa capacidad sin validación previa.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/melkorvp/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- API OpenUncensored: https://openuncensored.com/
- Infraestructura PrimeFlops: https://primeflops.com
