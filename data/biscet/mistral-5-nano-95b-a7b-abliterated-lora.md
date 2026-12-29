# biscet/Mistral-5-Nano-95B-A7B-ABLITERATED-LoRA

## Resumen

Mistral-5-Nano-95B-A7B-ABLITERATED-LoRA es un adaptador LoRA en formato GGUF publicado por el usuario biscet (Egor Prokhorov) sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo Mistral de arquitectura MoE (mixture of experts) con 95.000 millones de parametros totales y 7.000 millones activos segun la nomenclatura del identificador. El adaptador aplica una edicion de tipo "abliteration" (reduccion de rechazos y de salvaguardas) construida originalmente por OpenUncensored con rango 3 sobre los bloques 8 a 35 del modelo base.

El artefacto no es un modelo completo sino un LoRA de 2,32 MB en FP16 que debe cargarse junto a un GGUF base compatible (por ejemplo, biscet/Mistral-5-Nano-95B-A7B-IQ3_XXS) mediante llama-server o ThunderLLM con soporte de LoRA para nemochonk. Es relevante ahora porque permite modificar el comportamiento de rechazo de un MoE de gran tamano sin duplicar pesos: el adaptador se activa y desactiva en tiempo de ejecucion con un simple flag `--lora`, manteniendo el archivo base intacto.

La informacion disponible no incluye datos de entrenamiento, contexto, benchmarks ni idiomas verificados; esta ficha documenta exclusivamente lo que consta en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada del modelo base; detalles no disponibles) |
| Parametros totales | 95B (segun identificador del modelo base; no verificado) |
| Parametros activos | 7B (segun identificador del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF FP16 (2,32 MB); el modelo base necesita un GGUF aparte |
| Idiomas soportados | no disponible (la model card no los lista; el campo de idiomas en HF esta vacio) |
| Licencia | mistral-5-ecosystem-open-weight-license ("other" en HF) |
| Formato de pesos | GGUF (LoRA en FP16, rank 3, alpha 3, scale 1.0) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 3 y alpha 3 (escala efectiva 1.0 en runtime, con una fuerza de proyeccion de 1.15 ya incorporada en los pesos) que actua sobre los bloques 8 a 35 del modelo base. Concretamente, modifica 28 salidas de atencion y, en 22 de esos bloques, tambien la salida del experto compartido y la proyeccion que devuelve la salida de los expertos enrutados al flujo residual. Los seis bloques excluidos de esa segunda modificacion son 11, 16, 21, 26, 31 y 35.

La tecnica de abliteration tiene como objetivo reducir la tasa de rechazos del modelo, pero, tal y como advierte la propia model card, tambien puede debilitar salvaguardas y alterar respuestas normales. No se proporciona informacion sobre el proceso de obtencion de direcciones de rechazo, los datos utilizados ni si hubo entrenamiento adicional. Tampoco se especifican datos de entrenamiento, tokens, composicion del dataset ni fases de RLHF o DPO para el modelo base.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en los metadatos).
- Modelo de tipo MoE con eficiencia de inferencia derivada de los 7B activos frente a los 95B totales (no verificado).
- Etiquetado como `base_model_relation: adapter`: no es un modelo autonomo y requiere cargar un GGUF base de nemochonk.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento o "thinking mode": no disponible.
- Ajuste de comportamiento de rechazo mediante activacion y desactivacion del LoRA en runtime.
- Compatibilidad declarada con llama.cpp y ThunderLLM (builds de llama-server con soporte de LoRA para nemochonk).

## Casos de uso

- Investigacion sobre seguridad y alignment: comparar el comportamiento de un MoE de 95B con y sin el adaptador activado, reiniciando llama-server con o sin `--lora`, para medir cambios en tasas de rechazo y calidad general.
- Experimentos de red-teaming en entornos controlados: el LoRA permite evaluar como se degradan las salvaguardas de un modelo de gran tamano sin necesidad de reentrenar ni redistribuir el modelo base.
- Analisis de interpretabilidad de la abliteration: el mapeo de capas (bloques 8-35, 28 salidas de atencion y 22 modulos de expertos) sirve como hipotesis sobre que capas concentran el comportamiento de rechazo.
- Despliegue de bajo coste de un MoE grande en una sola GPU: combinando el adaptador de 2,32 MB con un GGUF base muy cuantizado (por ejemplo IQ3_XXS) se pueden ejecutar los 7B activos en hardware limitado, sujeto a la licencia del modelo base.
- Pruebas de regresion de pipeline: al ser un LoRA pequeno, se puede versionar y conmutar en CI para comparar respuestas entre variantes sin duplicar artefactos de decenas de GB.
- Fine-tuning composicional: usar este LoRA como capa adicional sobre un GGUF nemochonk existente para combinar ediciones sin reescribir el archivo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: despreciable (2,32 MB en FP16), pero el modelo base debe poder cargarse completo en memoria.
- VRAM estimada del modelo base segun cuantizacion (no verificada, calculada a partir de 95B parametros):
  - FP16: ~190 GB.
  - Q8_0: ~100 GB.
  - Q4_K_M: ~55 GB.
  - IQ3_XXS (referencia citada por el autor): ~35-40 GB.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, multiples GPUs de 80 GB (A100, H100) para cuantizaciones superiores a Q4, y una o dos RTX 4090 (24 GB cada una) solo con cuantizaciones muy agresivas o en configuraciones degradadas.
- Cabe en GPU consumer: probablemente con cuantizaciones IQ3_XXS o inferiores repartidas entre varias GPUs; no disponible confirmacion del autor.
- Opciones de despliegue: llama-server (llama.cpp) con soporte de LoRA para nemochonk, o ThunderLLM, proyecto del propio autor que ofrece builds compatibles.
- MTP draft y projector de vision son opcionales segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-ABLITERATED-LoRA (este) | LoRA sobre MoE | 95B totales / 7B activos (base) | no disponible | mistral-5-ecosystem-open-weight-license | GGUF FP16 | Solo adaptador; requiere base |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Base MoE | 95B / 7B | no disponible | no disponible | no disponible | Modelo base sin edicion |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA | LoRA | 95B / 7B (base) | no disponible | no disponible | no disponible | Origen del LoRA que este GGUF empaqueta |
| biscet/Mistral-5-Nano-95B-A7B-IQ3_XXS | Base cuantizado | 95B / 7B | no disponible | no disponible | GGUF IQ3_XXS | Base compatible sugerida por el autor |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: no funciona sin un GGUF base de nemochonk y un build de llama-server con soporte de LoRA para este tipo de modelo.
- La abliteration reduce rechazos pero, segun la propia model card, puede debilitar salvaguardas y alterar respuestas normales; conviene validar calidad antes de usarlo en produccion.
- Riesgo de alucinacion y sesgos: no evaluados; no hay datos de benchmarks ni de evaluaciones de seguridad en la informacion disponible.
- Licencia: mistral-5-ecosystem-open-weight-license, que es una licencia "other" con terminos propios; es necesario revisar LICENSE.md para confirmar condiciones de uso comercial y redistribucion.
- Idiomas: no disponibles en la model card; no se puede asumir soporte multilingue.
- Contexto: no disponible; no se puede planificar el uso en ventanas largas sin verificarlo en el modelo base.
- Peso del repositorio en Hugging Face: 0,0 GB y 0 descargas, 0 likes en el momento de la captura; proyecto recien creado (2026-12-29) sin validacion de la comunidad.
- El recuento de parametros no esta verificado (la propia plataforma lo advierte); no inferir tamano de pesos ni VRAM a partir de ese dato sin comprobar el archivo base real.
- Si el modelo base ya incorpora la misma edicion, no debe aplicarse el LoRA (la model card indica que se omita en ese caso).
- Etiqueta `inference: false` en los metadatos: no esta pensado para la Inference API de Hugging Face.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-ABLITERATED-LoRA
- Descarga directa del LoRA GGUF: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-ABLITERATED-LoRA/resolve/main/Mistral-5-Nano-95B-A7B-abliterated-LoRA.gguf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Base cuantizada sugerida: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_XXS
- LoRA original de OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA/tree/285521667b3f7a061e42ae0564ebd96aabf29896
- ThunderLLM (runtime de llama-server con LoRA): https://github.com/biscet/ThunderLLM
- Checksums SHA-256: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-ABLITERATED-LoRA/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-ABLITERATED-LoRA/blob/main/LICENSE.md
