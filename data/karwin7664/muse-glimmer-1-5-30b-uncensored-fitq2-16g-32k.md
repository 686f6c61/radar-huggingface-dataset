# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k es una cuantización en formato FITQ 2.0 publicada por el usuario karwin7664 sobre el modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. Se trata de un checkpoint orientado a tareas de imagen-texto a texto (pipeline image-text-to-text), es decir, un modelo multimodal conversacional derivado de un fine-tune sin censura de Muse-Glimmer-1.5-30B. La cuantización FITQ 2.0 emplea redondeo trellis bilateral (`H_out`) y está calibrada para ejecutarse en GPUs con 16 GB de VRAM manteniendo una ventana de contexto de 32k.

El paquete ocupa aproximadamente 14,0 GB en el repositorio, con pesos en motivación mixta safetensors y una cuantización nominal de 3,24 bits por peso (etiqueta 16G-32k). Según la model card, el reparto estimado es de 11,69 GiB para los pesos de texto y 1,35 GiB para la parte visual `fq6`, a lo que se suma la caché KV de 32k, que ocupa 0,482 GiB en FP16 o 0,241 GiB en INT8. Esta combinación lo convierte en una opción poco habitual para desplegar un modelo multimodal de 30B nominales en hardware de consumo de gama alta.

La relevancia del repositorio es doble: por un lado, permite ejecutar un modelo multimodal sin las restricciones de alineación típicas de los lanzamientos comerciales; por otro, introduce el formato FITQ 2.0 y su cadena de herramientas (Morrowmake/fitq v2.0.1), con soporte de inferencia nativa previsto para CUDAXceed v1.1. Hay que tener en cuenta que el repo no registra descargas ni likes y que los metadatos del Hub informan de 4.510.993.808 parámetros en los pesos, muy por debajo de los 30B que sugiere el nombre, lo que probablemente refleja la cuenta de parámetros efectivos tras la cuantización trellis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text derivado de Muse-Glimmer-1.5-30B; la libreria es `trellis`) |
| Parametros totales | 30B nominales segun el nombre del checkpoint; metadatos Hub: 4.510.993.808 parametros en los pesos |
| Parametros activos | No disponible |
| Longitud de contexto | 32k tokens (indicado en el nombre y en la model card) |
| Tipos de cuantizacion | FITQ 2.0 (trellis, 3,24 bpw), etiqueta 16G-32k; pesos de texto y vision en `fq6` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (preservada del modelo base) |
| Formato de pesos | Safetensors (formato trellis/FITQ 2.0) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna del modelo base en la informacion proporcionada. El pipeline declarado es image-text-to-text, lo que confirma que el modelo acepta imagenes y texto como entrada y genera texto. La documentacion menciona dos componentes separados: pesos de texto (11,69 GiB) y pesos de vision (1,35 GiB, cuantizados en `fq6`), lo que sugiere una arquitectura de decoder de lenguaje acoplada a un codificador visual.

El proceso de cuantizacion se realizo con Morrowmake/fitq v2.0.1, un cuantizador trellis abierto con redondeo bilateral `H_out` y una herramienta de verificacion y evaluacion asociada (`fitq eval`). La model card afirma que el checkpoint fue evaluado frente al modelo original en BF16. No se especifican datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas del modelo base. El modelo subyacente es un fine-tune sin censura de Muse-Glimmer-1.5-30B publicado por OpenUncensored.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento multimodal: descripcion de imagenes, preguntas y respuestas sobre contenido visual.
- Procesamiento de contexto de 32k tokens.
- Fine-tune sin censura: el alineamiento del modelo base se ha relajado, lo que amplia el rango de temas admitidos.
- No disponible: tool calling, function calling, modo thinking, capacidades de audio y soporte multilingue explicito no se mencionan en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes en entornos sin filtros restrictivos: el modelo puede describir y razonar sobre imagenes con un contexto de 32k tokens, adecuado para tareas de analisis documental o forense donde otros modelos aplican rechazos.
- Investigacion sobre alineacion y seguridad: al ser un fine-tune sin censura, sirve como referencia para estudiar el efecto de eliminar el alineamiento en modelos multimodales, comparando sus respuestas con las del modelo original.
- Despliegue en GPU de 16 GB: la cuantizacion FITQ 2.0 permite ejecutar un modelo de 30B nominales con contexto de 32k en tarjetas de consumo o profesionales de gama media, como aplicaciones locales de asistencia visual.
- Prototipado de asistentes visuales conversacionales: el formato conversacional y la ventana de 32k permiten mantener diálogos largos con historial de imagenes y texto.
- Generacion de descripciones y anotaciones de datasets de imagenes: el modelo puede producir texto descriptivo sobre lotes de imagenes, util para preetiquetado.
- Evaluacion de la cadena FITQ 2.0: el checkpoint sirve como caso de prueba para validar el cuantizador y el motor de inferencia CUDAXceed, dado que la model card referencia herramientas de verificacion (`fitq eval`, `Morrowmake/fitq`).
- Entornos de baja latencia visual en local: con 11,69 GiB de pesos de texto y 1,35 GiB de vision, es posible mantener el modelo cargado en una GPU de 16 GB y atender peticiones visuales sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint fue evaluado frente al modelo original en BF16 mediante `fitq eval`, pero no se incluyen las cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: ~13,04 GiB para pesos (11,69 GiB de texto + 1,35 GiB de vision `fq6`) mas la cache KV de 32k (0,482 GiB en FP16 o 0,241 GiB en INT8). Encaja en GPUs de 16 GB.
- GPU recomendadas: tarjetas con 16 GB o mas; la model card menciona soporte de CUDAXceed para NVIDIA `sm_61..sm_121a`, con forked por arquitectura (Volta, Turing, Ampere, Ada, Blackwell).
- GPU de consumo: cabe en GPU de consumo con 16 GB como RTX 4080/4090 (24 GB) o RTX 5070 Ti en el límite; modelos de 12 GB no son suficientes.
- Opciones de despliegue: inferencia nativa prevista en CUDAXceed v1.1 y sus forked por arquitectura; verificacion y evaluacion mediante Morrowmake/fitq v2.0.1. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k | 30B nominales (4,51B en metadatos) | 32k | Apache-2.0 | safetensors / FITQ 2.0 | Cuantizado a 3,24 bpw; pensado para 16 GB |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar |
| Alternativas multimodales de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

Los datos comparativos frente a otros modelos multimodales de tamano similar no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tune sin censura elimina parte del alineamiento del modelo base, lo que puede producir contenido inapropiado o no seguro en produccion; requiere filtrado o politicas propias.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de un modelo derivado conviene revisar las obligaciones de atribucion y las condiciones del modelo base.
- Los metadatos indican 4.510.993.808 parametros, muy por debajo de los 30B del nombre; la documentacion no aclara la discrepancia, por lo que hay que verificar el comportamiento real del checkpoint.
- No hay resultados de benchmarks publicados, por lo que la degradacion frente al modelo BF16 no es cuantificable con los datos disponibles.
- No se declaran idiomas soportados; la capacidad multilingue no esta garantizada.
- El soporte de inferencia nativa FITQ 2.0 en CUDAXceed esta previsto para v1.1; hasta entonces solo hay herramientas de verificacion, lo que puede complicar el despliegue en motores estandar.
- Riesgo de alucinacion: no documentado explicitamente, pero aplicable a modelos generativos de esta familia en tareas visuales y de texto.
- El repositorio tiene 0 descargas y 0 likes, sin senales de uso comunitario ni mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- CUDAXceed (hub de inferencia): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador FITQ 2.0: https://github.com/Morrowmake/fitq
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed , https://github.com/wjsghk7664/TuringXceed , https://github.com/wjsghk7664/AmpereXceed , https://github.com/wjsghk7664/AdaXceed , https://github.com/wjsghk7664/BlackwellXceed
- Cuenta X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
