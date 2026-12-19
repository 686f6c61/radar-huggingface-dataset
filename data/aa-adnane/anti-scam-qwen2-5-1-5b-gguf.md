# aa-adnane/anti-scam-qwen2.5-1.5b-gguf

## Resumen

Anti-Scam 1.5B es un ajuste fino (LoRA) del modelo Qwen2.5-1.5B-Instruct de Alibaba, desarrollado por el usuario aa-adnane y publicado en Hugging Face en formato GGUF Q8_0. Su proposito es actuar como asistente local para usuarios no tecnicos que necesitan evaluar si un mensaje, correo o SMS es sospechoso, devolviendo siempre una respuesta estructurada en tres lineas: veredicto, explicacion y accion recomendada.

El modelo parte de la arquitectura transformer densa de Qwen2.5-1.5B-Instruct, con 1.500 millones de parametros y una ventana de contexto de 32.768 tokens (heredada del modelo base). Al estar cuantizado en Q8_0 y empaquetado para Ollama, su tamano en disco es de aproximadamente 1,65 GB, lo que permite ejecutarlo en portatiles y equipos de sobremesa sin GPU dedicada.

Su relevancia radica en que demuestra un flujo de trabajo completo de ajuste ligero con Unsloth y despliegue local via Ollama para una tarea de seguridad cotidiana. No obstante, se trata de una prueba de concepto v1 entrenada con solo 40 ejemplos, por lo que su robustez en produccion es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer densa de Qwen2.5-1.5B-Instruct, con 1.500 millones de parametros y atencion estandar. Sobre esta base se aplico un ajuste fino con LoRA de rango 16 y lora_alpha 16 mediante la libreria Unsloth, entrenando unicamente los tokens de respuesta (response tokens only). El dataset de entrenamiento consta de 40 ejemplos curados que cubren estafas, mensajes ambiguos y alertas legitimas (codigos 2FA, recordatorios, actualizaciones de entrega).

La innovacion principal no es arquitectonica sino de producto: el autor define un formato de salida estricto de tres lineas (Verdict, Why, Action) que se impone mediante un system prompt incluido en el Modelfile. El modelo cuantizado se exporta a GGUF Q8_0 (aproximadamente 1,65 GB) para su ejecucion con Ollama. No se reporta uso de RLHF ni DPO.

## Capacidades

- Clasificacion de mensajes sospechosos en tres niveles: LIKELY SCAM (High risk), SUSPICIOUS — VERIFY FIRST (Medium risk) y LOOKS LEGITIMATE (Low risk).
- Generacion de texto conversacional en ingles con un formato de salida fijo de tres lineas.
- Explicacion en lenguaje llano de por que un mensaje es sospechoso.
- Recomendacion de una accion practica inmediata.
- Deteccion de patrones comunes de phishing: enlaces sospechosos, solicitudes de pequenas tarifas, urgencia temporal, dominios falsos.
- Reconocimiento de alertas legitimas como codigos 2FA, recordatorios y avisos de entrega.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Filtrado de correos de phishing para usuarios no tecnicos: el modelo recibe el cuerpo del correo y devuelve un veredicto con una explicacion en lenguaje llano y una accion recomendada, pensado para integrarse en un cliente de correo o un bot domestico.
- Analisis de SMS sospechosos en el movil: al ejecutarse en local via Ollama, el usuario puede pegar un SMS recibido y obtener una evaluacion sin enviar el contenido a servicios en la nube.
- Asistente de soporte en hogares y pequenas oficinas: un script local que envia mensajes recibidos al modelo y muestra el veredicto antes de que el usuario interactue con un enlace o pago.
- Educacion y concienciacion en ciberseguridad: el formato fijo de tres lineas facilita mostrar ejemplos reales en talleres, con explicaciones breves y acciones claras.
- Prototipado de filtros antiphishing en pipelines propios: al ser GGUF Q8_0 y estar bajo licencia Apache 2.0, puede incrustarse en scripts de Python que llamen a Ollama y clasifiquen lotes de mensajes.
- Verificacion previa de alertas de entrega o pagos: el modelo distingue entre alertas legitimas (codigos 2FA, avisos de entrega) y solicitudes de pago fraudulentas, util para validar mensajes antes de actuar.
- Demo educativa de ajuste fino con Unsloth: el repositorio sirve como plantilla reproducible para crear asistentes especializados de bajo coste sobre modelos Qwen2.5 pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2 GB en Q8_0, segun el tamano del fichero GGUF (1,65 GB) y el overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: Ollama (metodo documentado por el autor con Modelfile), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anti-Scam 1.5B (este) | 1.500 M | 32.768 tokens | Clasificacion antiphishing en ingles | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | Asistente generalista | Apache 2.0 | Multiples formatos (safetensors, GGUF) |
| Llama 3.2 1B Instruct | 1.230 M | 128.000 tokens | Asistente generalista | Llama 3.2 Community | Multiples formatos |
| Gemma 2 2B Instruct | 2.600 M | 8.192 tokens | Asistente generalista | Gemma Terms | Multiples formatos |

Los modelos comparables son asistentes generalistas; Anti-Scam 1.5B es un ajuste especializado sobre Qwen2.5-1.5B-Instruct con un formato de salida fijo y un dominio muy acotado. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Entrenado con solo 40 ejemplos: es una prueba de concepto v1 y su generalizacion a patrones de estafa no vistos es limitada.
- Requiere el Modelfile con el system prompt: si se ejecuta el GGUF directamente sin configurar el prompt de sistema, el modelo revierte al comportamiento del modelo base.
- Solo soporta ingles: los mensajes en castellano u otros idiomas pueden producir respuestas incorrectas o incoherentes.
- Riesgo de alucinacion: puede clasificar como legitimos mensajes fraudulentos o viceversa, especialmente en casos ambiguos.
- No sustituye la verificacion por canales oficiales: el propio autor advierte de que se deben comprobar los mensajes financieros o personales importantes por vias oficiales.
- Sin datos de evaluacion: no hay benchmarks publicados que cuantifiquen su precision o tasa de falsos positivos.
- Licencia Apache 2.0 en el modelo ajustado, pero sujeta a las condiciones del modelo base Qwen2.5-1.5B-Instruct.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de evaluacion y el tamano minimo del dataset desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aa-adnane/anti-scam-qwen2.5-1.5b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
