# mradermacher/Qwen3.5-4B-CraigslistBargain-Buyer-SFT-GGUF

## Resumen

Qwen3.5-4B-CraigslistBargain-Buyer-SFT-GGUF es una cuantizacion GGUF del modelo YuyangZhao/Qwen3.5-4B-CraigslistBargain-Buyer-SFT, un ajuste fino supervisado (SFT) sobre Qwen3.5-4B orientado especificamente a la negociacion de compra en el dominio de Craigslist Bargain. El modelo original lo desarrolla YuyangZhao y esta pensado para interpretar el rol de comprador en dialogos de regateo multi-turno, un subdominio clasico de los benchmarks de negociacion (CraigslistBargain). Esta version la publica mradermacher, conocido por generar cuantizaciones estaticas GGUF de modelos populares para su uso en llama.cpp y ecosistemas compatibles.

El modelo base Qwen3.5-4B tiene 4.326.350.848 parametros (aproximadamente 4,3 mil millones), lo que lo situa en la gama de modelos pequenos desplegables en hardware de consumo. La cuantizacion GGUF incluida en este repositorio permite ejecutar el modelo con requisitos de VRAM muy reducidos, desde unos 2,1 GB en Q2_K hasta 8,8 GB en f16, lo que lo hace accesible en GPUs consumer y en CPU.

La relevancia de esta ficha radica en que se trata de un modelo especializado y de nicho: no es un modelo generalista, sino un asistente de negociacion entrenado mediante SFT sobre un unico dominio. Su licencia Apache 2.0 facilita su uso comercial, aunque su alcance funcional esta deliberadamente acotado al rol de comprador en conversaciones de regateo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; familia Qwen3.5) |
| Parametros totales | 4.326.350.848 (aprox. 4,3 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante SFT (supervised fine-tuning) sobre Qwen3.5-4B, un transformer denso de aproximadamente 4,3 mil millones de parametros. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados, mas alla de indicar que se trata de un SFT orientado a negociacion (tags: negotiation, bargaining, craigslist-bargain, sft). No se dispone de informacion sobre si hubo RLHF, DPO u otras fases de alineamiento posteriores.

La innovacion tecnica principal de esta publicacion es la propia cuantizacion: mradermacher ha generado cuantizaciones estaticas (no ponderadas/imatrix, segun indica el autor) en multiples precisiones, incluyendo un suplemento multimodal mmproj que sugiere que el modelo base Qwen3.5-4B podria tener capacidades de vision, aunque no se confirma en la informacion disponible. El repositorio ocupa 41,3 GB en total, lo que refleja la suma de todas las variantes GGUF mas los ficheros mmproj.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de negociacion multi-turno.
- Interpretacion del rol de comprador (buyer) en escenarios de regateo tipo Craigslist Bargain.
- Razonamiento sobre precios, ofertas y contraofertas dentro de una conversacion.
- Capacidad de mantener contexto conversacional a lo largo de varios turnos (longitud exacta de contexto no disponible).
- Soporte multimodal potencial segun la presencia de ficheros mmproj (no confirmado en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Simulacion de comprador en entornos de investigacion sobre negociacion: el modelo puede actuar como agente comprador en entornos tipo CraigslistBargain para evaluar estrategias de regateo o generar dialogos sinteticos de entrenamiento.
- Generacion de datos de negociacion para aumentar datasets: util para producir trayectorias de conversacion comprador-vendedor etiquetadas, gracias a su especializacion SFT en el dominio.
- Evaluacion de agentes vendedores: sirve como contraparte fija (comprador) contra la que probar modelos o heuristicas de venta en benchmarks de negociacion.
- Prototipado de asistentes de compra en marketplaces de segunda mano: el modelo puede sugerir ofertas y contraofertas en ingles dentro de un flujo conversacional acotado.
- Educacion y formacion en tecnicas de regateo: permite generar ejemplos de dialogos de negociacion realistas para materiales didacticos o simuladores.
- Investigacion en alineamiento y comportamiento estrategico: al ser un modelo pequeno y especializado, es adecuado para estudiar sesgos y estrategias emergentes en tareas de negociacion con recursos computacionales limitados.
- Despliegue en entornos con hardware modesto: gracias a las cuantizaciones Q4_K_S (2,7 GB) o Q4_K_M (2,9 GB), puede ejecutarse en portatiles y GPUs consumer para demos interactivas de regateo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,5 GB; Q3_K_L ~2,7 GB; IQ4_XS ~2,7 GB; Q4_K_S ~2,7 GB; Q4_K_M ~2,9 GB; Q5_K_S ~3,2 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB.
- Suplemento multimodal: mmproj-Q8_0 ~0,5 GB; mmproj-f16 ~0,8 GB (anadir a la VRAM del modelo si se usa vision).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060/4060 o superiores para Q5/Q6; RTX 4090, A100 o H100 no son necesarias dado el tamano del modelo, pero permiten mayor throughput y contextos mas largos.
- Cabe en GPU consumer: si, practicamente en todas las GPUs modernas con 4 GB o mas de VRAM en cuantizaciones Q4; en CPU tambien es viable con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa (requeririan el modelo base en safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-CraigslistBargain-Buyer-SFT-GGUF (este) | ~4,3 B | no disponible | Apache 2.0 | GGUF | Especializado en negociacion comprador, solo ingles |
| Qwen3.5-4B (base) | ~4,3 B | no disponible | no disponible | safetensors | Modelo generalista del que deriva; capacidades mas amplias pero sin especializacion en regateo |
| YuyangZhao/Qwen3.5-4B-CraigslistBargain-Buyer-SFT | ~4,3 B | no disponible | Apache 2.0 | safetensors | Version original sin cuantizar; misma especializacion, mayor VRAM requerida |
| Modelos de negociacion genericos (p. ej. fine-tunes sobre Llama o Mistral) | variable | variable | variable | variable | No disponible en la informacion proporcionada para comparacion directa |

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para el rol de comprador en negociacion tipo Craigslist Bargain; su rendimiento fuera de ese dominio sera previsiblemente pobre.
- Solo ingles: el campo language indica unicamente "en"; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se puede confirmar la ventana real de contexto, lo que limita el diseno de conversaciones largas.
- Riesgo de alucinacion: como todo modelo generativo pequeno, puede inventar precios, condiciones o argumentos no sustentados, especialmente fuera de distribucion.
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento sobre un unico dataset de negociacion puede heredar sesgos de estilo, genero o estrategia presentes en los datos.
- Cuantizaciones estaticas: el autor indica que las cuantizaciones ponderadas/imatrix no estan disponibles; las estaticas pueden degradar mas la calidad en precisiones bajas (Q2_K, Q3_K_S).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene verificar antes de produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, por lo que cualquier evaluacion en produccion debe hacerse con datos propios.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen3.5-4B-CraigslistBargain-Buyer-SFT-GGUF
- Modelo base original: https://huggingface.co/YuyangZhao/Qwen3.5-4B-CraigslistBargain-Buyer-SFT
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-4B-CraigslistBargain-Buyer-SFT-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
