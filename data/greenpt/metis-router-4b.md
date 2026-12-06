# GreenPT/metis-router-4b

## Resumen

Metis Router 4B es un modelo de decisión especializado en enrutamiento (routing) de peticiones entre distintos modelos de un catálogo. Lo desarrolla GreenPT y se construye como un adaptador LoRA (rango 16) más una cabeza de decisión de tipo pointer sobre el modelo base congelado Qwen/Qwen3.5-4B. No genera texto libre: lee un catálogo de modelos, una política de enrutamiento y una petición entrante, y devuelve en una sola pasada una probabilidad para cada posible respuesta de enrutamiento.

El modelo resuelve el problema de seleccionar dinámicamente a qué modelo derivar cada solicitud en función de coste, latencia, calidad, emisiones de carbono, región y reglas duras de política. La innovación clave es que los nombres y números del catálogo se inventan en cada ejemplo de entrenamiento, de modo que el modelo aprende a comparar los datos que recibe en tiempo de servicio en lugar de memorizar modelos concretos; así, precios, reglas y modelos pueden cambiar sin reentrenar.

Se publica como checkpoint de investigación (`routing5-policy3x`, 2026-12-04) con código de carga (`integrated_decisions_v2/`) y un script de servidor incluidos. El repo ocupa 0,2 GB y la interfaz de entrada/salida sigue el esquema TypeSafe Jev `/v1/systemone`. Es relevante ahora porque aborda el enrutamiento como un problema de calibración probabilística y no como generación de texto, lo que permite integrarlo en pipelines de serving con reglas de negocio explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-4B congelado) + adaptador LoRA rango 16 + cabeza de decisión pointer |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; el adaptador LoRA añade un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; heredada del modelo base Qwen3.5-4B |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (la tarea es de decisión estructurada, no generación multilingüe) |
| Licencia | other / mixed-see-card (licencia mixta, consultar la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B congelado y le superpone un adaptador LoRA de rango 16 junto con una cabeza de decisión de tipo pointer que produce distribuciones de probabilidad sobre las respuestas candidatas (opciones de modelo, sí/no o niveles de score). El entrenamiento continuó desde el checkpoint de la ronda 2 Metis Hybrid 4B (GreenPT/metis-hybrid-4b, repositorio privado). La entrada se estructura en tres bloques: el catálogo de modelos (precio por millón de tokens de entrada y salida, energía por 1.000 tokens, intensidad de carbono de la red, tiempo hasta el primer token, tokens por segundo, calidad por tipo de tarea, región, pesos abiertos y estado), la política de enrutamiento (reglas duras numeradas más un objetivo) y la petición o su perfil.

Una decisión de diseño destacable es que los nombres de modelos y las cifras se inventan en cada ejemplo de entrenamiento, forzando al modelo a razonar sobre los números del catálogo en lugar de memorizar entidades. Los catálogos de entrenamiento tenían entre 3 y 8 modelos. La salida es estructurada y calibrada: para preguntas de tipo `choice` devuelve la etiqueta elegida, el mapa de probabilidades y la confianza (probabilidad máxima); para `noul` devuelve P(verdadero); para `score` devuelve el nivel esperado con su distribución. No se documentan en la información disponible detalles sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Enrutamiento de peticiones entre modelos de un catálogo, devolviendo una distribución de probabilidad por respuesta en una sola pasada.
- Preguntas de tipo `choice` (selección de modelo o `no_eligible_model`), `noul` (sí/no, por ejemplo para escalado) y `score` (nivel esperado con distribución).
- Comparación de métricas de coste, latencia, carbono, calidad por tarea, región y pesos abiertos leídas del catálogo en tiempo de servicio.
- Aplicación de políticas con reglas duras (encaje de contexto, calidad mínima, datos personales en la UE, topes de coste, latencia y carbono, solo pesos abiertos) más un objetivo de optimización.
- Soporte de cadenas de fallback mediante el campo `status` (`up`, `down`, `rate_limited`) y órdenes de preferencia.
- Perfilado de peticiones por tipo de tarea (`code`, `reasoning`, `writing`, `extraction`), tokens de entrada/salida, adjuntos, tool calling y clase de datos.
- Salida calibrada con confianza, apta para umbrales y lógica de escalado.
- No genera texto libre ni realiza razonamiento multi-step en el sentido de agentes; es exclusivamente un modelo de decisión.

## Casos de uso

- Enrutamiento inteligente en una pasarela LLM: el modelo recibe el catálogo de proveedores y la petición, y devuelve qué modelo usar minimizando coste, integrándose en un gateway que despacha la llamada real.
- Control de costes en producción: con un objetivo de coste mínimo por petición (tokens de entrada por precio de entrada más tokens de salida por precio de salida), selecciona el modelo más barato que cumpla las reglas de calidad y latencia.
- Cumplimiento de residencia de datos: aplica la regla de que las peticiones con datos personales solo van a regiones `eu-*`, útil en despliegues con requisitos GDPR.
- Optimización de huella de carbono: con un objetivo de carbono mínimo (tokens totales por energía por token por intensidad de red de la región), enruta hacia las opciones menos emisivas bajo un tope de gCO2e.
- Escalado selectivo: mediante preguntas `noul` sobre si el modelo por defecto puede atender la petición, decide cuándo escalar a un modelo superior.
- Cadenas de fallback ante caídas: con el campo `status` y un orden de preferencia, selecciona el primer modelo disponible que cumpla todas las reglas cuando un proveedor está caído o limitado.
- Cumplimiento de SLA de latencia: con un tope de latencia total (tiempo hasta el primer token más tokens de salida dividido por tokens por segundo), descarta modelos que no cumplen el objetivo de tiempo de respuesta.

## Benchmarks y rendimiento

| Escenario | Resultado |
|---|---|
| Catálogos de 9 a 12 modelos | 81,3 % de acierto |
| Formato de petición distinto al de entrenamiento | Aproximadamente 9 puntos por debajo |
| Calidad mínima igual a un score del catálogo (sonda de 12 peticiones) | 6 de 6 correctas |
| Calidad mínima entre dos scores del catálogo (sonda de 12 peticiones) | 4 de 6 incorrectas (dejó pasar el modelo un punto por debajo, a menudo con confianza superior a 0,9) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: al partir de Qwen3.5-4B congelado, se requiere cargar el modelo base (aproximadamente 8 GB en FP16) más el adaptador LoRA y la cabeza pointer, de tamaño reducido.
- GPU recomendadas: A100, H100 o L40S para serving de alta concurrencia; RTX 4090 o RTX 3090 viables para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más de VRAM en FP16; en cuantización de 8 bits cabría en GPUs de 8-10 GB (aunque el repo no documenta cuantizaciones).
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; el repo incluye código de carga (`integrated_decisions_v2/`) y un script de servidor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metis Router 4B | Router de decisión (LoRA sobre Qwen3.5-4B) | Base 4B + LoRA | No disponible | other / mixed-see-card | Hugging Face (público) |
| Metis Hybrid 4B (ronda 2) | Checkpoint previo del mismo linaje | 4B | No disponible | No disponible (repo privado) | Privado |
| Qwen3.5-4B | LLM de propósito general (base) | 4B | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros enrutadores en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación (`routing5-policy3x`), no un modelo listo para producción sin validación adicional.
- Solo funciona bien con peticiones en el formato con el que fue entrenado; con otra redacción o disposición pierde aproximadamente 9 puntos de acierto.
- El perfil de la petición (tipo de tarea, tokens, adjuntos, tool calling, clase de datos) debe fijarse externamente; deducirlo del texto crudo no es un uso soportado.
- La calidad mínima debe coincidir con un score presente en el catálogo; fijarla entre dos scores provoca errores frecuentes con confianza alta (más de 0,9), lo que puede enmascarar fallos.
- Solo se entrenaron cuatro tipos de tarea (`code`, `reasoning`, `writing`, `extraction`); otros tipos no están soportados.
- Los catálogos de entrenamiento tenían de 3 a 8 modelos; con 9 a 12 el acierto baja a 81,3 %, y no se documenta comportamiento con catálogos mayores.
- Los scores de calidad los aporta el usuario y deben estar en una escala común; una escala inconsistente degrada las decisiones.
- Riesgo de calibración excesiva: la alta confianza no garantiza acierto en configuraciones fuera de distribución.
- Licencia mixta (`mixed-see-card`): es imprescindible revisar las condiciones antes de cualquier uso comercial.
- No se documentan sesgos idiomáticos ni de otro tipo, ni idiomas soportados, al ser un modelo de decisión estructurada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenPT/metis-router-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint previo (privado): GreenPT/metis-hybrid-4b
