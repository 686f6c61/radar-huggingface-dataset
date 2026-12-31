# mradermacher/tuk-cua-4B-GGUF

## Resumen

tuk-cua-4B-GGUF es la version cuantizada en formato GGUF del modelo tuk-cua-4B, un modelo de 4.000 millones de parametros orientado a computer use y automatizacion de interfaces graficas (GUI agent), publicado originalmente por el usuario noahoksuz y cuantizado por mradermacher. Su proposito es actuar como agente capaz de interpretar capturas de pantalla y ejecutar acciones sobre entornos de escritorio, con especial enfoque en el benchmark OSWorld.

El modelo deriva de la familia Qwen3.5 (segun la etiqueta qwen3_5 de la model card) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de automatizacion. La cuantizacion GGUF permite ejecutarlo en hardware consumer mediante llama.cpp y herramientas compatibles, algo relevante para agentes GUI que deben desplegarse en local por motivos de privacidad o latencia.

La relevancia actual radica en la creciente demanda de agentes que operen ordenadores de forma autonoma: este modelo combina un tamano manejable (4B) con soporte multimodal (archivos mmproj incluidos) y una licencia permisiva. No obstante, la informacion publica disponible es muy limitada: no hay datos de benchmarks, contexto ni detalles de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta qwen3_5; probable transformer multimodal, sin confirmar) |
| Parametros totales | 4B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; complementos multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos mmproj para el componente multimodal) |

## Arquitectura y entrenamiento

La model card no aporta detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas asociadas al modelo (computer-use, gui-agent, osworld, gui-automation, qwen3_5) sugieren que se trata de un modelo derivado de Qwen3.5 ajustado para tareas de interaccion con interfaces graficas, probablemente mediante fine-tuning sobre trazas de uso de escritorio y el entorno OSWorld.

La presencia de archivos mmproj en el repositorio confirma que el modelo incorpora un componente multimodal (vision), necesario para procesar capturas de pantalla como entrada. No se dispone de informacion sobre innovaciones tecnicas adicionales, como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Interpretacion de capturas de pantalla para comprender el estado de una interfaz grafica.
- Generacion de acciones de agente (clics, escritura, navegacion) orientadas a la automatizacion de escritorio.
- Soporte multimodal mediante los archivos mmproj incluidos en el repositorio.
- Enfoque especifico en tareas de computer use evaluadas en entornos tipo OSWorld.
- Capacidad de agente GUI de un solo paso o multi-paso (no se detalla el nivel de soporte).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo puede actuar como agente que observa capturas de pantalla y genera acciones sobre la UI, integrándose en pipelines de QA para validar flujos de aplicaciones de escritorio.
- RPA asistida por IA: sustituye o complementa scripts de automatizacion rigidos en tareas donde la interfaz cambia con frecuencia, ya que interpreta el estado visual en lugar de depender de selectores fijos.
- Asistentes de escritorio locales: al ejecutarse en GGUF con llama.cpp, permite desplegar agentes GUI en equipos sin GPU dedicada, manteniendo los datos del usuario en local.
- Soporte tecnico remoto automatizado: un agente basado en este modelo puede guiar o ejecutar pasos de resolucion de incidencias sobre aplicaciones de escritorio a partir de la pantalla compartida.
- Extraccion de datos de aplicaciones legacy sin API: el agente navega por menus y formularios de software antiguo para extraer o introducir informacion de forma automatizada.
- Prototipado de agentes de investigacion: sirve como modelo base de bajo coste para experimentar con arquitecturas de agentes GUI (percepcion-accion) antes de escalar a modelos mayores.
- Automatizacion de tareas administrativas repetitivas: rellenado de formularios y gestion de ventanas en entornos controlados con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 4B en GGUF, las cuantizaciones Q4_K_M ocupan aproximadamente 2,5-3 GB de pesos, a lo que se suma el complemento mmproj (0,5-0,8 GB) para el modo multimodal.
- GPU recomendadas: no especificadas por el autor; por tamano, el modelo es viable en GPUs consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 6 GB o mas en cuantizaciones Q4 y superiores; en Q2/Q3 podria ejecutarse incluso en equipos con 4 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; el modelo base es compatible con transformers. No se confirma soporte en vLLM o TGI para esta variante GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuk-cua-4B-GGUF | 4B | No disponible | Computer use / GUI agent | Apache 2.0 | GGUF en Hugging Face |
| Modelos GUI agent de la familia Qwen (p. ej. Qwen2.5-VL) | 3B-7B | No disponible en esta ficha | Vision-lenguaje general | Apache 2.0 (segun version) | Hugging Face |
| UI-TARS (ByteDance) | 2B-72B | No disponible en esta ficha | GUI agent | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no hay datos de entrenamiento, contexto, benchmarks ni evaluacion de sesgos.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de acciones, especialmente en interfaces no vistas durante el entrenamiento.
- Al ser un agente GUI, un error de accion puede tener consecuencias reales sobre el sistema (borrado de archivos, envio de formularios); se recomienda supervision humana y sandboxing.
- La cuantizacion GGUF introduce perdida de calidad respecto al modelo original en f16, mas acusada en Q2_K y Q3_K_S.
- No se confirma el soporte de tool calling ni de etiquetas think en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base debe verificarse por si impone condiciones adicionales.
- El recuento de parametros no esta verificado y el tamano del repo (1,0 GB) no refleja todos los archivos de cuantizacion completos.

## Enlaces

- Modelo cuantizado: https://huggingface.co/mradermacher/tuk-cua-4B-GGUF
- Modelo base: https://huggingface.co/noahoksuz/tuk-cua-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#tuk-cua-4B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
