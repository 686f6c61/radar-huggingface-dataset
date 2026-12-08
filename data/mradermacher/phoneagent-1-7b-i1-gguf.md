# mradermacher/PhoneAgent-1.7B-i1-GGUF

## Resumen

PhoneAgent-1.7B-i1-GGUF es la versión cuantizada en formato GGUF del modelo PhoneAgent-1.7B, un modelo de lenguaje de 1.728 millones de parámetros orientado específicamente a tool calling y function calling en dispositivos móviles. El modelo original fue desarrollado por alexc09 y esta versión ha sido generada por mradermacher mediante cuantización con imatrix, empleando el formato i1 (quantize_version 2) de llama.cpp. El resultado es un conjunto de ficheros GGUF que van desde 0,6 GB hasta 1,5 GB, pensados para ejecutarse en hardware con recursos limitados, incluidos teléfonos y dispositivos de borde.

El modelo base se presenta como un modelo conversacional especializado en interacción con teléfono y agentes on-device, con soporte explícito de tool calling y function calling. Se entrenó sobre el dataset alexc09/PhoneAgent-data y está etiquetado como compatible con endpoints. La licencia del modelo base es lfm1.0, lo que condiciona el uso comercial del modelo cuantizado.

Esta ficha describe la versión cuantizada publicada por mradermacher, pero la mayor parte de las capacidades, arquitectura y comportamiento provienen del modelo base alexc09/PhoneAgent-1.7B. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada: la model card del repositorio cuantizado se centra en el proceso de cuantización y en la lista de ficheros generados, no en las características del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado en la informacion) |
| Parametros totales | 1.728.801.600 (1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (cuantizacion con imatrix, quantize_version 2) |
| Idiomas soportados | ingles (segun la model card del modelo base) |
| Licencia | lfm1.0 (licencia del modelo base, heredada) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repo | 21,3 GB (incluye todas las variantes cuantizadas) |
| Modelo base | alexc09/PhoneAgent-1.7B |
| Dataset | alexc09/PhoneAgent-data |
| Cuantizado por | mradermacher |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Por el tamano (1,73 mil millones de parametros) y las etiquetas (transformers, conversational, tool-calling, function-calling), se trata presumiblemente de un transformer decoder-only de pequeno tamano, pero no se confirma en la documentacion disponible. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado.

Lo que si se documenta es el proceso de cuantizacion: mradermacher ha generado cuantizaciones ponderadas con imatrix (fichero PhoneAgent-1.7B.imatrix.gguf de 0,1 GB) usando la version 2 del formato de cuantizacion de llama.cpp. Se ofrecen tanto cuantizaciones estaticas (en el repositorio hermano mradermacher/PhoneAgent-1.7B-GGUF) como cuantizaciones i1, que suelen ofrecer mejor calidad por tamano que las estaticas equivalentes. La model card incluye recomendaciones sobre que variantes priorizar: IQ3_S frente a Q3_K*, IQ3_M frente a Q3_K_L, IQ4_XS frente a IQ4_NL, y Q4_K_M como opcion rapida y recomendada.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de asistencia telefonica y agentes.
- Tool calling y function calling: el modelo esta etiquetado explicitamente para invocar herramientas y funciones, lo que permite integrarlo en flujos de agente.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere que puede servirse mediante APIs compatibles con el esquema de Hugging Face.
- Ejecucion on-device: el formato GGUF y los tamanos reducidos (desde 0,6 GB) permiten inferencia en dispositivos locales con llama.cpp.
- Capacidades multilingues: limitadas al ingles segun la model card del modelo base; no se documentan otros idiomas.
- No se documentan capacidades de vision, audio, razonamiento extendido ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente telefonico automatizado: el modelo puede gestionar conversaciones de voz transcritas a texto y decidir que funciones invocar (marcar, consultar agenda, enviar mensajes) gracias a su soporte de tool calling y su entrenamiento orientado a dominio telefonico.
- Agente movil on-device: integrado en una aplicacion Android o iOS mediante llama.cpp, permite ejecutar un agente local que interpreta ordenes del usuario y llama a APIs del sistema sin enviar datos a la nube, con ficheros de 1,2 GB en Q4_K_M.
- Automatizacion de tareas de call center: el modelo puede clasificar intenciones, extraer parametros y generar respuestas en conversaciones multi-turno en ingles, reduciendo la dependencia de servicios en la nube.
- Prototipado rapido de function calling: al ser un modelo pequeno y cuantizable, sirve para validar pipelines de agentes y esquemas de herramientas antes de escalar a modelos mayores.
- Asistente de accesibilidad: ejecucion local en dispositivos de gama baja para interpretar comandos de voz y ejecutar acciones del sistema, con latencia baja al no requerir red.
- Educacion y demostraciones: su tamano reducido (desde 0,6 GB en IQ1_S) permite desplegarlo en entornos docentes o de investigacion con recursos limitados para estudiar comportamiento de agentes y tool calling.
- Integracion en pipelines CI/CD de agentes: el modelo puede usarse como componente de pruebas para validar esquemas de function calling y respuestas estructuradas en entornos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto. Las variantes Q4_K_M (1,2 GB) requieren en torno a 1,5-2 GB de memoria; las variantes IQ1_S (0,6 GB) pueden ejecutarse con menos de 1 GB.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM puede ejecutar las variantes Q4. Una RTX 3060, RTX 4060 o superior ofrece margen amplio. En A100 o H100 el modelo esta infrautilizado, pero puede servir para servir multiples instancias.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Cabe en dispositivos moviles: si, especialmente las variantes IQ2 e IQ3 (0,7-1,0 GB), disenadas para ejecucion on-device.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF. El modelo base en safetensors puede servirse con transformers, vLLM o TGI, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Por el tamano (1,73 mil millones de parametros), se espera una latencia baja en hardware consumer, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| PhoneAgent-1.7B (i1-GGUF) | 1,73 mil millones | no disponible | lfm1.0 | GGUF | Tool calling on-device, dominio telefonico |
| Modelos de ~1-2B tipo Qwen2.5-1.5B | ~1,5 mil millones | no disponible en esta ficha | Apache 2.0 (segun modelo) | safetensors, GGUF | Generales, multilingues |
| Modelos de ~1-2B tipo Llama 3.2 1B | ~1,2 mil millones | no disponible en esta ficha | Llama 3.2 Community License | safetensors, GGUF | Generales, multilingues |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; se recomienda consultar las fichas de los modelos alternativos para obtener datos de benchmarks y contexto.

## Limitaciones y advertencias

- Idiomas: el modelo base esta etiquetado solo para ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto: no se documenta la longitud de contexto soportada, lo que impide planificar conversaciones largas con garantias.
- Alucinacion: al ser un modelo pequeno (1,73 mil millones de parametros), el riesgo de alucinacion y de invocar herramientas con parametros incorrectos es elevado en comparacion con modelos mayores; requiere validacion de las llamadas a funciones.
- Licencia: la licencia lfm1.0 impone condiciones al uso comercial; es necesario revisar el fichero LICENSE del modelo base antes de desplegarlo en produccion.
- Cuantizacion agresiva: las variantes IQ1 e IQ2 (0,6-0,8 GB) degradan notablemente la calidad; la propia model card advierte que IQ1_S es "for the desperate" y que Q2_K_S es de "very low quality". Para produccion se recomienda Q4_K_M o superior.
- Datos de entrenamiento y evaluacion no documentados: no hay informacion sobre sesgos, composicion del dataset ni evaluaciones de seguridad.
- Uso en produccion: sin benchmarks publicados ni contexto documentado, el modelo debe evaluarse internamente antes de usarse en escenarios criticos.
- Fecha de creacion: el repositorio figura creado en 2026-12-05, dato que conviene verificar en la plataforma por si se trata de un error de metadatos.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/PhoneAgent-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/alexc09/PhoneAgent-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/PhoneAgent-1.7B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#PhoneAgent-1.7B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Licencia (lfm1.0): https://huggingface.co/mradermacher/PhoneAgent-1.7B-i1-GGUF/blob/main/LICENSE
