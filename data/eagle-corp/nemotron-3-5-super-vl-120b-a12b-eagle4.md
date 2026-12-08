# EAGLE-Corp/Nemotron-3.5-Super-VL-120B-A12B-EAGLE4

## Resumen

EAGLE-4 Draft Model for Nemotron-3.5-Super-VL-120B-A12B es un modelo borrador (draft model) desarrollado por EAGLE-Corp para acelerar la inferencia del modelo objetivo Nemotron-3.5-Super-VL-120B-A12B mediante decodificacion especulativa. No es un modelo de generacion de texto autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica, manteniendo la distribucion de salida original. Se integra con la implementacion EAGLE-4, la cuarta generacion de la familia EAGLE (Extrapolation Algorithm for Greater Language-model Efficiency).

La propuesta diferencial de EAGLE-4 es un unico drafter flexible que adapta dinamicamente su estrategia de decodificacion especulativa a distintos tamanos de batch, plataformas de hardware y cargas de trabajo, en lugar de requerir variantes especificas por escenario. El checkpoint contiene aproximadamente 4.115 millones de parametros (4,1 B) en formato safetensors con arquitectura llama, lo que supone una fraccion muy reducida del modelo objetivo de 120B con 12B activos (MoE).

Es relevante para equipos que ya desplegan Nemotron-3.5-Super-VL-120B-A12B y buscan reducir latencia y aumentar throughput sin alterar la calidad de las respuestas. Segun la model card, en SPEED-Bench con concurrencia 1 sobre 4 GPU NVIDIA B300 (TP=4) y temperatura 0, EAGLE-4 alcanza 647 tokens/s frente a 236 del modo vanilla, un speedup de 2,74x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (draft model para decodificacion especulativa EAGLE-4) |
| Parametros totales | 4.115.169.792 (4,1 B) |
| Parametros activos | no disponible (el modelo objetivo es MoE 120B-A12B; el drafter no declara activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | eagle4 (license: other, license_name: eagle4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint es un draft model disenado para acoplarse al modelo objetivo Nemotron-3.5-Super-VL-120B-A12B dentro del esquema de decodificacion especulativa de EAGLE-4. En este esquema, el drafter genera propuestas de tokens que el modelo objetivo verifica en paralelo, de modo que la salida final conserva la distribucion del modelo grande. La arquitectura declarada en los metadatos es llama, con 4,1 B de parametros, y el repositorio ocupa 8,2 GB en safetensors.

La innovacion central de EAGLE-4 es el "single flexible drafter": un unico modelo borrador que ajusta su estrategia de especulacion segun el tamano de batch, el hardware y la carga, evitando la necesidad de mantener drafters separados por configuracion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. El linaje EAGLE (EAGLE, EAGLE-2, EAGLE-3) se documenta en las publicaciones citadas, pero los detalles de entrenamiento especificos de este checkpoint no se incluyen.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa del modelo objetivo Nemotron-3.5-Super-VL-120B-A12B.
- Generacion de propuestas de tokens (drafting) verificadas por el modelo objetivo, preservando la distribucion de salida.
- Adaptacion dinamica de la estrategia especulativa a distintos tamanos de batch y plataformas de hardware.
- Funcionamiento en escenarios de baja concurrencia (la model card reporta resultados a concurrencia 1).
- No es un modelo de generacion de texto autonomo: no debe usarse sin el modelo objetivo y el codigo EAGLE-4.
- Capacidades multilingues, tool calling, agentes, vision o modo thinking: no disponibles en la informacion proporcionada (heredarian, en su caso, del modelo objetivo, no del drafter).

## Casos de uso

- Servicio de inferencia de baja latencia: desplegar Nemotron-3.5-Super-VL-120B-A12B con EAGLE-4 para reducir el tiempo por token en atencion interactiva, donde el speedup de 2,74x a temperatura 0 se traduce directamente en respuestas mas rapidas.
- Aumento de throughput en produccion: incrementar los tokens/s por GPU en endpoints de generacion, permitiendo atender mas peticiones con el mismo hardware (la model card reporta 647 tokens/s frente a 236 en vanilla).
- Chat multi-turno con contexto largo: al acelerar la decodificacion, el coste de generar respuestas largas (hasta 4.096 tokens de salida en las pruebas) se reduce, mejorando la experiencia en conversaciones extensas.
- Despliegue en clusters con tensor parallelism: el checkpoint esta pensado para ejecutarse junto al modelo objetivo en configuraciones multi-GPU (TP=4 sobre B300 en las pruebas), adecuado para infraestructuras de inferencia a gran escala.
- Evaluacion comparativa de tecnicas de aceleracion: usar el drafter como referencia para medir EAGLE-4 frente a MTP u otras estrategias de especulacion en el mismo modelo objetivo.
- Investigacion en decodificacion especulativa: analizar el comportamiento del "flexible drafter" bajo distintas cargas y tamanos de batch para estudiar el equilibrio entre speedup y aceptacion de propuestas.

## Benchmarks y rendimiento

Resultados publicados en la model card: throughput en el split cualitativo de SPEED-Bench con Nemotron-3.5-Super-VL-120B-A12B, concurrencia 1, 4 GPU NVIDIA B300 (TP=4), longitud maxima de salida 4.096 tokens, temperatura T=0.

| Metodo | Tokens/s | Speedup |
|---|---:|---:|
| EAGLE-4 | 647 | 2,74x |
| MTP | 568 | 2,41x |
| Vanilla | 236 | 1,00x |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este checkpoint; como drafter, su metrica relevante es el speedup y la tasa de aceptacion, no el rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el drafter (4,1 B, repo de 8,2 GB) se suma a la memoria requerida por el modelo objetivo de 120B-A12B.
- GPU recomendadas: la model card reporta pruebas sobre 4 GPU NVIDIA B300 con TP=4; no se especifican otras configuraciones validadas.
- Cabe en GPU consumer: no disponible; depende del modelo objetivo, que con 120B de parametros totales excede la memoria de GPU consumer convencionales.
- Opciones de despliegue: implementacion EAGLE-4 (repositorio GitHub oficial); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 647 tokens/s a concurrencia 1 con la configuracion indicada (4x B300, TP=4); no hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EAGLE-4 (este checkpoint) | Draft model especulativo | 4,1 B | no disponible | 647 tokens/s, 2,74x vs vanilla (SPEED-Bench, T=0, concurrencia 1, 4x B300) | eagle4 | Hugging Face (130 descargas) |
| MTP | Metodo de especulacion multi-token | no disponible | no disponible | 568 tokens/s, 2,41x vs vanilla (misma configuracion) | no disponible | integrado en el modelo objetivo segun la model card |
| Vanilla (sin especulacion) | Inferencia estandar | 120B-A12B (modelo objetivo) | no disponible | 236 tokens/s, 1,00x | no disponible | linea base |

No se dispone de informacion sobre otros drafters EAGLE-4 para modelos comparables ni sobre variantes EAGLE-3 con las que contrastar en esta misma configuracion.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Nemotron-3.5-Super-VL-120B-A12B y el codigo EAGLE-4; usarlo de forma aislada no produce generacion de texto valida.
- Los resultados de rendimiento se limitan a una configuracion concreta (4x B300, TP=4, concurrencia 1, T=0, salida de 4.096 tokens); el comportamiento en otros hardwares, tamanos de batch o temperaturas no esta documentado en la informacion disponible.
- Licencia "eagle4" (license: other): es necesario revisar el LICENSE y el NOTICE del repositorio EAGLE-4, asi como la licencia de los pesos subyacentes de Nemotron-3.5-Super-VL-120B-A12B, antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no aplica directamente al drafter, ya que la verificacion del modelo objetivo preserva la distribucion de salida; cualquier sesgo proviene del modelo objetivo.
- No se documentan idiomas soportados, contexto maximo ni cuantizaciones disponibles para este checkpoint.
- El numero de descargas (130) y likes (2) es bajo, lo que sugiere adopcion temprana y poca validacion externa.
- La fecha de creacion (2026-10-15) y actualizacion (2026-12-08) indican un checkpoint reciente; conviene verificar la compatibilidad exacta con la version del codigo EAGLE-4.

## Enlaces

- Hugging Face: https://huggingface.co/EAGLE-Corp/Nemotron-3.5-Super-VL-120B-A12B-EAGLE4
- Repositorio EAGLE-4 (codigo y setup): https://github.com/eagle-hq/EAGLE-4
- Paper EAGLE-4 (PDF): https://github.com/eagle-hq/EAGLE-4/blob/main/EAGLE4_Paper.pdf
- Licencia EAGLE-4: https://github.com/eagle-hq/EAGLE-4/blob/main/LICENSE
- NOTICE EAGLE-4: https://github.com/eagle-hq/EAGLE-4/blob/main/NOTICE
- Sitio web EAGLE: https://eagle.ai/
- Modelos EAGLE en Hugging Face: https://huggingface.co/EAGLE-Corp
