# fiolek/FIBI

## Resumen

FIBI es una coleccion de modelos multimodales especializados (texto, imagen, audio y video) publicada por el usuario fiolek en formato `.litertlm`, disenada para ejecutarse en el runtime LiteRT-LM de Google (capa de orquestacion sobre LiteRT). El objetivo es el procesamiento local en dispositivos (on-device / edge) de multiples modalidades simultaneamente, con soporte de tool calling y baja latencia sin depender de una API externa.

El repositorio tiene un tamano de 16,7 GB y declara soporte para polaco (`pl`) e ingles (`en`), con pipeline `any-to-any`. Los modelos estan cuantizados y ajustados especificamente para las tareas de la aplicacion FIBI, por lo que su calidad fuera de ese dominio puede ser inferior a la de modelos de servidor de mayor tamano. La licencia es Apache 2.0, lo que permite uso comercial, modificacion y redistribucion.

No se dispone de informacion publica sobre arquitectura interna, numero de parametros ni longitud de contexto en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion aplicada (tipo concreto no disponible) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de transformer, numero de capas, dimensiones o si emplea mezcla de expertos). Se indica unicamente que los modelos se ejecutan sobre LiteRT-LM (`v0.20.1` o superior), una capa de orquestacion sobre Google LiteRT que gestiona la carga de pesos, tokenizador, encoders de vision/audio y plantilla de conversacion dentro de un unico archivo `.litertlm`.

Los modelos han sido cuantizados y ajustados (fine-tuning) para las tareas especificas de la aplicacion FIBI. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La aceleracion en tiempo de ejecucion es automatica segun el dispositivo: CPU via XNNPack, GPU via ML Drift o WebGPU, y NPU cuando esta disponible.

## Capacidades

- Procesamiento multimodal: texto, imagen, audio y video (pipeline `any-to-any`).
- Generacion de texto en polaco e ingles.
- Soporte de tool calling / function calling, segun la model card.
- Ejecucion local on-device / edge con funcionamiento offline.
- Integracion nativa en aplicaciones FIBI para Android (Kotlin), iOS (Swift), C++, WebGPU y Python.
- Aceleracion automatica en CPU, GPU y NPU segun el hardware destino.
- No se documentan capacidades de razonamiento multi-paso, modo thinking ni agentes mas alla del tool calling mencionado.

## Casos de uso

- Asistentes locales en movil: el modelo puede procesar texto, imagen y audio sin conexion, lo que resulta adecuado para aplicaciones que requieren privacidad de datos y baja latencia en dispositivos Android o iOS.
- Transcripcion y analisis de audio en el dispositivo: la inclusion de encoder de audio en el archivo `.litertlm` permite procesar voz localmente sin enviar datos a la nube.
- Analisis de imagenes en edge: el encoder de vision integrado permite clasificar o describir imagenes en dispositivos con NPU o GPU, util en escenarios de campo sin conectividad.
- Automatizacion con tool calling: el soporte de function calling permite que el modelo invoque funciones locales de la aplicacion FIBI (calendario, archivos, sensores) en flujos de asistente personal.
- Procesamiento de video en el dispositivo: la modalidad de video habilita resumen o deteccion de eventos en grabaciones locales, con la ventaja de no requerir subida de contenido.
- Prototipado rapido con LiteRT-LM CLI: el comando `litert-lm run --from-huggingface-repo=...` permite probar el modelo directamente desde el repositorio sin infraestructura adicional.
- Aplicaciones de accesibilidad multilingues (polaco/ingles): traduccion o descripcion de contenido en tiempo real en dispositivos de gama media con aceleracion por NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el repositorio ocupa 16,7 GB, lo que sugiere que el conjunto completo de modelos (varias modalidades) requiere espacio de almacenamiento considerable, pero el tamano de cada modelo individual no se detalla.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona aceleracion via GPU (ML Drift / WebGPU) y NPU segun el dispositivo.
- Compatibilidad con GPU de consumo: no confirmada; el enfoque es on-device (movil, edge), no servidor con A100/H100.
- Opciones de despliegue: LiteRT-LM (`v0.20.1` o superior) via CLI, y carga nativa en Android (Kotlin), iOS (Swift), C++, WebGPU y Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card afirma baja latencia como objetivo de diseno, sin cifras.

## Comparativa con modelos similares

No disponible: no se proporcionan modelos comparables en la informacion suministrada. Como referencia generica de la categoria on-device multimodal con runtime LiteRT, cabria comparar con otros paquetes `.litertlm` de Google (Gemma en LiteRT-LM), pero no hay datos de rendimiento de FIBI para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar ajustado a la aplicacion FIBI, puede heredar sesgos de los datos de ajuste no especificados.
- Riesgo de alucinacion: no cuantificado; la model card advierte que fuera de la domena objetivo la calidad puede ser inferior a la de modelos de servidor.
- Limitaciones de contexto o idioma: solo se declaran polaco e ingles; no hay informacion sobre la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de la licencia.
- Caveats para produccion: los modelos estan cuantizados y especializados; requieren LiteRT-LM `v0.20.1` o superior; el rendimiento depende del soporte de NPU/GPU del dispositivo; no hay benchmarks publicados que permitan validar calidad en produccion.
- El repositorio es un conjunto de modelos, no un unico modelo; es necesario seleccionar el archivo `.litertlm` adecuado a la modalidad y tarea.

## Enlaces

- Hugging Face: https://huggingface.co/fiolek/FIBI
- LiteRT-LM (referencia en la model card): https://google.dev
