# mradermacher/PhoneAgent-1.7B-GGUF

## Resumen

PhoneAgent-1.7B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo PhoneAgent-1.7B, desarrollado originalmente por el usuario alexc09 y convertido a GGUF por mradermacher. El nombre sugiere un modelo orientado a tareas de agente telefonico o control de dispositivos moviles, aunque la model card del repositorio no incluye informacion sustantiva sobre el proposito, el entrenamiento o las capacidades del modelo original.

El repositorio es unicamente un artefacto de conversion: no aporta documentacion adicional, licencia declarada ni idiomas soportados. La unica informacion tecnica disponible proviene de los metadatos de la herramienta de cuantizacion, que indica una conversion desde pesos en formato Hugging Face (convert_type: hf) y una lista de cuantizaciones generadas.

Con 1.700 millones de parametros, el modelo se situa en el rango de modelos pequenos aptos para inferencia en hardware de consumo. Sin embargo, al no publicarse resultados de benchmarks, licencia ni detalles de arquitectura, cualquier evaluacion rigurosa requiere consultar el repositorio original del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1,7 mil millones (segun el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (original presumiblemente safetensors en el repo de alexc09) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo original (transformer, MoE, SSM u otra), el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card del repositorio GGUF no incluye ningun detalle al respecto.

La unica informacion tecnica procede de los metadatos de la herramienta de cuantizacion de mradermacher: se trata de una conversion desde el formato Hugging Face (convert_type: hf) con cuantizacion de tensores de salida (output_tensor_quantised: 1) y version de cuantizacion 2. No se indica si se preservo el modulo multimodal (skip_mmproj no especificado), lo que impide confirmar si el modelo original tiene capacidades de vision.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- El nombre "PhoneAgent" sugiere orientacion a tareas de agente para telefonia o dispositivos moviles, pero no hay confirmacion tecnica.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de agentes telefonicos: si el modelo cumple lo que su nombre indica, podria emplearse para gestionar interacciones automatizadas por voz o texto en centralitas, aunque no hay documentacion que lo respalde.
- Experimentacion en hardware de consumo: con 1,7B parametros y cuantizaciones Q4_K_M o Q5_K_M, es viable ejecutarlo en GPUs de gama media para pruebas exploratorias.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes GGUF, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Integracion en pipelines locales con llama.cpp u Ollama: el formato GGUF facilita el despliegue en entornos sin GPU dedicada.
- Fine-tuning posterior sobre tareas de agente: al ser un modelo pequeno, es candidato a ajuste fino con LoRA en una sola GPU.
- Investigacion sobre modelos compactos para control de dispositivos: util como linea base en estudios de agentes ligeros, siempre que se valide su comportamiento real.

En todos los casos, la ausencia de benchmarks y de licencia obliga a validar el modelo antes de cualquier uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en Q4_K_M, 1,4 GB en Q8_0 y 3,4 GB en F16 (calculado a partir del numero de parametros; no confirmado por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o A100 para las variantes de mayor precision.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas para cuantizaciones Q4 y Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| PhoneAgent-1.7B-GGUF | 1,7B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k | Apache 2.0 | safetensors, GGUF | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8k | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128k | Llama 3.2 Community | safetensors, GGUF | Hugging Face |

La comparativa se ofrece a titulo orientativo por tamano; no hay datos de rendimiento del modelo PhoneAgent que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no se documentan sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; contactar con el autor original antes de cualquier despliegue productivo.
- Riesgo de alucinacion: desconocido, pero inherente a modelos de este tamano sin documentacion de alineacion.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento aceptable en castellano.
- Contexto maximo desconocido: limita el diseno de aplicaciones multi-turno o con documentos largos.
- El repositorio es una conversion de terceros; la responsabilidad sobre el modelo base recae en alexc09, no en mradermacher.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en un modelo de solo 1,7B parametros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PhoneAgent-1.7B-GGUF
- Modelo original: https://huggingface.co/alexc09/PhoneAgent-1.7B
