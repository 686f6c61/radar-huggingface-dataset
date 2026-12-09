# litert-community/Mage-VL-Cowork

## Resumen

Mage-VL-Cowork es un agente de uso de ordenador (computer-use) de 4B de parametros desarrollado originalmente por Microsoft y convertido al formato LiteRT-LM (`.litertlm`) por la comunidad litert-community para su ejecucion en dispositivos de borde. El modelo combina un codificador visual de 24 capas con un decodificador de texto Qwen3-4B, y esta entrenado para responder a cada paso con su razonamiento, una linea de accion y una llamada a herramienta con coordenadas normalizadas de 0 a 999 sobre la captura de pantalla.

La relevancia de esta conversion radica en que permite ejecutar un agente GUI multimodal completamente en local sobre GPU de movil y portatil, sin depender de la nube. En una Mac M4 Max el modelo procesa una captura de pantalla y emite la siguiente accion en 10,3 segundos; en un iPhone 18 Pro en 26,16 segundos; y en un Galaxy S26 en 50,75 segundos con la variante de vision en CPU. El repositorio ocupa 14,0 GB e incluye dos artefactos de pesos que se diferencian en donde se ejecuta el codificador visual.

El modelo acepta una captura por peticion, reescalada a 1920 x 1088 pixeles (2.040 tokens de imagen), y opera con una ventana total de 4.096 tokens que cubre el prompt de sistema, la captura, la instruccion del usuario, los pasos anteriores y la respuesta. Esta pensado exclusivamente para ingles y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador visual de 24 capas + decodificador de texto Qwen3-4B |
| Parametros totales | 4B (decodificador); tamano del codificador visual no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (incluye prompt de sistema, imagen, instruccion, historial y respuesta) |
| Tipos de cuantizacion | Decodificador int4 (blockwise, 128 por bloque); tabla de embeddings int8; codificador visual fp32 (archivo principal) o fp16 (archivo vision-fp16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM 0.19.0) |
| Tokens de imagen | 2.040 por captura (1920 x 1088 pixeles) |
| Tamano de los artefactos | 3,80 GB (`Mage-VL-Cowork.litertlm`) y 3,19 GB (`Mage-VL-Cowork_vision-fp16.litertlm`) |

## Arquitectura y entrenamiento

La arquitectura es un modelo vision-language compuesto por dos modulos: un codificador visual de 24 capas que procesa la captura de pantalla reescalada a 1920 x 1088 pixeles (generando 2.040 tokens de imagen) y un decodificador de texto Qwen3-4B que genera la respuesta del agente. La salida sigue un formato estructurado en tres partes: el razonamiento del modelo entre etiquetas think, una linea `Action:` con una frase descriptiva y un bloque `<tool_call>` con la accion y las coordenadas normalizadas de 0 a 999.

En la conversion a LiteRT-LM, el decodificador usa pesos int4 con cuantizacion por bloques de 128 elementos y una cache KV de 4.096 tokens, ejecutada en GPU con activaciones fp16 a traves de una ruta exacta de rotary-position. La tabla de embeddings se cuantiza a int8. El codificador visual y el adaptador usan pesos fp32 en el archivo principal (con activaciones fp32 declaradas para GPU) o pesos fp16 en la variante optimizada para la ruta fp16 de XNNPACK. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de razonamiento explicito antes de cada accion, delimitado por etiquetas think.
- Comprension de capturas de pantalla de interfaces graficas y localizacion de elementos por coordenadas normalizadas (0-999).
- Emision de llamadas a herramienta estructuradas en formato `<tool_call>` con nombre de funcion `computer_use`, accion (`click`), coordenadas y boton del raton.
- Planificacion de un paso de agente GUI por peticion, con historial de pasos anteriores condensado en una linea por paso.
- Capacidad multimodal image-text-to-text (pipeline oficial del repositorio).
- Soporte de instrucciones en lenguaje natural para guiar la navegacion de interfaces.
- Ejecucion on-device en GPU de movil (Metal, GPU de Android) y en CPU como alternativa.
- No dispone de soporte documentado de audio, tool calling generico fuera del esquema `computer_use`, ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo recibe una captura y una instruccion y devuelve la siguiente accion de clic, lo que permite construir bucles de agente que navegan menus, dialogos y paneles de configuracion sin intervencion humana.
- Agentes GUI en movil: con la variante `vision-fp16` puede ejecutarse en un Galaxy S26 con el decodificador en GPU y el codificador visual en CPU, habilitando asistentes que operan la interfaz del propio telefono en local.
- Testing automatizado de interfaces: integrado en pipelines de QA, el modelo puede recorrer flujos de UI a partir de capturas y verificar que los elementos esperados son alcanzables, emitiendo las coordenadas de cada interaccion.
- Asistencia a usuarios con accesibilidad: un agente que interpreta la pantalla y sugiere o ejecuta la accion necesaria para completar una tarea descrita en lenguaje natural, con el razonamiento visible para el usuario.
- Prototipado de agentes computer-use sin infraestructura cloud: al ejecutarse en una Mac M4 Max en 10,3 segundos por paso, permite iterar sobre prompts y flujos de agente en local con coste cero de inferencia.
- Automatizacion de tareas administrativas repetitivas: rellenar formularios, abrir paneles de ajustes o navegar entre secciones de una aplicacion siguiendo instrucciones de alto nivel, con la accion concreta devuelta en coordenadas normalizadas.
- Investigacion en agentes multimodales: su formato de salida estructurado (razonamiento, accion y tool call) facilita la evaluacion y el analisis de trazas de agente en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de latencia por peticion en distintos dispositivos:

| Dispositivo | Configuracion | Latencia por peticion |
|---|---|---|
| Mac M4 Max | Decodificador GPU + vision GPU | 10,3 s |
| Mac M4 Max | CPU | 56-62 s |
| iPhone 18 Pro | Decodificador GPU + vision GPU (Metal) | 26,16 s (desde frio, sin creacion del motor) |
| iPhone 18 Pro | CPU | 85,36 s |
| Galaxy S26 | Decodificador GPU + vision CPU (archivo fp16) | 50,75 s (desde frio) |
| Galaxy S26 | Todo en CPU | 159,7-182,7 s (desde caliente) |
| Pixel 11 Pro | Decodificador GPU + vision GPU | 106,97 s de media (tras 7 min de reposo) |
| Pixel 11 Pro | Vision en CPU | 79,83 s desde frio; 151,99-184,28 s desde caliente |

El archivo principal paso una prueba de 120 capturas de pantalla en las cuatro configuraciones indicadas. La etapa de vision en el Pixel 11 Pro tardo 29,28-35,25 s en GPU y 79,83 s en CPU desde frio.

## Requisitos de hardware

- VRAM/almacenamiento: los artefactos ocupan 3,80 GB (archivo principal) y 3,19 GB (archivo vision-fp16); el repositorio completo son 14,0 GB.
- GPU recomendadas: Mac M4 Max (GPU Metal), iPhone 18 Pro (Metal), Pixel 11 Pro (GPU), Galaxy S26 (GPU para decodificador). En Mac la GPU es claramente superior a la CPU (10,3 s frente a 56-62 s).
- Cabe en hardware de consumo: si, en telefonos de gama alta recientes y en portatiles Apple Silicon; no se documenta soporte en GPU de escritorio NVIDIA.
- Opciones de despliegue: runtime LiteRT-LM 0.19.0, con el script `cowork_step.py` como referencia de integracion; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: entre 10,3 s (Mac M4 Max) y 106,97 s (Pixel 11 Pro) por peticion segun dispositivo y backend; el rendimiento empeora en ejecuciones consecutivas sin reposo.
- Limitacion de hardware: en el Galaxy S26 el codificador visual en GPU termina el proceso, por lo que es obligatorio usar la variante fp16 con vision en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mage-VL-Cowork (LiteRT-LM) | 4B | 4.096 tokens | Agente GUI on-device | Apache 2.0 | Hugging Face (litert-community) |
| microsoft/Mage-VL-Cowork | 4B | no disponible | Agente GUI (original) | Apache 2.0 | Hugging Face (microsoft) |
| Alternativas de agente GUI de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Ventana de contexto de 4.096 tokens que debe cubrir prompt de sistema, imagen (2.040 tokens), instruccion, historial y respuesta, lo que limita la longitud del historial de pasos.
- Procesa una unica captura por peticion; no admite multiples imagenes en una misma solicitud.
- La captura debe reescalarse a 1920 x 1088 pixeles (bicubic, sin padding) y aplicarse la orientacion EXIF antes de la inferencia, lo que impone un preprocesado obligatorio.
- Riesgo de alucinacion en la localizacion de elementos y en el razonamiento previo a la accion; las coordenadas normalizadas requieren conversion a pixeles y validacion.
- En el Galaxy S26 el codificador visual en GPU provoca el fin del proceso, por lo que hay que usar la variante fp16 con vision en CPU.
- El rendimiento degrada en ejecuciones consecutivas sin reposo (el Pixel 11 Pro necesita 7 minutos de reposo para su media de 106,97 s).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de Microsoft y la conversion es de la comunidad litert-community; conviene verificar la procedencia de los pesos originales.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado para interfaces en ingles puede fallar en UIs con texto en otros idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Mage-VL-Cowork
- Modelo base original: https://huggingface.co/microsoft/Mage-VL-Cowork
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Script de referencia cowork_step.py: https://github.com/john-rocky/hf-to-litertlm/blob/main/magevlcowork_work/cowork_step.py
- Runtime LiteRT-LM de Google: https://github.com/google-ai-edge/LiteRT-LM
