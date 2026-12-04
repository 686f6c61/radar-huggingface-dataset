# appcrafttechnologies/aurdio-intent-qwen2.5-0.5b-gguf

## Resumen

Aurdio Intent es un ajuste fino del modelo Qwen2.5-0.5B-Instruct desarrollado por AppCraft Technologies para su reproductor de musica Aurdio en Android. El modelo resuelve un problema muy acotado: convertir una peticion corta en lenguaje natural ("sube los graves", "pasa a la siguiente cancion", "que significa DAC?") en una accion JSON tipada que la aplicacion valida y ejecuta con su propio codigo determinista. No es un modelo conversacional general, sino un clasificador de intenciones con salida estructurada.

Tecnicamente es un transformer decoder-only de 494 millones de parametros, ajustado mediante LoRA (r=16, alpha=32, 3 epocas, lr 2e-4) sobre el modelo base y convertido a GGUF con cuantizacion Q4_K_M (397,8 MB). La inferencia se ejecuta integramente en el telefono mediante llama.cpp, sin que ninguna peticion ni salida abandone el dispositivo.

Su relevancia practica esta en el patron de diseno: un modelo pequeno, especializado y empaquetado para ejecucion local, integrado como propuesta no confiable dentro de una aplicacion que valida cada accion antes de aplicarla. Es un ejemplo claro de como un modelo de 0,5B puede sustituir a un servicio en la nube para tareas de intencion bien delimitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens; el ajuste no documenta cambios) |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`aurdio-intent-qwen2.5-0.5b-q4_k_m.gguf`) |
| Tamano del fichero | 397.807.360 bytes |
| SHA-256 | `c57556065df54ae9d1d66075e241b41329a3b668720de875a72efd391303f203` |
| Version del modelo | 2026-09-22 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, y se ajusta con LoRA de rango 16 y alpha 32 durante 3 epocas con tasa de aprendizaje 2e-4. El adaptador se fusiona en los pesos base y el resultado se convierte a GGUF en cuantizacion Q4_K_M. No se documentan innovaciones arquitectonicas adicionales: el interes esta en la especializacion, no en el diseno del modelo.

Los datos de entrenamiento son aproximadamente 36.000 ejemplos sinteticos en ingles, generados de forma programatica a partir del esquema de acciones propio de Aurdio, con variedad de formulaciones, erratas y lenguaje informal. No se usaron datos de usuarios, datos personales ni contenido raspado de la web. La model card no menciona fases de RLHF ni DPO posteriores al ajuste supervisado.

## Capacidades

- Clasificacion de intenciones: mapea una peticion a una de las 20 acciones soportadas por la aplicacion.
- Ajuste de ecualizador: genera deltas en dB por banda.
- Presets de sonido con nombre y carga de presets guardados.
- Control de reproduccion: pista siguiente, pausa, reanudacion y transporte en general.
- Control de volumen.
- Acciones de deshacer, confirmar y restablecer.
- Explicacion de terminos de audio (por ejemplo, que significa DAC).
- Respuesta de ayuda dentro de la aplicacion.
- Rechazo educado de peticiones no soportadas o fuera de alcance.
- Salida en JSON tipado, validable por codigo determinista.
- No soporta tool calling generico, agentes multi-paso ni vision.
- Multilingue: solo ingles.

## Casos de uso

- Asistente de voz en reproductor movil: el modelo traduce una frase corta del usuario en una accion JSON que la app valida y ejecuta; encaja porque el espacio de acciones esta cerrado y el modelo se entreno exactamente para ese esquema.
- Ajuste de ecualizacion por lenguaje natural: convierte "dale mas cuerpo a los graves" en deltas de dB por banda, con proteccion de headroom y clipping aplicada por el codigo de la app.
- Control de reproduccion manos libres: "pasa a la siguiente", "pausa", "sube el volumen" se resuelven localmente sin latencia de red ni coste de API.
- Explicacion de conceptos de audio dentro de la app: responde a preguntas como "que es un DAC?" como accion de ayuda acotada, sin salir del dominio.
- Confirmacion y deshacer de cambios de sonido: el modelo propone la accion y la app exige confirmacion del usuario antes de aplicar el cambio, lo que permite un flujo seguro de modificacion de ajustes.
- Asistencia offline y con privacidad: al ejecutarse en el telefono con llama.cpp, funciona sin conexion y sin enviar audio ni texto a servidores externos, adecuado para usuarios sensibles a la privacidad.
- Filtrado de peticiones fuera de alcance: rechaza solicitudes no relacionadas con el reproductor, reduciendo el ruido en la interfaz conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision de clasificacion, exactitud de JSON, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M ocupa unos 398 MB; la inferencia en llama.cpp requiere del orden de 0,5-1 GB de memoria en funcion del contexto y del backend.
- GPU dedicada: no necesaria; el objetivo es ejecucion en CPU de telefono movil.
- GPU consumer: cabe sobradamente en cualquier GPU con 2 GB o mas (GTX 1650, RTX 3050, RTX 4090), aunque no es el escenario previsto.
- Despliegue: llama.cpp (formato nativo), asi como Ollama o cualquier runtime compatible con GGUF; no se documenta soporte de vLLM ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Aurdio Intent (este) | 494 M | no disponible | Apache 2.0 | Clasificacion de intenciones de audio, solo ingles, GGUF Q4_K_M |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | Chat general multilingue |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 tokens | Apache 2.0 | Chat general, mayor capacidad y coste |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens | Apache 2.0 | Chat general en dispositivo |

La comparacion con modelos de proposito general es orientativa: Aurdio Intent sacrifica amplitud por precision en un esquema cerrado de 20 acciones, por lo que no es sustituible por un modelo mayor sin reentrenamiento o prompting especifico.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera del formato de prompt y del esquema de acciones de Aurdio se comporta como un modelo pequeno y poco fiable.
- Solo ingles: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinacion en la salida JSON: por eso la app valida cada accion con codigo determinista y exige confirmacion del usuario para cambios de sonido.
- Entrenamiento exclusivamente con datos sinteticos: puede no cubrir formulaciones reales de usuarios fuera de la distribucion generada.
- Una unica cuantizacion publicada (Q4_K_M); no hay variantes Q8, Q5 o F16 en el repositorio.
- Sin metricas publicadas de precision, latencia ni robustez ante entradas adversarias.
- Licencia Apache 2.0: permite uso comercial con atribucion a Qwen (Alibaba Cloud) y a AppCraft Technologies por las modificaciones.
- No dispone de acceso a ficheros, red ni base de datos; cualquier integracion que le otorgue esas capacidades queda fuera del diseno previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appcrafttechnologies/aurdio-intent-qwen2.5-0.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
