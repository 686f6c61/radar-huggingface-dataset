# mradermacher/ANTRU-3B-GGUF

## Resumen

ANTRU-3B-GGUF es la coleccion de cuantizaciones GGUF del modelo ANTRU-3B, publicada por el usuario mradermacher (nethype GmbH) el 28 de octubre de 2026. No se trata de un modelo entrenado desde cero por el cuantizador, sino de una conversion de los pesos originales de ANTRUhub/ANTRU-3B a formatos ejecutables con llama.cpp y derivados, con 12 variantes de cuantizacion desde Q2_K (1,4 GB) hasta f16 (6,3 GB).

El modelo base ANTRU-3B es un modelo de 3.000 millones de parametros derivado de Qwen2.5-Coder, ajustado mediante LoRA y SFT con orientacion a generacion de codigo y uso en local. Las etiquetas de la model card indican entrenamiento en hardware de consumo, lo que lo situa en la categoria de modelos pequenos para despliegue on-device o en equipos sin GPU dedicada de gama alta.

Es relevante ahora porque ofrece una alternativa de ~3B parametros con licencia Qwen Research (uso no comercial sin permiso adicional) y pesos en GGUF listos para ejecutar en CPU o GPUs de consumo, con un peso minimo de 1,4 GB en Q2_K que permite correrlo en portatiles modestos. El repo ocupa 27,9 GB en total por acumular las 12 variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder, ajuste LoRA/SFT), segun etiquetas de la model card |
| Parametros totales | 3B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (licencia "other" en Hugging Face) |
| Formato de pesos | GGUF (el modelo base ANTRUhub/ANTRU-3B esta en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica que ANTRU-3B parte de Qwen2.5-Coder y se ajusta con LoRA y SFT (supervised fine-tuning) orientado a tareas de codigo. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Las etiquetas incluyen "trained-on-consumer-hardware", lo que sugiere que el ajuste se realizo en equipos de consumo, aunque no se especifican las caracteristicas del hardware.

La cuantizacion GGUF la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen tanto cuantizaciones estaticas (esta ficha) como cuantizaciones con pesos ponderados/imatrix en el repositorio hermano mradermacher/ANTRU-3B-i1-GGUF. Los tamanos por fichero van de 1,4 GB (Q2_K) a 6,3 GB (f16), coherentes con un modelo de ~3B parametros.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Generacion y asistencia de codigo, heredada del ajuste sobre Qwen2.5-Coder y de las etiquetas "coding", "lora" y "sft".
- Razonamiento y matematicas: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitado a ingles segun el campo language.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Autocompletado de codigo en editores locales: con pesos GGUF de 1,9-2,0 GB (Q4_K_S/Q4_K_M) puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, ofreciendo sugerencias de codigo sin enviar datos a servicios en la nube.
- Asistente de programacion en terminal: integrado en herramientas CLI tipo `llama-cli` o `ollama run`, puede responder preguntas sobre fragmentos de codigo y generar scripts en ingles.
- Prototipado rapido de aplicaciones con API local: el repo es compatible con endpoints (etiqueta "endpoints_compatible") y el formato GGUF se sirve mediante llama.cpp server, permitiendo pruebas de concepto sin coste de inferencia.
- Educacion y aprendizaje de programacion: un modelo de 3B en Q4_K_M (2,0 GB) puede desplegarse en aulas o entornos con recursos limitados para explicar conceptos basicos de codigo en ingles.
- Generacion de fragmentos de codigo en pipelines offline: en entornos aislados sin acceso a internet se puede usar la variante Q8_0 (3,4 GB) para tareas batch de generacion de codigo.
- Evaluacion de modelos cuantizados: este repositorio sirve como banco de pruebas para comparar la degradacion de calidad entre Q2_K (1,4 GB) y f16 (6,3 GB) en tareas de codigo, gracias a disponer de las 12 variantes.
- Filtrado y clasificacion de texto tecnico en ingles: aunque orientado a codigo, el modelo mantiene capacidad conversacional basica para tareas de etiquetado o resumen corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun la cuantizacion (solo pesos, sin contar overhead de contexto):
  - Q2_K: 1,4 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: 1,6 / 1,7 / 1,8 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: 1,9 / 1,9 / 2,0 GB
  - Q5_K_S / Q5_K_M: 2,3 / 2,3 GB
  - Q6_K: 2,6 GB
  - Q8_0: 3,4 GB
  - f16: 6,3 GB
- GPU recomendadas: no se especifican en la informacion. Por tamano, las variantes Q4_K_M y menores caben en GPUs de consumo con 4-6 GB de VRAM (por ejemplo, RTX 3060 6 GB, RTX 4060 8 GB) y en CPU con suficiente RAM; las variantes Q8_0 y f16 requieren entorno de 4-8 GB de VRAM.
- Si cabe en consumer GPU: si, practicamente todas las variantes hasta Q6_K/ Q8_0 caben en GPUs de consumo; f16 (6,3 GB) requiere al menos 8 GB de VRAM para dejar margen al contexto.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama.cpp server, cualquier runtime compatible con GGUF; el modelo base ANTRUhub/ANTRU-3B tambien esta disponible en formato transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ANTRU-3B-GGUF | 3B (sin verificar) | No disponible | qwen-research | GGUF (12 cuantizaciones) | Base Qwen2.5-Coder con LoRA/SFT, solo ingles |
| Qwen2.5-Coder-3B | 3,09B | 32.768 tokens (hasta 128K en versiones Large, no en 3B) | Apache 2.0 | Safetensors, GGUF de terceros | Modelo original con mas contexto y licencia permisiva |
| Qwen2.5-Coder-1.5B | 1,54B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF | Alternativa mas ligera para entornos muy limitados |

La comparativa se apoya solo en el conocimiento del catalogo de Qwen2.5-Coder; no hay datos de benchmark de ANTRU-3B que permitan medir diferencias de rendimiento frente al modelo original. La principal diferencia practica es la licencia: Qwen2.5-Coder-3B se distribuye bajo Apache 2.0, mientras que ANTRU-3B hereda qwen-research.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial sin autorizacion; no apta para productos comerciales sin revisar los terminos.
- Solo ingles: el campo language declara unicamente "en"; el rendimiento en castellano no esta garantizado ni documentado.
- El recuento de parametros de 3B no esta verificado (la propia plataforma avisa de que el alcance del recuento no esta verificado).
- No hay resultados de benchmarks publicados: no se puede evaluar la degradacion por cuantizacion ni el rendimiento en tareas de codigo.
- Riesgo de alucinacion inherente a modelos de ~3B y a cuantizaciones agresivas como Q2_K (1,4 GB); la model card indica que Q3_K_M es de "lower quality" y recomienda Q4_K_S/Q4_K_M como equilibrio rapido, o Q8_0/f16 para maxima calidad.
- La model card del cuantizador no documenta el contexto maximo, ni datos de entrenamiento, ni evaluaciones, por lo que su comportamiento en prompts largos es incierto.
- Es un repositorio de cuantizaciones (27,9 GB por acumular 12 variantes), no el modelo original; para uso con transformers debe acudirse a ANTRUhub/ANTRU-3B.
- No se confirman capacidades de tool calling ni de agentes; no asumir compatibilidad con frameworks de function calling sin validarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ANTRU-3B-GGUF
- Modelo base: https://huggingface.co/ANTRUhub/ANTRU-3B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ANTRU-3B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ANTRU-3B-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
