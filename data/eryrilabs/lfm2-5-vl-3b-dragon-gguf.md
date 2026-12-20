# EryriLabs/LFM2.5-VL-3B-DragOn-GGUF

## Resumen

LFM2.5-VL-3B-DragOn-GGUF es la version cuantizada en formato GGUF de EryriLabs/LFM2.5-VL-3B-DragOn, un ajuste fino de LiquidAI LFM2.5-VL-3B especializado en tareas de drag-and-drop sobre capturas de pantalla de interfaz grafica. El modelo recibe una imagen de pantalla y una instruccion en lenguaje natural, y devuelve un objeto JSON con las coordenadas normalizadas (0-1000) del punto de inicio y del punto de fin del arrastre. El ajuste se realizo sobre el conjunto de datos Hcompany/DragOn y eleva la precision del modelo base en la evaluacion publica de DragOn desde un 0,7 % hasta un 70,8 % acc@5 (78,5 % acc@10), con un coste de entrenamiento aproximado de 36 dolares.

La relevancia de este modelo radica en que cubre una carencia concreta de los agentes de interfaz grafica: la mayoria de modelos de grounding de GUI predicen un unico punto de clic, pero no trayectorias de arrastre. Al estar distribuido en GGUF, puede ejecutarse en llama.cpp con cuantizaciones desde Q4_K_M (1,5 GB) hasta F16 (5,1 GB), lo que lo hace viable en GPU de consumo y en entornos de escritorio. El repositorio incluye pesos de 2.697.198.592 parametros y requiere obligatoriamente el proyector de vision `mmproj` para funcionar.

Es importante senalar que se trata de una publicacion independiente de caracter aficionado y de investigacion, distribuida "tal cual" y sin garantias, bajo la licencia heredada lfm1.0 del modelo base de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de vision-lenguaje LFM2.5-VL-3B) |
| Parametros totales | 2.697.198.592 (~2,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso de llama.cpp emplea `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp), mas proyector de vision `mmproj` en F16 |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI LFM2.5-VL-3B, un modelo multimodal de vision-lenguaje de aproximadamente 2,7 mil millones de parametros. EryriLabs realizo un ajuste fino supervisado sobre el conjunto Hcompany/DragOn para especializarlo en prediccion de trayectorias de arrastre sobre capturas de pantalla, con salida estructurada en JSON de coordenadas normalizadas 0-1000. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de especializacion: el modelo base obtiene un 0,7 % en la evaluacion publica de DragOn y el ajuste fino alcanza un 70,8 % acc@5 y un 78,5 % acc@10, con un coste de entrenamiento de unos 36 dolares. La distribucion GGUF es una cuantizacion realizada por Dwain Barnes (EryriLabs) en agosto de 2026, que incluye el proyector de vision en F16 como archivo separado y obligatorio.

## Capacidades

- Grounding de arrastre (drag-and-drop) sobre capturas de pantalla de interfaz grafica: produce punto de inicio y punto de fin en coordenadas normalizadas 0-1000.
- Comprension de instrucciones en lenguaje natural combinadas con imagen: el prompt debe seguir la plantilla exacta de entrenamiento.
- Salida estructurada en JSON: `{"start":[x,y],"end":[x,y]}`.
- Integracion en agentes de interfaz grafica y automatizacion de computer-use.
- Soporte de conversacion multimodal mediante llama.cpp con el proyector de vision.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, tool calling ni razonamiento multi-paso fuera del dominio de grounding.

## Casos de uso

- Automatizacion de pruebas de interfaz: un agente puede ejecutar arrastres sobre elementos de UI (sliders, ordenacion de listas, seleccion de rangos) a partir de instrucciones en lenguaje natural, validando el comportamiento de aplicaciones web o de escritorio.
- Agentes de computer-use para RPA: el modelo actua como componente de percepcion que traduce instrucciones como "arrastra el archivo X a la carpeta Y" en coordenadas ejecutables por un controlador de raton.
- Asistentes de accesibilidad: conversion de instrucciones verbales en acciones de arrastre para usuarios con movilidad reducida, operando sobre capturas de pantalla en tiempo real.
- Gestion de archivos y escritorio automatizada: mover, ordenar o agrupar elementos en gestores de archivos mediante arrastres precisos, con la ventaja de que el modelo funciona en cuantizaciones de 1,5-2 GB ejecutables en portatiles.
- Edicion de lienzos y herramientas graficas: seleccion de regiones mediante arrastre en editores de imagen o diagramas, donde el modelo devuelve las coordenadas de inicio y fin de la seleccion.
- Generacion de datos sinteticos para entrenamiento de agentes: usar el modelo para etiquetar trayectorias de arrastre sobre capturas nuevas, aprovechando su precision acc@5 del 70,8 % como fuente de pseudoetiquetas.
- Investigacion en grounding de GUI: linea base reproducible y ligera para comparar tecnicas de prediccion de trayectorias frente a modelos de mayor tamano.

## Benchmarks y rendimiento

| Metrica | Modelo base | LFM2.5-VL-3B-DragOn |
|---|---|---|
| DragOn public eval (acc@5) | 0,7 % | 70,8 % |
| DragOn public eval (acc@10) | no disponible | 78,5 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni desgloses por dominio mas alla de la referencia a que el repositorio principal contiene numeros por dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5 GB con Q4_K_M, ~1,8 GB con Q5_K_M, ~2,0 GB con Q6_K, ~2,7 GB con Q8_0 y ~5,1 GB con F16, mas ~0,8 GB del proyector de vision `mmproj` en F16 (siempre obligatorio).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM; con Q4_K_M funciona en equipos con 3-4 GB.
- GPU recomendadas: RTX 3060/4060 o superiores para cuantizaciones Q4-Q6; RTX 4090, A100 o H100 sobredimensionadas para este tamano, pero utiles si se procesan muchas capturas en paralelo.
- Opciones de despliegue: llama.cpp (`llama-server`), y cualquier runtime compatible con GGUF y proyector multimodal (Ollama, LM Studio u otros basados en llama.cpp). No es compatible con vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de uso recomienda `-ngl 99 -c 4096 --temp 0`, es decir, descargar todas las capas a GPU y muestreo determinista.
- Nota practica: al ser una tarea de precision de coordenadas, la model card advierte de que si se observa degradacion en Q4 conviene subir de cuantizacion antes de atribuir el fallo al modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en DragOn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-3B-DragOn (GGUF) | ~2,7 B | no disponible | 70,8 % acc@5 / 78,5 % acc@10 | lfm1.0 | GGUF en Hugging Face |
| LFM2.5-VL-3B (base) | ~2,7 B | no disponible | 0,7 % acc@5 | lfm1.0 | Hugging Face |
| Otros modelos de grounding de GUI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos frente a otros modelos de grounding de interfaz grafica (por ejemplo, modelos de clic o de trayectoria de otros autores), por lo que la unica comparacion solida es frente al modelo base.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo predice arrastres; no es un asistente general ni un modelo de clic o de navegacion.
- Dependencia estricta de la plantilla de prompt: la model card indica que se debe usar la forma exacta de prompt de entrenamiento; desviarse de ella puede degradar la precision.
- Sensibilidad a la cuantizacion: las coordenadas son una tarea de precision y las cuantizaciones bajas (Q4) pueden reducir la exactitud.
- Riesgo de alucinacion: como todo modelo multimodal, puede devolver coordenadas plausibles pero incorrectas sobre elementos inexistentes o mal interpretados; se requiere validacion en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento se realizo sobre el dataset DragOn, cuyos sesgos de dominio y resolucion no se detallan.
- Idiomas soportados: no disponibles; las instrucciones se documentan en ingles.
- Restricciones de licencia: licencia lfm1.0 heredada de LiquidAI; es responsabilidad del usuario revisar los terminos del modelo base para uso comercial.
- Publicacion independiente: EryriLabs es un proyecto personal de Dwain Barnes, sin soporte profesional; los archivos se distribuyen "tal cual" y sin garantia alguna.
- El repositorio tiene un tamano total de 15,0 GB por incluir todas las cuantizaciones; descargar solo los archivos necesarios.
- No se documenta la longitud de contexto real del modelo base; el ejemplo usa 4096 tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/LFM2.5-VL-3B-DragOn-GGUF
- Repositorio principal (modelo sin cuantizar): https://huggingface.co/EryriLabs/LFM2.5-VL-3B-DragOn
- Modelo base de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM2.5-VL-3B/blob/main/LICENSE
- Dataset DragOn: https://huggingface.co/datasets/Hcompany/DragOn
- Perfil del cuantizador: https://huggingface.co/EryriLabs
