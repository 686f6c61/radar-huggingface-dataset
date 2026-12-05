# mradermacher/Sico-GUI-0.8B-GGUF

## Resumen

Sico-GUI-0.8B es un modelo multimodal de tipo vision-language disenado especificamente para actuar como agente de interfaz grafica (GUI agent) en entornos de escritorio y moviles, con enfasis en Android. Desarrollado originalmente por Microsoft, el modelo base se distribuye en este repositorio unicamente en formato GGUF, cuantizado por mradermacher para su uso con llama.cpp y herramientas compatibles. Con 752 millones de parametros totales (aproximadamente 0,8B), esta pensado para ejecutarse en hardware modesto, incluyendo dispositivos de borde y GPUs de consumo.

El modelo resuelve el problema de la automatizacion de tareas en interfaces graficas: dado un objetivo en lenguaje natural y una captura de pantalla, el modelo predice la siguiente accion (toque, deslizamiento, entrada de texto, etc.) sobre la UI. Esto lo hace relevante para pipelines de computer-use, testing automatizado de aplicaciones moviles y asistentes que operan sobre telefonos Android sin necesidad de APIs internas.

La relevancia actual del repositorio radica en su empaquetado GGUF: permite desplegar un agente GUI multimodal en CPU o GPU de gama baja con cuantizaciones desde Q2_K (0,5 GB) hasta f16 (1,6 GB), manteniendo el proyector multimodal (mmproj) en Q8_0 o f16. La licencia MIT facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base microsoft/Sico-GUI-0.8B en la documentacion proporcionada. Por las etiquetas del repositorio (multimodal, vision-language, gui-agent, mobile-agent, android, computer-use) se infiere que se trata de un modelo transformer multimodal que combina un codificador visual con un decodificador de lenguaje, capaz de procesar capturas de pantalla junto con instrucciones textuales y emitir acciones sobre la interfaz.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. El repositorio es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) del modelo original de Microsoft; no se incluyen pesos con imatrix ni cuantizaciones ponderadas en el momento de la publicacion.

## Capacidades

- Comprension de capturas de pantalla (vision) para interpretar el estado de una interfaz grafica.
- Prediccion de acciones sobre UI: toques, deslizamientos, entradas de texto y navegacion en pantallas Android.
- Razonamiento de agente multi-paso para completar tareas en varios pasos sobre una aplicacion.
- Procesamiento conjunto de instrucciones en lenguaje natural e imagen (multimodal).
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servicios de inferencia.
- Capacidad de ejecucion en llama.cpp y herramientas derivadas gracias al formato GGUF.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo recibe capturas de pantalla y genera las acciones necesarias para recorrer flujos de UI, permitiendo tests end-to-end sin scripts fragiles basados en coordenadas fijas.
- Agentes de computer-use en produccion: integrado en un bucle de control que captura la pantalla, consulta al modelo y ejecuta la accion predicha, puede automatizar tareas repetitivas en telefonos o emuladores.
- Asistencia a usuarios en movil: un asistente que observa la pantalla del usuario y sugiere o ejecuta el siguiente paso para completar una tarea (por ejemplo, configurar un ajuste o rellenar un formulario).
- Automatizacion de tareas de soporte tecnico: el modelo puede guiar la resolucion de incidencias en apps moviles interpretando el estado visual y proponiendo acciones concretas.
- Despliegue en dispositivos de borde: con cuantizaciones Q4_K_M (0,6 GB) o Q2_K (0,5 GB) puede ejecutarse en hardware con poca memoria, lo que habilita agentes GUI locales sin conexion.
- Investigacion en agentes multimodales: sirve como modelo ligero de referencia para experimentar con politicas de accion sobre UI y comparar frente a modelos mayores.
- Prototipado rapido de automatizaciones: gracias a la licencia MIT y al formato GGUF, se puede integrar en pipelines de CI/CD para validar regresiones visuales o de navegacion en apps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con Q2_K, 0,6 GB con Q4_K_M, 0,9 GB con Q8_0 y 1,6 GB con f16, a lo que se suma el proyector multimodal (0,2 GB en Q8_0 o 0,3 GB en f16).
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 e incluso GPUs integradas con suficiente memoria compartida.
- Ejecucion en CPU viable con llama.cpp gracias al tamano reducido del modelo.
- Opciones de despliegue: llama.cpp, Ollama (previa importacion del GGUF), y servidores compatibles con endpoints; vLLM y TGI no se documentan para este repositorio GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-0.8B (este repo, GGUF) | 0,75B | no disponible | Vision-lenguaje, GUI agent | MIT | GGUF en HF |
| Modelo base microsoft/Sico-GUI-0.8B | 0,75B | no disponible | Vision-lenguaje, GUI agent | MIT | safetensors en HF |
| Alternativas GUI-agent de mayor tamano | no disponible | no disponible | Vision-lenguaje | variable | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser un modelo de 0,8B, su capacidad de razonamiento y generalizacion es limitada frente a modelos mayores; puede fallar en tareas GUI complejas o poco representadas en el entrenamiento.
- Riesgo de alucinacion en la prediccion de acciones: puede generar toques o entradas de texto incorrectas, por lo que en produccion conviene validar cada accion antes de ejecutarla.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar la model card del modelo base de Microsoft por si impone condiciones adicionales.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la precision en tareas de percepcion visual; se recomienda Q4_K_M o superior para uso real.
- No se han publicado resultados de benchmarks que permitan estimar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sico-GUI-0.8B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Sico-GUI-0.8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
