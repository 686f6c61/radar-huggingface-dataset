# mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF

## Resumen

El modelo EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated es un modelo de lenguaje multimodal derivado de la familia Qwen3.5, publicado por el usuario EEU en Hugging Face. Se trata de un merge de modelos que combina caracteristicas de Qwen3.5 con tecnicas de "abliteration" (eliminacion de mecanismos de rechazo) y fusion biproyectada con preservacion de normas. La version aqui documentada es la cuantizacion GGUF realizada por mradermacher, que facilita su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo esta disenado para tareas de generacion de texto, razonamiento y vision, con soporte declarado para ingles y chino. Su nombre sugiere una ventana de contexto amplia (la designacion "4B" en la familia Qwen3.5 suele asociarse a contextos de 128K o superiores), aunque la model card no confirma este dato de forma explicita. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que se trata de una cuantizacion GGUF de un modelo derivado, con un numero de parametros real declarado de 333.514.240 (aproximadamente 333 millones), lo que resulta llamativamente bajo para la denominacion "4B" del nombre. Esta discrepancia debe tenerse en cuenta al evaluar el modelo, ya que el identificador comercial no coincide con el recuento de parametros de los safetensors originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Qwen3.5), con merge biproyectado y preservacion de normas |
| Parametros totales | 333.514.240 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal derivado de Qwen3.5, segun indican las etiquetas del repositorio (qwen3_5, multimodal, vision). El modelo es el resultado de un merge de pesos que incorpora tecnicas de abliteration (eliminacion de direcciones de activacion asociadas a rechazos) y fusion biproyectada con preservacion de normas (norm-preserving biprojected merge). Estas tecnicas buscan combinar las capacidades de dos o mas modelos sin degradar las normas de las capas, un enfoque habitual en merges comunitarios para preservar coherencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del repositorio GGUF es una plantilla generica de cuantizacion de mradermacher y no aporta detalles sobre el proceso de entrenamiento original. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento: el modelo declara la etiqueta "reasoning", lo que sugiere soporte para cadenas de razonamiento, aunque no se detalla el mecanismo (posible uso de etiquetas think).
- Vision multimodal: incluye archivos mmproj (Q8_0 y f16) que permiten el procesamiento de imagenes junto con texto.
- Soporte multilingue limitado a ingles y chino segun la model card.
- Capacidad de merge/abliterated: el modelo ha sido modificado para reducir rechazos, lo que puede afectar a su comportamiento en dominios sensibles.
- No se confirma soporte de tool calling, function calling ni razonamiento multi-paso agentico en la informacion disponible.
- No se confirma soporte de audio.

## Casos de uso

- Procesamiento de imagenes con descripcion textual: el modelo puede recibir una imagen y generar una descripcion o responder preguntas sobre ella, gracias a los archivos mmproj incluidos en la cuantizacion GGUF. Adecuado para prototipos de accesibilidad o catalogacion de imagenes.
- Generacion de texto en ingles y chino: util para aplicaciones de traduccion o redaccion bilingue en entornos donde solo se requieren estos dos idiomas.
- Despliegue en hardware de consumo: al estar cuantizado en GGUF (desde Q2_K hasta f16), puede ejecutarse en equipos con GPU modestas o incluso en CPU mediante llama.cpp, lo que facilita pruebas locales y experimentacion.
- Razonamiento basico en entornos educativos: la etiqueta "reasoning" sugiere uso en tareas de resolucion de problemas sencillos, aunque sin benchmarks publicados no se puede garantizar su calidad.
- Investigacion sobre abliteration y merges: el modelo es interesante para estudiar el efecto de tecnicas de eliminacion de rechazos y fusion de pesos en modelos pequenos.
- Prototipado rapido con Ollama o llama.cpp: al ser GGUF, se integra facilmente en pipelines de experimentacion sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de aproximadamente 333 millones de parametros, las cuantizaciones Q4_K_M ocuparian en torno a 0,3-0,4 GB, y la version f16 alrededor de 0,7 GB, segun el tamano del repo (1,0 GB incluyendo mmproj).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, etc.) e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La libreria declarada es transformers, pero para GGUF se recomienda llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated (este) | 333.514.240 | no disponible | Apache 2.0 | GGUF / safetensors | Merge abliterated con vision |
| Qwen2.5-0.5B | ~494M | 32K | Apache 2.0 | safetensors / GGUF | Modelo base oficial de Alibaba, sin abliteration |
| Qwen2.5-1.5B | ~1.5B | 32K | Apache 2.0 | safetensors / GGUF | Mayor capacidad, sin vision declarada en todas las variantes |
| SmolVLM-256M | ~256M | 2K | Apache 2.0 | safetensors | Multimodal pequeno oficial de Hugging Face |

La comparativa es orientativa: el modelo aqui documentado tiene un recuento de parametros inferior al que sugiere su nombre comercial, y carece de benchmarks publicados que permitan una comparacion rigurosa de rendimiento.

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: el nombre indica "4B" pero los safetensors declaran 333.514.240 parametros, lo que puede deberse a un merge parcial o a un error de nomenclatura. Verificar antes de usar en produccion.
- Sesgos conocidos: al ser un merge abliterated, se han eliminado mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado o danino.
- Riesgo de alucinacion: no hay benchmarks ni evaluaciones publicadas que permitan estimar la tasa de alucinacion.
- Limitaciones de idioma: solo se declaran ingles y chino; no hay soporte confirmado para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento originales pueden tener condiciones adicionales no documentadas aqui.
- Caveat para produccion: la ausencia de benchmarks, de documentacion sobre el entrenamiento y la discrepancia de parametros hacen desaconsejable su uso en entornos de produccion sin una evaluacion previa exhaustiva.
- La model card del repositorio GGUF es una plantilla generica que no aporta informacion tecnica sobre el modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF
- Modelo base: https://huggingface.co/EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
