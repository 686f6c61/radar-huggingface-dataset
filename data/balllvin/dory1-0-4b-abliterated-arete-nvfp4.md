# balllvin/Dory1.0-4B-abliterated-Arete-NVFP4

## Resumen

Dory1.0-4B-abliterated-Arete-NVFP4 es un modelo de lenguaje de aproximadamente 3.975 millones de parametros (4B) publicado por el usuario balllvin en Hugging Face. Se trata de un fine-tune del modelo balllvin/Dory1.0-4B-abliterated-NVFP4, que a su vez deriva de la familia Dory, y que ha sido ajustado sobre el dataset NousResearch/arete-data-pairs. El modelo esta orientado a generacion de texto conversacional y se distribuye en formato NVFP4, una cuantizacion de 4 bits optimizada para GPUs NVIDIA (tecnologia ModelOpt).

La particularidad principal del modelo es su caracter "abliterated", es decir, se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para reducir los comportamientos de negativa del modelo base ante determinadas peticiones. Esto lo hace relevante para investigadores interesados en estudiar alineamiento, seguridad y comportamiento de modelos sin las capas habituales de rechazo, aunque con las advertencias eticas y de licencia correspondientes.

El modelo es de acceso restringido (gated) en Hugging Face, requiere aceptar condiciones en la plataforma, y su licencia es openmdw-1.1. El idioma declarado es unicamente ingles. Con 51 descargas y 0 likes en el momento de la consulta, se trata de una publicacion de nicho, sin benchmarks publicados conocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Dory, no se detalla variante) |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt), tambien referenciado como 8-bit en tags |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (NVFP4 cuantizado) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un modelo de la familia Dory con aproximadamente 4B parametros. Por los tags y el pipeline (text-generation, transformers), se infiere un transformer decoder-only estandar, aunque no se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones. El modelo ha sido cuantizado a NVFP4 mediante ModelOpt (NVIDIA), lo que reduce el tamano del repo a 3.2 GB.

El entrenamiento parte de balllvin/Dory1.0-4B-abliterated-NVFP4 como modelo base y aplica un fine-tune sobre el dataset NousResearch/arete-data-pairs, un conjunto de pares conversacionales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO en esta etapa. La tecnica de "abliteration" implica la modificacion de direcciones de activacion asociadas a rechazos, un proceso que no se documenta en detalle en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Comportamiento "abliterated": reduccion de rechazos ante peticiones que el modelo base declinaria.
- Fine-tune sobre pares de instruccion-respuesta (arete-data-pairs), lo que sugiere capacidad de seguir instrucciones.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion.
- Compatible con endpoints (tag endpoints_compatible) y con la libreria transformers.

## Casos de uso

- Investigacion en seguridad y alineamiento: el caracter abliterated permite estudiar como se comporta un modelo sin capas de rechazo, comparando respuestas frente al modelo base para analizar sesgos y mecanismos de negativa.
- Evaluacion de tecnicas de ablacion: util para reproducir y medir el impacto de la ablacion de direcciones de rechazo en calidad, coherencia y seguridad de las respuestas.
- Generacion de dialogos sinteticos en ingles: el fine-tune sobre pares conversacionales lo hace adecuado para producir datos de entrenamiento conversacionales en pipelines de aumento de datos.
- Prototipado de chatbots de nicho: con 4B parametros y cuantizacion NVFP4, puede desplegarse en entornos con recursos limitados para pruebas de concepto conversacionales.
- Benchmarking de cuantizacion NVFP4: sirve como caso de estudio para medir la degradacion de calidad al pasar de pesos completos a 4 bits con ModelOpt en GPUs NVIDIA.
- Experimentacion con fine-tunes sobre datasets pequenos: al ser un modelo de 4B, es viable reentrenar o ajustar en una sola GPU de gama alta para tareas especificas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 3.2 GB en NVFP4, por lo que la inferencia requiere aproximadamente 4-5 GB de VRAM para los pesos, mas overhead de contexto y activaciones (estimacion orientativa, no confirmada).
- GPU recomendadas: al ser NVFP4 (ModelOpt), el formato esta optimizado para GPUs NVIDIA con soporte de FP4, como las de arquitectura Blackwell (B200, RTX 50xx). En arquitecturas anteriores puede requerir conversion o no ser compatible directamente.
- Cabe en GPU consumer: previsiblemente si en GPUs NVIDIA recientes con al menos 8 GB de VRAM, aunque la compatibilidad exacta con NVFP4 en consumer no esta confirmada.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dory1.0-4B-abliterated-Arete-NVFP4 | ~4B | no disponible | openmdw-1.1 | Gated en HF | NVFP4, abliterated, solo ingles |
| balllvin/Dory1.0-4B-abliterated-NVFP4 (base) | ~4B | no disponible | no disponible | HF | Modelo base del fine-tune |
| Alternativas de ~4B abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Modelo "abliterated": la reduccion de rechazos implica un mayor riesgo de generar contenido danino, sesgado o inapropiado; no debe usarse en produccion sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo de 4B, la precision factual es limitada y puede inventar datos.
- Idioma: solo declarado para ingles; el rendimiento en castellano no esta garantizado.
- Licencia openmdw-1.1: es necesario revisar los terminos exactos para uso comercial; el acceso es gated y requiere aceptar condiciones.
- Cuantizacion NVFP4: la compatibilidad con hardware no Blackwell es incierta y puede degradar la calidad respecto a pesos completos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Dataset de fine-tune pequeno y de nicho (arete-data-pairs): posible sobreajuste y cobertura limitada de dominios.
- Fecha de creacion futura en metadatos (2026): conviene verificar la procedencia y autenticidad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-Arete-NVFP4
- Modelo base: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-NVFP4
- Dataset de fine-tune: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
