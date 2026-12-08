# mradermacher/MobiusDM-v2-Pro-4B-GGUF

## Resumen

MobiusDM-v2-Pro-4B-GGUF es la version cuantizada en formato GGUF del modelo MobiusDM-v2-Pro-4B, desarrollado originalmente por MobiusQuant y empaquetado por mradermacher, un conocido publicador de cuantizaciones estaticas para llama.cpp. El modelo base es un transformer de 4.022.468.096 parametros (aproximadamente 4B) orientado a finanzas cuantitativas, series temporales y datos OHLCV de mercados de criptomonedas, con capacidades multimodales y un modo de razonamiento profundo ("deep-think").

El modelo se presenta como una especializacion sobre una arquitectura de la familia Qwen3 (indicada en los tags de la model card), enfocada en el analisis de datos financieros y macroeconomicos de Bitcoin. Soporta los idiomas chino e ingles y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que el repositorio GGUF facilita el despliegue local del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo especialmente util para analistas cuantitativos que necesitan ejecutar inferencia sobre datos de mercado sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags de la model card) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no aporta detalles sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base. Los tags indican que se trata de un modelo de la familia Qwen3 con capacidades multimodales (procesamiento de series temporales y datos OHLCV), orientado a finanzas cuantitativas y con un modo de razonamiento profundo ("deep-think"). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La informacion disponible sobre el proceso de cuantizacion si es concreta: mradermacher ha generado cuantizaciones estaticas (sin imatrix ni weighted quants en el momento de la publicacion) con `quantize_version: 2` y `output_tensor_quantised: 1`, lo que indica que los tensores de salida tambien han sido cuantizados. El modelo base se convirtio desde formato Hugging Face (`convert_type: hf`) antes de aplicar la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento especializado en dominios financieros y de mercados de criptomonedas.
- Procesamiento de series temporales y datos OHLCV (apertura, maximo, minimo, cierre, volumen) segun los tags del modelo.
- Capacidades multimodales declaradas en los tags, aunque no se detalla que modalidades concretas cubre.
- Modo de razonamiento profundo ("deep-think") para tareas de analisis multi-paso.
- Soporte de conversacion multi-turno (tag `conversational`).
- Idiomas: chino e ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de series temporales de Bitcoin: el modelo puede procesar secuencias OHLCV y generar interpretaciones o resumenes de la evolucion del precio, aprovechando su especializacion declarada en datos de mercado.
- Investigacion cuantitativa local: un analista puede ejecutar el modelo en su propia maquina con llama.cpp para explorar hipotesis sobre datos macro y de cripto sin enviar datos sensibles a servicios externos.
- Generacion de informes macro-financieros: dado su enfoque en "btc-macro", puede redactar resumenes narrativos a partir de indicadores economicos y de mercado introducidos en el prompt.
- Prototipado de asistentes financieros: su naturaleza conversacional permite construir chatbots de analisis de mercado en ingles o chino para entornos de prueba.
- Educacion y formacion: util para demostrar tecnicas de razonamiento multi-paso aplicadas a dominios financieros en cursos o talleres.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (2,6 GB) permiten ejecutar el modelo en portatiles con GPU modesta o incluso en CPU, facilitando experimentos de bajo coste.
- Analisis exploratorio de datos de mercado con razonamiento explicito: el modo "deep-think" puede emplearse para obtener cadenas de razonamiento sobre decisiones de inversion hipoteticas, siempre con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,8 GB; Q4_K_M ~2,6 GB; Q6_K ~3,4 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para cuantizaciones Q4-Q8; para f16 se recomienda 12 GB o mas (RTX 4070 Ti, RTX 4080). En entornos de servidor, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 6 GB o mas usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama (tras importar el GGUF), LM Studio, y servidores compatibles con GGUF. vLLM y TGI no son la via natural para este formato, aunque el modelo base en safetensors podria servirse con ellos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MobiusDM-v2-Pro-4B-GGUF | ~4B | no disponible | Apache 2.0 | GGUF | Especializado en finanzas cuantitativas y cripto |
| Qwen3-4B (referencia de familia) | ~4B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista de la misma familia base |
| Otros modelos financieros de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparaciones publicadas en la informacion |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card del repositorio GGUF es una plantilla de cuantizacion y no documenta sesgos, datos de entrenamiento ni evaluaciones del modelo base.
- Riesgo de alucinacion elevado en un dominio como el financiero, donde las afirmaciones incorrectas pueden tener consecuencias economicas; se requiere supervision humana en cualquier uso relacionado con decisiones de inversion.
- Idiomas limitados a chino e ingles; no se garantiza un rendimiento adecuado en castellano.
- No se especifica la longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de documentacion sobre procedencia de datos y evaluaciones dificulta una validacion rigurosa en produccion.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion de la comunidad.
- No hay informacion sobre soporte de tool calling ni capacidades de agente, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MobiusDM-v2-Pro-4B-GGUF
- Modelo base: https://huggingface.co/MobiusQuant/MobiusDM-v2-Pro-4B
- Pagina de descargas del publicador: https://hf.tst.eu/model#MobiusDM-v2-Pro-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
