# mradermacher/Kotoba-1.0-Quark-GGUF

## Resumen

Kotoba-1.0-Quark es un modelo de lenguaje de 31,8 millones de parametros entrenado desde cero (from-scratch) por el usuario Spasy7h, especializado en la generacion de cuentos infantiles en ruso. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware muy modesto, incluidos dispositivos de bajos recursos o incluso CPU.

El modelo se enmarca en la categoria de modelos "tiny" (menos de 100 millones de parametros) y esta disenado especificamente para una tarea acotada: la generacion de relatos para ninos en idioma ruso, usando como base de entrenamiento el dataset `cointegrated/taiga_stripped_proza`. Su relevancia actual radica en que demuestra que es posible entrenar modelos utiles desde cero para dominios muy especificos con un coste computacional minimo, y que las cuantizaciones GGUF de mradermacher facilitan su despliegue en entornos donde no cabe un modelo mayor.

La version GGUF ocupa apenas 0,3 GB en el repositorio e incluye cuantizaciones desde Q2_K hasta f16, lo que lo hace adecuado para pruebas de concepto, investigacion educativa y despliegues embebidos donde el tamano y el consumo de recursos son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo llama, segun tags) |
| Parametros totales | 31.842.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un transformer de tipo llama entrenado desde cero, con aproximadamente 31,8 millones de parametros. El modelo base (Spasy7h/Kotoba-1.0-Quark) se entreno sobre el dataset `cointegrated/taiga_stripped_proza`, un corpus de prosa en ruso, con el objetivo declarado de generar cuentos infantiles. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado.

La unica innovacion tecnica documentada es la publicacion de cuantizaciones estaticas en formato GGUF por parte de mradermacher. El autor de las cuantizaciones senala que no hay disponibles cuantizaciones ponderadas con imatrix en el momento de la publicacion, y que las cuantizaciones IQ pueden ser preferibles a las no-IQ de tamano similar. No se documentan innovaciones arquitectonicas como atencion lineal, decodificacion especulativa o modos de razonamiento.

## Capacidades

- Generacion de texto en ruso, orientada a prosa narrativa y cuentos infantiles.
- Conversacion basica (el tag `conversational` sugiere soporte de dialogos simples).
- Generacion de historias cortas y relatos con estructura narrativa sencilla.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ruso; no se declaran otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de cuentos infantiles en ruso: el modelo esta entrenado especificamente sobre prosa rusa y orientado a relatos para ninos, por lo que puede producir historias cortas para aplicaciones de lectura infantil o ludotecas digitales.
- Prototipado de chatbots narrativos: gracias a su tamano minimo y a las cuantizaciones GGUF, permite iterar rapidamente en el diseno de asistentes conversacionales de dominio acotado sin infraestructura GPU.
- Educacion e investigacion: sirve como caso de estudio de entrenamiento from-scratch de modelos tiny, util para cursos de machine learning y experimentos de tokenizacion sobre corpus rusos.
- Despliegue en dispositivos embebidos: con cuantizaciones de 0,1 GB, puede ejecutarse en Raspberry Pi, moviles o navegadores mediante llama.cpp, para demos de generacion de texto offline.
- Generacion de contenido de relleno en pruebas: util para pruebas de integracion de pipelines de NLP en ruso donde se necesita un modelo ligero que produzca texto plausible sin coste de API.
- Filtrado y aumento de datos: puede emplearse para generar variaciones de cuentos o frases en ruso en tareas de data augmentation para entrenar modelos mayores o clasificadores de texto infantil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; la version f16 requiere aproximadamente 0,2 GB y las cuantizaciones Q4 rondan los 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria, incluidas GTX 1050, RTX 3050 o integradas modernas; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo actual e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput: no disponibles; por el tamano, se espera inferencia en tiempo real incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kotoba-1.0-Quark (este) | 31,8 M | no disponible | ru | Apache 2.0 | GGUF, safetensors |
| Modelos tiny de proposito general (p. ej. variantes <100M) | variable | variable | multilingue | variable | variable |
| Modelos de cuentos infantiles en ruso | no disponible | no disponible | ru | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria; los datos de rendimiento de modelos comparables no estan publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 31,8 millones de parametros: la coherencia en textos largos sera limitada y es probable que pierda el hilo narrativo en generaciones extensas.
- Entrenado exclusivamente en ruso: no se espera un rendimiento util en castellano ni en otros idiomas.
- Riesgo elevado de alucinacion y de repeticiones, habitual en modelos tiny entrenados sobre corpus acotados.
- No hay informacion sobre sesgos del dataset de entrenamiento (`cointegrated/taiga_stripped_proza`), por lo que se recomienda auditar las salidas antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad o adecuacion del modelo.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.
- No se documentan limitaciones de contexto especificas porque la longitud de contexto no esta disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kotoba-1.0-Quark-GGUF
- Modelo base: https://huggingface.co/Spasy7h/Kotoba-1.0-Quark
- Dataset de entrenamiento: https://huggingface.co/datasets/cointegrated/taiga_stripped_proza
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Kotoba-1.0-Quark-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
