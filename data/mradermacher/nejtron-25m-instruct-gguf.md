# mradermacher/Nejtron-25M-Instruct-GGUF

## Resumen

Nejtron-25M-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Nejtron-1-25M-Instruct, desarrollado originalmente por Jadro-ML y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de tipo transformer con aproximadamente 24,6 millones de parametros, disenado para generacion de texto conversacional en ingles y entrenado en el ecosistema de TinyStories, un corpus de historias cortas sinteticas orientado a modelos de lenguaje de muy pequeno tamano.

Su relevancia radica en que permite ejecutar un modelo de chat en hardware extremadamente limitado (CPU, movil, Raspberry Pi o incluso microcontroladores con suficiente memoria) gracias a que los ficheros cuantizados ocupan alrededor de 0,1 GB. Es un modelo util para experimentacion, prototipado educativo, pruebas de pipelines de inferencia local y validacion de flujos de cuantizacion, no para tareas de produccion que requieran razonamiento complejo.

La licencia Apache 2.0 y la disponibilidad de 12 variantes de cuantizacion (desde Q2_K hasta f16) facilitan su uso y redistribucion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, segun tags del repositorio) |
| Parametros totales | 24.648.192 (~24,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo base, Jadro-ML/Nejtron-1-25M-Instruct, es un transformer de aproximadamente 24,6 millones de parametros etiquetado como parte de la familia llama y entrenado sobre el corpus TinyStories. TinyStories es un dataset sintetico de historias cortas en ingles generado para entrenar modelos de lenguaje de muy pequeno tamano que, pese a su reducida capacidad, producen texto gramaticalmente coherente y narrativamente consistente dentro de su dominio.

La variante Instruct indica que el modelo fue ajustado para seguir instrucciones y mantener conversaciones, aunque la model card no detalla si se emplearon tecnicas de RLHF, DPO o simplemente fine-tuning supervisado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

Esta version concreta es una cuantizacion estatica del modelo base realizada por mradermacher mediante conversion a GGUF. No se generaron cuantizaciones ponderadas/imatrix; todas las variantes son estaticas.

## Capacidades

- Generacion de texto en ingles dentro del dominio de historias cortas y conversaciones sencillas.
- Seguimiento basico de instrucciones (variante Instruct).
- Chat conversacional de un solo turno o multi-turno muy corto.
- Generacion de narrativa breve y coherente localmente, heredada del entrenamiento en TinyStories.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingue mas alla del ingles.
- No dispone de modo thinking, vision, audio ni otras capacidades multimodales.

## Casos de uso

- Prototipado educativo de pipelines de inferencia local: sirve para validar el flujo completo de descarga de GGUF, carga con llama.cpp u Ollama y generacion de texto en maquinas sin GPU, dado su reducido tamano de 0,1 GB por fichero.
- Pruebas de cuantizacion y comparacion de calidad: al ofrecer 12 variantes desde Q2_K hasta f16, permite medir el impacto de la cuantizacion en perplejidad y coherencia sobre un modelo pequeno y rapido de evaluar.
- Generacion de historias cortas para demos y entornos educativos: el entrenamiento en TinyStories le permite producir narraciones sencillas en ingles, adecuadas para talleres o ejemplos didacticos sobre modelos de lenguaje.
- Chatbot de juguete embebido en aplicaciones moviles o dispositivos IoT: con ~0,1 GB de pesos puede ejecutarse en CPU en dispositivos con poca memoria, sirviendo para validar integraciones de inferencia on-device antes de escalar a modelos mayores.
- Evaluacion de infraestructura de servidores de inferencia: util para pruebas de carga, benchmarking de llama.cpp o vLLM con modelos minimos, y validacion de endpoints compatibles (el repositorio incluye el tag endpoints_compatible).
- Experimentos de investigacion sobre modelos de muy pequeno tamano: permite reproducir resultados de TinyStories y estudiar comportamientos de modelos de 25M de parametros con coste computacional minimo.
- Base para fine-tuning rapido en dominios acotados: su reducido tamano facilita iteraciones de ajuste en una sola GPU consumer para tareas muy especificas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,5 GB en todas las cuantizaciones (los ficheros GGUF ocupan ~0,1 GB); el modelo puede residir completamente en RAM de CPU.
- GPU recomendadas: cualquier GPU, incluso integradas; no requiere GPU dedicada. Funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) y en hardware embebido como Raspberry Pi con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base en transformers puede ejecutarse con la libreria transformers y, potencialmente, con vLLM o TGI aunque no hay documentacion especifica.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera generacion de decenas o cientos de tokens por segundo en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nejtron-25M-Instruct-GGUF | ~24,6 M | No disponible | Apache 2.0 | GGUF y base en HF | Entrenado en TinyStories, ingles |
| TinyStories-33M (ejemplo de la familia TinyStories) | ~33 M | No disponible | Variable segun variante | HF | Modelos de referencia del mismo corpus |
| SmolLM-135M | ~135 M | 2.048 tokens (segun version) | Apache 2.0 | HF, GGUF | Mayor capacidad, mas recursos |
| Qwen2.5-0.5B | ~500 M | 32.768 tokens | Apache 2.0 | HF, GGUF | Mucho mayor, uso general |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se basa en parametros, contexto y licencia.

## Limitaciones y advertencias

- Riesgo alto de alucinacion y de incoherencias fuera del dominio de TinyStories (historias cortas en ingles).
- Capacidad de razonamiento, matematicas y codigo muy limitada por el tamano de 25M de parametros.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones multi-turno largas.
- No se ha documentado soporte de tool calling, agentes ni modos especiales; no debe asumirse.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso general.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad del modelo lo hace inadecuado para aplicaciones de produccion reales.
- No se han publicado evaluaciones formales (benchmarks) que permitan comparar su rendimiento de forma objetiva.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del Hub; verificar la vigencia y posibles actualizaciones del modelo base.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Nejtron-25M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Pagina de descargas y vision general de cuantizaciones: https://hf.tst.eu/model#Nejtron-25M-Instruct-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
