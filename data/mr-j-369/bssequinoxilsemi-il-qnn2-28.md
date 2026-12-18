# Mr-J-369/BSSEquinoxILSemi-IL-qnn2.28

## Resumen

BSSEquinoxILSemi-IL-qnn2.28 es una conversión a formato Qualcomm QNN (Qualcomm Neural Network) del modelo de difusión de texto a imagen BSSEquinoxILSemi_v50, pensada para ejecutarse sobre la NPU (unidad de procesamiento neuronal) de los SoC Snapdragon de gama alta. El autor del repositorio, Mr-J-369, publica el paquete bajo licencia Apache 2.0 con el objetivo de habilitar la generación de imágenes SDXL en dispositivos móviles Android, concretamente en los chips Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5.

El modelo se deriva de BSSEquinoxILSemi_v50, un checkpoint SDXL de estética semi-realista publicado en Civitai, y se distribuye como artefacto QNN listo para integración en aplicaciones Android. La relevancia de esta publicación radica en que demuestra la viabilidad de ejecutar modelos de difusión de gran tamaño (repositorio de 11,1 GB) de forma local en NPUs móviles, un nicho todavía poco cubierto frente a las soluciones en la nube.

No se han publicado datos sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas soportados en la información disponible; los únicos parámetros de generación recomendados por el autor son 25-40 pasos, CFG de 7 y el sampler Euler A con Karras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL (Stable Diffusion XL), convertido a formato QNN para NPU Qualcomm |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato QNN; el autor no detalla niveles de cuantización) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN (Qualcomm Neural Network); el repositorio pesa 11,1 GB |
| Pipeline | text-to-image |
| Plataformas objetivo | Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5 |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint SDXL BSSEquinoxILSemi_v50, un modelo de difusión latente de la familia Stable Diffusion XL. El autor no documenta el proceso de conversión a QNN ni los detalles de cuantización aplicados, por lo que no se dispone de información sobre el formato exacto de los pesos, el esquema de cuantización (por ejemplo, int8 o int16) ni los requisitos precisos de memoria.

Tampoco se especifican los datos de entrenamiento del modelo base: número de tokens o pares imagen-texto, composición del dataset, uso de RLHF/DPO o ajuste fino adicional. La model card únicamente indica que BSSEquinoxILSemi_v50 es un modelo SDXL semi-realista publicado en Civitai y que la conversión está orientada a la NPU de Qualcomm mediante QNN.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con el modelo SDXL subyacente.
- Estética semi-realista, según la descripción del modelo base BSSEquinoxILSemi_v50.
- Ejecución en NPU de Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5 mediante el runtime QNN de Qualcomm.
- Integración en aplicaciones Android, como demuestra la app Fancy AI del propio autor.
- Compatibilidad con el proyecto Local Dream, un runtime de difusión para Android.
- Parámetros de generación recomendados: 25 a 40 pasos, CFG de 7, sampler Euler A con Karras.
- No consta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- **Generación de imágenes en aplicaciones Android**: el modelo puede integrarse en apps nativas que ejecuten SDXL en la NPU del dispositivo, como Fancy AI, ofreciendo generación local sin depender de servicios en la nube.
- **Prototipado de experiencias creativas en móvil**: desarrolladores que quieran ofrecer generación de avatares, ilustraciones o fondos de pantalla directamente en el teléfono, con latencia determinada por la NPU del Snapdragon.
- **Aplicaciones de privacidad estricta**: escenarios en los que el usuario no puede enviar prompts a servidores externos; el procesamiento íntegro en NPU evita la salida de datos del dispositivo.
- **Pruebas de rendimiento en NPU**: evaluación de la viabilidad de modelos de difusión SDXL en SoC móviles, útil para equipos de investigación en eficiencia energética e inferencia en el borde.
- **Integración con Local Dream**: uso del modelo dentro del proyecto Local Dream para experimentar con pipelines de difusión en Android.
- **Generación de contenido semi-realista para apps de ocio**: retratos estilizados, escenas ilustradas o material promocional generado en el propio dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **Dispositivo objetivo**: exclusivamente Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5 (según la model card). No hay soporte documentado para GPU de escritorio ni para otras NPUs.
- **VRAM/RAM**: no disponible. El repositorio ocupa 11,1 GB, pero el autor no detalla el consumo en tiempo de ejecución.
- **GPU recomendadas**: no aplica; el modelo está pensado para NPU Qualcomm. No se indica compatibilidad con A100, H100, RTX 4090 ni GPUs consumer.
- **Opciones de despliegue**: runtime QNN de Qualcomm, integrado en apps Android como Fancy AI o mediante Local Dream. No consta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no de difusión).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|
| BSSEquinoxILSemi-IL-qnn2.28 | SDXL convertido a QNN | NPU Snapdragon 8 Gen 3/4/5 | Apache 2.0 | Hugging Face (0 descargas, 12 likes) |
| BSSEquinoxILSemi_v50 | SDXL original | GPU / Civitai | no disponible | Civitai |
| SDXL base (Stability AI) | SDXL | GPU / NPU vía conversión | CreativeML OpenRAIL++-M | Hugging Face |
| Local Dream (runtime) | Runtime de difusión Android | Android | no disponible | GitHub |

La comparativa con modelos de la misma categoría (SDXL convertidos a QNN para NPU móvil) no está disponible en la información proporcionada; el ecosistema de checkpoints SDXL en formato QNN es reducido y el autor no cita alternativas directas.

## Limitaciones y advertencias

- **Compatibilidad muy restringida**: solo funciona en Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5. No hay soporte para otros SoC, GPUs de escritorio ni entornos de servidor.
- **Documentación escasa**: no se detallan parámetros, cuantización, arquitectura interna ni requisitos de memoria; dificulta la reproducibilidad y la integración en producción.
- **Riesgo de alucinación visual**: como todo modelo de difusión, puede generar artefactos, anatomías incorrectas o contenido incoherente con el prompt; no se documentan evaluaciones de calidad.
- **Sesgos**: no se han publicado análisis de sesgos del modelo base BSSEquinoxILSemi_v50 ni de la conversión.
- **Licencia**: Apache 2.0 en el repositorio, pero la licencia del modelo base en Civitai no está confirmada en la información disponible; conviene verificarla antes de uso comercial.
- **Madurez**: 0 descargas y 12 likes en el momento de la consulta; el modelo es muy reciente y no cuenta con validación comunitaria extensa.
- **Sin soporte multilingüe documentado**: los prompts se procesan con el codificador de texto de SDXL, pero el autor no especifica idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-J-369/BSSEquinoxILSemi-IL-qnn2.28
- Modelo base en Civitai: https://civitai.red/models/1833737/bss-equinox-il-semi-realistic-model?modelVersionId=2973682
- Local Dream (GitHub): https://github.com/xororz/local-dream
- LaylaAI: https://www.layla-network.ai/
- Fancy AI (Google Play): https://play.google.com/store/apps/details?id=com.fancyai
- Apoyo al autor: https://ko-fi.com/mrj369
