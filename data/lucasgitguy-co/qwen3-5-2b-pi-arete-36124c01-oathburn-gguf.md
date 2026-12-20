# Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn-GGUF

## Resumen

Qwen3.5-2B-Pi-Arete-36124c01-oathburn-GGUF es una distribucion en formato GGUF de un fine-tune de 2B parametros derivado de la familia Qwen3.5, publicado por el usuario Lucasgitguy-co. El modelo parte de un fine-tune propietario del mismo autor (Qwen3.5-2B-Pi-Arete-36124c01) al que se le han eliminado los mecanismos de rechazo mediante la herramienta Oathburn, un proceso de "abliteration" que suprime las respuestas de negativa del modelo. Esta version GGUF empaqueta los pesos en dos cuantizaciones (Q4_K_M y Q8_0) para su uso directo con llama.cpp y Ollama.

El modelo tiene 1.881.825.088 parametros (aproximadamente 1,88B) y esta orientado a generacion de texto conversacional en ingles. Su relevancia practica radica en que permite ejecutar un modelo de la familia Qwen3.5 en hardware de consumo con cuantizacion de 4 bits (1,27 GB), y en que ofrece una variante sin filtros de rechazo para casos de uso donde las negativas del modelo base resultan un obstaculo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); no se detalla la variante concreta |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido desde bf16 con convert_hf_to_gguf.py, commit ad9d9e8) |

## Arquitectura y entrenamiento

El modelo es un fine-tune (relacion `finetune`) del checkpoint Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01, que a su vez se basa en la arquitectura Qwen3.5 de 2B parametros. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el fine-tune. La unica innovacion tecnica documentada es el proceso de "abliteration" aplicado con la herramienta Oathburn (Oathbreaker-AI), que elimina las respuestas de rechazo del modelo base; los tags del repositorio incluyen `abliterated`, `uncensored` y `decensored`.

La conversion a GGUF se realizo con `convert_hf_to_gguf.py` (commit `ad9d9e8`) y la cuantizacion con `llama-quantize` (Homebrew llama.cpp 1.2.0), sin matriz de importancia (importance matrix). El autor indica que solo probo el archivo Q4_K_M en `llama-cli` con dos prompts (una pregunta simple y una sobre lock picking), y que las cifras de rechazo y GSM8K corresponden al modelo bf16 original, no a los GGUF. La plantilla de chat activa el modo de razonamiento por defecto en llama.cpp; con `--reasoning off` se obtienen respuestas directas, que es como se midieron los numeros de la model card principal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo "thinking" activable o desactivable mediante la bandera `--reasoning off` en llama.cpp.
- Respuestas sin mecanismos de rechazo (abliterated), lo que permite abordar solicitudes que el modelo base declinaria.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.
- No se documenta soporte de multi-step reasoning ni de contexto largo.

## Casos de uso

- Ejecucion local en portatil o equipo de sobremesa: con 1,27 GB en Q4_K_M, el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM, o incluso en CPU, lo que permite prototipar un asistente conversacional sin conexion a internet.
- Experimentacion con modelos sin filtros de rechazo: util para investigadores que estudian el comportamiento de modelos abliterated, la calibracion de negativas o la robustez frente a prompts adversarios.
- Generacion de texto creativo sin restricciones editoriales: el modelo puede producir narrativa o dialogos sobre temas que el modelo base rechazaria, dentro de un entorno controlado y con supervision humana.
- Integracion en pipelines de llama.cpp u Ollama: la disponibilidad de GGUF y las instrucciones de ejecucion (`llama-cli -hf ...` y `ollama run hf.co/...`) permiten desplegarlo en flujos existentes de inferencia local con una sola linea de comando.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q4_K_M y Q8_0 del mismo modelo, sirve para medir el impacto de la cuantizacion en calidad y velocidad en tareas de generacion de texto.
- Base para fine-tunes adicionales: al ser un modelo de 1,88B con licencia Apache 2.0, puede servir como punto de partida para ajustes especificos en tareas de dominio en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de rechazo y GSM8K medidas sobre el modelo bf16 original, pero no las incluye en el repositorio GGUF ni en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB con Q4_K_M (archivo de 1,27 GB) y 2,1-2,3 GB con Q8_0 (archivo de 2,01 GB), mas el overhead de contexto KV.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien cabe en A100, H100 o L4, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn-GGUF:Q4_K_M --reasoning off`), Ollama (`ollama run hf.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn-GGUF:Q4_K_M`). No se documenta compatibilidad con vLLM o TGI para este repositorio GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Pi-Arete-36124c01-oathburn-GGUF | ~1,88B | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo ingles |
| Qwen3.5-2B-Pi-Arete-36124c01 (modelo base del fine-tune) | ~1,88B | no disponible | no disponible | no disponible | Sin abliteration; no se detallan datos |
| Qwen3.5-2B-Pi-Arete-36124c01-oathburn (bf16) | ~1,88B | no disponible | no disponible | bf16 | Version sin cuantizar del mismo modelo |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: la supresion de rechazos puede degradar la calidad general, aumentar el riesgo de alucinacion y producir contenido inapropiado; no se han publicado evaluaciones que cuantifiquen este efecto en esta version GGUF.
- Solo ingles: no se documenta soporte de otros idiomas, por lo que su uso en castellano no esta garantizado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificacion previa.
- Cuantizacion sin importance matrix: el autor indica que la cuantizacion se hizo sin matriz de importancia, lo que puede implicar mayor perdida de calidad en Q4_K_M frente a cuantizaciones calibradas.
- Pruebas limitadas: el autor solo probo el archivo Q4_K_M con dos prompts; no hay validacion exhaustiva de los GGUF.
- Licencia Apache 2.0 declarada, pero el modelo base del fine-tune no tiene licencia documentada en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.
- El modo de razonamiento esta activado por defecto en llama.cpp; sin `--reasoning off` las respuestas pueden incluir trazas de razonamiento no deseadas en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn-GGUF
- Modelo bf16 (oathburn): https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn
- Modelo base del fine-tune: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
