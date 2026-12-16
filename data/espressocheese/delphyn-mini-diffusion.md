# espressocheese/delphyn-mini-diffusion

## Resumen

Delphyn Mini Diffusion es un proyecto experimental de espressocheese que propone un fine-tune mediante LoRA del modelo base google/diffusiongemma-26B-A4B-it, un modelo de difusion por bloques. El objetivo es crear la variante "Mini" del tier Flipper One dentro de la familia Delphyn v0.2, orientada a dispositivos pequenos. A diferencia de un modelo autorregresivo clasico, no genera token a token: escribe un bloque completo y lo refina en varias pasadas.

El modelo se encuentra en estado experimental y, segun la propia model card, todavia no ha sido entrenado: su ejecucion de entrenamiento esta encolada en ultimo lugar en la maquina de entrenamiento. Utilizara el dataset delphyn-v0.2-data con una perdida de entrenamiento de difusion por bloques, en la que se reemplazan tokens aleatorios de un bloque de respuesta y el modelo aprende a restaurarlos.

Su relevancia es fundamentalmente investigadora: busca comprobar si un NPU o GPU, que manejan bien el trabajo por lotes, pueden hacer lo bastante rapida la difusion por bloques en dispositivos pequenos. En CPU el coste es alto (unos 90 s por pasada en una placa RK3588), lo que limita su uso practico actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion por bloques (block diffusion), fine-tune LoRA sobre google/diffusiongemma-26B-A4B-it |
| Parametros totales | No disponible (heredados del modelo base, 26B segun su nomenclatura) |
| Parametros activos | No disponible (el modelo base es MoE A4B, 4B activos segun nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (fine-tune LoRA; el base usa safetensors) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA del modelo base google/diffusiongemma-26B-A4B-it, que emplea una arquitectura de difusion por bloques. En lugar de decodificar de forma autorregresiva token a token, el modelo genera un bloque de tokens simultaneamente y lo refina en sucesivas pasadas. El entrenamiento planificado utiliza el dataset espressocheese/delphyn-v0.2-data con una perdida especifica de difusion por bloques: se sustituyen aleatoriamente parte de los tokens de un bloque de respuesta y el modelo aprende a reconstruirlos.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplico RLHF o DPO. La model card indica explicitamente que el modelo aun no ha sido entrenado y que su ejecucion esta encolada en la maquina de entrenamiento. Tampoco se detalla si el fine-tune modifica solo adaptadores LoRA o si se fusionan en los pesos finales.

## Capacidades

- Generacion de texto mediante difusion por bloques con refinamiento iterativo.
- Razonamiento y respuesta a instrucciones (heredados del modelo base, no verificados en este fine-tune).
- Capacidades multilingues: no disponibles.
- Soporte de tool calling: no. La model card indica que, como el resto de modelos v0.2, no llama a herramientas; el entorno de ejecucion busca en los knowledge packs (delphyn-rag) e inserta los mejores pasajes en un bloque de referencia dentro del mensaje.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento, vision o audio: no disponible.
- Capacidad especial: generacion por bloques con varias pasadas de refinamiento, pensada para aprovechar aceleradores por lotes (NPU/GPU).

## Casos de uso

- Investigacion sobre difusion por bloques en dispositivos pequenos: el proposito declarado es medir si un NPU o GPU hace viable la difusion por bloques en hardware de borde, comparando latencia por pasada frente a CPU (90 s por pasada en RK3588).
- Experimentos de generacion no autorregresiva: permite estudiar el comportamiento de un modelo que escribe bloques completos y los refina, frente a decodificacion token a token.
- Integracion en el tier Mini de Flipper One: cuando el entrenamiento finalice, serviria como modelo de la categoria Mini dentro de la familia Delphyn v0.2 para dispositivos con recursos limitados.
- RAG sin tool calling: el entorno recupera pasajes de delphyn-rag y los inyecta como bloque de referencia en el prompt, de modo que el modelo responde con contexto documental sin necesidad de llamar a herramientas.
- Prototipado de pipelines de inferencia por lotes: util para evaluar frameworks que agrupan operaciones (batching) y su impacto en la latencia de la difusion.
- Evaluacion comparativa de fine-tunes LoRA sobre modelos de difusion: sirve como referencia para medir el efecto de la perdida de difusion por bloques en un modelo base de 26B con 4B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento mencionado es que, en CPU sobre una placa RK3588, cada pasada de refinamiento tarda aproximadamente 90 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al derivar de un modelo base de 26B parametros totales (4B activos segun nomenclatura), el requisito dependera de la cuantizacion y de si se aplican adaptadores LoRA sobre el base.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se especifican frameworks (vLLM, llama.cpp, Ollama, TGI). La model card menciona que el interes es evaluar NPU y GPU por su eficiencia en trabajo por lotes.
- Latencia y throughput: en CPU sobre RK3588, aproximadamente 90 s por pasada de refinamiento. No hay datos de throughput en GPU o NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Delphyn Mini Diffusion | No disponible (base 26B-A4B) | No disponible | Apache-2.0 | Experimental, sin entrenar |
| google/diffusiongemma-26B-A4B-it | 26B totales / 4B activos (segun nomenclatura) | No disponible | No disponible | Modelo base publicado |
| Otros modelos Delphyn v0.2 | No disponible | No disponible | No disponible | Familia referenciada en la model card |

No hay datos de rendimiento comparativo disponibles. La comparativa se limita a la relacion de dependencia con el modelo base y a la pertenencia a la familia Delphyn v0.2.

## Limitaciones y advertencias

- El modelo no ha sido entrenado: la model card lo declara explicitamente como experimental y sin entrenar, por lo que no debe usarse en produccion.
- Sesgos conocidos: no disponibles; al heredar del modelo base, podria arrastrar los sesgos de este, pero no se documentan.
- Riesgo de alucinacion: no evaluado en este fine-tune.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0, igual que el modelo base, lo que permite uso comercial segun esa licencia, aunque el estado experimental desaconseja su despliegue.
- Sin soporte de tool calling: el modelo no invoca herramientas; la recuperacion de conocimiento depende del entorno que lo ejecuta (delphyn-rag).
- Coste computacional alto en CPU: unas 90 s por pasada en RK3588, lo que hace impractico su uso en dispositivos sin acelerador.
- Dependencia del modelo base: cualquier limitacion o cambio en google/diffusiongemma-26B-A4B-it afecta directamente a este fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espressocheese/delphyn-mini-diffusion
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/espressocheese/delphyn-v0.2-data
- Knowledge packs RAG: https://huggingface.co/datasets/espressocheese/delphyn-rag
