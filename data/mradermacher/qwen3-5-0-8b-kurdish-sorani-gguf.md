# mradermacher/Qwen3.5-0.8B-Kurdish-Sorani-GGUF

## Resumen

Qwen3.5-0.8B-Kurdish-Sorani-GGUF es la version cuantizada en formato GGUF del modelo SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani, un ajuste fino del modelo base Qwen3.5 de 0,8B de parametros orientado al kurdo sorani (central kurdish, codigo ISO ckb). El trabajo de cuantizacion lo firma mradermacher, un prolífico generador de cuantizaciones GGUF de la comunidad, que publica los pesos en 13 variantes de precision (desde Q2_K hasta f16) mas dos ficheros mmproj para el componente multimodal.

El modelo base parte de la familia Qwen3.5 de Alibaba y ha sido sometido a un pipeline de tres fases: continued pre-training (CPT) sobre el dataset SoftMaxRD/kurdish-sorani-tier-c, supervised fine-tuning (SFT) y DPO. Con 752.393.024 parametros reales en safetensors, se posiciona como un modelo pequeno, desplegable en hardware muy modesto, especializado en una lengua de bajos recursos donde los modelos generalistas rinden mal.

Su relevancia practica es doble: por un lado cubre kurdo sorani con licencia Apache 2.0, algo poco habitual en modelos de este tamano; por otro, los quants GGUF permiten ejecutarlo en CPU, en navegador (los tags mencionan browser-llm y wasm) y en GPUs de gama de entrada, lo que lo hace util para despliegues edge y para investigacion linguistica en comunidades kurdoparlantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), no disponible el detalle exacto |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | kurdo sorani (ckb), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con aproximadamente 0,75 mil millones de parametros. El autor del modelo base (SoftMaxRD) aplica un pipeline de tres etapas documentado en los tags: continued pre-training sobre el dataset SoftMaxRD/kurdish-sorani-tier-c, seguido de SFT y de optimizacion por preferencias con DPO. Esta combinacion CPT + SFT + DPO es la estrategia habitual para adaptar modelos multilingues generalistas a lenguas de bajos recursos: el CPT incorpora vocabulario y estructuras del sorani, el SFT ensena el formato conversacional y el DPO alinea el estilo de respuesta.

La cuantizacion la realiza mradermacher con el toolchain estandar de llama.cpp. La model card indica explicitamente que no se han generado cuantizaciones ponderadas con imatrix (weighted/imatrix quants) en el momento de la publicacion; solo estan disponibles las estaticas. La presencia de ficheros mmproj (multi-modal supplement) sugiere que el modelo base incorpora un componente de vision, aunque la model card no detalla su arquitectura ni su resolucion de entrada.

## Capacidades

- Generacion de texto conversacional en kurdo sorani e ingles, con formato de chat multi-turno.
- Capacidades multilingues limitadas a los dos idiomas declarados (ckb y en); no se documenta soporte para otros idiomas.
- Posible soporte multimodal (vision) por la presencia de ficheros mmproj, aunque no se detalla en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking ni etiquetas think.
- Compatible con endpoints (tag endpoints_compatible) y con despliegue en navegador via WebAssembly (tags browser-llm, wasm).

## Casos de uso

- Atencion al cliente en kurdo sorani: el modelo puede gestionar conversaciones multi-turno en ckb con un coste de inferencia minimo gracias a sus 0,75B de parametros, adecuado para chatbots de bajo volumen en webs de servicios kurdos.
- Traduccion asistida kurdo sorani - ingles: util para pre-traducir documentos administrativos o periodisticos antes de la revision humana, dado que el modelo ha sido entrenado especificamente en ambos idiomas.
- Generacion de contenido editorial en sorani: redaccion de resumenes, articulos breves o publicaciones en redes para medios kurdos, con la ventaja de que el modelo corre en local y evita enviar datos a APIs externas.
- Educacion y aprendizaje de idiomas: ejercicios de practica conversacional y correccion de textos en sorani para estudiantes, desplegable en un portatil o incluso en el navegador.
- Investigacion linguistica: generacion de corpus sinteticos y evaluacion de fenomenos morfologicos del sorani, ya que el modelo es pequeno y reproducible en hardware de laboratorio.
- Despliegue edge y offline: integracion en aplicaciones de escritorio o moviles mediante llama.cpp u Ollama, para zonas con conectividad limitada o requisitos de privacidad estrictos.
- Prototipado rapido de asistentes conversacionales: con quants Q4_K_M de 0,6 GB, sirve como baseline para validar pipelines RAG o de dialogo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 0,9 GB (Q8_0); f16 requiere 1,6 GB. Los ficheros mmproj anaden 0,2-0,3 GB si se usa el componente multimodal.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; RTX 3060, RTX 4060, GTX 1650 o superiores son suficientes. En A100 o H100 el modelo esta sobredimensionado para el hardware.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y despliegue en navegador via WebAssembly (tags browser-llm, wasm). Compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Kurdish-Sorani (este) | 752M | no disponible | ckb, en | Apache 2.0 | GGUF, safetensors |
| Qwen3.5-0.8B base | ~0,8B | no disponible | multilingue | Apache 2.0 | safetensors, GGUF |
| Otros ajustes kurdo sorani de la comunidad | no disponible | no disponible | ckb | variable | variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste frente a alternativas de la misma categoria; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de 0,75B de parametros: capacidad de razonamiento y conocimiento factual limitados en comparacion con modelos de 7B o superiores.
- Riesgo de alucinacion elevado en temas especializados, especialmente fuera del dominio kurdo sorani.
- Cobertura linguistica restringida a ckb y en; no se garantiza un comportamiento correcto en otros idiomas.
- Longitud de contexto no documentada; conviene verificar experimentalmente el limite real antes de usarlo en produccion.
- No hay cuantizaciones imatrix disponibles, lo que puede penalizar la calidad en los quants mas agresivos (Q2_K, Q3_K_S).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener terminos adicionales que conviene revisar en su repositorio original.
- El soporte multimodal (mmproj) no esta documentado en la model card; su funcionamiento y calidad no estan garantizados.
- No se documentan evaluaciones de sesgo; al entrenarse sobre un dataset especifico (kurdish-sorani-tier-c) puede heredar sesgos de su composicion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-0.8B-Kurdish-Sorani-GGUF
- Modelo base: https://huggingface.co/SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani
- Dataset de entrenamiento: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-0.8B-Kurdish-Sorani-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
