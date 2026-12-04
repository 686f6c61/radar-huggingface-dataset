# aidansmyth95/nanoVLM-MobileCLIP-S0-flame27m-grounded-presence-counting-v3

## Resumen

nanoVLM-MobileCLIP-S0-flame27m-grounded-presence-counting-v3 es un modelo de vision-lenguaje (VLM) de muy pequeno tamano publicado por el usuario aidansmyth95 en Hugging Face. Se trata de un fine-tuning del framework nanoVLM, un proyecto minimalista de Hugging Face que implementa un VLM completo en aproximadamente 750 lineas de PyTorch puro. El modelo combina un codificador visual MobileCLIP-S0 con un modelo de lenguaje causal ligero (la model card cita SmolLM2-135M como base del componente de lenguaje en el modelo original), y el nombre del checkpoint sugiere un ajuste especifico para tareas de conteo y presencia de objetos con anclaje visual ("grounded presence counting").

El interes de este checkpoint no reside en su rendimiento bruto, sino en su caracter experimental: con unos 40 millones de parametros efectivos en los pesos publicados y un repositorio de solo 0,2 GB, es un ejemplo de VLM de bolsillo orientado a investigacion, prototipado rapido y despliegue en hardware muy limitado. El sufijo "flame27m" del nombre sugiere un dataset o componente de entrenamiento especifico de aproximadamente 27 millones de elementos, aunque la model card no lo detalla.

La relevancia actual de este tipo de modelos radica en la demanda de VLMs ligeros que puedan ejecutarse en CPU, GPUs de consumo o dispositivos edge sin renunciar a capacidades basicas de descripcion de imagen y respuesta a preguntas visuales. No obstante, la informacion publicada es muy escasa: la model card es practicamente una plantilla del proyecto nanoVLM y no documenta el proceso de fine-tuning, los datos de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en transformer: codificador visual MobileCLIP-S0 (ViT) + modelo de lenguaje causal ligero (SmolLM2-135M en el modelo base nanoVLM) |
| Parametros totales | 40.189.088 (segun safetensors del checkpoint publicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de nanoVLM: un codificador de imagen tipo ViT (en este caso MobileCLIP-S0, en lugar del SigLIP-B/16-224-85M del modelo base) conectado mediante un proyector a un modelo de lenguaje causal ligero. La model card del modelo base describe un total de 222M de parametros para la combinacion SigLIP + SmolLM2-135M, pero el checkpoint aqui descrito contiene 40,2M de parametros en safetensors, lo que sugiere que los pesos publicados corresponden a un subconjunto (posiblemente solo el adaptador, el proyector o el componente visual) o a una configuracion reducida. Esta discrepancia no se aclara en la documentacion disponible.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El nombre del checkpoint ("grounded-presence-counting-v3") indica un ajuste orientado a tareas de conteo y localizacion de presencia de objetos, pero no se detalla la metodologia. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) mediante el pipeline declarado.
- Descripcion de imagenes y respuesta a preguntas visuales basicas, segun la arquitectura VLM.
- Capacidad especializada (presuntamente) en conteo de objetos y deteccion de presencia con anclaje visual, a juzgar por el nombre del checkpoint; no verificada en la documentacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo thinking, vision adicional, audio: no disponible.

## Casos de uso

- Prototipado e investigacion en VLMs ligeros: el modelo sirve como banco de pruebas para experimentar con arquitecturas vision-lenguaje en PyTorch puro, dado su tamano reducido y su codigo base de ~750 lineas.
- Educacion y docencia: permite ilustrar el funcionamiento interno de un VLM completo (codificador visual, proyector, LLM) en un entorno manejable para estudiantes.
- Despliegue en dispositivos edge o CPU: con 40M de parametros y 0,2 GB de repositorio, es viable en entornos con recursos muy limitados, aunque su calidad de respuesta sera acotada.
- Experimentos de conteo de objetos: si el fine-tuning cumple lo que sugiere su nombre, podria emplearse en tareas acotadas de conteo y verificacion de presencia en imagenes controladas.
- Generacion de pipelines de bajo coste para preprocesado visual: etiquetado preliminar o filtrado de imagenes en lotes donde no se requiera alta precision.
- Base para fine-tuning adicional: al estar bajo licencia MIT y con pesos en safetensors, puede reutilizarse como punto de partida para ajustes especificos en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 dado el tamano del checkpoint (40M de parametros); en FP16 aproximadamente 80 MB solo de pesos, mas activaciones y cache.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100/H100. Una RTX 4090 o incluso una GTX 1650 serian mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: la libreria declarada es `nanovlm`, por lo que el uso previsto es mediante el repositorio de Hugging Face nanoVLM en PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanoVLM-MobileCLIP-S0-flame27m-grounded-presence-counting-v3 | 40,2M (checkpoint) | no disponible | MIT | Hugging Face |
| nanoVLM-222M (base) | 222M | no disponible | MIT (segun proyecto) | Hugging Face (lusxvr/nanoVLM-222M) |
| SmolVLM (familia) | 256M-2B | no disponible en esta ficha | Apache 2.0 (segun familia) | Hugging Face |

La comparacion con SmolVLM se ofrece solo como referencia de categoria (VLMs ligeros); no se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion muy escasa: la model card es esencialmente una plantilla del proyecto nanoVLM y no describe el fine-tuning ni los datos empleados.
- Discrepancia de parametros: el checkpoint contiene 40,2M de parametros frente a los 222M del modelo base, sin explicacion en la documentacion; podria tratarse de un subconjunto de pesos o de una configuracion distinta.
- Riesgo elevado de alucinacion: los VLMs de este tamano tienen capacidad limitada de razonamiento y fidelidad factual.
- Idiomas no declarados: no se garantiza soporte multilingue ni siquiera en ingles.
- Contexto no documentado: se desconoce la ventana de contexto efectiva, lo que limita su uso en tareas de contexto largo.
- Sesgos: no documentados, pero previsibles en funcion del dataset de entrenamiento (no publicado).
- Licencia MIT: permite uso comercial, pero al ser un modelo experimental sin evaluacion publicada, no se recomienda su uso en produccion sin validacion previa.
- Descargas y likes muy bajos (20 descargas, 0 likes): no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidansmyth95/nanoVLM-MobileCLIP-S0-flame27m-grounded-presence-counting-v3
- Modelo base nanoVLM-222M: https://huggingface.co/lusxvr/nanoVLM-222M
- Repositorio nanoVLM en GitHub: https://github.com/huggingface/nanoVLM
- Especificacion de model cards de Hugging Face: https://github.com/huggingface/hub-docs/blob/main/modelcard.md?plain=1
