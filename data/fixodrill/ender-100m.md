# Fixodrill/Ender-100M

## Resumen

Ender-100M es un modelo de lenguaje de 100,8 millones de parametros entrenado desde cero por el autor Fixodrill (que en la model card se identifica como Tantax y nombra al modelo Tessra-100M, mientras que el repositorio de Hugging Face figura como Fixodrill/Ender-100M). Se trata de un decoder estilo Llama con atencion de consulta agrupada, tokenizer BPE propio de 32.896 tokens y una ventana de contexto de 4.096 tokens. El objetivo declarado es construir un asistente abierto orientado a ciencia (matematicas, biologia, quimica y diseno 3D) dentro de una serie de modelos pequenos.

Su relevancia radica en que demuestra un flujo completo de entrenamiento reproducible con un presupuesto minimo: 5.000 millones de tokens de preentrenamiento en aproximadamente 30 dolares de GPU en la nube (una H100 en Modal) y un ajuste fino conversacional realizado en una GPU de consumo RTX 5060. El modelo se distribuye con licencia Apache 2.0, en formato safetensors y compatible con la libreria transformers.

Es un modelo de nicho, pensado para experimentacion, docencia e investigacion sobre entrenamiento desde cero, no para cargas de produccion que requieran precision factual o generacion de codigo fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RMSNorm, SwiGLU, RoPE con theta=500k, atencion de consulta agrupada) |
| Parametros totales | 100.780.800 (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas / dimension oculta / cabezas | 12 / 768 / 12 cabezas de consulta y 4 cabezas clave-valor |
| Tokenizer | BPE propio, 32.896 tokens |
| Precision | bfloat16 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de tipo Llama con 12 capas, dimension oculta de 768 y atencion de consulta agrupada (12 cabezas de consulta frente a 4 de clave-valor). Emplea RMSNorm, activacion SwiGLU y RoPE con theta de 500.000, lo que permite extender la longitud de contexto hasta 4.096 tokens. Los embeddings de entrada y salida estan compartidos, lo que reduce el recuento total a 100,8 millones de parametros. El tokenizer es un BPE propio de 32.896 tokens, entrenado especificamente para este modelo.

El preentrenamiento consumio 5.000 millones de tokens en 19.073 pasos con un tamano de lote de 262.000 tokens, alcanzando una perdida final de aproximadamente 2,4. La composicion del dataset fue: 70% FineWeb-Edu (texto web educativo), 20% OpenCoder annealing corpus (codigo) y 10% FineMath (matematicas). Posteriormente se aplico un ajuste fino supervisado (SFT) de unos 500 millones de tokens con SmolTalk2, cubriendo conversacion cotidiana, razonamiento paso a paso con etiquetas think, programacion y llamada a herramientas, con una perdida final de aproximadamente 1,43. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con formato conversacional multi-turno mediante plantilla de chat propia (etiquetas de sistema, usuario y asistente).
- Modo de razonamiento activable: el mensaje de sistema admite `/think` para que el modelo razone dentro de etiquetas think antes de responder, o `/no_think` para desactivarlo.
- Conocimiento basico de ciencias, matematicas y codigo, derivado de la mezcla de datos de preentrenamiento.
- Llamada a herramientas (tool calling) y programacion, introducidas en la fase de SFT con SmolTalk2, aunque con fiabilidad limitada segun el propio autor.
- Conversacion cotidiana y respuesta a preguntas factuales simples.
- Capacidad multilingue: no disponible; solo ingles declarado.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Docencia y formacion en entrenamiento de LLM: el modelo sirve como ejemplo completo y reproducible de un pipeline desde cero (tokenizer, preentrenamiento y SFT) con un coste de GPU documentado de unos 30 dolares, adecuado para cursos y talleres practicos.
- Experimentacion academica con arquitecturas pequenas: investigadores pueden reproducir o modificar el preentrenamiento para estudiar efectos de la mezcla de datos (FineWeb-Edu, OpenCoder, FineMath) en un modelo de 100M con recursos muy limitados.
- Pruebas de integracion en pipelines de transformers: al ser compatible con text-generation-inference y endpoints, sirve para validar infraestructura de despliegue (plantillas de chat, parada en el token de fin, parametros de muestreo) antes de pasar a modelos mayores.
- Desarrollo de asistentes conversacionales de bajo coste para entornos sin requisitos de precision: el modelo mantiene conversaciones multi-turno dentro de su ventana de 4.096 tokens y puede desplegarse en hardware de consumo.
- Generacion de borradores y prototipado de texto en ingles: util para completar plantillas, resumir fragmentos cortos o generar ideas en contextos donde la exactitud no es critica y se revisara la salida.
- Investigacion sobre modos de razonamiento: la conmutacion entre `/think` y `/no_think` permite estudiar el efecto del razonamiento explicito en modelos pequenos y comparar calidad y latencia de ambas configuraciones.
- Base para ajuste fino especifico: su licencia Apache 2.0 y su tamano permiten reentrenarlo o hacer SFT en una GPU de consumo para tareas acotadas de dominio, como el propio autor plantea para la version 2 orientada a ciencias y diseno 3D.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13:

| Benchmark | Tessra-100M | Azar |
|---|---|---|
| SciQ (acc) | 73,5% | 25% |
| PIQA (acc) | 60,9% | 50% |
| ARC-Easy (acc) | 47,1% | 25% |
| HellaSwag (acc_norm) | 31,4% | 25% |
| LAMBADA (acc) | 27,1% | No disponible |
| ARC-Challenge (acc_norm) | 25,2% | 25% |
| WinoGrande (acc) | 52,1% | 50% |

El autor situa estos resultados en el mismo rango que GPT-2 small (124M) y Pythia-160M, modelos entrenados con muchos mas tokens. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los pesos ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM; con cuantizacion a 8 o 4 bits el consumo seria aun menor, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU moderna, incluida una RTX 5060 de consumo (el autor la uso para el ajuste fino); para entrenamiento completo se cito una H100 en Modal.
- Cabe en GPU de consumo: si, en practicamente todas las GPU actuales, e incluso en CPU con llama.cpp si se convirtieran los pesos, aunque no se distribuyen ficheros GGUF.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles (segun las etiquetas del repositorio). No se documentan recetas para vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ender-100M / Tessra-100M | 100,8M | 4.096 | SciQ 73,5%, PIQA 60,9%, ARC-Easy 47,1% | Apache 2.0 | Hugging Face (transformers, safetensors) |
| GPT-2 small | 124M | 1.024 | Citado por el autor como rango comparable | MIT (segun distribucion habitual) | Hugging Face |
| Pythia-160M | 160M | 2.048 | Citado por el autor como rango comparable | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos que el propio autor menciona como referencia; no se dispone de tablas comparativas detalladas con cifras por benchmark de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeno: el autor advierte explicitamente de que afirma hechos incorrectos con confianza, no escribe codigo funcional de forma fiable y tiene dificultades con el razonamiento de varios pasos. No debe usarse en aplicaciones donde la exactitud sea critica.
- Riesgo de alucinacion elevado, coherente con un entrenamiento de solo 5.000 millones de tokens y 100M de parametros.
- Solo ingles: no hay soporte multilingue declarado, por lo que su uso en castellano producira resultados de baja calidad.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las limitaciones tecnicas hacen desaconsejable su empleo en produccion con requisitos de precision.
- Inconsistencia de nomenclatura: el repositorio se llama Fixodrill/Ender-100M mientras que la model card se titula Tessra-100M y el ejemplo de codigo apunta a Fixodrill/Tessra-100M; conviene verificar el identificador correcto antes de integrarlo.
- No se publican variantes cuantizadas ni recetas de despliegue para motores distintos de transformers/TGI.
- El ajuste fino conversacional se realizo en una GPU de consumo, sin documentarse evaluaciones especificas de seguridad, sesgos o toxicidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Fixodrill/Ender-100M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenCoder annealing corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset SmolTalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
