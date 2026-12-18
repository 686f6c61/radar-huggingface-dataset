# Mr-J-369/intorealismUltra_Amateur_v40_qnn2.28_8gen3

## Resumen

intorealismUltra_Amateur_v40_qnn2.28_8gen3 es una conversión a formato QNN del modelo de difusión SDXL intorealismUltra_v40 (variante Amateur), publicada por el usuario Mr-J-369 para ejecutarse sobre la NPU de los SoC Qualcomm Snapdragon de octava generación (8 Gen 3, 8 Gen 4 y 8 Gen 5). El modelo original es un checkpoint de texto-a-imagen basado en SDXL, procedente de Civitai, y esta versión ha sido empaquetada con el runtime QNN 2.28 para inferencia en dispositivo móvil.

La relevancia de esta ficha radica en que muestra el patrón de despliegue de modelos generativos de imagen en NPU móvil: no es un modelo nuevo entrenado desde cero, sino una adaptación de un checkpoint SDXL a un backend de cuantización y ejecución específico de Qualcomm. El repositorio ocupa 3,8 GB y la model card indica una configuración de inferencia muy concreta (8-12 pasos, CFG 1,5, sampler Euler A), lo que sugiere destilación o ajuste para pocos pasos.

No se dispone de información sobre el entrenamiento del modelo base, el dataset utilizado ni resultados de benchmarks. La licencia declarada es Apache 2.0, aunque conviene verificar la licencia del checkpoint original en Civitai antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL (difusión latente, text-to-image) convertida a formato QNN para NPU Qualcomm |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | QNN 2.28 (cuantizacion específica de Qualcomm; no se detalla el esquema exacto) |
| Idiomas soportados | no disponible (prompts en texto; no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN (backend Qualcomm); el repo ocupa 3,8 GB |

## Arquitectura y entrenamiento

El modelo deriva de SDXL, una arquitectura de difusión latente con un UNet y codificadores de texto, adaptada aquí para ejecutarse sobre la NPU de los Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5 mediante el runtime QNN en versión 2.28. La model card no describe el proceso de conversión ni el esquema de cuantización aplicado, más allá de la etiqueta qnn2.28 en el nombre del repositorio.

Respecto al entrenamiento, no hay información en la model card sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO ni técnicas de destilación. La configuración recomendada de 8-12 pasos con CFG 1,5 y sampler Euler A es coherente con un modelo ajustado para inferencia rápida en dispositivo, pero el autor no documenta cómo se obtuvo esa capacidad. Tampoco se detalla si se aplicó decodificación especulativa u otras optimizaciones.

## Capacidades

- Generación de imágenes texto-a-imagen (pipeline text-to-image) a partir de prompts en lenguaje natural.
- Ejecución en NPU de SoC Qualcomm Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5 (no soportado en otras plataformas según la model card).
- Inferencia en pocos pasos: la configuración recomendada es de 8 a 12 pasos con CFG 1,5 y sampler Euler A.
- Integración con la aplicación Android Fancy AI del autor y con proyectos como Local Dream y LaylaAI, citados como créditos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think), por tratarse de un modelo de generación de imagen.

## Casos de uso

- Generación de imágenes en aplicaciones Android: el modelo está empaquetado para NPU Snapdragon 8 Gen 3/4/5 y puede integrarse en apps móviles mediante el runtime QNN, aprovechando la aceleración hardware para evitar depender de la nube.
- Prototipado de apps de creación de imágenes con la app Fancy AI: el autor ofrece su aplicación en Google Play como ejemplo de integración, lo que permite evaluar el modelo en un entorno real de usuario final.
- Inferencia offline en dispositivo: al ejecutarse en NPU local, es adecuado para escenarios sin conectividad o con requisitos de privacidad, donde las imágenes no deben salir del teléfono.
- Generación rápida con pocos pasos: la configuración de 8-12 pasos y CFG 1,5 permite iterar prompts con baja latencia en dispositivos compatibles, útil para pruebas de concepto y ajuste de estilos.
- Integración en pipelines de imagen con Local Dream: el proyecto Local Dream, citado en los créditos, sirve como referencia para ejecutar modelos de difusión en Android, y este checkpoint puede sustituir o complementar otros modelos en ese flujo.
- Evaluación de cuantización QNN en NPU: investigadores y desarrolladores pueden usar este repositorio para estudiar el impacto de la conversión a QNN 2.28 en la calidad de imagen frente al checkpoint SDXL original.
- Generación de imágenes en entornos con recursos limitados: al estar optimizado para NPU móvil, encaja en dispositivos donde no es viable ejecutar SDXL completo en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score, etc.), latencia ni throughput.

## Requisitos de hardware

- NPU Qualcomm Snapdragon 8 Gen 3, 8 Gen 4 u 8 Gen 5 (requisito explícito de la model card; no se soportan otras plataformas).
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,8 GB, lo que da una referencia del espacio de almacenamiento necesario, pero no de memoria de ejecución.
- GPU recomendadas: no aplica; el modelo está empaquetado para NPU Qualcomm, no para GPU NVIDIA/AMD.
- Compatibilidad con GPU de consumo: no disponible; el formato QNN no está pensado para ejecutarse en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: runtime QNN 2.28 en Android, app Fancy AI, y proyectos de referencia como Local Dream y LaylaAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intorealismUltra_Amateur_v40_qnn2.28_8gen3 | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (repo de 3,8 GB) |
| intorealismUltra_v40 (original, Civitai) | no disponible | no aplica | no disponible | no disponible | Civitai |
| SDXL base | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos SDXL convertidos a QNN | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la información proporcionada no incluye parámetros, benchmarks ni licencias de los modelos comparables.

## Limitaciones y advertencias

- Restricción de hardware severa: solo funciona en NPU Snapdragon 8 Gen 3, 8 Gen 4 y 8 Gen 5; no es desplegable en GPU de escritorio ni en otros SoC.
- Dependencia de un runtime concreto: el formato QNN 2.28 ata el modelo a una versión específica del stack de Qualcomm, lo que puede dificultar la portabilidad y el mantenimiento.
- Licencia: se declara Apache 2.0, pero el checkpoint original proviene de Civitai y su licencia no está documentada en la información disponible; conviene verificarla antes de uso comercial.
- Sin datos de entrenamiento ni de evaluación: no hay información sobre el dataset, sesgos, calidad de imagen ni tasas de fallo, lo que impide valorar su robustez en producción.
- Riesgo de alucinación visual y artefactos: al ser una conversión cuantizada a QNN, puede degradar la fidelidad respecto al checkpoint SDXL original; no se documenta el impacto de la cuantización.
- Repositorio con 0 descargas y 5 likes: el modelo tiene muy poca validación comunitaria, lo que reduce la confianza en su estabilidad.
- Idiomas no especificados: no se indica si los prompts funcionan igual de bien en castellano u otros idiomas distintos del inglés.
- Configuración de inferencia restrictiva: la model card recomienda 8-12 pasos, CFG 1,5 y Euler A; usar otros parámetros puede producir resultados fuera de lo esperado.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-J-369/intorealismUltra_Amateur_v40_qnn2.28_8gen3
- Modelo original en Civitai: https://civitai.red/models/2105477/intorealism-ultra-amateur
- Local Dream (GitHub): https://github.com/xororz/local-dream
- LaylaAI: https://www.layla-network.ai/
- App Fancy AI en Google Play: https://play.google.com/store/apps/details?id=com.fancyai
- Apoyo al autor (Ko-fi): https://ko-fi.com/mrj369
