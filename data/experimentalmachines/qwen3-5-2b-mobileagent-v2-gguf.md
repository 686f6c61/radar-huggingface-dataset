# experimentalmachines/Qwen3.5-2B-MobileAgent-v2-GGUF

## Resumen

Qwen3.5-2B-MobileAgent-v2-GGUF es una distribucion en formato GGUF de un modelo derivado de Qwen3.5-2B, ajustado por el colectivo ExperimentalMachines para actuar como agente de interfaz grafica en telefonos Android. El modelo recibe capturas de pantalla junto con un objetivo en lenguaje natural y produce la siguiente accion sobre la UI. Esta version concreta es la que se uso en las evaluaciones del proyecto y se mantiene publicada unicamente para reproducir resultados; el propio autor la marca como no recomendada y redirige a LFM3-VL-2B-MobileAgent como sustituta.

El modelo base del ajuste es Qwen3.5-2B-MobileAgent-Dev-MultiSource, a su vez derivado de Qwen/Qwen3.5-2B. Con 1.881.825.088 parametros (aproximadamente 1,88 mil millones), es un modelo pequeno pensado para ejecucion local en dispositivos moviles o en hardware de gama baja. La distribucion incluye dos artefactos: el modelo de lenguaje cuantizado en Q4_K_M y un proyector de vision en F16, ambos generados con llama.cpp.

Su relevancia es acotada y experimental: demuestra un pipeline completo de agente movil (captura, razonamiento visual, accion) sobre un modelo de menos de 2B parametros, con licencia Apache-2.0 y pesos en GGUF que caben en un telefono moderno. No obstante, se trata de un artefacto de investigacion con contexto efectivo de 8 pasos y sin interaccion con telefonos reales durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Qwen3.5-2B mas proyector de vision), no se detalla la configuracion interna |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la invocacion de referencia de llama-server; el historial de agente se limita a 8 pasos de texto |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; F16 para el proyector de vision (mmproj) |
| Idiomas soportados | Ingles (objetivos en ingles; unico idioma declarado) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje y mmproj) |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base Qwen3.5-2B ni la composicion del dataset de ajuste. La model card indica que el modelo se entreno exclusivamente con demostraciones grabadas y que nunca interactuo con un telefono real durante el entrenamiento. El ajuste se realizo sobre el modelo experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-MultiSource, que a su vez parte de Qwen/Qwen3.5-2B; la relacion declarada en Hugging Face es "quantized".

La innovacion tecnica del artefacto es el pipeline multimodal para agentes moviles: el modelo recibe una captura de pantalla por paso junto con el objetivo en ingles y un historial de texto de hasta 8 pasos, y emite la siguiente accion. La conversion a GGUF se realizo con llama.cpp en el commit `cd959bae9`, generando el modelo de lenguaje en Q4_K_M y el proyector de vision en F16 a partir del modelo fusionado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Comprension de capturas de pantalla de interfaz movil (image-text-to-text) y generacion de la siguiente accion sobre la UI.
- Ejecucion de tareas de agente GUI en Android a partir de un objetivo en lenguaje natural en ingles.
- Razonamiento multi-paso limitado: historial de texto de hasta 8 pasos, una captura por paso.
- Generacion de texto conversacional (etiqueta `conversational` en Hugging Face).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo mediante APIs compatibles.
- Capacidades multilingues: solo ingles declarado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.
- Vision: si, mediante el proyector mmproj en F16.
- Audio: no disponible.

## Casos de uso

- Prototipado de agentes GUI moviles: sirve como referencia reproducible para validar pipelines de captura de pantalla, razonamiento y accion sobre Android, ya que es exactamente el artefacto sobre el que se ejecutaron las evaluaciones del proyecto.
- Investigacion en agentes multimodales de bajo coste: permite estudiar el comportamiento de un modelo de menos de 2B parametros en tareas de control de UI sin depender de infraestructura en la nube.
- Reproduccion de resultados academicos: al estar publicado el binario exacto de las evaluaciones y el arnes de benchmarks en el repositorio del proyecto, se puede replicar la comparativa frente a otros modelos.
- Pruebas de despliegue en dispositivo: con Q4_K_M y un proyector F16, el modelo cabe en telefonos de gama media-alta, lo que permite medir latencia y consumo reales en hardware movil.
- Automatizacion de pruebas de UI: un agente que interpreta capturas puede generar secuencias de interaccion para validar flujos de aplicaciones en entornos de test controlados.
- Educacion y divulgacion: ejemplo didactico de ajuste fino multimodal con cuantizacion GGUF y servicio via llama-server con una unica linea de comandos.
- Evaluacion de tecnicas de cuantizacion: comparar Q4_K_M frente al modelo original en tareas de percepcion visual y decision de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al documento de resultados del repositorio del proyecto (`docs/results.md`), pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,88 B parametros, el fichero Q4_K_M ocupa del orden de 1,1-1,2 GB y el proyector F16 anade unos cientos de MB; el repositorio completo pesa 1,9 GB.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, el modelo es apto para GPUs de consumo, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del fichero cuantizado, aunque no se confirma en la documentacion.
- Opciones de despliegue: llama.cpp mediante `llama-server` con los flags `-m`, `--mmproj` y `-c 8192`; el tag `endpoints_compatible` sugiere compatibilidad con APIs estilo OpenAI. No se mencionan vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El contexto de servicio de referencia es de 8192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-MobileAgent-v2-GGUF (este) | 1,88 B | 8192 tokens en servicio; historial de agente de 8 pasos | Apache-2.0 | GGUF en Hugging Face | Modelo de desarrollo, no recomendado por el autor |
| LFM3-VL-2B-MobileAgent | no disponible | no disponible | no disponible | Hugging Face | Alternativa recomendada por el propio autor de este modelo |
| Qwen3.5-2B-MobileAgent-Dev-MultiSource | 1,88 B (base) | no disponible | Apache-2.0 | Hugging Face | Modelo base sin cuantizar del que deriva este GGUF |
| Qwen/Qwen3.5-2B | 1,88 B (aprox.) | no disponible | Apache-2.0 | Hugging Face | Modelo generalista original, sin ajuste para agentes moviles |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo mantiene solo para reproducir resultados y recomienda explicitamente no usarlo, redirigiendo a LFM3-VL-2B-MobileAgent.
- Modelo de investigacion: no debe dejarse actuar de forma desatendida en un telefono con cuentas reales, mensajes o pagos.
- Solo acepta objetivos en ingles; no hay soporte multilingue declarado.
- Una unica captura de pantalla por paso y sin memoria mas alla del historial de texto de 8 pasos, lo que limita tareas largas o con cambios de contexto amplios.
- Entrenado unicamente con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento, por lo que puede generalizar mal a estados de UI no vistos.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz y en la seleccion de acciones no validas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones tecnicas y la advertencia del autor desaconsejan su uso en produccion.
- El artefacto esta atado a un commit concreto de llama.cpp (`cd959bae9`); cambios posteriores en el formato o en el soporte de mmproj pueden afectar al servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-v2-GGUF
- Modelo base del ajuste: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-MultiSource
- Alternativa recomendada por el autor: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
