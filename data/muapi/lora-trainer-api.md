# Muapi/LoRA-Trainer-API

## Resumen

Muapi/LoRA-Trainer-API no es un modelo de IA, sino un repositorio de integración que documenta el acceso a una API REST alojada y de pago para entrenar adaptadores LoRA sobre distintos modelos de generación de imagen (FLUX, Qwen-Image y Z-Image). Lo publica Muapi, un servicio independiente que actúa como intermediario y no como creador oficial de los modelos base. El repositorio no contiene pesos: únicamente incluye guías de uso, ejemplos de llamadas y tablas de precios por petición.

El problema que resuelve es el de lanzar entrenamientos LoRA personalizados sin gestionar infraestructura de GPU: el usuario sube un archivo ZIP con entre 10 y 50 imágenes (y captions opcionales) junto a una frase disparadora, y el servicio devuelve un archivo `.safetensors` portable que se puede cargar en cualquier pipeline de FLUX Dev u otros modelos compatibles. La API expone ocho endpoints de entrenamiento, entre ellos `flux-lora-trainer`, `z-image-lora-trainer`, `qwen-image-lora-trainer` y variantes específicas para estilos sobre FLUX.1 [dev], FLUX.2 [klein] 4B y 9B.

Es relevante ahora porque reduce el entrenamiento de LoRA a una llamada HTTP con precios por petición que van de 2 a 4,5 USD, lo que interesa a equipos que necesitan adaptar modelos de imagen a personajes, marcas o estilos sin mantener un clúster de entrenamiento. La ficha se centra en la API, ya que no existen parámetros de modelo que describir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de integración de API; no contiene modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (etiqueta `language: en` del repositorio) |
| Licencia | MIT (solo para el código de ejemplo; el servicio es propietario y de pago) |
| Formato de pesos | no disponible para el modelo base; la salida del entrenamiento es `.safetensors` |

## Arquitectura y entrenamiento

El repositorio no describe ninguna arquitectura de red neuronal. Lo que documenta son ocho endpoints REST bajo `https://api.muapi.ai/api/v1` que entrenan adaptadores LoRA sobre modelos base concretos de generación de imagen: FLUX (incluido FLUX.1 [dev] y FLUX.2 [klein] en versiones de 4B y 9B), Qwen-Image (también la variante 2512) y Z-Image (base y no base). Para cada uno se indican campos de entrada como `images_data_url` o `data` (ZIP con las imágenes), `trigger_phrase` o `trigger_word`, `steps` o `training_steps`, `learning_rate` y, en algunos endpoints, `lora_rank` con rango de 1 a 64 y valor por defecto 16.

Los rangos de hiperparámetros documentados son 1.000 a 10.000 pasos en los endpoints de Qwen-Image y Z-Image, y 1.000 a 4.000 pasos en los de estilo sobre FLUX. Las tasas de aprendizaje por defecto varían según el modelo: 0,0001 en Z-Image, 0,0004 en Qwen-Image, 0,0005 en el entrenador de estilo de FLUX.1 [dev] y 5e-5 en los de FLUX.2 [klein]. No se documentan datos de entrenamiento de los modelos base, composición de datasets, uso de RLHF o DPO ni innovaciones técnicas de inferencia.

## Capacidades

- Entrenamiento de LoRA para sujetos o personajes consistentes sobre FLUX Dev, con entrenamiento de estilo como alternativa (`training_style`: `subject` o `style`).
- Entrenamiento de LoRA de estilo sobre FLUX.1 [dev], FLUX.2 [klein] 4B y FLUX.2 [klein] 9B.
- Entrenamiento de LoRA de imagen sobre Qwen-Image y Qwen-Image-2512, con ajuste automático de tasa de aprendizaje y pasos para iteración rápida.
- Entrenamiento de LoRA sobre Z-Image y Z-Image Base con parámetros de pasos, tasa de aprendizaje y rango LoRA configurables.
- Soporte de captions opcionales en el ZIP de datos.
- Integración por API REST con autenticación mediante clave en la cabecera `x-api-key`.
- Consulta de coste previo mediante el endpoint `estimate-cost`.
- Consulta del estado de la petición mediante `GET /predictions/{request_id}`.
- No detectado soporte de tool calling, agentes, razonamiento multietapa, visión, audio ni modo de pensamiento.

## Casos de uso

- **Creación de personajes consistentes para cómic o ilustración**: se sube un ZIP con 10 a 50 imágenes del personaje, se define una frase disparadora y se reciben los `.safetensors` que luego se cargan en cualquier pipeline de FLUX Dev para mantener la identidad visual entre escenas.
- **Adaptación de estilo de marca en generación de imágenes**: con `flux-1-dev-style-lora-trainer` o el equivalente para FLUX.2 [klein], un equipo de marketing entrena un adaptador de estilo (paleta, textura, tratamiento fotográfico) y lo reutiliza en producción sin reentrenar para cada composición.
- **Prototipado rápido de modelos de imagen personalizados**: los endpoints de Qwen-Image y Z-Image aceptan entre 1.000 y 10.000 pasos con tasa y rango configurables, lo que permite iterar entre 1.000 y 2.000 pasos para validar si un concepto es viable antes de invertir más presupuesto.
- **Pipelines de generación en backend sin infraestructura GPU**: una aplicación web que necesite generar imágenes con conceptos propios puede delegar el entrenamiento a la API y almacenar los `.safetensors` en su propio bucket, evitando mantener un clúster de entrenamiento.
- **Integración mediante MCP o cliente agente**: el repositorio está etiquetado con `mcp` y `rest-api`, lo que permite que un orquestador lance el entrenamiento como una llamada HTTP tipificada dentro de un flujo automatizado de producción de activos visuales.
- **Generación de variantes de un mismo producto para catálogo**: se entrena un LoRA de sujeto con fotos del producto y se genera el mismo objeto en distintos fondos y ángulos mediante cualquier pipeline FLUX compatible con el adaptador resultante.
- **Control de costes previo a producción**: el endpoint `estimate-cost` permite estimar el gasto antes de lanzar lotes grandes, algo útil para equipos que entrenan decenas de LoRA al mes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM local: el entrenamiento se ejecuta en la infraestructura del proveedor; el usuario solo envía imágenes y parámetros por HTTP.
- No se requieren GPU para consumir la API. Para la fase de inferencia posterior con el `.safetensors` generado, los requisitos dependen del modelo base sobre el que se entrenó (FLUX, Qwen-Image o Z-Image), cuyos pesos no están incluidos en este repositorio.
- Recomendaciones de GPU no disponibles en la información proporcionada.
- Opciones de despliegue de la API: no aplica; es un servicio hospedado en `https://api.muapi.ai/api/v1`. El repositorio no documenta alternativas autoalojadas para el entrenador.
- Latencia y throughput no disponibles; el repositorio no publica tiempos de entrenamiento por petición.
- Los precios documentados (leídos el 30 de diciembre de 2026) van de 2 USD por `qwen-image-lora-trainer` a 4,5 USD por `flux-2-klein-4b-style-lora-trainer`; el precio por defecto de `flux-lora-trainer` es 3,2 USD.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con otras plataformas de entrenamiento LoRA hospedado, ya que la información proporcionada no incluye cifras de rendimiento, calidad ni latencia de Muapi ni de competidores. La única comparación posible dentro del propio catálogo es la de precios y rangos de hiperparámetros entre endpoints, resumida a continuación.

| Endpoint | Precio por defecto | Pasos | Learning rate por defecto | Rango LoRA |
|---|---|---|---|---|
| `flux-lora-trainer` | 3,2 USD | no disponible | no disponible | no disponible |
| `z-image-lora-trainer` | 2,5 USD | 1.000–10.000 | 0,0001 | 1–64 |
| `qwen-image-lora-trainer` | 2 USD | 1.000–10.000 | 0,0004 | 1–64 |
| `z-image-base-lora-trainer` | 2,5 USD | 1.000–10.000 | 0,0001 | 1–64 |
| `qwen-image-2512-lora-trainer` | 2 USD | 1.000–10.000 | 0,0004 | 1–64 |
| `flux-1-dev-style-lora-trainer` | 2,5 USD | 1.000–4.000 | 0,0005 | no disponible |
| `flux-2-klein-4b-style-lora-trainer` | 4,5 USD | 1.000–4.000 | 5e-5 | no disponible |
| `flux-2-klein-9b-style-lora-trainer` | 4 USD | 1.000–4.000 | 5e-5 | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier expectativa de uso offline o autoalojado no está soportada por esta publicación.
- Es un servicio de pago operado por un tercero independiente (Muapi), no por los creadores de los modelos base (FLUX, Qwen-Image, Z-Image); los precios pueden cambiar sin aviso y los inputs extra, como material de referencia, pueden incrementar el coste.
- La licencia MIT declarada cubre el código de ejemplo del repositorio, no el servicio ni los modelos base; el uso comercial del modelo base debe verificarse con la licencia de cada uno.
- El repositorio está etiquetado únicamente en inglés; no hay evidencia de soporte para captions o documentación en otros idiomas.
- Las etiquetas `pipeline: text-to-image` y `inference: false` indican que el repositorio se indexa como modelo de generación de imagen pero no es directamente inferible en Hugging Face.
- No se publican métricas de calidad, similitud de identidad, diversidad ni tasas de fallo de los LoRA entrenados, por lo que la evaluación queda a cargo del usuario.
- Riesgos habituales de los LoRA de imagen, como sobreajuste al dataset de entrenamiento o dependencia excesiva de la frase disparadora, no están documentados en el repositorio.
- No hay información sobre retención de las imágenes subidas, privacidad del dataset ni política de borrado de los archivos generados.
- 0 descargas y 0 likes a fecha de creación: el repositorio es reciente y no cuenta con validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Muapi/LoRA-Trainer-API
- Página del servicio: https://muapi.ai/lora-trainer
- Playground: https://muapi.ai/playground/flux-lora-trainer
- Obtención de clave API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/LoRA-Trainer-API
- Base URL de la API: https://api.muapi.ai/api/v1
