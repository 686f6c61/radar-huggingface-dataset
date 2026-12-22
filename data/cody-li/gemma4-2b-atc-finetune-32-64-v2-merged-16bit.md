# cody-li/gemma4-2b-atc-finetune-32-64-v2-merged-16bit

## Resumen

`cody-li/gemma4-2b-atc-finetune-32-64-v2-merged-16bit` es un ajuste fino (finetune) del modelo base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una variante cuantizada en 4 bits de la familia Gemma 4 en su version E2B (instruida). El modelo ha sido entrenado con la libreria Unsloth y TRL de Hugging Face, y posteriormente fusionado (merged) y exportado en precision de 16 bits, lo que da lugar a un repositorio de 10,3 GB con pesos en formato safetensors.

El modelo esta orientado a la pipeline `image-text-to-text`, por lo que conserva la capacidad multimodal del Gemma 4 base (entrada de imagen y texto, salida de texto). El autor del finetune aparece como `cody-li` en Hugging Face y como `xl-24` en la model card. La licencia declarada es Apache 2.0 y el unico idioma soportado explicitamente es el ingles (`en`).

La relevancia de esta ficha es limitada: el modelo tiene 4 descargas y 0 likes en el momento de la consulta, no publica datos de entrenamiento ni benchmarks, y la model card es esencialmente la plantilla automatica de Unsloth. Se trata, por tanto, de un experimento de finetune personal sobre Gemma 4 E2B, no de un modelo con validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4; el modelo base es `gemma-4-E2B-it`) |
| Parametros totales | no disponible (la denominacion E2B sugiere ~2B, sin confirmar en la info) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16 bits (merged 16bit); el modelo base se entreno sobre una variante bnb 4bit |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura en la informacion disponible. El modelo pertenece a la familia Gemma 4 y la pipeline declarada es `image-text-to-text`, lo que implica un modelo multimodal con codificador de imagen y decodificador de texto. El modelo base es `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una version instruida cuantizada en 4 bits con BitsAndBytes y preparada para entrenamiento con Unsloth.

El proceso de entrenamiento consistio en un finetune con Unsloth y TRL sobre el modelo base cuantizado, seguido de una fusion (merge) de los adaptadores y exportacion a 16 bits. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento adicional. La model card no documenta hiperparametros, duracion del entrenamiento ni datos de evaluacion.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base instruido (`gemma-4-E2B-it`).
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`), segun la metadata del repositorio.
- Compatibilidad con `text-generation-inference` y `transformers`.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Capacidad de tool calling / function calling: no disponible en la informacion.
- Razonamiento multi-paso y agentes: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la metadata (`language: en`).
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede usarse con `transformers` o TGI para levantar un endpoint de chat sobre el modelo base Gemma 4 E2B, aprovechando su formato conversacional y su licencia Apache 2.0.
- Experimentacion con entrada de imagen y texto: al mantener la pipeline `image-text-to-text`, sirve para probar tareas de descripcion de imagenes o preguntas sobre imagenes en un entorno de investigacion.
- Finetune iterativo sobre el propio modelo: al estar fusionado en 16 bits, puede reutilizarse como punto de partida para nuevos ajustes con Unsloth o PEFT sin depender del modelo base cuantizado.
- Evaluacion comparativa de finetunes: util como caso de estudio de como un finetune sobre una variante bnb 4bit se comporta tras el merge a 16 bits, en terminos de calidad y tamano de pesos.
- Integracion en pipelines de generacion de texto con TGI: la etiqueta `endpoints_compatible` y el formato safetensors permiten desplegarlo en infraestructura de Hugging Face Inference Endpoints.
- Base para tareas de dominio especifico en ingles: el nombre del repositorio (`atc-finetune-32-64-v2`) sugiere un ajuste orientado a un dominio concreto (posiblemente control de trafico aereo, ATC), aunque no hay documentacion que lo confirme; puede servir como plantilla para finetunes de dominio similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~2B parametros en 16 bits requiere aproximadamente 4-5 GB de VRAM para los pesos, mas memoria para el contexto y el codificador de imagen.
- GPU recomendadas: no disponible en la informacion. Para un modelo de este tamano, GPU consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 serian suficientes en 16 bits; no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (10,3 GB) y la denominacion E2B, pero no hay confirmacion en la model card.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y Hugging Face Inference Endpoints, segun las etiquetas del repositorio. No se menciona soporte de GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cody-li/gemma4-2b-atc-finetune-32-64-v2-merged-16bit` | no disponible (~2B por denominacion E2B) | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face, 4 descargas |
| `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit` (modelo base) | no disponible (~2B) | no disponible | Si | Apache 2.0 (segun metadata del finetune) | Hugging Face |
| Gemma 4 E2B-it (modelo original) | no disponible (~2B) | no disponible | Si | Apache 2.0 (no confirmado en la info) | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento, contexto o parametros exactos con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion; al ser un finetune sobre Gemma 4, hereda los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no evaluado en la informacion disponible; no hay benchmarks ni evaluaciones de calidad.
- Limitaciones de contexto o idioma: el unico idioma declarado es el ingles (`en`); la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base `gemma-4-E2B-it` y la variante Unsloth mantengan la misma licencia, ya que la model card no lo detalla.
- Caveats para produccion: el modelo tiene 4 descargas y 0 likes, no publica datos de entrenamiento, hiperparametros ni evaluaciones, y la model card es la plantilla automatica de Unsloth. No se recomienda su uso en produccion sin una evaluacion propia.
- El nombre del repositorio sugiere un finetune de dominio (`atc-finetune-32-64-v2`) sin documentacion que lo respalde; el comportamiento fuera de ese dominio es desconocido.
- Al haberse entrenado sobre una variante cuantizada en 4 bits y fusionado a 16 bits, puede haber perdida de calidad respecto al modelo base original; no hay datos que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-2b-atc-finetune-32-64-v2-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
