# clintbailo94/FlorenceNM-4B-1.1

## Resumen

FlorenceNM-4B-1.1 es un adaptador LoRA de rango 16 (alpha 32, dropout 0,05) entrenado mediante SFT sobre el modelo base google/medgemma-2-E4B-it, orientado al sector de enfermeria y atencion social del Reino Unido. Lo desarrolla NurseMate (nursemate.co.uk) y su proposito es dotar a un modelo medico compacto de fluidez en normativa britanica: Mental Capacity Act 2005, DoLS, safeguarding, terminologia centrada en la persona y herramientas clinicas del NHS como NEWS2, MUST, PainChek, IDDSI o Waterlow.

El modelo se distribuye como adaptador PEFT (0,2 GB de repositorio) que se fusiona con el base de 4B parametros efectivos, de modo que puede ejecutarse en una unica GPU de consumo o de estacion de trabajo con 8-12 GB de VRAM, manteniendo los datos de pacientes en local sin enviarlos a APIs externas. Es relevante ahora porque combina el enfoque de modelos medicos abiertos de Google con un ajuste de dominio muy especifico y verificable, y porque su autoria reporta mejoras sustanciales frente al base en pruebas de enfermeria britanica.

El entrenamiento se realizo sobre fuentes estatutarias y de salud publica del Reino Unido bajo Open Government Licence v3.0, junto con material educativo propietario de NurseMate, excluyendo textos de guias con derechos de autor no OGL. El idioma soportado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre google/medgemma-2-E4B-it, transformer multimodal con decodificador causal de lenguaje |
| Parametros totales | 4B (tamano efectivo del modelo base); el adaptador LoRA no declara su numero de parametros |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (terminos HAI-DEF de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

FlorenceNM-4B-1.1 no es un modelo completo sino un adaptador LoRA de rango 16 con alpha 32 y dropout 0,05, entrenado en bfloat16 mediante SFT sobre el checkpoint google/medgemma-2-E4B-it. El modelo base es un transformer multimodal con envoltorio de lenguaje multimodal (la model card usa AutoModelForMultimodalLM) y un decodificador causal de lenguaje; el adaptador se carga con PeftModel y se fusiona con merge_and_unload para inferencia. En el ejemplo de la model card se ajusta la implementacion de atencion del decodificador a SDPA tras cargar el envoltorio multimodal.

Los datos de entrenamiento combinan fuentes estatutarias y de salud publica britanicas bajo OGL v3.0 con tareas educativas propietarias de enfermeria de NurseMate. La model card indica explicitamente que se excluyeron textos de guias con derechos de autor no OGL, y que el ajuste cubre legislacion de enfermeria britanica, principios de la Mental Capacity Act 2005, DoLS, safeguarding, terminologia centrada en la persona y herramientas clinicas del NHS (NEWS2, MUST, PainChek, IDDSI, Waterlow). No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; el unico metodo declarado es SFT. Tampoco se documenta ninguna innovacion de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con registro clinico y de atencion social.
- Conocimiento de normativa britanica de enfermeria: Mental Capacity Act 2005, DoLS, safeguarding y terminologia centrada en la persona.
- Manejo de herramientas clinicas del NHS: NEWS2, MUST, PainChek, IDDSI y Waterlow.
- Redaccion de planes de cuidados residenciales con salida estructurada y terminologia neutral ("the digital care record") en lugar de nombres de software propietario.
- Razonamiento en escenarios clinicos y resolucion de preguntas tipo examen de enfermeria del Reino Unido, incluida numeracion con desarrollo del calculo.
- Soporte de plantilla de chat con opcion de desactivar el modo de razonamiento (enable_thinking=False en el ejemplo de la model card).
- Capacidad multimodal heredada del modelo base (el ejemplo usa AutoModelForMultimodalLM), aunque la model card no detalla tareas de vision especificas del adaptador.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Preparacion de examenes de enfermeria del Reino Unido: el modelo se evalua precisamente sobre preguntas tipo CBT britanica con items reservados, por lo que puede usarse como tutor de estudio y generador de explicaciones razonadas en un entorno educativo.
- Formacion regulatoria en MCA 2005, DoLS y safeguarding: permite generar escenarios de simulacion y preguntas de comprobacion de comprension para personal de residencias y trusts, con la ventaja de ejecutarse en local sin exponer datos de residentes.
- Borrador supervisado de planes de cuidados residenciales: la evaluacion publicada sobre 40 casos con un juez Qwen3-14B reporta 4,68/5 y 32 casos PASS, lo que lo hace adecuado como asistente de redaccion que un profesional revisa antes de firmar.
- Calculo de escalas clinicas en modo asistido: NEWS2, MUST, IDDSI o Waterlow pueden generarse como borrador estructurado a partir de observaciones introducidas por el profesional, siempre con verificacion humana.
- Despliegue en residencias con requisitos de privacidad: al caber en una GPU de 8-12 GB y no requerir llamadas a la nube, encaja en entornos donde el RGPD y la politica del centro impiden enviar texto de residentes a terceros.
- Integracion en pipelines internos de documentacion clinica: el adaptador se fusiona con el base y se sirve con transformers en un servidor propio, de modo que puede alimentar formularios o borradores de registro asistencial sin dependencia de proveedor.
- Investigacion en ajuste de dominio sanitario: sirve como referencia reproducible de LoRA sobre MedGemma 2 E4B con fuentes OGL y evaluacion por ejes separados (escenarios clinicos, numeracion, planes de cuidados).

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a items estrictamente reservados del Reino Unido, sin solapamiento con el entrenamiento:

| Eje de benchmark | Direccion | FlorenceNM-4B-1.1 | MedGemma 1.5 4B (Base) | MedGemma 2 E4B |
|---|---|---|---|---|
| UK CBT global (500 items reservados) | Mayor es mejor | 97,2 % (486/500; 98,0 % con numeracion desarrollada) | 90,4 % (452/500) | 89,4 % (447/500) |
| UK CBT escenarios clinicos (489 items) | Mayor es mejor | 98,4 % (481/489) | 91,6 % (448/489) | 89,4 % (437/489) |
| UK CBT numeracion (11 items) | Mayor es mejor | 81,8 % con desarrollo (45,5 % respuesta directa) | 36,4 % (4/11) | 90,9 % (10/11) |
| Salidas no parseadas o con timeout | Menor es mejor | 0/500 | 0/500 | 38/500 |
| Planes de cuidados residenciales (40 casos, juez Qwen3-14B) | Mayor es mejor | 4,68/5 (32 PASS, 39/40 limpios de reglas) | 3,31/5 (0 PASS) | 4,35/5 (28 PASS, 2,79 en auditoria humana) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. La metodologia completa, los criterios de rubrica C1-C10 y el analisis de ablacion se remiten al informe tecnico en PDF enlazado en la model card.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 4B parametros efectivos; en bfloat16 requiere del orden de 8-9 GB solo para pesos, y con cache KV y overhead de ejecucion conviene disponer de 10-12 GB. La model card menciona explicitamente GPUs de 8-12 GB (RTX 3060/4060 o superior) y estaciones de trabajo.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para uso local; A100, H100 o L40S para despliegue en servidor. No se publican cifras de latencia ni throughput.
- Cabe en GPU de consumo: si, segun la propia model card, en tarjetas de 8-12 GB o mas.
- Opciones de despliegue: el ejemplo oficial usa transformers >= 5.5.0 con peft >= 0.15.0 (la model card cita PEFT 0.22.0 en las versiones del framework), cargando el adaptador con PeftModel y fusionandolo con merge_and_unload. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador sobre un base multimodal conviene validar la compatibilidad antes de asumir soporte.
- Requisitos de acceso: el modelo base google/medgemma-2-E4B-it esta restringido bajo terminos HAI-DEF, por lo que es necesario aceptar el acceso en su repositorio y autenticarse con huggingface-cli login o hf auth login antes de descargarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento UK CBT (segun la model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlorenceNM-4B-1.1 | 4B efectivos (LoRA r=16 sobre MedGemma 2 E4B) | No disponible | 97,2 % global; 4,68/5 en planes de cuidados | HAI-DEF (hereda terminos de Google) | Abierto en HF, requiere acceso al base |
| MedGemma 2 E4B | 4B efectivos | No disponible | 89,4 % global; 38/500 salidas no parseadas | HAI-DEF | Abierto en HF con acceso restringido |
| MedGemma 1.5 4B (Base) | 4B | No disponible | 90,4 % global; 3,31/5 en planes de cuidados | HAI-DEF | Abierto en HF con acceso restringido |

La comparativa se limita a los modelos incluidos en la evaluacion del autor. No se dispone de datos para comparar con alternativas de proposito general del mismo tamano (por ejemplo, familias Qwen o Llama de 4B) porque la model card no las evalua.

## Limitaciones y advertencias

- No es un dispositivo medico: la model card lo define como ayuda educativa y de redaccion, y prohibe su uso autonomo para diagnostico, prescripcion, calculo de dosis en atencion clinica real o sustitucion del juicio de un enfermero o prescriptor registrado.
- Riesgo de alucinacion: el prompt de sistema del ejemplo oficial instruye explicitamente no inventar observaciones de pacientes, lo que indica que el modelo puede generar datos clinicos no aportados si no se le restringe.
- Alcance normativo limitado: el ajuste es especifico del Reino Unido y del idioma ingles; no hay evidencia de generalizacion a otros sistemas sanitarios ni a otros idiomas.
- Numeracion: en la evaluacion de 11 items de numeracion, la respuesta directa fue del 45,5 % frente al 90,9 % de MedGemma 2 E4B; la mejora a 81,8 % depende de permitir el desarrollo del calculo, por lo que no debe usarse para calculo de dosis sin verificacion.
- Evaluacion parcial: los benchmarks son de autoria propia sobre un conjunto de 500 items y 40 casos de planes de cuidados, con un juez LLM (Qwen3-14B); no hay resultados en benchmarks estandar independientes.
- Restricciones de licencia: el adaptador hereda los terminos Health AI Developer Foundations de Google; el uso comercial requiere revisar y cumplir esos terminos, y el repositorio del modelo base es de acceso restringido.
- Trazabilidad de datos: aunque se declara el uso de fuentes OGL v3.0 y material propietario de NurseMate, no se publica la composicion exacta del dataset ni el numero de tokens de entrenamiento.
- Contexto y cuantizacion no documentados: no se indica la longitud de contexto soportada ni se han publicado pesos cuantizados, lo que complica planificar despliegues con llama.cpp u Ollama.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el producto Florence se anuncia como "coming soon"; conviene tratarlo como un artefacto de investigacion joven.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clintbailo94/FlorenceNM-4B-1.1
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Informe tecnico (PDF): https://nursemate.co.uk/papers/florence-nm-4b-technical-report.pdf
- Sitio del desarrollador: https://nursemate.co.uk
- Terminos Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
