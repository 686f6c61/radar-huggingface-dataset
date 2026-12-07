# adrboaventura/medgemma-2-E4B-it-q4f16_1-MLC

## Resumen

MedGemma-2-E4B-it es un modelo multimodal especializado en el dominio médico desarrollado por Google, distribuido bajo la licencia Health AI Developer Foundations. Esta ficha describe la versión cuantizada y empaquetada para MLC-LLM por el usuario adrboaventura, identificada como `medgemma-2-E4B-it-q4f16_1-MLC`, pensada para su ejecución en WebLLM dentro del navegador. Se trata de un artefacto derivado, no del modelo original: el repositorio contiene únicamente los pesos convertidos al formato de MLC-LLM con cuantización de 4 bits para pesos y 16 bits para activaciones.

El modelo base, `google/medgemma-2-E4B-it`, forma parte de la familia MedGemma de Google, orientada a tareas clínicas como razonamiento sobre imágenes médicas, respuesta a preguntas biomédicas y generación de texto especializado. La nomenclatura "E4B" sugiere una arquitectura con aproximadamente 4.000 millones de parámetros efectivos, aunque no se dispone de confirmación oficial en la información proporcionada. La relevancia de este artefacto radica en que permite desplegar un modelo médico cuantizado directamente en el navegador mediante WebLLM, sin necesidad de infraestructura de servidor.

No se dispone de información sobre el pipeline, los idiomas soportados ni los detalles técnicos del entrenamiento original en los metadatos del repositorio. El acceso está restringido (gated), lo que obliga a aceptar las condiciones de uso en Hugging Face antes de la descarga, coherente con la sensibilidad del dominio médico y la licencia Health AI Developer Foundations.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/medgemma-2-E4B-it, presumiblemente transformer multimodal) |
| Parametros totales | no disponible (la nomenclatura E4B sugiere ~4.000 millones efectivos, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (pesos en 4 bits, activaciones en 16 bits) segun el identificador del repositorio |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (acceso restringido) |
| Formato de pesos | MLC-LLM (artefacto compilado para WebLLM/MLC, tamano del repo 4,5 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `google/medgemma-2-E4B-it` en los metadatos proporcionados. La nomenclatura "E4B" y la pertenencia a la familia MedGemma de Google apuntan a un modelo multimodal de aproximadamente 4.000 millones de parametros efectivos, disenado para tareas medicas que combinan texto e imagen. El sufijo "it" indica un ajuste por instrucciones (instruction-tuned).

El artefacto de este repositorio no contiene el modelo original, sino una conversion a MLC-LLM con cuantizacion `q4f16_1`, es decir, pesos cuantizados a 4 bits y activaciones en punto flotante de 16 bits. Esta conversion la realiza el usuario adrboaventura a partir del modelo base de Google y esta orientada a la ejecucion en WebLLM, el runtime de MLC-LLM para navegador basado en WebGPU. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni las tecnicas de alineacion (RLHF, DPO) empleadas en el modelo original.

## Capacidades

- Generacion de texto especializado en dominio medico y biomedico, segun la orientacion de la familia MedGemma.
- Procesamiento multimodal de imagenes medicas (radiografias, dermatologia, histologia y similares), presumiblemente heredado del modelo base.
- Respuesta a preguntas clinicas y razonamiento sobre casos medicos.
- Ejecucion en navegador mediante WebLLM y WebGPU, sin backend de servidor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en los metadatos.
- Modo thinking, vision o audio: no confirmado en la informacion disponible.

## Casos de uso

- Demos educativas en navegador: el artefacto permite cargar un modelo medico cuantizado directamente en una pagina web con WebLLM, sin infraestructura de servidor, lo que facilita prototipos de demostracion para estudiantes de medicina.
- Asistencia a la formacion clinica: un residente puede plantear casos clinicos de texto y recibir respuestas orientativas con fines exclusivamente formativos, aprovechando el ajuste por instrucciones del modelo base.
- Preprocesamiento de documentacion clinica: el modelo puede resumir o estructurar notas medicas en entornos de investigacion, siempre con supervision humana y sin uso diagnostico directo.
- Investigacion en IA medica: util como linea base cuantizada para comparar el rendimiento de modelos medicos en entornos de bajos recursos o sin GPU dedicada, gracias a la ejecucion en navegador.
- Prototipos de triaje informativo: en entornos controlados, el modelo puede clasificar consultas de pacientes por especialidad o urgencia aparente, como paso previo a la revision por un profesional.
- Educacion del paciente: generacion de explicaciones divulgativas sobre terminos medicos a partir de texto, con revision posterior por parte de personal sanitario y avisos claros de que no sustituye la consulta medica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,5 GB en cuantizacion q4f16_1; en ejecucion se requiere espacio adicional para el contexto y las activaciones, por lo que se estima un consumo en torno a 5-6 GB, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: al ejecutarse mediante WebLLM/WebGPU, requiere un navegador con soporte WebGPU (Chrome, Edge) y una GPU compatible; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: presumiblemente si, dado el tamano cuantizado, aunque no se confirma en los metadatos.
- Opciones de despliegue: MLC-LLM y WebLLM (runtime de navegador). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato de pesos es especifico de MLC.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones suficientes para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de dominio medico: no debe utilizarse como herramienta de diagnostico ni para decisiones clinicas sin supervision de profesionales sanitarios; la propia licencia Health AI Developer Foundations impone restricciones de uso.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Artefacto derivado no oficial: la conversion a MLC-LLM la realiza un tercero (adrboaventura), no Google, por lo que puede introducir degradaciones respecto al modelo original.
- Cuantizacion agresiva: los pesos en 4 bits pueden reducir la precision en tareas de razonamiento medico sensible en comparacion con el modelo en precision completa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en dominio medico el impacto puede ser grave si no se valida la salida.
- Idiomas y contexto: no declarados en los metadatos, lo que impide garantizar cobertura multilingue ni longitud de contexto concreta.
- Restricciones de licencia: la licencia Health AI Developer Foundations limita el uso comercial y exige el cumplimiento de sus terminos; debe revisarse antes de cualquier despliegue en produccion.
- Sin benchmarks publicados: no hay evidencia de rendimiento verificable para este artefacto concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adrboaventura/medgemma-2-E4B-it-q4f16_1-MLC
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- MLC-LLM: https://github.com/mlc-ai/mlc-llm
- WebLLM: https://webllm.mlc.ai/
