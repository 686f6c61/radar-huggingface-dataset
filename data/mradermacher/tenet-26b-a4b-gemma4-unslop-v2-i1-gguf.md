# mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por mr-andrey-isachenko y cuantizado en formato GGUF por mradermacher. Con aproximadamente 25.230 millones de parametros totales y una designacion "A4B" que indica unos 4.000 millones de parametros activos por token, el modelo se construye sobre una base derivada de la familia Gemma 4 y ha sido afinado con tecnicas de GRPO (Group Relative Policy Optimization) sobre datasets propios orientados a agentes, uso de herramientas y generacion de codigo.

El modelo se presenta explicitamente como "abliterated" y "uncensored", lo que significa que se ha aplicado una tecnica de ablacion de direcciones de rechazo para eliminar los comportamientos de negativa del modelo base. Ademas, incorpora capacidades de vision (se mencionan archivos mmproj en el repositorio estatico) y esta optimizado para despliegue en vLLM y plataformas como OpenRouter. Su licencia Apache 2.0 lo hace atractivo para uso comercial sin restricciones significativas.

Esta ficha describe la version cuantizada con imatrix (i1) publicada por mradermacher, que ofrece un amplio abanico de cuantizaciones desde IQ1_S (8,4 GB) hasta Q5_K_M (19,2 GB), permitiendo su despliegue en hardware muy diverso. La relevancia actual del modelo radica en su combinacion de tamano moderado con activacion dispersa (MoE), capacidades agenticas y ausencia de filtros de rechazo, lo que lo posiciona para casos de uso donde se requiere control total sobre el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, derivada de Gemma 4; designacion A4B (aprox. 4B parametros activos) |
| Parametros totales | 25.233.142.046 (aprox. 25,2B) |
| Parametros activos | Aproximadamente 4B (segun designacion A4B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M (cuantizaciones i1 con imatrix) |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts derivada de Gemma 4, con aproximadamente 25,2 mil millones de parametros totales de los cuales alrededor de 4 mil millones se activan por token (designacion A4B). Esta configuracion permite un rendimiento cercano a modelos densos de mayor tamano con un coste computacional de inferencia reducido, ya que solo se activa una fraccion de los expertos en cada paso.

El entrenamiento parte del modelo base mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2 y utiliza tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Se ha aplicado GRPO (Group Relative Policy Optimization) como tecnica de alineacion, orientada a mejorar capacidades agenticas, uso de herramientas y generacion de codigo SQL. El modelo ha sido sometido a un proceso de "abliteration" (ablacion de rechazo) para eliminar las respuestas de negativa, y se distribuye tambien en formato FP8 para vLLM. La cuantizacion i1 (imatrix) de mradermacher utiliza un fichero imatrix para ponderar la cuantizacion por importancia de pesos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento agentico y multi-step reasoning (entrenado con GRPO y datasets orientados a agentes).
- Uso de herramientas y function calling (tag "tool-use").
- Generacion de codigo, con enfasis particular en SQL (dataset Tenet-Incident-SQL-RLVR).
- Capacidades de vision: el modelo base incluye componentes multimodales (se mencionan archivos mmproj en el repositorio estatico).
- Multilingue: ingles, chino y ruso segun la model card.
- Modo "uncensored": comportamiento sin rechazos tras la ablacion.
- Compatible con endpoints (tag "endpoints_compatible") y despliegue en vLLM y OpenRouter.

## Casos de uso

- Agentes autonomos de codigo: el modelo puede integrarse en pipelines de CI/CD para generar, revisar y corregir codigo, incluyendo consultas SQL, gracias a su entrenamiento especifico con GRPO y el dataset Tenet-Incident-SQL-RLVR. Su naturaleza MoE reduce el coste por token en comparacion con un denso de 25B.

- Asistente de operaciones con bases de datos: puede generar y depurar consultas SQL complejas en escenarios de incidentes, aprovechando el entrenamiento orientado a SQL y su capacidad de razonamiento multi-paso para diagnosticar problemas en produccion.

- Automatizacion de atencion al cliente sin filtros: al ser un modelo abliterated, permite gestionar conversaciones donde se requiere un tono directo o el tratamiento de temas sensibles sin rechazos, con soporte multilingue (en, zh, ru) para mercados internacionales.

- Procesamiento de documentos con vision: la presencia de componentes multimodales permite extraer informacion de imagenes y documentos escaneados, combinando OCR implicito con razonamiento sobre el contenido textual.

- Despliegue en hardware de consumo: las cuantizaciones i1 desde IQ1_S (8,4 GB) hasta Q4_K_M (16,9 GB) permiten ejecutar el modelo en GPUs consumer de 12-24 GB de VRAM mediante llama.cpp u Ollama, habilitando prototipado local de agentes y asistentes.

- Backend para plataformas de inferencia: al ser compatible con vLLM y OpenRouter y estar disponible en FP8, puede servir como modelo de produccion en infraestructura cloud con throughput elevado gracias a la activacion dispersa MoE.

- Generacion de contenido creativo y roleplay: la ausencia de filtros de rechazo y el entrenamiento conversacional lo hacen adecuado para narrativa interactiva y personajes, aunque con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S ~8,4 GB; IQ2_M ~10,5 GB; IQ3_M ~12,5 GB; IQ4_XS ~14,0 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB; Q5_K_M ~19,2 GB. Anadir margen para contexto KV cache.
- GPU recomendadas: para cuantizaciones bajas (IQ1-IQ2) cabe en GPUs consumer de 12 GB (RTX 3060, RTX 4070); cuantizaciones medias (IQ3-IQ4) requieren 16-24 GB (RTX 4080, RTX 4090, RTX 3090); cuantizaciones altas (Q5) requieren 24 GB o mas. Para FP8 en vLLM se recomienda A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en RTX 3060 12 GB con cuantizaciones IQ1/IQ2, y en RTX 4090 24 GB con cuantizaciones hasta Q5_K_M.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, vLLM (version FP8 del modelo base), TGI (posible con conversion), OpenRouter como servicio gestionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 (este) | ~25,2B | ~4B | no disponible | Apache 2.0 | GGUF, safetensors, FP8 |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-32B | ~32,5B | denso | 128K | Apache 2.0 | safetensors, GGUF |
| Gemma 2 27B | ~27B | denso | 8K | Gemma license | safetensors, GGUF |

La comparativa con Mixtral 8x7B resulta pertinente por tratarse de otro MoE de licencia permisiva, aunque Tenet activa menos parametros (~4B frente a ~12,9B), lo que reduce el coste de inferencia. Frente a densos como Qwen2.5-32B o Gemma 2 27B, la ventaja de Tenet es la activacion dispersa y la orientacion agentica, aunque se desconocen datos de rendimiento comparativo. Los datos de contexto de los competidores son orientativos y pueden variar segun la version.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion falsa con aparente seguridad; el modo "uncensored" no elimina este riesgo.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento multilingue limitado (en, zh, ru) puede producir un rendimiento deficiente en otros idiomas, incluido el espanol.
- Ausencia de filtros de seguridad: al ser un modelo abliterated, no rechaza peticiones potencialmente daninas; requiere moderacion externa en produccion.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Idiomas: no se garantiza soporte de castellano; el modelo declara solo en, zh y ru.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base deriva de Gemma 4, cuya licencia original podria imponer condiciones adicionales; conviene verificar la cadena de licencias.
- Calidad de cuantizaciones extremas: las cuantizaciones IQ1 e IQ2 (8-10 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Fecha de creacion futura (2026-11-25) en los metadatos: inconsistencia que sugiere posibles errores en la publicacion o en los datos del repositorio.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
