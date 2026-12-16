# mradermacher/AEGIS-12B-GGUF

## Resumen

AEGIS-12B-GGUF es la version cuantizada en formato GGUF del modelo AEGIS-12B, desarrollado originalmente por Ggabc y convertido por mradermacher. Se trata de un modelo de lenguaje de 11.907.350.576 parametros (aproximadamente 12B) con capacidades multimodales, orientado a dominios de supervivencia offline, preparacion ante emergencias e ingenieria civil, con un enfoque de respuestas fundamentadas en evidencia ("evidence-grounded") y ajuste mediante DPO de seguridad ("safety-dpo").

El modelo esta disenado para escenarios donde la fiabilidad y la trazabilidad de la informacion son criticas, como la gestion de emergencias o la asistencia tecnica en entornos con conectividad limitada. Soporta portugues e ingles, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

La relevancia de esta ficha radica en que ofrece cuantizaciones estaticas en multiples niveles (desde Q2_K hasta Q8_0, ademas de f16 y suplementos multimodales mmproj), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores. El repositorio ocupa 83,7 GB en total debido a la gran cantidad de variantes disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal; detalles no especificados) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; suplementos mmproj en f16 y Q8_0 |
| Idiomas soportados | pt, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones), safetensors y bfloat16 en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Ggabc/AEGIS-12B mas alla de que se trata de un modelo multimodal (etiqueta "multimodal" y presencia de ficheros mmproj para el proyector de vision) con pesos en bfloat16 y safetensors. El modelo emplea ajuste por DPO orientado a seguridad ("safety-dpo") y un enfoque de generacion fundamentada en evidencia ("evidence-grounded"), segun las etiquetas de la model card.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas especificas (como decodificacion especulativa o atencion lineal). La cuantizacion GGUF realizada por mradermacher es estatica (quantize_version: 2, output_tensor_quantised: 1), sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (proyector multimodal) en f16 y Q8_0, lo que indica soporte de entrada de imagenes junto con texto.
- Razonamiento orientado a dominios de emergencia, supervivencia offline e ingenieria civil.
- Respuestas fundamentadas en evidencia ("evidence-grounded"), pensadas para reducir afirmaciones no verificables en contextos criticos.
- Ajuste de seguridad mediante DPO ("safety-dpo").
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona explicitamente).
- Capacidades multilingues limitadas a portugues e ingles.

## Casos de uso

- Asistencia en gestion de emergencias: el modelo puede responder consultas sobre protocolos de actuacion, primeros auxilios o evaluacion de riesgos, apoyandose en su ajuste de seguridad DPO y su enfoque fundamentado en evidencia para priorizar respuestas fiables en situaciones criticas.
- Soporte tecnico de ingenieria civil en campo: con capacidades multimodales, puede analizar imagenes de estructuras o planos junto con texto para orientar inspecciones o diagnosticos preliminares en obras sin acceso a internet.
- Sistemas de ayuda offline para supervivencia: despliegue en dispositivos locales (portatiles, estaciones de campo) mediante GGUF en llama.cpp u Ollama, ofreciendo consultas sobre tecnicas de supervivencia, orientacion o recursos basicos sin conectividad.
- Formacion y simulacros de preparacion civil: generacion de escenarios, checklists y material formativo en portugues para programas de proteccion civil, aprovechando el soporte nativo de portugues.
- Analisis de documentacion tecnica con imagenes: interpretacion de fotografias de danos, esquemas o senalizacion combinada con texto para apoyar evaluaciones rapidas en terreno.
- Chatbot de consulta ciudadana en portugues: atencion de preguntas frecuentes sobre protocolos de emergencia o normativa basica, con respuestas trazables y ajustadas a seguridad.
- Prototipado de asistentes multimodales en local: uso como base para experimentar con entrada de imagenes y texto en entornos de desarrollo sin depender de APIs en la nube, gracias a las cuantizaciones GGUF y los ficheros mmproj.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar overhead de contexto ni KV cache):
  - Q2_K: ~4,9 GB
  - Q3_K_S: ~5,6 GB
  - Q3_K_M: ~6,2 GB
  - Q3_K_L: ~6,7 GB
  - IQ4_XS: ~6,8 GB
  - Q4_K_S: ~7,1 GB
  - Q4_K_M: ~7,5 GB
  - Q5_K_S: ~8,4 GB
  - Q5_K_M: ~8,6 GB
  - Q6_K: ~9,9 GB
  - Q8_0: ~12,8 GB
  - Suplemento multimodal mmproj: 0,2 GB (f16) o 0,3 GB (Q8_0)
- GPU recomendadas: no disponible de forma especifica; por tamano, las cuantizaciones Q4_K_S/Q4_K_M (~7-7,5 GB) encajan en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080), mientras que Q8_0 (~12,8 GB) requiere al menos 16 GB de VRAM (RTX 4090, A100 40 GB, H100) o descarga parcial a CPU.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q4_K_M para GPUs de 6-8 GB; Q5 y superiores requieren 10-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, text-generation-webui). El modelo base tambien puede servirse con vLLM o TGI en formato safetensors/bfloat16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (12B, multimodal, licencia Apache 2.0, cuantizaciones GGUF) con otros modelos de ~12B de la familia abierta, pero no se aportan numeros que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AEGIS-12B-GGUF | ~12B | no disponible | Apache 2.0 | GGUF (multiples cuantizaciones) + safetensors | Multimodal, pt/en, safety-DPO |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier LLM; el enfoque "evidence-grounded" busca mitigarlo, pero no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: solo se declaran portugues e ingles; el contexto maximo no esta disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S/M) degradan la calidad; la model card recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q8_0 como mejor calidad. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion. El modelo multimodal requiere cargar el fichero mmproj correspondiente. No hay datos de benchmarks que avalen el rendimiento en tareas estandar.
- El modelo esta orientado a dominios muy especificos (emergencias, supervivencia, ingenieria civil); su comportamiento fuera de esos dominios no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AEGIS-12B-GGUF
- Modelo base: https://huggingface.co/Ggabc/AEGIS-12B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#AEGIS-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
