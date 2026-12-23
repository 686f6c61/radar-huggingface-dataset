# balllvin/LFM3-1.7B-Abliterated-NVFP4

## Resumen

LFM3-1.7B-Abliterated-NVFP4 es una version cuantizada a 4 bits en formato NVFP4 del modelo orcarouter/LFM3-1.7B-abliterated, publicado por el usuario balllvin en Hugging Face. Se trata de un modelo de generacion de texto de 1,7 mil millones de parametros basado en la familia LFM3, que a su vez deriva de un modelo base al que se le ha aplicado la tecnica de "abliteration" para eliminar los mecanismos de rechazo aprendidos durante el ajuste fino, con el objetivo de obtener respuestas sin filtros de contenido.

La relevancia de esta ficha reside en dos aspectos: por un lado, la cuantizacion NVFP4 (formato de 4 bits de NVIDIA orientado a GPU con tensor cores de cuarta generacion) reduce el peso del modelo a aproximadamente 1,8 GB en el repositorio, lo que facilita su despliegue en hardware modesto; por otro, el acceso al repositorio esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. El modelo esta etiquetado unicamente para ingles y su licencia es LFM 1.0, con la etiqueta adicional "license:other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3); detalles de capas y atencion no disponibles |
| Parametros totales | 1,7 B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), con etiquetas adicionales de 8 bits y modelopt |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiqueta "license:other") |
| Formato de pesos | safetensors (repo de 1,8 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es una cuantizacion NVFP4 de orcarouter/LFM3-1.7B-abliterated, que a su vez es una version "abliterated" de un modelo de la familia LFM3 de 1,7 B de parametros. La etiqueta "abliterated" hace referencia a una tecnica de edicion de pesos que busca suprimir la direccion de rechazo en el espacio de activaciones, de modo que el modelo responda a peticiones que el modelo original rechazaria. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion se ha realizado con modelopt (la herramienta de NVIDIA para cuantizacion de modelos) y produce pesos en formato NVFP4, un formato de 4 bits con escala de bloque pensado para aprovechar los tensor cores FP4 de las GPU NVIDIA Blackwell. El repositorio incluye codigo personalizado (tag "custom_code") y es compatible con endpoints de inferencia (tag "endpoints_compatible"). No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Razonamiento y generacion de codigo: no hay informacion especifica que lo confirme o lo descarte; al ser un modelo de la familia LFM3 de 1,7 B, se espera capacidad basica, pero no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo "thinking" o razonamiento extendido: no disponible.
- Vision o audio: no disponible.
- Comportamiento "abliterated": el modelo ha sido modificado para reducir los rechazos, lo que afecta a su comportamiento en conversaciones sensibles.

## Casos de uso

- Prototipado de chatbots conversacionales en ingles: el modelo puede generar respuestas multi-turno en ingles con un peso de aproximadamente 1,8 GB, lo que permite ejecutarlo en estaciones de trabajo con GPU de gama media para pruebas de concepto.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, resulta util como caso de estudio para comparar el comportamiento de un modelo con y sin mecanismos de rechazo, siempre que se respete la licencia y las condiciones de acceso.
- Evaluacion de cuantizacion NVFP4: sirve para medir la perdida de calidad de una cuantizacion de 4 bits frente al modelo base en tareas de generacion de texto, comparando perplejidad y respuestas cualitativas.
- Despliegue en entornos con VRAM limitada: al ocupar 1,8 GB en disco, puede cargarse en GPU consumer con 4-8 GB de VRAM para inferencia local en ingles.
- Generacion de texto creativo sin filtros: para usuarios que necesitan respuestas sin rechazos en dominios creativos o de ficcion, con las advertencias legales y eticas correspondientes.
- Integracion en pipelines de inferencia compatibles con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse a traves de infraestructura de inferencia gestionada, aunque el acceso esta restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB para los pesos en NVFP4, mas overhead de activaciones y KV cache; se estima un rango de 2 a 4 GB segun la longitud de contexto (no disponible).
- GPU recomendadas: GPU NVIDIA con soporte de FP4 (Blackwell, como B100/B200/RTX 50) para aprovechar el formato NVFP4; en GPU sin soporte nativo de FP4 la cuantizacion puede requerir de-cuantizacion a FP16/BF16, aumentando el uso de VRAM.
- Cabe en GPU consumer: si, en principio en tarjetas con 4 GB o mas de VRAM, siempre que el runtime soporte NVFP4 o realice de-cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), con posible soporte de vLLM/TGI si el formato NVFP4 esta integrado; llama.cpp y Ollama no soportan NVFP4 de forma nativa segun la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Abliterated-NVFP4 (este) | 1,7 B | no disponible | lfm1.0 | Gated en Hugging Face |
| orcarouter/LFM3-1.7B-abliterated (base) | 1,7 B | no disponible | no disponible | Hugging Face |
| Modelos LFM3 originales de 1,7 B | 1,7 B | no disponible | lfm1.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo abliterated, es probable que aumente la probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: inherente a modelos de 1,7 B; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: solo ingles segun la etiqueta; longitud de contexto no disponible.
- Restricciones de licencia: licencia LFM 1.0 con etiqueta "license:other"; es necesario revisar los terminos completos antes de uso comercial. El acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: la cuantizacion NVFP4 puede degradar la calidad respecto al modelo en precision completa; el soporte de NVFP4 en runtimes de inferencia es limitado fuera de hardware NVIDIA Blackwell; el modelo base es una modificacion abliterated, lo que puede entrar en conflicto con politicas de contenido en entornos productivos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-NVFP4
- Modelo base: https://huggingface.co/orcarouter/LFM3-1.7B-abliterated
