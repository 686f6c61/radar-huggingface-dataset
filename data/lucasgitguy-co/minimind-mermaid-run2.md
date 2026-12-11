# Lucasgitguy-co/minimind-mermaid-run2

## Resumen

MiniMind-3 Mermaid — Run 2 Epoch Checkpoints es un ajuste fino (finetune) del modelo base jingyaogong/minimind-3, publicado por el usuario Lucasgitguy-co. El repositorio no contiene un unico modelo, sino una coleccion de tres checkpoints independientes (ep1, ep2 y ep3), cada uno con sus pesos en safetensors, configuracion y tokenizador. El modelo esta especializado en la generacion de diagramas Mermaid, una sintaxis textual para describir graficos que se renderizan en Markdown y en herramientas de documentacion.

Segun la configuracion inspeccionada del checkpoint ep3, la arquitectura declarada es Qwen3ForCausalLM con 8 capas ocultas, tamano oculto de 768 y un vocabulario de 6.400 tokens, con pesos en float16. Cada fichero de pesos ocupa 0,256 GB, lo que situa al modelo en la categoria de modelos muy pequenos, aptos para ejecucion en CPU y en GPU de consumo. El autor no documenta el numero total de parametros ni la longitud de contexto en los artefactos inspeccionados.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso concreto (generacion de diagramas Mermaid) sobre un modelo diminuto; por otro, es un ejemplo de publicacion de checkpoints intermedios de entrenamiento con licencia Apache 2.0. La model card advierte explicitamente de que no se documentan los datos de entrenamiento, el procedimiento ni los resultados de benchmarks, por lo que la evaluacion de calidad queda en manos del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 en los pesos originales; version GGUF publicada en repositorio aparte (cuantizaciones concretas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo se exporta como Qwen3ForCausalLM, es decir, un transformer decoder-only con atencion causal. La configuracion del checkpoint ep3 declara 8 capas ocultas, un tamano oculto de 768 y un vocabulario de 6.400 tokens, con pesos en float16 y un tamano de fichero de 0,256 GB por checkpoint. Se trata, por tanto, de un modelo de escala muy reducida, coherente con el proyecto MiniMind del que deriva. No se incluye proyector de vision: es un modelo exclusivamente de texto.

El repositorio contiene tres checkpoints (ep1, ep2 y ep3) correspondientes a distintas epocas de un mismo entrenamiento de ajuste fino sobre el modelo base jingyaogong/minimind-3. La model card indica que el entrenamiento se realizo con herramientas propias del autor (lvw-calibrate) y que existe documentacion sobre calibracion y reentrenamiento en las carpetas `calibration/` y `training/`, pero no se detalla el volumen de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion arquitectonica adicional mas alla de la propia arquitectura Qwen3.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Generacion de diagramas en sintaxis Mermaid, que es la especialidad declarada del ajuste fino.
- Checkpoints intermedios seleccionables (ep1, ep2, ep3) para comparar el efecto de las epocas de entrenamiento.
- Compatibilidad con la libreria transformers y con el pipeline de text-generation.
- Disponibilidad de pesos en GGUF para su uso con llama.cpp.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades de vision o audio: no incluidas.

## Casos de uso

- Generacion de diagramas Mermaid en documentacion tecnica: el modelo puede producir bloques de codigo Mermaid a partir de una descripcion textual, que luego se renderizan en GitHub, GitLab o generadores de sitios estaticos. Su tamano reducido permite integrarlo en un paso de preprocesado de documentacion sin coste elevado.
- Autocompletado de diagramas en editores Markdown: al ser un modelo de 0,256 GB por checkpoint, puede ejecutarse en local con llama.cpp o transformers y ofrecer sugerencias de sintaxis Mermaid mientras el usuario escribe.
- Prototipado rapido de graficos de flujo y diagramas de secuencia: util para generar borradores de diagramas de arquitectura o de secuencia que el ingeniero revisa y corrige manualmente.
- Educacion y ensenanza de sintaxis Mermaid: el modelo puede servir como ejemplo practico de ajuste fino de un modelo pequeno sobre un lenguaje formal, y como base para talleres de fine-tuning.
- Generacion de diagramas en pipelines de CI/CD para documentacion viva: un script puede invocar el modelo para regenerar diagramas a partir de descripciones versionadas en el repositorio, manteniendo la documentacion sincronizada con el codigo.
- Investigacion sobre checkpoints intermedios: los tres checkpoints permiten estudiar como evoluciona la calidad de generacion de Mermaid a lo largo de las epocas, sin necesidad de reentrenar.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPU de consumo, es adecuado para demos, prototipos y entornos sin aceleradores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de evaluacion no estan documentados en los artefactos inspeccionados y que los ejemplos de carga no constituyen una afirmacion de calidad medida.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 para cada checkpoint (0,256 GB de pesos mas overhead de activaciones y cache KV); en la practica, menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 en adelante, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers (carga por subcarpeta), llama.cpp mediante el repositorio GGUF, y potencialmente Ollama si se convierte el GGUF a su formato.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 8 capas y 768 de dimension oculta, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimind-mermaid-run2 (este modelo) | no disponible (8 capas, hidden 768) | no disponible | Generacion de Mermaid | Apache 2.0 | Hugging Face, GGUF |
| jingyaogong/minimind-3 (modelo base) | no disponible | no disponible | Generacion de texto general | no disponible en esta ficha | Hugging Face |
| Modelos especializados en Mermaid de mayor tamano | no disponible | no disponible | Generacion de Mermaid | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta los datos de entrenamiento, el procedimiento exacto ni los resultados de evaluacion; la calidad del modelo no esta verificada.
- El modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser un modelo muy pequeno (8 capas, hidden 768), es probable que tenga una capacidad limitada de razonamiento y de coherencia en secuencias largas, aunque no hay mediciones que lo confirmen.
- Riesgo de alucinacion en la sintaxis Mermaid: puede generar diagramas sintacticamente invalidos o semanticamente incorrectos; se recomienda validacion automatica antes de publicar.
- No se especifica la longitud de contexto soportada; secuencias largas pueden degradar la calidad o fallar.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar la atribucion al proyecto upstream y los avisos de terceros al redistribuir.
- Los checkpoints ep1, ep2 y ep3 no estan etiquetados como "mejor checkpoint"; la eleccion entre ellos debe basarse en evaluacion propia.
- El repositorio tiene muy pocas descargas (8) y ningun "like", lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minimind-mermaid-run2
- Version GGUF: https://huggingface.co/Lucasgitguy-co/minimind-mermaid-run2-GGUF
- Coleccion de modelos Mermaid: https://huggingface.co/collections/Lucasgitguy-co/mermaid-models-6aec32e19fcffdc51361686e
- Modelo base: https://huggingface.co/jingyaogong/minimind-3
- Dataset de texto e imagenes de diagramas: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-diagram-text-images
- Dataset de texto original en ingles y neerlandes: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-text-en-nl
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Informe tecnico (paper): docs/paper.md en el repositorio del modelo
- PDF del informe: docs/paper.pdf en el repositorio del modelo
- Instrucciones de uso: docs/USAGE.md en el repositorio del modelo
