# jlabs1729/SARA-MathCore-8B-GGUF

## Resumen

SARA MathCore 8B es un ajuste fino (fine-tune) del modelo base Qwen3-8B-Base, desarrollado por J1729 Labs (jlabs1729). El modelo está orientado a razonamiento estructurado paso a paso: matematicas, cuestiones de politicas y preguntas de tipo ERP donde la respuesta debe explicitar sus supuestos. Es el motor local que impulsa SARA, un espacio de trabajo de IA privado que se ejecuta integramente en el ordenador del usuario, sin que ningun servicio en la nube vea conversaciones ni ficheros.

El repositorio aloja una unica cuantizacion GGUF de 4 bits (Q4_K_M, 5,03 GB), la misma que la aplicacion de escritorio SARA descarga durante la instalacion. El modelo conserva la arquitectura Qwen3 de 36 capas y 8.190.735.360 parametros, con una ventana de contexto de 40.960 tokens (SARA usa 8.192 por defecto) y la plantilla de chat ChatML de Qwen3 embebida en el fichero GGUF.

Su relevancia actual reside en el enfoque "on-device": un modelo de 8B cuantizado que cabe en 8 GB de RAM (16 GB recomendados) y que prioriza la verificabilidad de las respuestas frente al rendimiento bruto. El autor declara explicitamente que no es un modelo de frontera y que no pretende superar a GPT, Claude o Gemini; su ventaja es ser pequeno, local y auditable. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3, 36 capas |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (8.192 por defecto en SARA) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 5,03 GB) |
| Idiomas soportados | Ingles y coreano (probados); otros idiomas dependen del base Qwen3 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`SARA-MathCore-8B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-8B-Base, un transformer denso de 36 capas y 8,19 B de parametros. El ajuste fino se orienta a razonamiento estructurado y verificable: respuestas que muestran sus supuestos en matematicas, politicas y preguntas de estilo ERP. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible.

La innovacion practica del repositorio no esta en la arquitectura, sino en el empaquetado y el flujo de uso: la plantilla de chat ChatML de Qwen3 va embebida en el GGUF, lo que permite ejecutarlo con una sola linea en Ollama o llama.cpp. El autor recomienda muestreo con temperatura 0,3, top_p 0,9 y num_ctx 8192, los valores que usa la aplicacion SARA. La validacion publicada se limita a pruebas de humo con llama.cpp (build CPU x64) y Ollama, y a suites internas del propio autor, que no son benchmarks publicos.

## Capacidades

- Generacion de texto y razonamiento paso a paso con exposicion de supuestos.
- Resolucion de problemas matematicos y aritmeticos estructurados.
- Razonamiento sobre politicas y preguntas de tipo ERP.
- Conversacion multi-turno con plantilla ChatML embebida.
- Ejecucion local en CPU y GPU mediante Ollama y llama.cpp.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: la aplicacion SARA incluye un agente (CoworkSpace), pero no se detalla si el modelo por si solo implementa capacidades agenticas.
- Capacidades multilingues limitadas a ingles y coreano probados.
- Modo thinking / etiquetas think: no confirmado en la informacion disponible.
- Vision y audio: no soportados.

## Casos de uso

- Asistencia matematica con trazabilidad: el modelo resuelve problemas aritmeticos y algebraicos mostrando los pasos y los supuestos, lo que permite auditar la respuesta en entornos educativos o de analisis.
- Consultas de politicas internas: para preguntas donde hay que justificar la interpretacion de una norma o procedimiento, el modelo estructura la respuesta con sus premisas explicitas.
- Razonamiento sobre datos ERP: interpretacion de preguntas de negocio (inventario, pedidos, reglas de negocio) en un asistente local que no envia datos a la nube.
- Despliegue de IA privada en escritorio: un asistente que funciona integramente en el equipo del usuario, adecuado para entornos con requisitos de confidencialidad (despachos, administracion, salud no clinica).
- Base para RAG local: integrado en la base de conocimiento de SARA, que pseudonimiza informacion personal antes de indexar, sirve para consultar documentacion propia sin exponerla.
- Revision y reparacion de codigo funcion por funcion: el modelo puede integrarse en flujos de revision asistida dentro de la aplicacion SARA (DevSpace).
- Prototipado rapido en Ollama: gracias a la ejecucion en una linea (`ollama run hf.co/jlabs1729/SARA-MathCore-8B-GGUF`), es util para pruebas de concepto de razonamiento estructurado en local.
- Verificacion de afirmaciones: combinado con el runtime de SARA, permite contrastar cada afirmacion de la respuesta contra fuentes (Wikipedia y web) y mostrar que afirmaciones estan respaldadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta pruebas internas propias:

| Prueba | Resultado | Naturaleza |
|---|---|---|
| SDLC v15 (ProofState accuracy) | 93,1% | Suite interna, no benchmark publico |
| Security v13 (ProofState accuracy) | 100% | Suite interna, no benchmark publico |
| Runtime E2E (release-validation) | 100% | Incluye el runtime determinista de SARA, no solo el modelo |
| Velocidad | ~20 tokens/s | Apple Silicon MacBook Air (16 GB) |

El propio autor advierte de que las cifras del 100% de validacion de release corresponden al runtime de SARA junto con el modelo, no al modelo aislado.

## Requisitos de hardware

- VRAM/RAM estimada: 8 GB de RAM minimo, 16 GB recomendados para la cuantizacion Q4_K_M (5,03 GB de fichero).
- GPU recomendadas: no especificadas en la informacion disponible; el modelo se ha validado en CPU x64 (llama.cpp) y en Apple Silicon.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4070); no confirmado oficialmente por el autor.
- Opciones de despliegue: Ollama (`ollama run hf.co/jlabs1729/SARA-MathCore-8B-GGUF`), llama.cpp (`llama-cli -hf jlabs1729/SARA-MathCore-8B-GGUF`). Compatible con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput: aproximadamente 20 tokens/s en un MacBook Air con Apple Silicon y 16 GB de RAM.
- Ajustes recomendados: temperatura 0,3, top_p 0,9, num_ctx 8192.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| SARA MathCore 8B | 8,19 B | 40.960 tokens | Q4_K_M GGUF | Apache 2.0 | Fine-tune de Qwen3-8B-Base orientado a razonamiento verificable |
| Qwen3-8B-Base | 8,19 B | No disponible en la informacion | Multiples (safetensors, GGUF) | Apache 2.0 | Modelo base sin ajuste; referencia directa |
| Otros modelos de 7-8B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion disponible; cualquier comparacion cuantitativa seria especulativa.

## Limitaciones y advertencias

- Un modelo de 8B puede equivocarse, especialmente en hechos; el autor recomienda verificar respuestas importantes o usar la comprobacion de afirmaciones de SARA.
- Probado principalmente en ingles y coreano; el resto de idiomas depende de la capacidad del base Qwen3 y no ha sido validado.
- No debe usarse para decisiones medicas, legales o financieras sin supervision de un profesional cualificado.
- Las cifras de validacion publicadas son pruebas internas del autor, no benchmarks publicos; no deben compararse con resultados de MMLU, HumanEval u otros.
- El rendimiento del 100% en release-validation incluye el runtime determinista de SARA, no solo el modelo.
- Solo se distribuye la cuantizacion Q4_K_M; no hay otras cuantizaciones en el repositorio.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base Qwen3-8B-Base.
- La aplicacion SARA Desktop esta disponible para macOS Apple Silicon; Windows x64/ARM64 en acceso anticipado.
- Riesgo de alucinacion inherente a modelos de este tamano; no se han publicado evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jlabs1729/SARA-MathCore-8B-GGUF
- Modelo base Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Sitio web de SARA: https://sara-ai.site
- Descarga de SARA Desktop: https://sara-ai.site/download
- Instaladores de SARA Desktop en Hugging Face: https://huggingface.co/jlabs1729/SARA-Desktop
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Contacto del autor: director@j1729labs.online
