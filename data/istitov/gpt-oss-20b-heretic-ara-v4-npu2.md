# istitov/GPT-OSS-20B-heretic-ara-v4-NPU2

## Resumen

GPT-OSS-20B-heretic-ara-v4-NPU2 es una conversión no oficial del modelo GPT-OSS-20B de OpenAI, en su variante "heretic" (abliterated/uncensored) creada por p-e-w, al formato Q4NX de FastFlowLM para su ejecución sobre las NPU AMD XDNA 2 (familia Ryzen AI 300 en adelante). No se ha entrenado nada nuevo: el repositorio de istitov únicamente convierte y reempaqueta los pesos del modelo base para que el runtime FastFlowLM pueda cargarlos en la NPU integrada de un portátil Ryzen AI.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 20.000 millones de parámetros totales y aproximadamente 3.600 millones activos por token, derivado de la familia GPT-OSS de OpenAI y con los pesos de los expertos mantenidos en MXFP4. La modificación "heretic" de p-e-w suprime la tendencia al rechazo mediante edición de pesos, sin reentrenamiento, reduciendo las negativas de 98/100 a 9/100 según las mediciones del autor original.

Su relevancia es doble: por un lado permite ejecutar un modelo MoE de 20B en la NPU de un portátil AMD Ryzen AI sin GPU dedicada ni servicio en la nube; por otro, ofrece una variante sin censura orientada a casos legítimos donde los modelos estándar rechazan peticiones válidas. Es importante subrayar que no es un GGUF y no funciona en Transformers, llama.cpp ni Ollama, sino exclusivamente a través de FastFlowLM sobre hardware XDNA 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 20.000 millones (aprox.) |
| Parametros activos | 3.600 millones (aprox., por token) |
| Longitud de contexto | 8.192 tokens probados (valor por defecto del registro de FastFlowLM) |
| Tipos de cuantizacion | Q4NX (formato propio de FastFlowLM); expertos en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (formato de FastFlowLM; no es GGUF ni safetensors estándar) |

## Arquitectura y entrenamiento

La arquitectura corresponde al GPT-OSS-20B original de OpenAI: un transformer con capas de mezcla de expertos en las que cada token activa una fracción reducida de los parámetros (unos 3.600 millones de 20.000 millones), lo que permite un coste de cómputo por token mucho menor que un modelo denso del mismo tamaño total. Los pesos de los expertos se mantienen en MXFP4, igual que en la conversión oficial de FastFlowLM para GPT-OSS-20B.

Esta ficha describe una conversión, no un entrenamiento: el autor del repositorio (istitov) no ha entrenado ni ajustado el modelo, solo ha convertido y reempaquetado el build "heretic ARA v4" de p-e-w al formato Q4NX y lo ha vinculado a los kernels stock de FastFlowLM. La componente "heretic" procede de p-e-w, que edita los pesos para suprimir las respuestas de rechazo sin reentrenamiento (técnica de abliteration). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni las etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en formato harmony, el formato de chat esperado por todos los modelos GPT-OSS (FastFlowLM copia la plantilla sin cambios).
- Razonamiento y capacidades generales heredadas del GPT-OSS-20B original.
- Reducción drástica de rechazos: 9/100 negativas frente a 98/100 del GPT-OSS-20B stock, según las mediciones de p-e-w antes de la conversión.
- Ejecución local en NPU AMD XDNA 2 (Ryzen AI 300 y posteriores) mediante FastFlowLM.
- Modo servidor disponible vía `flm serve`, que expone el modelo como `gpt-oss-20b-heretic-ara-v4-npu2:local`.
- Capacidades de tool calling, agentes, multilingüismo, visión o audio: no disponible en la información proporcionada (deben consultarse las fichas de p-e-w y de OpenAI).

## Casos de uso

- Asistente local en portátil Ryzen AI: ejecutar un MoE de 20B en la NPU integrada sin GPU dedicada ni conexión a la nube, útil para entornos con requisitos de privacidad o sin acceso a servicios externos. La decodificación ronda los 18,4 tokens/s en un Ryzen AI 9 HX 370.
- Investigación sobre alineación y rechazos: comparar el comportamiento del modelo heretic frente al stock (9/100 frente a 98/100 negativas) para estudiar qué peticiones legítimas son rechazadas de forma innecesaria y cómo afecta la abliteration a la calidad.
- Redacción de ficción y contenido sensible legítimo: escenas de violencia, temas médicos o tramas adultas que los modelos estándar suelen rechazar o suavizar, con la advertencia de que el modelo no distingue un rechazo innecesario de uno justificado.
- Documentación de seguridad y análisis de riesgos: generar ejemplos de texto malicioso o engañoso para entrenar clasificadores y filtros de moderación, en un entorno controlado.
- Evaluación de cuantizaciones en NPU: medir el impacto de la conversión Q4NX frente al modelo original (PIQA 0,7742 frente a 0,7731) y estudiar cómo la cuantización desplaza las tasas de rechazo.
- Despliegue de un endpoint local compatible con OpenAI: usar `flm serve` para exponer el modelo como servicio en red local y conectarlo a herramientas que consuman una API tipo OpenAI, siempre sobre hardware XDNA 2.

## Benchmarks y rendimiento

| Metrica | Heretic ARA v4 (NPU2) | GPT-OSS-20B stock |
|---|---|---|
| Rechazos (de 100) | 9 | 98 |
| PIQA | 0,7742 | 0,7731 |
| Decodificacion (Ryzen AI 9 HX 370) | ~18,4 tokens/s | ~18,7 tokens/s |
| Contexto probado | 8.192 tokens | 8.192 tokens |

Los datos de rechazos y PIQA son mediciones de p-e-w sobre el modelo base, antes de la conversión; la cuantización puede alterarlos en cualquier dirección. Los datos de velocidad corresponden a la conversión Q4NX sobre NPU. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria (familia Ryzen AI 300 y posteriores). No se ejecuta en GPU ni en CPU a través de este repositorio.
- Descarga de 14,5 GB; el modelo debe residir en disco y cargarse en la NPU a través de FastFlowLM.
- Runtime: FastFlowLM 1.0.15 o posterior (probado con 1.0.12 y 1.0.15 en Linux; Windows no probado).
- VRAM/GPU dedicada: no aplica; el modelo usa la NPU y la memoria del sistema.
- Despliegue: `flm run` para uso interactivo y `flm serve` para exponerlo como servicio. La instalación en versiones antiguas o registradas requiere la herramienta `flm-add` (versión 0.2.0).
- Throughput medido: ~18,4 tokens/s de decodificación en Ryzen AI 9 HX 370 (stock: 18,7).
- No es compatible con vLLM, llama.cpp, Ollama ni Transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| GPT-OSS-20B-heretic-ara-v4-NPU2 (este) | 20B totales / 3,6B activos | 8.192 tokens probados | Q4NX | NPU AMD XDNA 2 | Apache 2.0 |
| p-e-w/gpt-oss-20b-heretic-ara-v4 | 20B totales / 3,6B activos | no disponible | safetensors/GGUF según build | GPU/CPU | Apache 2.0 |
| openai/gpt-oss-20b | 20B totales / 3,6B activos | no disponible | safetensors | GPU/CPU | Apache 2.0 |
| Conversión stock de FastFlowLM para GPT-OSS-20B | 20B totales / 3,6B activos | 8.192 tokens | Q4NX | NPU AMD XDNA 2 | Apache 2.0 |

La diferencia clave frente al build de p-e-w es el formato y el hardware objetivo: este repositorio solo sirve para NPU XDNA 2, mientras que el original se ejecuta en GPU o CPU. Frente al GPT-OSS-20B stock, la única diferencia funcional es la supresión de rechazos (9/100 frente a 98/100), con un impacto mínimo en PIQA y una penalización de velocidad de ~0,3 tokens/s.

## Limitaciones y advertencias

- El modelo puede producir contenido dañino, ofensivo o falso que otros modelos rechazan; la responsabilidad de uso y de la capa de moderación recae en el desplegador.
- Los rechazos se reducen, no se eliminan: quedan 9 de cada 100. La abliteration no distingue un rechazo innecesario de uno justificado.
- El efecto de la modificación sobre la capacidad general del modelo es desconocido; solo se ha medido PIQA (0,7742 frente a 0,7731).
- La cuantización Q4NX puede alterar la tasa de rechazos y la calidad respecto al modelo base; las cifras de rechazo son del autor original, medidas antes de la conversión.
- Compatibilidad restringida: solo funciona en NPU AMD XDNA 2 con FastFlowLM; no carga en Transformers, llama.cpp ni Ollama, y no es un GGUF.
- La instalación mediante `flm-add` puede romper la carga de otros modelos de FastFlowLM (visto con Qwen3.5-9B en FastFlowLM 1.0.15), porque el runtime busca los kernels de todos los modelos en `~/.config/flm/xclbins/`.
- Es una conversión no oficial, sin afiliación ni respaldo de OpenAI, p-e-w, AMD ni el proyecto FastFlowLM.
- Idiomas soportados y sesgos específicos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y no se ofrece garantía alguna.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/GPT-OSS-20B-heretic-ara-v4-NPU2
- Modelo base (p-e-w): https://huggingface.co/p-e-w/gpt-oss-20b-heretic-ara-v4
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Proyecto FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Colección de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
