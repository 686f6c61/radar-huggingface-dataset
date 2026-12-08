# mradermacher/Ultimate-OCR-v3-GGUF

## Resumen

Ultimate-OCR-v3-GGUF es la version cuantizada en formato GGUF del modelo Ultimate-OCR-v3, publicado por el usuario Lucasgitguy-co y convertido a GGUF por mradermacher. Se trata de un modelo especializado en reconocimiento optico de caracteres (OCR) construido sobre una base de la familia Qwen 3.5, segun la etiqueta `qwen3.5` de la model card, con aproximadamente 752 millones de parametros totales. Su proposito es extraer texto estructurado de imagenes de documentos, formularios y capturas, y el autor lo ha ajustado con el dataset FUNSD (nielsr/funsd), orientado a comprension de formularios escaneados.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia gama de cuantizaciones (desde Q2_K hasta f16, pasando por IQ4_XS y Q8_0), lo que permite ejecutarlo en hardware modesto, incluidas GPU de consumo. Al estar en formato GGUF, es compatible con llama.cpp y sus derivados (Ollama, LM Studio), y el repo incluye los ficheros `mmproj` necesarios para el procesamiento multimodal de imagenes.

No obstante, conviene senalar que el modelo cuenta con cero descargas y cero likes en el momento de la consulta, esta creado en diciembre de 2026 y solo declara soporte para ingles. Es, por tanto, una publicacion reciente y poco validada por la comunidad, cuyo rendimiento real no esta documentado con benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen 3.5, segun etiqueta de la model card) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para el componente multimodal); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion estatica del modelo base Lucasgitguy-co/Ultimate-OCR-v3, que a su vez se apoya en una arquitectura de la familia Qwen 3.5, segun la etiqueta declarada. Se trata de un modelo multimodal: el repositorio incluye ficheros `mmproj` (proyector multimodal) en f16 y Q8_0, lo que confirma que el modelo procesa entrada de imagen ademas de texto. El tamano de 752 millones de parametros corresponde al componente de lenguaje; el proyector visual se distribuye por separado.

La informacion sobre el entrenamiento es muy limitada. La model card solo declara el uso del dataset nielsr/funsd, un corpus de formularios escaneados anotados para comprension de documentos, lo que sugiere un ajuste fino orientado a la extraccion de campos y texto en formularios. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Las cuantizaciones son estaticas (no ponderadas ni con imatrix), segun indica el propio autor.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos y formularios escaneados.
- Extraccion de texto estructurado y comprension de campos en formularios, gracias al ajuste con FUNSD.
- Procesamiento multimodal: acepta entrada de imagen mediante los ficheros mmproj incluidos.
- Generacion de texto conversacional (la model card lo etiqueta como `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue como servicio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision avanzada o audio: no documentado mas alla del procesamiento de imagen para OCR.

## Casos de uso

- Digitalizacion de formularios escaneados: el modelo, ajustado con FUNSD, puede extraer pares clave-valor de formularios administrativos y bancarios, convirtiendo documentos en papel en datos estructurados.
- Automatizacion de entrada de datos en back-office: integrado en un pipeline que recibe imagenes de facturas o solicitudes y devuelve texto para su volcado en un ERP o base de datos.
- Procesamiento de documentos en local: al disponer de cuantizaciones de 0,5 a 0,9 GB, puede ejecutarse en portatiles o equipos sin GPU dedicada mediante llama.cpp u Ollama, util para entornos con requisitos de privacidad.
- Extraccion de texto en aplicaciones de archivo y gestion documental: indexacion de documentos escaneados para motores de busqueda internos, aprovechando la salida de texto del modelo.
- Prototipado rapido de soluciones OCR: gracias a la licencia Apache 2.0 y a la variedad de cuantizaciones, sirve para validar flujos de OCR antes de invertir en modelos mayores.
- Despliegue en el borde (edge): las versiones Q4_K_S o Q4_K_M (0,6 GB) permiten ejecutar OCR en dispositivos con recursos limitados, como mini-PC o Raspberry Pi con suficiente RAM, para tareas de captura de documentos in situ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB para cuantizaciones Q2_K a Q4_K_M; 0,7 GB para Q5/Q6; 0,9 GB para Q8_0; 1,6 GB para f16. Hay que sumar el proyector multimodal (0,2-0,3 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para servidores, A100 o H100 no son necesarias dado el tamano, pero permitirian alto throughput por lotes.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en CPU gracias al formato GGUF.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada. Para el modelo base en transformers, vLLM o TGI serian opciones, aunque no se confirman en la informacion.
- Latencia y throughput estimados: no disponibles. Dado el tamano reducido, se espera baja latencia en GPU de consumo, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ultimate-OCR-v3-GGUF | 752 M | no disponible | en | Apache 2.0 | GGUF | Especializado en OCR de formularios (FUNSD) |
| Qwen2.5-VL-3B | 3 B (aprox.) | no disponible en esta ficha | multilingue | Apache 2.0 | safetensors, GGUF | Modelo multimodal generalista de mayor tamano |
| Donut (base) | ~200 M | no disponible | en | MIT | safetensors | OCR de documentos de referencia, sin cuantizaciones GGUF oficiales |

La comparativa con alternativas concretas es limitada porque la informacion proporcionada no incluye datos de rendimiento del modelo ni de sus competidores. Las cifras de los modelos alternativos son orientativas y no provienen de la busqueda realizada.

## Limitaciones y advertencias

- Modelo practicamente sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de evidencia externa sobre su calidad.
- Solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Entrenado o ajustado con un unico dataset (FUNSD), lo que puede limitar su generalizacion a otros tipos de documentos fuera del dominio de formularios.
- Riesgo de alucinacion y de errores de transcripcion inherente a los modelos de lenguaje; en OCR, esto puede traducirse en texto inventado o campos mal extraidos.
- No se documentan sesgos conocidos, pero al derivar de un modelo base de proposito general pueden persistir sesgos de ese modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Lucasgitguy-co/Ultimate-OCR-v3 y de la familia Qwen 3.5 subyacente.
- Las cuantizaciones son estaticas (sin imatrix), por lo que las versiones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la precision del OCR.
- No hay informacion sobre longitud de contexto, lo que dificulta planificar el procesamiento de documentos de muchas paginas.
- Fecha de creacion futura (diciembre de 2026) y metadatos escasos: conviene tratar la ficha como provisional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ultimate-OCR-v3-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Pagina de descargas del autor: https://hf.tst.eu/model#Ultimate-OCR-v3-GGUF
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
