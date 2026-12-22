# meetara-lab/meetara-medgemma-2-e4b-it-gguf

## Resumen

meetara-medgemma-2-e4b-it-gguf es una cuantizacion Q4_K_M en formato GGUF del checkpoint google/medgemma-2-E4B-it, un modelo multimodal de dominio medico desarrollado por Google y empaquetado por meeTARA Lab para inferencia local en entornos compatibles con llama.cpp. El modelo base pertenece a la familia Gemma 4 y esta ajustado por instrucciones, con aproximadamente 4.500 millones de parametros efectivos y una longitud de contexto de 128.000 tokens validada en origen.

La relevancia de este artefacto radica en que permite ejecutar un modelo medico multimodal (texto e imagen) en hardware de consumo mediante cuantizacion de 4 bits, con un peso principal de unos 5,34 GB y un proyector visual separado (meetara-vl-medgemma-2-e4b-it.gguf). Esta pensado para el stack meeTARA, que anade enrutado de dominio, adaptacion emocional, gestion de seguridad y formateo de respuestas, aunque el GGUF puede usarse de forma independiente.

El modelo no sustituye el juicio clinico profesional ni software medico regulado: se distribuye como artefacto de investigacion y desarrollo bajo los terminos HAI-DEF de Google, y no incluye resultados de benchmarks clinicos propios para la version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4, transformer multimodal ajustado por instrucciones |
| Parametros totales | 7.518.069.290 (metadatos del Hub); ~4,5B efectivos segun la model card |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K (longitud de validacion upstream); los limites reales de KV dependen del hardware |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | other (Health AI Developer Foundations Terms of Use del modelo base) |
| Formato de pesos | GGUF (llama.cpp); proyector visual GGUF separado |
| Tamano del repo | 6,3 GB |
| Tamano del GGUF principal | ~5,34 GB |
| Runtime previsto | llama.cpp reciente con soporte para Gemma 4 |
| Cuantizado por | meetara-lab |

## Arquitectura y entrenamiento

El modelo base es un checkpoint de la familia Gemma 4 de Google, de tipo transformer multimodal y ajustado por instrucciones, orientado al dominio medico. La model card del GGUF no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO; esos datos corresponden a la model card upstream de google/medgemma-2-E4B-it y no se reproducen aqui.

La innovacion principal de este repositorio no es arquitectonica sino de empaquetado: la conversion a GGUF Q4_K_M del peso de lenguaje y la exportacion del proyector visual a un GGUF independiente (meetara-vl-medgemma-2-e4b-it.gguf) para inferencia imagen+texto con llama-mtmd-cli. La model card advierte de que el comportamiento de "thinking mode" depende del runtime y de las opciones de plantilla de chat, y que el texto de razonamiento interno de un turno previo no debe incorporarse al historial de conversacion. El proyecto meeTARA anade enrutado de dominio, adaptacion emocional, gestion de seguridad y formateo de respuestas en su runtime, no dentro del GGUF.

## Capacidades

- Generacion de texto conversacional en dominio medico y general.
- Comprension de imagenes medicas mediante el proyector visual (requiere runtime llama.cpp multimodal compatible con Gemma 4).
- Razonamiento multi-turno con ventana de contexto de hasta 128K tokens en origen.
- Modo de razonamiento ("thinking mode") condicionado al runtime y a la plantilla de chat.
- Ajuste por instrucciones (variante -it) para seguir indicaciones y formatos de respuesta.
- Soporte de plantilla de chat via `--jinja` en llama.cpp.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente clinico de apoyo en consulta: el modelo puede resumir historiales y responder preguntas sobre casos aportados como evidencia, con la ventana de 128K tokens del modelo base para incluir notas y documentos extensos. Requiere revision profesional.
- Analisis preliminar de imagenes medicas: con llama-mtmd-cli y el proyector meetara-vl-medgemma-2-e4b-it.gguf se pueden describir radiografias o imagenes dermatologicas indicando incertidumbre, como paso previo a la lectura de un especialista.
- Formacion medica y simulacion de casos: generacion de dialogos clinicos y explicaciones de fisiopatologia en entornos docentes, aprovechando el ajuste por instrucciones y el modo de razonamiento.
- Triaje conversacional en atencion primaria: gestion de conversaciones multi-turno con encuadre de sintomas y derivacion, integrado en el runtime meeTARA para el enrutado de dominio y la gestion de seguridad.
- Procesamiento local de documentos clinicos sensibles: al ejecutarse en llama.cpp sobre hardware propio, los datos de paciente no salen del entorno, lo que facilita el cumplimiento de requisitos de privacidad y consentimiento.
- Integracion en pipelines de investigacion: evaluacion de tecnicas de cuantizacion Q4_K_M frente a BF16 en tareas medicas, o generacion de borradores de informes a partir de evidencia suministrada.
- Chat de accesibilidad sanitaria: asistente en dispositivos de consumo (por ejemplo, portatiles con GPU de 8 GB) para responder dudas generales de salud con avisos de limitacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se hacen afirmaciones de benchmarks clinicos para el artefacto cuantizado y que la cuantizacion puede alterar el rendimiento respecto a los pesos BF16, por lo que las versiones convertidas deben validarse por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5,5-6,5 GB para el GGUF Q4_K_M de ~5,34 GB, mas la cache KV, que crece con la longitud de contexto; con contexto largo (decenas de miles de tokens) la VRAM puede superar los 8-12 GB.
- GPU recomendadas: A100, H100 o L40S para contexto largo y throughput alto; RTX 4090 o RTX 3090 para uso individual con contexto moderado.
- GPU de consumo: cabe en tarjetas de 8 GB (RTX 3070, RTX 4060 Ti 8 GB) con contexto reducido; en 12-16 GB (RTX 4070 Ti, RTX 4080) se puede ampliar la ventana de contexto.
- Despliegue: llama.cpp (llama-cli, llama-mtmd-cli para multimodal, llama-server), Ollama y otros runtimes compatibles con GGUF y con soporte de Gemma 4; la model card cita llama.cpp build 9744 como version validada.
- Latencia y throughput estimados: no disponibles. La model card solo indica que se valido la generacion de texto en local con llama.cpp 9744, sin cifras de rendimiento.
- Ajustes recomendados de generacion: temperature=0.7, top_p=0.9, top_k=40, y un presupuesto de salida de 1024 tokens o mas para respuestas detalladas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara-medgemma-2-e4b-it-gguf (Q4_K_M) | ~4,5B efectivos (7,5B en metadatos) | 128K en origen | Si (proyector GGUF) | HAI-DEF (other) | Hugging Face, GGUF |
| google/medgemma-2-E4B-it (BF16) | ~4,5B efectivos | 128K | Si | HAI-DEF (other) | Hugging Face, safetensors |
| google/gemma-3-4b-it | ~4B | 128K | Si | Gemma Terms of Use | Hugging Face |
| Modelos medicos de 7-8B en GGUF | 7-8B | Variable | Depende del modelo | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigacion y desarrollo: no sustituye el juicio de un clinico licenciado ni software medico regulado.
- Las salidas pueden ser inexactas, incompletas o estar desactualizadas; no deben usarse para diagnostico, manejo de pacientes o decisiones terapeuticas sin revision clinica independiente.
- La cuantizacion Q4_K_M puede degradar la calidad frente a los pesos BF16; la model card recomienda validar las versiones convertidas por separado.
- El rendimiento en vision y documentos varia segun la modalidad, el tipo de dato y el prompt.
- Las respuestas fundamentadas dependen de la evidencia suministrada; sin evidencia, el riesgo de alucinacion aumenta.
- Pueden existir sesgos distintos segun poblacion, entorno asistencial, idioma y dispositivo.
- La privacidad medica y los requisitos de consentimiento son responsabilidad del desplegador.
- Licencia HAI-DEF: el uso comercial y clinico esta sujeto a los terminos de Google; el empaquetado GGUF no sustituye ni amplia dichos terminos.
- El proyector visual no es un modelo de lenguaje autonomo y requiere un runtime multimodal compatible con Gemma 4.
- El modo de razonamiento depende del runtime y de la plantilla de chat; el texto de razonamiento interno de turnos previos no debe incluirse en el historial conversacional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- llama.cpp: https://github.com/ggml-org/llama.cpp
