# Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-5.2bit-Mac es una edicion cuantizada en formato Trellis del modelo MoE Qwen4-35B-A3B de Qwen, publicada por Micrinf y optimizada especificamente para Apple Silicon mediante el motor Metal de su runtime local Micrinf. La cuantizacion reduce los pesos base a 25,8 GB (frente a los 36,4 GB de la referencia all-INT8 en expertos), lo que permite ejecutar el modelo en Macs con al menos 48 GB de memoria unificada, con un KLD-11 de 0,0653 y una tasa de coincidencia top-1 del 92,5 % frente a la referencia BF16 en vLLM.

La propuesta de valor es doble: por un lado, ofrece una relacion calidad/tamano superior a cuantizaciones GGUF comparables (Unsloth UD-Q5_K_S con 25,9 GB obtiene KLD 0,0742 y top-1 91,6 %); por otro, integra decodificacion especulativa mediante arboles de borrador DFlash 2 y soporte de cabezales de salida `korean` y `global`, ademas de vision opcional en fp16. El modelo esta orientado a inferencia local en Mac con API compatible con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35B (indicado en el nombre del modelo) |
| Parametros activos | 3B (indicado en el nombre del modelo) |
| Longitud de contexto | 64K (usado en evaluacion de 2.5bit y 3.8bit; 36K en evaluacion de 5.2bit) |
| Tipos de cuantizacion | Trellis 5.2 bits (edicion Mac); familia completa Trellis 1.9/2.5/3.8/5.2 bits; INT8 en expertos como referencia |
| Idiomas soportados | Coreano (ko) e ingles (en); el cabezal `korean` cubre coreano, ingles y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime Trellis) |
| Tamano en disco | 51,4 GB (pesos base 25,8 GB, mas n-gram y otros componentes) |
| Tamano del repositorio | 98,7 GB |
| Memoria recomendada | 48 GB de memoria unificada o superior |
| Libreria | trellis |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso de 35B manteniendo una capacidad de representacion alta. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada.

La innovacion principal de esta edicion es la cuantizacion Trellis, un esquema de pesos escalonado que Micrinf ejecuta en su motor Metal para Apple Silicon. Ademas, el runtime verifica arboles de borrador DFlash 2 para decodificacion especulativa, lo que acelera la generacion en hardware Mac. El repositorio incluye una carpeta `vision/` de 0,9 GB con la parte de imagen del modelo original en fp16, que se carga solo cuando hay una imagen en la entrada. Tambien se ofrecen dos cabezales de salida: `korean`, ajustado a coreano, ingles y codigo, y `global`, que usa el vocabulario completo.

## Capacidades

- Generacion de texto en coreano e ingles, con cabezal `korean` optimizado para estos idiomas y codigo.
- Razonamiento y matematicas: el modelo soporta modo de pensamiento (thinking), desactivable en inferencia; en las evaluaciones KMMLU-Pro y MMLU-Pro se uso con thinking off.
- Generacion de codigo: el cabezal `korean` cubre codigo y el modelo se puede conectar a herramientas de programacion via API local compatible con OpenAI y Anthropic.
- Vision: lectura de imagenes PNG y JPEG desde Micrinf v0.4.0, con la parte visual en fp16 cargada bajo demanda.
- Tool calling y function calling: no se menciona explicitamente en la informacion disponible; la API compatible con OpenAI/Anthropic sugiere soporte a traves del runtime, pero no se detalla.
- Agentes y razonamiento multi-paso: no se detalla en la informacion proporcionada.
- Decodificacion especulativa con arboles de borrador DFlash 2 para acelerar la generacion.
- API local compatible con OpenAI y Anthropic para conectar herramientas de desarrollo.

## Casos de uso

- Asistente de programacion local en Mac: el modelo se conecta a herramientas de codigo mediante la API local compatible con OpenAI y Anthropic, y el cabezal `korean` cubre codigo ademas de coreano e ingles. Su tamano de 25,8 GB de pesos base permite ejecutarlo en un Mac con 48 GB de memoria unificada sin depender de la nube.
- Atencion al cliente en coreano e ingles: con 64K de contexto y soporte de conversaciones multi-turno, el modelo puede gestionar hilos largos de atencion al cliente en ambos idiomas, usando el cabezal `korean` para respuestas mas ajustadas al dominio.
- Procesamiento de documentos con imagenes: gracias a la carpeta `vision/` en fp16, el modelo puede leer capturas, formularios o documentos escaneados en PNG y JPEG y extraer o resumir su contenido, cargando la parte visual solo cuando hay imagen.
- Generacion de codigo en pipelines de desarrollo: la API local permite integrar el modelo en editores y flujos de CI/CD para autocompletado, revision de codigo o generacion de tests, con la ventaja de que los datos no salen del equipo.
- Analisis de documentos largos en coreano: con 64K de contexto, el modelo puede resumir o responder preguntas sobre informes extensos en coreano, un idioma con menos soporte en modelos open source de este tamano.
- Prototipado de agentes y asistentes personales en local: el runtime Micrinf ofrece API compatible con OpenAI y Anthropic, lo que facilita conectar el modelo a frameworks de agentes existentes sin cambiar el codigo de integracion.
- Evaluacion de cuantizaciones y experimentacion con decodificacion especulativa: el modelo incluye arboles DFlash 2 y cabezales alternativos, lo que lo hace util para investigadores que quieran medir el impacto de la cuantizacion Trellis frente a GGUF en tareas KMMLU-Pro y MMLU-Pro.

## Benchmarks y rendimiento

Calidad de cuantizacion (KLD-11, evaluacion propia de Micrinf con 382 documentos en 11 dominios y vocabulario completo, comparado contra vLLM BF16):

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Coincidencia top-1 (mayor es mejor) |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8 % |
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8 % |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8 % |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8 % |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1 % |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5 % |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4 % |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6 % |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0 % |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8 % |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9 % |
| Micrinf 5.2bit-Mac | 25,8 GB | 0,0653 | 92,5 % |
| Unsloth UD-Q5_K_S | 25,9 GB | 0,0742 | 91,6 % |
| Micrinf all-INT8 experts (referencia) | 36,4 GB | 0,0587 | 92,7 % |

Precision en tareas (500 preguntas por benchmark, Micrinf v0.3.1, modo `korean`, thinking off):

| Modelo | KMMLU-Pro | MMLU-Pro |
|---|---:|---:|
| vLLM BF16 | 339/500 (67,8 %) | 406/500 (81,2 %) |
| Micrinf 2.5bit-Mac | 324/500 (64,8 %) | 407/500 (81,4 %) |
| Micrinf 3.8bit-Mac | 329/500 (65,8 %) | 409/500 (81,8 %) |
| Micrinf 5.2bit-Mac | 343/500 (68,6 %) | 405/500 (81,0 %) |

Velocidad en un MacBook Air M5 de 32 GB, una peticion, thinking off, 512 tokens generados, contexto de 8K:

| Modo de generacion | Ingles (tok/s) | Coreano (tok/s) | Codigo (tok/s) |
|---|---:|---:|---:|
| DFlash 2 greedy | 53,6 | 51,2 | 63,6 |
| DFlash 2 sampling | 56,0 | 50,3 | 63,7 |

Prefill medido: 1.119 tok/s con 2.048 tokens de entrada y 1.002 tok/s con 20.480 tokens de entrada.

## Requisitos de hardware

- VRAM/memoria unificada: al menos 48 GB de memoria de sistema recomendados por el autor; los pesos base ocupan 25,8 GB y el repositorio completo 51,4 GB en disco.
- GPU recomendadas: Apple Silicon con Metal (el runtime Micrinf esta disenado para Mac). En la evaluacion se uso un MacBook Air M5 de 32 GB, aunque el autor recomienda 48 GB o mas.
- Cabe en GPU consumer: si, en Macs con memoria unificada de 48 GB o superior; en el MacBook Air M5 de 32 GB se ejecuto con contexto de 8K y MTP excedio el presupuesto de memoria por defecto.
- Opciones de despliegue: runtime Micrinf (app de chat para Mac y API local compatible con OpenAI y Anthropic). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: generacion de 50-64 tok/s en MacBook Air M5 de 32 GB con DFlash 2; prefill de 1.002-1.119 tok/s segun longitud de entrada.

## Comparativa con modelos similares

| Modelo | Pesos base | KLD-11 | Top-1 | KMMLU-Pro | MMLU-Pro | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Micrinf 5.2bit-Mac (este) | 25,8 GB | 0,0653 | 92,5 % | 68,6 % | 81,0 % | Apache 2.0 |
| Unsloth UD-Q5_K_S (GGUF) | 25,9 GB | 0,0742 | 91,6 % | no disponible | no disponible | Apache 2.0 (heredada del base) |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8 % | 65,8 % | 81,8 % | Apache 2.0 |
| Unsloth UD-IQ4_XS (GGUF) | 20,5 GB | 0,0978 | 89,9 % | no disponible | no disponible | Apache 2.0 (heredada del base) |
| Micrinf all-INT8 experts | 36,4 GB | 0,0587 | 92,7 % | no disponible | no disponible | Apache 2.0 |

La edicion 5.2bit-Mac mejora a Unsloth UD-Q5_K_S en KLD (0,0653 frente a 0,0742) y en coincidencia top-1 (92,5 % frente a 91,6 %) con un tamano practicamente identico de pesos base. Frente a la referencia all-INT8 en expertos, pierde ligeramente en KLD (0,0653 frente a 0,0587) pero reduce el tamano de 36,4 GB a 25,8 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo base Qwen, pueden existir sesgos heredados del entrenamiento original.
- Riesgo de alucinacion: no se cuantifica en la informacion proporcionada; como todo LLM, puede generar contenido incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto: la evaluacion de 5.2bit-Mac se hizo con un contexto reducido de 36K (frente a 64K en 2.5bit y 3.8bit), lo que sugiere restricciones de memoria en el runtime para esta cuantizacion.
- Limitaciones de idioma: el modelo esta orientado a coreano e ingles; el cabezal `korean` cubre coreano, ingles y codigo, pero no se garantiza un rendimiento equivalente en otros idiomas.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin restricciones de copyleft; se hereda del modelo base Qwen/Qwen4-35B-A3B.
- Caveat de produccion: el modelo depende del runtime Micrinf para ejecutar los pesos Trellis; no hay soporte documentado para vLLM, llama.cpp u otros motores, lo que limita su portabilidad fuera de Apple Silicon.
- MTP excedio el presupuesto de memoria por defecto en el MacBook Air M5 de 32 GB durante las pruebas de velocidad, por lo que en equipos de 32 GB puede ser necesario desactivarlo o reducir el contexto.
- La evaluacion de tareas uso thinking off y sampling por defecto sin semilla fija, lo que introduce variabilidad en los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
- Repositorio del runtime Micrinf: https://github.com/Micrinf/micrinf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Micrinf 1.9bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac
- Micrinf 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Micrinf 3.8bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Unsloth Qwen4-35B-A3B GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- ISTA-DASLab GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF#available-files
