# mradermacher/MedReason-SFT-llama-GGUF

## Resumen

MedReason-SFT-llama-GGUF es la version cuantizada en formato GGUF del modelo ferrazzipietro/MedReason-SFT-llama, un fine-tuning de un modelo Llama de 8.030 millones de parametros orientado al razonamiento y conocimiento biomedico. La cuantizacion la ha realizado el usuario de Hugging Face mradermacher, que publica de forma sistematica conversiones de modelos a GGUF para su uso con llama.cpp y herramientas compatibles.

El modelo base resuelve el problema de disponer de un asistente especializado en dominio medico que pueda ejecutarse en hardware modesto mediante cuantizacion por debajo de 16 bits. El repo ofrece 12 variantes de cuantizacion, desde Q2_K (3,3 GB) hasta f16 (16,2 GB), cubriendo desde entornos con poca VRAM hasta despliegues de calidad maxima.

Su relevancia practica radica en que combina un modelo de 8B con especializacion sanitaria y una distribucion en GGUF que permite ejecutarlo en GPU de consumo y CPU, algo especialmente util en entornos clinicos o de investigacion con requisitos de privacidad que impiden enviar datos a APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (deducida del nombre del modelo; detalles especificos no disponibles) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (12 archivos, de 3,3 GB a 16,2 GB) |

## Arquitectura y entrenamiento

Se trata de un modelo de 8.030 millones de parametros derivado de ferrazzipietro/MedReason-SFT-llama, a su vez basado en la familia Llama. La model card del repositorio GGUF no documenta la arquitectura interna, la longitud de contexto ni los detalles del proceso de entrenamiento del modelo original. Por el nombre y el origen se infiere un fine-tuning supervisado (SFT) del modelo Llama llevado a cabo por el autor ferrazzipietro, con especializacion en razonamiento dentro del ambito biomedico.

La innovacion de este repositorio concreto es la distribucion: mradermacher ha convertido el modelo a formato GGUF con quantizacion estatica (convert_type: hf), ofreciendo 12 niveles. No se han publicado cuantizaciones ponderadas ni con imatrix por el momento. El repositorio ocupa 71,8 GB en total al alojar todas las variantes.

## Capacidades

- Generacion de texto conversacional en ingles (tag conversational).
- Razonamiento especializado en conocimiento y preguntas de dominio medico, al ser un fine-tuning de MedReason.
- Comprension de instrucciones de tipo chat multi-turno.
- Inferencia local mediante llama.cpp, Ollama, LM Studio y otras herramientas compatibles con GGUF.
- Compatible con endpoints desplegados por frameworks que consumen GGUF (tag endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling ni agents en la informacion disponible.

## Casos de uso

- Asistente de apoyo a la formacion medica: el modelo puede responder preguntas de razonamiento clinico y explicar conceptos biomedicos a estudiantes, ejecutandose en local en un portatil con GPU de 8-12 GB gracias a las cuantizaciones Q4.
- Triage inicial en entornos con requisitos de privacidad: al ejecutarse on-premise con llama.cpp no se envian datos de pacientes a ningun proveedor externo, lo que reduce riesgo de cumplimiento normativo.
- Analisis de literatura biomedica: el modelo puede resumir y razonar sobre resumenes de articulos introducidos por el usuario, siempre que quepan en la ventana de contexto (no documentada).
- Prototipado de aplicaciones de salud en investigacion: permite validar prompts de razonamiento medico sin coste de API y con control total sobre version y cuantizacion.
- Sistemas de ayuda a la redaccion de informes tecnicos o divulgativos en ciencias de la salud: generacion de borradores que un profesional revisa, evitando dependencia de servicios en la nube.
- Evaluacion comparativa de tecnicas de cuantizacion: las 12 variantes ofrecidas (de Q2_K a f16) permiten medir el compromiso entre tamano, velocidad y calidad en tareas medicas, algo util para investigadores de compresion.
- Despliegues edge en hardware limitado: la variante Q2_K (3,3 GB) entra en placas con 4 GB de VRAM o incluso en CPU con 4 GB de RAM, adecuada para demos aisladas.
- Chatbot de apoyo con libreria biomedica interna: en una aplicacion web corporativa, el modelo puede desplegarse con llama.cpp server o Ollama y responder consultas cortas de personal formado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas una pequeña sobrecarga por la cache KV. De 3,5 GB (Q2_K) a 16,5 GB (f16).
- Cabe en GPU de consumo: si. Q2_K/Q3 (~3,3-4,4 GB) caben en GPU con 4-6 GB (p. ej. RTX 3050, GTX 1660); Q4_K_S/Q4_K_M (~4,8-5 GB) en GPU de 6-8 GB (RTX 3060, RTX 4060, RTX 2070); Q5/Q6 (~5,7-6,7 GB) en 8 GB; Q8_0 (~8,6 GB) en 10-12 GB; f16 (~16,2 GB) requiere 16-24 GB.
- GPU recomendadas: RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A10, L4 o A100 para las variantes de mayor precision.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier servidor que consuma GGUF. El tag endpoints_compatible indica compatibilidad con servicios de inferencia desplegados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MedReason-SFT-llama-GGUF | 8,03 B | No disponible | Ingles | No disponible | GGUF |
| ferrazzipietro/MedReason-SFT-llama (original) | 8,03 B (inferido) | No disponible | Ingles | No disponible | Pesos HF (safe tensors, no confirmado) |
| Otros GGUF medicos de ~8B (p. ej. BioMistral-7B en GGUF) | 7-8 B | Tipicamente 4K-32K segun variante | Ingles y multilingue parcial | Apache 2.0 (BioMistral) | GGUF |
| Llama-3.1-8B-Instruct (GGUF) | 8 B | 128K | Multilingue | Llama 3.1 Community License | GGUF |

La comparativa concreta con otros modelos medicos GGUF no se puede verificar con los datos aportados; las filas de BioMistral y Llama-3.1-8B se incluyen como referencia cualitativa de categoria.

## Limitaciones y advertencias

- No se proporciona la licencia del modelo original ni de la cuantizacion; es imprescindible verificarla en el repositorio base ferrazzipietro/MedReason-SFT-llama antes de usarlo en produccion o con fines comerciales.
- Modelo solo en ingles; la generacion en castellano no esta garantizada ni evaluada.
- Longitud de contexto no documentada; los casos de uso con historiales largos o documentos extensos requieren verificacion previa.
- Un modelo de 8B especializado en dominio medico puede alucinar con seguridad en recomendaciones clinicas. No debe usarse como sustituto de criterio profesional ni como diagnostico automatizado.
- Las cuantizaciones por debajo de Q4 (Q2_K, Q3_*) degradan notablemente la calidad y pueden producir errores de razonamiento. mradermacher marca Q3_K_M como "lower quality".
- No hay datos de benchmarks publicados que respalden el rendimiento en tareas medicas especificas; las cifras del modelo original (si existen) habria que consultarlas en su propia model card.
- Repo con 12 variantes en 71,8 GB: el usuario debe descargar solo la variante necesaria para evitar consumo innecesario de ancho de banda y almacenamiento.
- No hay cuantizaciones imatrix/ponderadas disponibles por el momento segun el autor.
- Los sesgos de genero, etnicos o de otro tipo inherentes al corpus de entrenamiento no estan documentados en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/MedReason-SFT-llama-GGUF
- Modelo base: https://huggingface.co/ferrazzipietro/MedReason-SFT-llama
- Pagina de vista general de cuantizaciones del autor: https://hf.tst.eu/model#MedReason-SFT-llama-GGUF
- Peticiones y FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- README de TheBloke usado como referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
