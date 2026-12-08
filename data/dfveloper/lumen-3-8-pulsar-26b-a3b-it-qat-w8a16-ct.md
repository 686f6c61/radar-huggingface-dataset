# DFveloper/Lumen-3.8-Pulsar-26B-A3B-it-qat-w8a16-ct

## Resumen

Lumen 3.8 Pulsar 26B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por Aeonthic, distribuido en Hugging Face bajo el identificador DFveloper/Lumen-3.8-Pulsar-26B-A3B-it-qat-w8a16-ct. Se trata de un fine-tune del modelo base google/gemma-4-26B-A4B, orientado a conversacion multimodal (image-text-to-text) y publicado con un pipeline de cuantizacion especifico: cuantizacion consciente del entrenamiento (QAT) en formato W8A16 sobre compressed-tensors.

La innovacion principal del modelo es su arquitectura de inferencia asimetrica: emplea un presupuesto de parametros activos distinto para la fase de prefill (3,82B) y para la fase de decode (3,08B), lo que reduce un 19,4% el coste computacional durante la generacion autorregresiva sin penalizar el procesamiento del prompt. Ademas, incorpora Weight Space Programming Optimization (WSPO), una metodologia propia de Aeonthic que modifica pesos directamente en el espacio de parametros sin retropropagacion clasica, mediante actualizaciones de bajo rango (rank-32) sobre las proyecciones ffn_down.

El modelo declara una ventana de contexto de 262.144 tokens con atencion deslizante de 1.024 tokens, seis niveles de esfuerzo de razonamiento y un total de 27.898.336.846 parametros segun los pesos safetensors. Esta edicion W8A16 esta disenada para preservar de forma bit-exacta los valores cuantizados del checkpoint de referencia Q4_0 GGUF, lo que la hace adecuada para evaluacion alineada con la referencia, reproducibilidad numerica e investigacion en cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso asimetrico (asymmetric sparse Mixture-of-Experts) sobre base gemma4 |
| Parametros totales | 27.898.336.846 (segun safetensors); clase 26B segun el autor |
| Parametros activos | 3,82B en prefill y 3,08B en decode |
| Longitud de contexto | 262.144 tokens (ventana de atencion deslizante de 1.024 tokens) |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones de 16 bits) mediante QAT y compressed-tensors; existe edicion W4A16 con perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 segun la model card; el campo de licencia del repositorio figura como no disponible |
| Formato de pesos | safetensors (compressed-tensors); existe checkpoint de referencia Q4_0 GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura gemma4 de Google, adaptada a un esquema MoE disperso con enrutamiento y un presupuesto de parametros activos que varia segun la fase de inferencia: 3,82B en prefill y 3,08B en decode, una reduccion del 19,4% en la generacion autorregresiva. La designacion A3B refleja una clase aproximada de parametros activos, no un coste fijo en todas las etapas. La model card advierte que los recuentos de parametros pueden variar segun como cada libreria contabilice embeddings, componentes de enrutamiento y parametros auxiliares.

El entrenamiento incorpora Quantization-Aware Training (QAT), de modo que la representacion de pesos en baja precision se tiene en cuenta durante la optimizacion, y Weight Space Programming Optimization (WSPO), una metodologia de Aeonthic que analiza activaciones y comportamiento de salida para aplicar modificaciones directas en el espacio de pesos sin retropropagacion convencional. La implementacion revisada de WSPO emplea actualizaciones de bajo rango de rango 32 sobre las proyecciones ffn_down, motivadas por la limitada capacidad representativa del enfoque anterior. La edicion W8A16 preserva de forma bit-exacta los valores cuantizados del checkpoint Q4_0 de referencia, incluidos los tensores de mayor precision usados para WSPO, algo que la edicion W4A16 no puede mantener. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento multimodal image-text-to-text segun el pipeline declarado.
- Razonamiento con seis niveles de esfuerzo configurables.
- Arquitectura MoE dispersa con enrutamiento que reduce el coste de decode.
- Preservacion bit-exacta de pesos de referencia para evaluacion y reproducibilidad numerica.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion alineada con la referencia: al preservar bit-exactamente los pesos cuantizados del checkpoint Q4_0, esta edicion sirve para comparar resultados entre backends sin introducir perdida adicional de conversion.
- Investigacion en cuantizacion: permite estudiar el efecto de QAT y W8A16 frente a W4A16 con una referencia numerica estable y reproducible.
- Validacion de backends de inferencia: util para verificar implementaciones de compressed-tensors y kernels W8A16 comparando logits y salidas frente a la referencia.
- Preservacion de pesos modificados por WSPO: al mantener los tensores de mayor precision de las proyecciones ffn_down, es la edicion preferida para desplegar el modelo con las modificaciones de WSPO intactas.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite ingerir informes, expedientes o bases de codigo extensas en una sola pasada, con atencion deslizante de 1.024 tokens para contener el coste.
- Asistentes conversacionales multimodales: el pipeline image-text-to-text habilita dialogos que combinan imagenes y texto con contexto prolongado.
- Despliegue con eficiencia en decode: la reduccion del 19,4% de parametros activos en decode beneficia escenarios de generacion larga y streaming, donde el coste por token generado es critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el objetivo de superar a AIKAR 3.2 Pro en capacidad general, pero no incluye cifras de MMLU, HumanEval, GSM8K ni otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 32,4 GB en safetensors W8A16; se requiere al menos esa cantidad de memoria para cargar los pesos completos, mas overhead de activaciones y cache KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para despliegue completo con contexto largo; con cuantizacion adicional podrian usarse GPU de 40-48 GB.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en formato W8A16 completo; seria necesario recurrir a cuantizaciones mas agresivas (W4A16 o GGUF de menor bit) y aun asi el contexto de 262.144 tokens exige cache KV considerable.
- Opciones de despliegue: entornos compatibles con compressed-tensors y W8A16; el checkpoint de referencia Q4_0 GGUF sugiere soporte en llama.cpp y ecosistemas GGUF. Soporte de vLLM, TGI u Ollama: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles. La model card advierte que las mejoras reales dependen de hardware, ancho de banda de memoria, batching, comportamiento del enrutamiento e implementacion del backend.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumen 3.8 Pulsar 26B-A3B (esta ficha) | 27,9B | 3,82B prefill / 3,08B decode | 262.144 | Apache 2.0 (segun model card) | Hugging Face, safetensors W8A16 |
| google/gemma-4-26B-A4B (modelo base) | no disponible | ~4B (clase A4B) | no disponible | no disponible | Hugging Face |
| AIKAR 3.2 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La preservacion bit-exacta de pesos no garantiza logits ni salidas identicas entre backends: la acumulacion en coma flotante, los kernels, el enrutamiento y el muestreo pueden introducir diferencias de ejecucion.
- La edicion W8A16 no recupera informacion eliminada por la cuantizacion de baja precision original; solo conserva los valores cuantizados del checkpoint de referencia.
- La edicion W4A16 no preserva completamente la asignacion de precision en los tensores FFN, incluidos los de mayor precision usados por WSPO.
- El campo de licencia del repositorio figura como no disponible, aunque la model card muestra Apache 2.0; conviene verificar la licencia efectiva antes de uso comercial.
- Los idiomas soportados no estan documentados, lo que impide garantizar calidad multilingue.
- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos comparables es desconocido.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a los modelos de lenguaje; se recomienda validacion en produccion.
- La implementacion de WSPO esta en evolucion y las actualizaciones rank-32 sobre ffn_down se describen como planificadas, no necesariamente presentes en esta edicion.
- Los recuentos de parametros pueden diferir entre plataformas segun el tratamiento de embeddings y componentes de enrutamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DFveloper/Lumen-3.8-Pulsar-26B-A3B-it-qat-w8a16-ct
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Paper WSP: https://arxiv.org/abs/2611.09382
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
