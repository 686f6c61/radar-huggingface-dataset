# mradermacher/BabyHercules-4x150M-GGUF

## Resumen

BabyHercules-4x150M-GGUF es la version cuantizada en formato GGUF del modelo BabyHercules-4x150M, un merge de tipo frankenmoe construido a partir de cuatro instancias del modelo base mahiatlinux/BabyHercules-150M. Lo publica mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad, y esta pensado para su uso con llama.cpp y derivados. El modelo original se genera mediante mergekit y lazymergekit, combinando cuatro copias de un transformer de aproximadamente 150 millones de parametros en una arquitectura MoE con 411,36 millones de parametros totales.

El interes de este modelo es practico: permite experimentar con arquitecturas MoE de muy bajo coste computacional y ejecutar inferencia en hardware muy modesto, incluso en CPU, gracias a las cuantizaciones que van desde 0,3 GB (Q2_K) hasta 0,9 GB (f16). No es un modelo de proposito general de alta calidad, sino una pieza de experimentacion y pruebas de infraestructura.

La licencia Apache 2.0 y el soporte unicamente del idioma ingles limitan su alcance, pero lo hacen util para validar pipelines de despliegue, comparar tecnicas de cuantizacion y estudiar el comportamiento de merges frankenmoe en entornos con recursos restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (frankenmoe, merge de 4x BabyHercules-150M) |
| Parametros totales | 411.360.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo original en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo es un merge de tipo frankenmoe generado con mergekit y lazymergekit, que combina cuatro instancias del modelo base mahiatlinux/BabyHercules-150M en una unica arquitectura de mezcla de expertos. Este tipo de merge no entrena el modelo desde cero, sino que reutiliza los pesos de los modelos de origen y los reorganiza en una estructura MoE, de modo que cada token se enruta a un subconjunto de expertos. El resultado es un modelo con 411,36 millones de parametros totales, aunque no se dispone de informacion sobre cuantos parametros se activan por token ni sobre el numero exacto de expertos activos.

No hay informacion publicada sobre el dataset de entrenamiento, el numero de tokens procesados, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Al tratarse de un merge, el conocimiento procede de los modelos de origen, no de un entrenamiento adicional. La aportacion de mradermacher se limita a la conversion y cuantizacion a GGUF, no al desarrollo del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de tipo chat.
- Razonamiento basico y respuesta a preguntas simples, limitado por el tamano del modelo.
- No hay evidencia de soporte de tool calling ni de function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- Soporte multilingue practicamente nulo: solo ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking).
- Compatible con endpoints de inferencia que aceptan formato GGUF.

## Casos de uso

- Pruebas de infraestructura de despliegue: sirve para validar pipelines con llama.cpp, Ollama o servidores compatibles antes de migrar a modelos mayores, gracias a su reducido tamano (0,3-0,9 GB).
- Experimentacion con arquitecturas MoE: util para investigadores que quieran estudiar el comportamiento de merges frankenmoe en un modelo de bajo coste y comparar el enrutamiento de expertos.
- Inferencia en CPU y dispositivos de bajos recursos: al caber en menos de 1 GB, se puede ejecutar en Raspberry Pi, portatiles antiguos o contenedores sin GPU.
- Educacion y demostraciones: adecuado para talleres y clases donde se explique el funcionamiento de GGUF, la cuantizacion y los formatos de pesos sin requerir hardware especializado.
- Benchmarking de tecnicas de cuantizacion: permite comparar la perplejidad y la calidad entre Q2_K, IQ3, Q4_K y Q8_0 sobre un mismo modelo base.
- Prototipado rapido de chatbots de dominio muy acotado en ingles, siempre que la calidad no sea critica y se acepte un alto riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,3 y 0,5 GB para cuantizaciones Q2 a Q5; 0,9 GB para f16. La inferencia puede ejecutarse integramente en RAM de sistema.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo, incluida la gama integrada, y en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF y, para los pesos originales, transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BabyHercules-4x150M-GGUF | 411,36 M | no disponible | apache-2.0 | GGUF | Merge frankenmoe, solo ingles |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | apache-2.0 | safetensors, GGUF | Transformer denso, mas calidad, mas recursos |
| Qwen2-0.5B | 0,5 B | 32.768 tokens | apache-2.0 | safetensors, GGUF | Multilingue, mejor rendimiento general |
| SmolLM-135M | 135 M | 2.048 tokens | apache-2.0 | safetensors, GGUF | Denso, muy ligero, solo ingles |

La comparativa se basa en caracteristicas publicas de cada modelo; no se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de muy pequeno tamano: alta probabilidad de alucinaciones, incoherencias y errores factuales, especialmente en tareas de razonamiento.
- Solo soporta ingles; no es adecuado para produccion en castellano ni en otros idiomas.
- Al ser un merge frankenmoe sin entrenamiento posterior, la calidad puede ser irregular y depende enteramente de los modelos de origen.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar conversaciones largas con garantias.
- No se ha verificado soporte de tool calling ni de agentes; no debe asumirse en produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad del modelo hace desaconsejable su uso en entornos productivos reales.
- Las cuantizaciones de baja precision (Q2_K, IQ3) degradan aun mas la calidad; para evaluacion seria se recomienda Q6_K o Q8_0.
- No hay informacion sobre sesgos especificos, pero al derivar de modelos en ingles puede heredar sesgos de sus datos de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/BabyHercules-4x150M-GGUF
- Modelo base (merge): https://huggingface.co/mahiatlinux/BabyHercules-4x150M
- Modelo de origen: https://huggingface.co/mahiatlinux/BabyHercules-150M
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#BabyHercules-4x150M-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
