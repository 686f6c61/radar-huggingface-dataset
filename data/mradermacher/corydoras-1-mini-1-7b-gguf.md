# mradermacher/Corydoras-1-Mini-1.7B-GGUF

## Resumen
Corydoras-1-Mini-1.7B-GGUF es la distribucion en formato GGUF del modelo Kype720184/Corydoras-1-Mini-1.7B, publicada por el cuantizador mradermacher. Se trata de un modelo conversacional de generacion de texto en ingles, con arquitectura tipo Llama transformada mediante Unsloth y cuantizada mediante llama.cpp para su ejecucion local y su uso con motores compatibles con GGUF y con text-generation-inference.

El modelo tiene 1.711.378.432 parametros en sus pesos completos de origen y la licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales sobre los pesos. Se ha entrenado sobre el conjunto de datos Kype720184/CorydorasData1.1 y esta pensado para casos ligeros en ingles. La relevancia de esta publicacion reside en la disponibilidad de 12 variantes cuantizadas (de Q2_K a f16) que reducen el tamano de 3,5 GB a 0,8-1,2 GB, permitiendo inferencia en CPU y en GPU de gama baja sin perder la compatibilidad con llama.cpp, Ollama y otros runtimes de GGUF.

El repositorio ocupa 15,3 GB en total por contener todos los ficheros de cuantizacion a la vez; el usuario solo necesita descargar la variante concreta que vaya a emplear. Se recomiendan aquellas de 4 bits o superiores (Q4_K_S, Q4_K_M, Q5_K_M o Q6_K) para preservar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tipo Llama (transformer decoder-only), adaptada con Unsloth; detalles de capas y cabezas no disponibles |
| Parametros totales | 1.711.378.432 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (12 variantes) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (a partir de pesos HF/transformers con conversion tipo hf) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer de tipo Llama con 1.711 millones de parametros. El autor de la cuantizacion indica que el original se preparo con Unsloth y que los pesos se convirtieron a GGUF con llama.cpp (convert_type: hf, output_tensor_quantised, quantize_version 2). El entrenamiento del modelo original (numero de tokens, composicion del dataset y si hubo RLHF, DPO u otra fase de alineamiento) no se documenta en la model card. El dataset referenciado es Kype720184/CorydorasData1.1, sin mas detalles en la informacion disponible.

En el plano de la cuantizacion, mradermacher ofrece cuantizaciones estaticas (K-quants e IQ4_XS) sin imatrix; la propia autora aclara que las cuantizaciones ponderadas (con imatrix) no estan disponibles en el momento de la publicacion. El fichero f16 conserva el formato de 16 bits por parametro (3,5 GB) y no deberia usarse salvo que se busque maxima fidelidad sobre el peso original.

## Capacidades
- Generacion de texto y conversacion multiturno en ingles (etiqueta "conversational").
- Modo instructivo/chat para asistentes en linea de comandos o aplicaciones web de chat.
- Capacidades de razonamiento y programacion basicas propias de un modelo de 1.7B: no se documentan resultados especificos.
- Compatibilidad con text-generation-inference y otros motores que cargan GGUF.
- Integracion con librerias comunas de llama.cpp, como llama-cpp-python, Ollama, LM Studio y KoboldCpp.
- No se documenta el soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Multilingue: solo ingles segun la etiqueta "language: en".

## Casos de uso
- Chat conversacional en local: el modelo responde en ingles en un equipo de escritorio o portatil sin GPU; con la variante Q4_K_S (1,1 GB) cabe en cualquier equipo y se ejecuta en CPU.
- Prototipado rapido de asistentes en CLI: puede integrarse en herramientas tipo llama-cli, llm o Ollama para crear prototipos de asistentes antes de invertir en modelos mayores o en APIs de pago.
- Bot conversacional bilingue no, pero en ingles: adecuado para demos de paginas de soporte o foros con respuestas en ingles y despliegues ligeros en Raspberry Pi 5 o GPU de gama media.
- Generacion de texto offline en aplicaciones de escritorio: embebible en aplicaciones Electron o Qt que requieran un modelo local para completar texto o reescribir frases sin conexion.
- Filtrado y respuestas automatizadas: su tamano permite generar respuestas para FAQs o clasificaciones conversacionales con latencia baja, siempre que el contexto no sea largo.
- Evaluacion comparativa de cuantizaciones: la oferta de 12 variantes permite estudiar la degradacion por cuantizacion (Q2_K a Q8_0) frente a f16 en tareas de generacion en ingles, util para experimentos de eficiencia.
- Investigacion sobre modelos ligeros: base para experimentos academicos con modelos pequenos y licencia permisiva, pudiendo servir de punto de partida para fine-tuning y estudio de sesgos en modelos pequenos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones (MMLU, HumanEval, GSM8K ni otros) ni compara con modelos similares.

## Requisitos de hardware
- VRAM aproximada para inferencia (residente en GPU): entre 0,8 y 1,3 GB en cuantizaciones de 2 a 5 bits; 1,5 GB en Q6_K; 1,9 GB en Q8_0; 3,5 GB en f16 (mas overhead de contexto, habitualmente 0,5-1 GB adicional segun la longitud de la ventana).
- Caben en cualquier GPU consumer actual: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; incluso en GPU integradas con 4-8 GB de VRAM compartida. En GPU profesional el modelo es trivial: A100, H100 y L4 lo cargan con margen amplio.
- Tambien es viable en CPU: los ficheros de Q3 a Q5 estan pensados para ejecucion en CPU gracias a llama.cpp, con rendimiento altamente dependiente del procesador y del numero de hilos.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cpp-python, Ollama (mediante Modelfile con el fichero GGUF), LM Studio, KoboldCpp, text-generation-inference (la etiqueta del repo lo indica) y Transformers cargando los ficheros GGUF con la libreria adecuada.
- Latencia y throughput estimados: no disponibles de forma oficial; en un 4060 o superior, las variantes de 4 bits suelen generar decenas de tokens por segundo, y en CPU suele ser inferior a 10-20 tokens por segundo, pero estos valores son orientativos y no estan verificados por el autor.
- Espacio en disco: 15,3 GB para el repo completo; descargar solo el fichero de la cuantizacion deseada ahorra espacio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Corydoras-1-Mini-1.7B-GGUF | 1,7B | no disponible | Apache 2.0 | Conversacional en ingles, 12 cuantizaciones GGUF |
| Llama 3.2 1B Instruct | 1,2B | 128K (oficial) | Llama Community License | Modelo de Meta, con variante GGUF difundida; uso comercial bajo licencia propia |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (oficial) | Apache 2.0 | Multilingue; existe en GGUF en el Hub |
| Gemma 3 1B | 1B | 32K (oficial) | Gemma Terms of Use | Soporte multilingue y vision en otras tallas; GGUF disponible |

Comparativa meramente cualitativa: los modelos de Meta, Qwen y Google cuentan con documentacion de entrenamiento, benchmarks oficiales y ecosistema amplio; Corydoras-1-Mini no publica esos datos, por lo que la eleccion depende de la disponibilidad de licencia permisiva y del requisito de ingles unicamente. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo unicamente en ingles: las capacidades en castellano o en otros idiomas no estan garantizadas y probablemente son pobres.
- No se documenta el entrenamiento: sin datos de tokens, dataset detallado, RLHF o evaluaciones, no hay evidencia publicada de calidad; el riesgo de alucinacion es alto, como en todo modelo de 1,7B.
- Ventana de contexto desconocida: puede limitar la conversacion multiturno y el procesamiento de documentos largos.
- Cuantizaciones bajas (Q2_K, Q3_K) pierden calidad de forma notable; se recomienda usar Q4_K_M, Q5_K_M o Q6_K en produccion.
- No ofrece cuantizaciones con imatrix por el momento, lo que daria mejor calidad en rangos bajos.
- Es un modelo derivado de pesos pequenos; no esta recomendado para tareas que exijan razonamiento complejo, codigo de calidad o funciones de agentes, dado que no se documenta soporte de tool calling.
- Licencia Apache 2.0: permite uso comercial, aunque se recomienda revisar el dataset y el modelo base para confirmar su compatibilidad.
- Descargas y likes en el Hub: 0 en el momento de la consulta; el modelo es reciente (creado en diciembre de 2026) y no hay ecosistema comunitario verificable.

## Enlaces
- Repositorio principal: https://huggingface.co/mradermacher/Corydoras-1-Mini-1.7B-GGUF
- Modelo base: https://huggingface.co/Kype720184/Corydoras-1-Mini-1.7B
- Dataset: https://huggingface.co/datasets/Kype720184/CorydorasData1.1
- Pagina de descarga de cuantizaciones (tercero): https://hf.tst.eu/model#Corydoras-1-Mini-1.7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora: https://www.nethype.de/
