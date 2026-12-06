# hikkian/Qwen4-35B-A3B-Mukhtasar-Wasit-v1-GGUF

## Resumen

Qwen4-35B-A3B-Mukhtasar-Wasit-v1-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hikkian bajo licencia Apache-2.0. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.896.231.808 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Esta version concreta pesa 15,67 GB y esta pensada para inferencia local en un PC de gaming convencional con 16 GB de VRAM y 32 GB de RAM.

El nombre sigue la nomenclatura de la familia Mukhtasar (Basit / Wasit / Wajiz / Khulasa), donde Wasit es el nivel intermedio. En arabe, *mukhtasar* designa un compendio que conserva la sustancia de un texto mayor, y *wasit* significa intermedio. El objetivo declarado es ofrecer una cuantizacion de alta fidelidad que quepa en GPUs de consumo, manteniendo la cabeza MTP (multi-token prediction) para acelerar la generacion y soportando contextos de hasta 200.000 tokens mediante offload selectivo de expertos a CPU.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion con mediciones de divergencia KL frente a Q8_0; por otro, muestra un patron de despliegue hibrido GPU/CPU con llama.cpp que permite ejecutar un MoE de 35B en hardware de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), heredada de Qwen4-35B-A3B; incluye cabeza MTP (multi-token prediction) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 204.800 tokens verificado en la configuracion de referencia (128k y 200k probados) |
| Tipos de cuantizacion | GGUF mixta: capas 24-39 con expertos en IQ3_XXS, gate/up con escala reajustada; resto de tensores copiados de UD-IQ3_XXS de Unsloth |
| Idiomas soportados | No disponible (la model card no detalla lista de idiomas; las pruebas de calidad incluyen ruso, ingles y codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (911 tensores: 881 core + 30 MTP `blk.40.*`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: cada token activa un subconjunto de aproximadamente 3.000 millones de parametros de los 35.896 millones totales. La cuantizacion Wasit v1 conserva la cabeza MTP (unos 0,45 GiB) que acelera la decodificacion sin afectar a la calidad de salida, y aplica IQ3_XXS a los expertos de las capas 24 a 39 con reajuste de escala en gate/up. Los 863 de 911 tensores son copias byte a byte del GGUF UD-IQ3_XXS de Unsloth, segun declara el autor.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO, ya que la model card de esta cuantizacion no lo detalla. La innovacion tecnica destacable de esta ficha es el proceso de cuantizacion y validacion: medicion de divergencia KL frente a logits de referencia Q8_0 sobre tres slices de texto humano (ruso, ingles y codigo) con 32.768 posiciones (28.672 en codigo) y una evaluacion determinista de 121 tareas sin juez LLM. Tambien es relevante la integracion con el ecosistema llama.cpp: soporte de `--ple` (tabla n-grama), `mmproj` para vision, offload selectivo de expertos por capa y modos de carga `dio`/`lazy`.

## Capacidades

- Generacion de texto conversacional multi-turno, con modos Thinking y Non-thinking configurables mediante sampling distinto.
- Razonamiento de multiples pasos y decodificacion especulativa mediante la cabeza MTP incluida.
- Capacidad de vision, siempre que se aporte el proyector `mmproj` desde los repositorios upstream (no incluido en este repo).
- Soporte de contexto largo: hasta 200.000 tokens verificado en hardware de consumo con offload de expertos.
- Procesamiento de codigo: la evaluacion de calidad incluye un slice especifico de codigo con la mejor concordancia top-1 (94,545%).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere integracion con APIs tipo OpenAI a traves de `llama-server`.
- Capacidades multilingues parcialmente evidenciadas (ruso e ingles en las pruebas), aunque la lista oficial de idiomas no esta disponible.

## Casos de uso

- Asistente local de codigo en un PC de gaming: con 15,67 GB y soporte de llama.cpp, el modelo puede ejecutarse en una RX 7800 XT de 16 GB para autocompletado, refactorizacion y explicacion de codigo, aprovechando que el slice de codigo es el que mejor fidelidad conserva tras la cuantizacion (94,5% de concordancia top-1 frente a Q8_0).
- Analisis de documentos largos: la ventana de 200.000 tokens permite cargar informes, expedientes o bases de codigo extensas en una sola pasada, con offload de expertos a partir de la capa 17 para mantener el contexto completo.
- Atencion al cliente automatizada en local: el modo conversacional y el soporte de `llama-server` con API compatible permiten desplegar un chatbot multi-turno sin depender de la nube, manteniendo los datos en la maquina del cliente.
- Procesamiento de imagenes con OCR o descripcion: añadiendo el `mmproj` de Unsloth, el modelo puede recibir imagenes (hasta 2.048 tokens por imagen) para tareas de extraccion de texto, descripcion o respuesta a preguntas visuales.
- Generacion aumentada por recuperacion (RAG) sobre corpus locales: la combinacion de contexto largo y ejecucion offline encaja en escenarios con requisitos de privacidad, como despachos legales o entornos sanitarios.
- Prototipado e investigacion en hardware de consumo: investigadores sin acceso a A100/H100 pueden reproducir experimentos con un MoE de 35B gracias a la receta de offload documentada y a las metricas de calidad publicadas.
- Traduccion y procesamiento multilingue (ruso/ingles evidenciados): util para pipelines de traduccion tecnica donde se prioriza la fidelidad en codigo y texto estructurado.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K), pero si mediciones de fidelidad de la cuantizacion frente a Q8_0 y una evaluacion de tareas:

| Metrica | Valor | Concordancia top-1 | Condiciones |
|---|---:|---:|---|
| Divergencia KL vs Q8_0 (ruso) | 0,12352 ± 0,00155 | 81,265% | p99 1,089256; 32.768 posiciones; ub 1024; ruta exacta |
| Divergencia KL vs Q8_0 (ingles) | 0,11399 ± 0,00167 | 85,162% | p99 1,421945; 32.768 posiciones; ub 1024; ruta exacta |
| Divergencia KL vs Q8_0 (codigo) | 0,08461 ± 0,00190 | 94,545% | p99 1,562141; 28.672 posiciones; ub 1024; ruta exacta |
| Evaluacion de 121 tareas | 111/121 (0,9638) | — | Sin juez LLM; 0 timeouts; 0 errores de peticion |
| Referencia Q8_0 vs BF16 (publicada por abacusai) | KLD media 0,0182 | 94,7% | 99% KLD 0,202; wikitext-2; llama.cpp b12969 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB es suficiente para el modelo con contexto de 128k y vision activada, con 1,844 GiB de VRAM libre minima y 6,66 GiB de RAM no reclamable. Para 200k de contexto se requieren 2,124 GiB de VRAM libre y 7,82-7,86 GiB de RAM no reclamable.
- GPU verificada: Radeon RX 7800 XT de 16 GB. No se documentan pruebas en A100, H100 ni RTX 4090, aunque por tamano deberian funcionar con holgura.
- CPU y RAM de referencia: Ryzen 5 5600 con 32 GB de RAM, con offload de expertos desde la capa 21 (128k) o la capa 17 (200k).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con 32 GB de RAM de sistema. El autor planifica tiers inferiores (Wajiz ~12 GiB para 8 GB de VRAM; Khulasa para 6 GB de VRAM).
- Opciones de despliegue: llama.cpp (`llama-server`) version b12969 o superior; flags verificados contra b12973. Requiere descargar por separado la tabla n-grama `--ple` y el `mmproj` desde unsloth/Qwen4-35B-A3B-GGUF.
- Latencia y throughput: no disponibles de forma numerica; la cabeza MTP acelera la generacion pero no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Mukhtasar-Wasit-v1 (este) | 35,9B totales / ~3B activos | 200k verificado | Apache-2.0 | GGUF 15,67 GB | Cuantizacion IQ3_XXS mixta con MTP; validacion KL publicada |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales / ~3B activos | No disponible | Apache-2.0 | Safetensors | Modelo original sin cuantizar; requiere hardware muy superior |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ3_XXS) | 35,9B totales / ~3B activos | No disponible | Apache-2.0 | GGUF | Origen del 94,7% de los tensores de esta ficha; incluye `--ple` y `mmproj` |
| abacusai/Qwen4-35B-A3B-GGUF | 35,9B totales / ~3B activos | No disponible | Apache-2.0 | GGUF | Referencia de evaluacion Q8_0 vs BF16 citada por el autor |

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS introduce perdida de fidelidad medible: la concordancia top-1 frente a Q8_0 cae al 81,3% en ruso, 85,2% en ingles y 94,5% en codigo. El texto menos predecible (PPL 12,3 en ruso) sufre mas.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion en tareas de baja previsibilidad.
- No se incluyen en el repo la tabla n-grama `--ple` ni el proyector de vision `mmproj`; sin ellos, las capacidades de vision y parte del rendimiento no estan disponibles.
- La lista oficial de idiomas soportados no esta publicada; las pruebas solo cubren ruso, ingles y codigo.
- El modelo solo se ha verificado en una configuracion concreta (RX 7800 XT 16 GB + Ryzen 5 5600 + 32 GB RAM); el rendimiento en otras GPUs, especialmente NVIDIA, no esta documentado.
- Requiere llama.cpp b12969 o superior y flags especificos (`--load-mode dio`, `--lazy-mode on`, `-fit off`); configuraciones incorrectas pueden provocar OOM o degradacion.
- Aunque la licencia es Apache-2.0, conviene verificar los terminos del modelo base Qwen4-35B-A3B para uso comercial, ya que esta ficha no detalla restricciones adicionales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/hikkian/Qwen4-35B-A3B-Mukhtasar-Wasit-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth (origen de tensores, `--ple` y `mmproj`): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Evaluacion de referencia Q8_0 vs BF16: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Licencia Apache-2.0: https://huggingface.co/Qwen/Qwen4-35B-A3B
