# mradermacher/Zabibu-Fikra-2B-GGUF

## Resumen

Zabibu-Fikra-2B-GGUF es la version cuantizada en formato GGUF del modelo Zabibu Fikra Model 1 2B, desarrollado originalmente por Zabibu Technika y empaquetado para inferencia local por mradermacher. El modelo base se presenta como un transformer de tipo Gemma 4 orientado a tareas de razonamiento, modo de pensamiento y flujos agenticos, con soporte para ingles y suajili. Esta publicacion concreta ofrece un conjunto de cuantizaciones estaticas (de Q2_K a f16) mas suplementos multimodales mmproj, lo que permite ejecutarlo en hardware de consumo.

El dato de parametros es llamativo: aunque el nombre comercial indica "2B", los safetensors del modelo base declaran 4.647.450.147 parametros totales (aproximadamente 4,6 mil millones). Esta discrepancia entre el nombre y el recuento real conviene tenerla en cuenta al planificar memoria. El repositorio ocupa 49,6 GB en total por acumular todas las variantes de cuantizacion, aunque cada fichero individual pesa entre 3,1 y 9,4 GB.

Su relevancia actual reside en la combinacion de tres factores: licencia propia de Zabibu Technika (no estandar), soporte declarado de capacidades agenticas y de razonamiento, y una via de despliegue local via llama.cpp u Ollama gracias a los ficheros GGUF. Es un modelo de nicho, con solo 444 descargas y 2 likes en el momento de la consulta, lo que sugiere una adopcion todavia muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (segun tags del autor) |
| Parametros totales | 4.647.450.147 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles), sw (suajili) |
| Licencia | zabibu-technika-license (licencia propia, marcada como "other") |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El autor etiqueta el modelo base como "gemma4", lo que sugiere que parte de la familia Gemma de Google o reutiliza su arquitectura. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones. Tampoco se documenta el mecanismo de atencion, la estrategia de posicional encoding ni innovaciones tecnicas concretas mas alla de las etiquetas "reasoning", "thinking" y "agentic".

La model card del repositorio cuantizado es fundamentalmente operativa: describe los ficheros GGUF, su tamano y recomendaciones de uso, pero no aporta informacion sobre el proceso de entrenamiento del modelo original. Las cuantizaciones son estaticas (no imatrix); el autor remite a un repositorio separado (`Zabibu-Fikra-2B-i1-GGUF`) para las variantes ponderadas con imatrix, que suelen ofrecer mejor calidad a igual tamano.

## Capacidades

- Generacion de texto conversacional en ingles y suajili.
- Razonamiento y modo de pensamiento (etiquetas think), segun los tags del autor.
- Capacidades agenticas y de razonamiento multi-paso declaradas en los tags.
- Soporte multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica que el modelo base acepta entradas de vision ademas de texto.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues limitadas a los dos idiomas declarados (en, sw).

## Casos de uso

- Asistencia conversacional en suajili: el modelo declara soporte nativo de sw, un idioma con escasa cobertura en modelos abiertos, lo que lo hace util para atencion al cliente o chatbots orientados a Africa Oriental.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M de 3,5 GB, cabe en GPUs de 8 GB o incluso en CPU con llama.cpp, ideal para prototipos locales sin infraestructura cloud.
- Procesamiento de documentos con imagenes: los suplementos mmproj permiten alimentar capturas, formularios o diagramas junto con texto para tareas de extraccion o resumen.
- Flujos agenticos ligeros: los tags "agentic" y "reasoning" sugieren uso en pipelines de varios pasos donde el coste por token importa, aunque conviene validar el rendimiento real antes de produccion.
- Educacion y tutoria en ingles y suajili: generacion de explicaciones y material didactico en ambos idiomas con un modelo pequeno y desplegable offline.
- Investigacion sobre modelos de nicho: util como caso de estudio de cuantizacion GGUF, licencias no estandar y cobertura de idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~3,1 GB; Q4_K_M ~3,5 GB; Q6_K ~3,9 GB; Q8_0 ~5,1 GB; f16 ~9,4 GB. Anadir ~0,7-1,1 GB si se usa el suplemento mmproj para vision.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para las variantes mayores; A100/H100 solo si se busca throughput alto con muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6-8 GB de VRAM puede ejecutar Q4_K_M; las variantes Q8_0 y f16 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (via tags), y cualquier runtime compatible con GGUF. Para vision, usar los ficheros mmproj junto al modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Zabibu-Fikra-2B (este) | ~4,6 B (segun safetensors) | no disponible | en, sw | zabibu-technika-license | GGUF, safetensors |
| Gemma 2 2B | 2,6 B | 8K | multilingue | Gemma license | safetensors, GGUF |
| Qwen2.5 3B | 3,1 B | 32K | multilingue | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | 3,2 B | 128K | multilingue | Llama license | safetensors, GGUF |

La comparativa es aproximada: no hay benchmarks publicados de Zabibu-Fikra-2B que permitan una comparacion cuantitativa. Frente a alternativas como Qwen2.5 3B o Llama 3.2 3B, este modelo ofrece soporte nativo de suajili y capacidades multimodales declaradas, pero parte con desventajas claras en transparencia (sin benchmarks), licencia (propietaria) y comunidad (444 descargas). El recuento real de parametros (~4,6 B) es superior al que sugiere el nombre, lo que lo situa mas cerca de modelos de 4-5 B en requisitos de memoria.

## Limitaciones y advertencias

- Discrepancia entre el nombre "2B" y los 4,6 B declarados en safetensors: planificar memoria segun el recuento real, no segun el nombre.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en razonamiento, codigo o matematicas.
- Licencia propia (zabibu-technika-license): es imprescindible revisar los terminos antes de uso comercial; no es una licencia open source estandar.
- Cobertura linguistica limitada a ingles y suajili; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado por la falta de evaluaciones publicas.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones largas o documentos extensos.
- Adopcion muy baja (444 descargas, 2 likes): escasa comunidad, pocos reportes de uso real y menor probabilidad de correcciones.
- Las cuantizaciones son estaticas; para mejor calidad a igual tamano, considerar las variantes imatrix del repositorio i1.
- El soporte de tool calling y agentes se basa en tags del autor, no en documentacion tecnica verificable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zabibu-Fikra-2B-GGUF
- Modelo base: https://huggingface.co/zabibutechnika/Fikra-Model-1-2B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Zabibu-Fikra-2B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Zabibu-Fikra-2B-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
