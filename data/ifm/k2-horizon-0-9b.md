# IFM/K2-Horizon-0.9B

## Resumen

K2-Horizon-0.9B es un modelo de lenguaje decoder-only de arquitectura densa desarrollado por IFM, presentado como el miembro compacto de la familia K2-Horizon. Con aproximadamente 0,9B de parametros (1,1B si se incluyen las capas de embedding de entrada y la cabeza LM), esta disenado para tareas de razonamiento, matematicas, codigo y uso de herramientas, y soporta una ventana de contexto de hasta 131.072 tokens mediante escalado YaRN de RoPE.

El modelo se entrena mediante destilacion multi-profesor, con profesores especializados en matematicas y codigo, STEM e instruccion general. Su relevancia actual radica en que combina un tamano muy reducido (apto para GPU de consumo) con un contexto de 128K y un enfoque de apertura total: datos de entrenamiento, receta y codigo de entrenamiento son publicos bajo licencia Apache 2.0.

La ficha se basa en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 0,9B (sin embeddings ni LM head); 1,1B con ellos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) con YaRN RoPE scaling |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se detallan formatos cuantizados en la informacion proporcionada) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado) |

## Arquitectura y entrenamiento

K2-Horizon-0.9B es un transformer decoder-only denso de 0,9B de parametros (1,1B contando embeddings y LM head). Emplea escalado YaRN de RoPE para extender la ventana de contexto hasta 131.072 tokens. El modelo se entrena mediante destilacion multi-profesor: profesores de dominio especializados en matematicas y codigo, STEM e instruccion general, lo que explica su orientacion a razonamiento y generacion de codigo.

La receta de entrenamiento, los datos y el codigo de entrenamiento son publicos (repositorios xllm, Eval360 y DATA_NAVIGATOR en GitHub). Los datasets declarados incluyen IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona checkpoints intermedios en un comentario HTML, pero no se confirma su publicacion en los metadatos disponibles.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y razonamiento sobre codigo.
- Razonamiento cientifico (STEM).
- Uso de herramientas (tool-use), segun los benchmarks evaluados en la model card.
- Capacidad de razonamiento extendido, con etiquetas think segun la model card.
- Contexto largo de hasta 128K tokens para documentos extensos y conversaciones multi-turno.
- Destilacion de comportamientos de instruccion (instruction following).

## Casos de uso

- Atencion al cliente automatizada en ingles o chino: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 128K tokens, manteniendo el contexto de interacciones previas sin truncar.
- Asistente de codigo en entornos de desarrollo: su entrenamiento con profesores de codigo y su capacidad de tool-use lo hacen adecuado para autocompletado, explicacion de fragmentos y generacion de pruebas dentro de pipelines de CI/CD.
- Resolucion de problemas matematicos y STEM en entornos educativos: el modelo razona paso a paso, lo que permite usarlo como tutor que muestra el desarrollo de la solucion.
- Analisis de documentos largos: con 128K de contexto puede procesar informes, contratos o articulos extensos y responder preguntas sobre su contenido en una sola pasada.
- Despliegue en dispositivos con recursos limitados: al ser un modelo de 0,9B, puede ejecutarse en GPU de consumo o incluso en CPU con cuantizacion, lo que facilita prototipos y aplicaciones edge.
- Agentes autonomos ligeros: su soporte de tool-use y razonamiento multi-paso permite construir agentes que invocan funciones externas en tareas acotadas (consulta de APIs, extraccion de datos).
- Investigacion sobre destilacion y entrenamiento: al publicarse datos, receta y codigo, es util como base reproducible para estudiar el efecto de la destilacion multi-profesor en modelos pequenos.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con modelos de referencia (Qwen3.5-0.8B, OpenBMB-1B y Qwen3.5-2B) evaluados en matematicas, codigo, ciencia y tool-use. Sin embargo, en la informacion proporcionada solo se muestra la cabecera de la tabla (parametros, parametros activos y arquitectura), sin los valores numericos de los benchmarks. Por tanto:

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,9B parametros (1,1B con embeddings) en precision FP16 se situaria en torno a 2-3 GB de pesos, y menos con cuantizacion de 8 o 4 bits, aunque estos calculos no figuran en la informacion proporcionada.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, asi como en A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, por su tamano de 0,9B; la model card no detalla configuraciones concretas.
- Opciones de despliegue: transformers (libreria declarada, con codigo personalizado). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-0.9B | 0,9B (1,1B con embeddings) | 131.072 tokens | Densa | Apache 2.0 | Hugging Face, datos y codigo publicos |
| Qwen3.5-0.8B | 0,8B | No disponible | Densa | No disponible en la informacion | Modelo de referencia en la model card |
| OpenBMB-1B | 1B | No disponible | Densa | No disponible en la informacion | Modelo de referencia en la model card |
| Qwen3.5-2B | 2B | No disponible | Densa | No disponible en la informacion | Modelo de referencia en la model card |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la model card referencia estos tres modelos como referencias en su figura de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como todo modelo entrenado con datos web y destilado, puede heredar sesgos de sus profesores y datasets.
- Riesgo de alucinacion: presente, como en cualquier LLM de este tamano; la model card no cuantifica tasas de alucinacion.
- Limitaciones de idioma: solo soporta oficialmente ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; no se indican restricciones adicionales.
- Caveats para produccion: el modelo requiere codigo personalizado (custom_code) en transformers, lo que puede complicar la integracion con frameworks de inferencia estandar; no se documentan formatos cuantizados oficiales ni soporte en motores como vLLM o llama.cpp; el contexto de 128K depende de YaRN y su calidad en el extremo de la ventana no esta cuantificada en la informacion disponible.
- El recuento de parametros del visor de Hugging Face (1,1B) difiere del nombre del modelo (0,9B) porque incluye embeddings y LM head; tenerlo en cuenta al estimar memoria.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/K2-Horizon-0.9B
- Codigo de entrenamiento: https://github.com/ifm-ai/xllm
- Codigo de evaluacion: https://github.com/ifm-ai/Eval360
- Datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
- Paper (arXiv): 2611.21003
- Datasets: IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning, IFM/Pretrain-Behaviors (en Hugging Face)
