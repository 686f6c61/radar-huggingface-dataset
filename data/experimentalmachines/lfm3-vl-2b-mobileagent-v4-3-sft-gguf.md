# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.3-sft-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-v4.3-sft-GGUF es una compilacion en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT, un ajuste fino de LiquidAI/LFM3-VL-2B orientado a la actuacion como agente de interfaz grafica en telefonos Android. El modelo parte de la familia LFM3-VL de Liquid AI, de arquitectura transformer multimodal con vision, y anade un entrenamiento supervisado continuado sobre demostraciones grabadas de uso de movil. El resultado es un modelo de 1.728.801.600 parametros (aproximadamente 1,7 mil millones) que recibe una captura de pantalla y un objetivo en ingles y produce la siguiente accion sobre la pantalla.

El autor, experimentalmachines, publica esta version como modelo de desarrollo para reproducir los resultados de sus evaluaciones con llama.cpp, no como modelo recomendado para produccion. La model card indica explicitamente que debe usarse la version principal LFM3-VL-2B-MobileAgent en su lugar. La relevancia actual reside en que demuestra un flujo completo de agente movil de bajo coste computacional: un modelo de menos de 2B parametros cuantizado a 4 bits que cabe en un telefono o en hardware de consumo y que opera sobre capturas de pantalla sin necesidad de APIs propietarias.

El repositorio ocupa 1,3 GB e incluye el modelo de lenguaje cuantizado en Q4_K_M y el proyector de vision en Q8_0, este ultimo sin modificar respecto al modelo base de LiquidAI. La licencia es la LFM Open License v1.0, heredada del modelo original, y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje LFM3-VL-2B con torre de vision y proyector) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de servicio documentada |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector de vision (mmproj) |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (generado con llama.cpp, commit cd959bae9) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) continuado sobre LFM3-VL-2B de Liquid AI, un transformer multimodal que combina un modelo de lenguaje de aproximadamente 1,7B parametros con una torre de vision y un proyector que mapea las representaciones visuales al espacio del lenguaje. El ajuste no modifico la torre de vision: el fichero mmproj-LFM3-VL-2B-Q8_0.gguf es identico al publicado por LiquidAI, lo que indica que el entrenamiento se concentro en el modelo de lenguaje y en la adaptacion de la interfaz vision-lenguaje. La cuantizacion se realizo con el procedimiento estandar de llama.cpp: conversion a F16 con convert_hf_to_gguf.py y posterior cuantizacion Q4_K_M con llama-quantize.

El entrenamiento se baso exclusivamente en demostraciones grabadas de interaccion con telefonos, sin interaccion en vivo durante la fase de entrenamiento. El modelo opera con un objetivo en ingles, una captura de pantalla por paso y una memoria limitada a los ultimos 8 pasos de historial de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona el uso de formato de razonamiento deepseek en el servidor de inferencia, lo que sugiere que el modelo puede emitir etiquetas think durante la generacion.

## Capacidades

- Generacion de acciones de agente movil a partir de capturas de pantalla: el modelo interpreta la imagen de la pantalla y el objetivo en lenguaje natural para producir la siguiente accion.
- Comprension de imagenes (image-text-to-text): procesa capturas de pantalla de Android como entrada visual.
- Razonamiento multi-paso acotado: mantiene un historial de texto de hasta 8 pasos para encadenar acciones.
- Formato conversacional: el pipeline declarado es image-text-to-text y el tag conversational indica soporte de dialogos multi-turno.
- Modo de razonamiento: el servidor de referencia usa --reasoning-format deepseek, lo que implica soporte de etiquetas think en la salida.
- Compatibilidad con endpoints: el tag endpoints_compatible indica que puede servirse mediante APIs compatibles.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta soporte de tool calling generico, audio ni otras modalidades mas alla de imagen y texto.

## Casos de uso

- Investigacion en agentes de interfaz grafica: el modelo sirve como banco de pruebas reproducible para estudiar como un modelo de menos de 2B parametros planifica acciones sobre pantallas de Android, gracias a que el repositorio conserva los ficheros exactos usados en las evaluaciones.
- Automatizacion de tareas repetitivas en entornos controlados: en un dispositivo de prueba sin cuentas reales, el modelo puede ejecutar secuencias como abrir ajustes, navegar menus o rellenar formularios, siempre con supervision humana.
- Evaluacion comparativa de tecnicas de cuantizacion: al incluir el modelo en Q4_K_M y el proyector en Q8_0, permite medir el impacto de la cuantizacion en tareas de percepcion visual y decision secuencial.
- Desarrollo de pipelines de agente movil con llama.cpp: el comando de servicio documentado (llama-server con -c 8192, --image-max-tokens 1024, -np 1, -ngl 99) sirve como base para integrar el modelo en herramientas de automatizacion de pruebas de aplicaciones Android.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el modelo pueden usarse para aumentar datasets de entrenamiento de agentes, filtrando posteriormente las acciones erroneas.
- Docencia y divulgacion: por su tamano reducido y su formato GGUF, es adecuado para explicar en cursos o articulos como funciona un agente multimodal completo sin infraestructura costosa.
- Despliegue en hardware de consumo o movil: al caber en cuantizacion de 4 bits, permite experimentar con inferencia local en un telefono o en una GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de resultados del proyecto (docs/results.md del repositorio de GitHub) pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M del modelo de lenguaje mas el proyector Q8_0 ocupan en torno a 1,3 GB en disco; en memoria, con contexto de 8192 tokens y hasta 1024 tokens de imagen, se estima un uso de VRAM del orden de 2 a 3 GB, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM efectiva; el comando documentado usa -ngl 99 para descargar todas las capas en GPU. Funciona en A100, H100, RTX 4090 y GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: si, en modelos con 4 GB o mas de VRAM; tambien es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de vision mediante --mmproj; el tag endpoints_compatible sugiere compatibilidad con servidores de API. No se documenta soporte explicito de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo se sirve con -np 1 (una sola peticion en paralelo), lo que indica una orientacion a inferencia secuencial mas que a alto throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.3-sft-GGUF (este) | 1,7B | 8192 tokens | Imagen + texto | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-VL-2B | no disponible en la informacion | no disponible | Imagen + texto | LFM Open License v1.0 | Hugging Face |
| experimentalmachines/LFM3-VL-2B-MobileAgent | no disponible en la informacion | no disponible | Imagen + texto | LFM Open License v1.0 | Hugging Face (version recomendada) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. Las alternativas de otros fabricantes para agentes moviles multimodales no se detallan en la model card.

## Limitaciones y advertencias

- Modelo de desarrollo: la model card lo describe como no recomendado y lo mantiene solo para reproducir resultados; debe usarse LFM3-VL-2B-MobileAgent en su lugar.
- Riesgo de seguridad: es un modelo de investigacion y no debe dejarse actuar sin supervision en un telefono con cuentas reales, mensajes o pagos.
- Idioma: solo soporta objetivos en ingles.
- Memoria limitada: una captura por paso y un historial de texto de solo 8 pasos, sin memoria a mas largo plazo.
- Entrenamiento solo con demostraciones grabadas: nunca interactuo con un telefono en vivo durante el entrenamiento, por lo que puede generalizar mal a estados de pantalla no vistos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion visual o de acciones; en tareas de agente, una accion incorrecta puede tener consecuencias reales en el dispositivo.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: LFM Open License v1.0, heredada de LiquidAI; es necesario revisar el fichero LICENSE para conocer las restricciones exactas de uso comercial.
- Compatibilidad: el proyector de vision debe servirse junto al modelo con --mmproj; sin el, el modelo no procesa imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.3-sft-GGUF
- Modelo base del ajuste: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT
- Version recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de LiquidAI en GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
