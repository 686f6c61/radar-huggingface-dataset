# mradermacher/ngo-nepali-llm-12b-i1-GGUF

## Resumen

Ngo-nepali-llm-12b-i1-GGUF es una cuantizacion en formato GGUF del modelo nepalgetonline/ngo-nepali-llm-12b, publicada por el usuario mradermacher. Se trata de un modelo de lenguaje conversacional de aproximadamente 11.907 millones de parametros, orientado al idioma nepali, que ha sido procesado mediante cuantizacion con imatrix (importance matrix) para reducir su huella de memoria y facilitar su despliegue en entornos con recursos limitados.

El modelo base parece ser un ajuste fino de una arquitectura transformer de la familia de 12B (por el recuento de parametros, compatible con arquitecturas tipo Mistral o similar), aunque la model card no especifica la arquitectura exacta ni el modelo del que deriva. La relevancia de esta publicacion radica en que pone a disposicion de la comunidad un modelo conversacional en nepali en multiples niveles de cuantizacion, desde IQ1_S hasta Q6_K, lo que permite elegir el equilibrio entre calidad y consumo de memoria.

La informacion disponible es muy limitada: la model card original solo contiene metadatos del proceso de cuantizacion y el enlace al modelo base. No se detallan datos de entrenamiento, licencia, idiomas soportados ni resultados de benchmarks, por lo que muchos apartados de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el tamano y formato) |
| Parametros totales | 11.907.350.576 (aproximadamente 11,9B) |
| Parametros activos | no aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponibles (por el nombre, orientado a nepali) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base nepalgetonline/ngo-nepali-llm-12b. Por el numero de parametros (11,9B) y el formato de publicacion, se trata con alta probabilidad de un transformer decoder-only, pero la model card no confirma la familia arquitectonica, el numero de capas, las dimensiones ocultas ni el mecanismo de atencion.

Respecto al entrenamiento, la informacion proporcionada no incluye el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La unica informacion tecnica disponible es el proceso de cuantizacion: se han generado cuantizaciones ponderadas con imatrix (importance matrix) a partir del modelo base, lo que suele mejorar la calidad de las cuantizaciones de baja precision al calibrar los pesos con datos representativos. El proceso de conversion indica convert_type hf, es decir, partiendo de pesos en formato Hugging Face.

## Capacidades

- Generacion de texto conversacional: el tag conversational sugiere un ajuste orientado a dialogo multi-turno.
- Soporte del idioma nepali: el nombre del modelo indica especializacion en este idioma, aunque no se detalla la cobertura ni la calidad.
- Capacidades multilingues: no disponibles; no se especifica si mantiene competencias en ingles u otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Atencion al cliente en nepali: el modelo puede gestionar conversaciones multi-turno en nepali para negocios con clientela nepali, aunque la longitud de contexto no esta documentada y debe validarse antes de produccion.
- Traduccion y localizacion: uso como generador de texto en nepali para localizar contenidos, con revision humana dada la ausencia de benchmarks publicados.
- Asistencia educativa: generacion de explicaciones y material de estudio en nepali para plataformas educativas locales.
- Procesamiento de documentos: resumen y extraccion de informacion de textos en nepali en pipelines internos, desplegando la cuantizacion Q4_K_M o Q5_K_M para equilibrar calidad y memoria.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en GPUs de gama media o incluso en CPU via llama.cpp, util para prototipos y demos locales.
- Chatbot integrado en aplicaciones: uso mediante la API compatible con OpenAI (tag endpoints_compatible) para integrar el modelo en aplicaciones existentes sin reescribir el cliente.
- Investigacion linguistica: analisis de generacion de texto en nepali y evaluacion de cuantizaciones de baja precision sobre un modelo de 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q6_K en torno a 10-11 GB; Q5_K_M en torno a 8-9 GB; Q4_K_M en torno a 7-8 GB; IQ3/IQ2 en torno a 4-6 GB. Estas cifras son estimaciones a partir del tamano del modelo y deben validarse en el despliegue real.
- GPU recomendadas: para Q6_K, una RTX 4090 (24 GB) o A100/H100 sobra; para Q4_K_M, una RTX 4070 Ti o superior (12-16 GB) es suficiente.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o inferiores en GPUs con 8-12 GB de VRAM; las cuantizaciones IQ2/IQ3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible indica compatibilidad con APIs tipo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse el modelo base nepalgetonline/ngo-nepali-llm-12b antes de cualquier despliegue en produccion.
- Ausencia de benchmarks: no hay evidencia publicada de calidad, por lo que el rendimiento real en nepali es desconocido.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion publicada no puede acotarse su magnitud.
- Sesgos: no documentados; el entrenamiento en un idioma de bajos recursos puede amplificar sesgos de los datos disponibles.
- Cobertura idiomatica incierta: no se especifica si el modelo conserva capacidades en ingles u otros idiomas tras el ajuste en nepali.
- Contexto desconocido: la longitud de contexto no esta documentada, lo que limita el diseno de aplicaciones con documentos largos.
- Cuantizaciones muy bajas (IQ1/IQ2): pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/ngo-nepali-llm-12b-i1-GGUF
- Modelo base: https://huggingface.co/nepalgetonline/ngo-nepali-llm-12b
