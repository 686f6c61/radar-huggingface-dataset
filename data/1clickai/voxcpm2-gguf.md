# 1clickAi/VoxCPM2-GGUF

## Resumen

VoxCPM2-GGUF es una cuantización Q4_K_M del modelo de síntesis de voz openbmb/VoxCPM2, publicada por el usuario 1clickAi para su uso con llama.cpp dentro de la función Voice Studio de la aplicación OneClickAI Desktop. No se trata de un modelo original, sino de una conversión de pesos orientada a reducir el espacio en disco manteniendo la calidad y la velocidad de inferencia del modelo de referencia.

El modelo base, VoxCPM2, lo desarrolla OpenBMB y se distribuye bajo licencia Apache-2.0. Es un sistema de text-to-speech conversacional con aproximadamente 1.471 millones de parámetros (1,47 B), empaquetado en formato GGUF para su ejecución en el ecosistema llama.cpp. El repositorio ocupa 0,9 GB e incluye un único archivo de pesos cuantizado de 916.039.776 bytes.

La relevancia de esta ficha radica en que permite ejecutar un modelo TTS de tamaño medio en hardware de consumo mediante llama.cpp, sin necesidad de GPU dedicada de gama alta, y con una licencia permisiva para uso comercial. Al no existir una cuantización Q4_K_M oficial, esta versión cubre un hueco práctico para despliegues con restricciones de memoria o almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de síntesis de voz, ejecutable en llama.cpp) |
| Parametros totales | 1.471.744.128 (1,47 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta publicación); el modelo base dispone de Q8_0 en ggml-org/VoxCPM2-GGUF |
| Idiomas soportados | no disponible (la model card menciona pruebas en birmano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (VoxCPM2-Q4_K_M.gguf); requiere el codificador de audio mmproj-VoxCPM2-BF16.gguf |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base VoxCPM2. Se sabe que es un modelo de text-to-speech conversacional de OpenBMB con 1,47 B de parámetros, y que su ejecución en llama.cpp requiere un codificador de audio separado en formato GGUF (mmproj-VoxCPM2-BF16.gguf), lo que sugiere una arquitectura multimodal con un componente de proyección de audio. No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

Respecto a esta publicación concreta, el autor indica que no existe una cuantización Q4_K_M oficial y que la generó re-cuantizando el Q8_0 de ggml-org/VoxCPM2 con el comando `llama-quantize --allow-requantize`. Según sus pruebas, el resultado suena como el mismo hablante que el Q8_0 en birmano y se ejecuta a la misma velocidad, con 0,6 GB menos de tamaño.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Generación de voz conversacional, según la etiqueta `conversational` del repositorio.
- Conservación de la identidad del hablante respecto al modelo Q8_0, según las pruebas del autor en birmano.
- Ejecución mediante llama.cpp, lo que permite integración en aplicaciones de escritorio (OneClickAI Desktop, función Voice Studio).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su exposición como servicio.
- Soporte multilingüe: no confirmado en la información disponible; solo se documenta una prueba en birmano.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles (no es un modelo de propósito general).

## Casos de uso

- Lectura de textos largos en aplicaciones de escritorio: el modelo puede integrarse en herramientas como OneClickAI Desktop para convertir documentos o artículos en audio, aprovechando su tamaño reducido y su formato GGUF.
- Asistentes de voz conversacionales locales: al ser un modelo TTS ejecutable con llama.cpp, permite construir asistentes que funcionen sin conexión y sin depender de APIs externas.
- Accesibilidad: generación de audio para personas con discapacidad visual o dificultades de lectura, desplegable en equipos de consumo gracias a los 0,9 GB del repositorio.
- Prototipado rápido de productos de voz: el formato GGUF y la licencia Apache-2.0 permiten experimentar y validar ideas sin costes de licencia ni infraestructura dedicada.
- Generación de contenido educativo o de divulgación: narración automática de cursos, tutoriales o podcasts a partir de guiones de texto.
- Integración en pipelines de CI/CD para pruebas de audio: al poder ejecutarse en llama.cpp, se puede automatizar la generación de muestras de voz en entornos de integración continua para validar regresiones de calidad.
- Pruebas de localización: el autor documenta una prueba en birmano, lo que sugiere su uso para validar la calidad de síntesis en distintos idiomas antes de un despliegue multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una comparación cualitativa con el Q8_0: misma identidad de hablante en birmano, misma velocidad de ejecución y 0,6 GB menos de tamaño.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con un archivo de pesos de 916 MB en Q4_K_M, la inferencia cabe holgadamente en GPUs de 4-8 GB, aunque el codificador de audio mmproj añade requisitos adicionales no cuantificados en la información.
- GPU recomendadas: no disponibles; por el tamaño del modelo, es razonable esperar que funcione en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no se confirma en la información.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del archivo, pero no confirmado explícitamente.
- Opciones de despliegue: llama.cpp (requisito del formato GGUF); compatible con endpoints según las etiquetas.
- Latencia y throughput: el autor indica que la velocidad es la misma que la del Q8_0, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1clickAi/VoxCPM2-GGUF (Q4_K_M) | 1,47 B | no disponible | GGUF | Apache-2.0 | Hugging Face |
| ggml-org/VoxCPM2-GGUF (Q8_0) | 1,47 B | no disponible | GGUF | Apache-2.0 | Hugging Face |
| openbmb/VoxCPM2 (modelo base) | 1,47 B | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es una cuantización no oficial: el autor la generó re-cuantizando el Q8_0, por lo que puede haber degradación de calidad no documentada más allá de la prueba cualitativa en birmano.
- Requiere un archivo adicional (mmproj-VoxCPM2-BF16.gguf) que no está incluido en este repositorio; sin él, el modelo no es funcional.
- Idiomas soportados no confirmados: solo se documenta una prueba en birmano, lo que impide garantizar la calidad en castellano u otros idiomas.
- Riesgo de alucinación y artefactos de audio: no se documentan evaluaciones formales de naturalidad, prosodia ni fidelidad al texto de entrada.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base openbmb/VoxCPM2 y del codificador de audio de ggml-org.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de calidad.
- Sin datos de benchmarks, latencia ni throughput medidos de forma reproducible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1clickAi/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Cuantización Q8_0 de referencia: https://huggingface.co/ggml-org/VoxCPM2-GGUF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
