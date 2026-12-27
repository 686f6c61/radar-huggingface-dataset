# MagnificentKevin/Wan2.2-TI2V-5B-GGUF

## Resumen

Wan2.2-TI2V-5B-GGUF es un espejo en cuantizacion GGUF del modelo Wan2.2-TI2V-5B, un modelo de generacion de video a partir de texto e imagen (text-to-video e image-to-video) desarrollado por Wan-AI (Alibaba Wan Team). El repositorio, mantenido por MagnificentKevin, replica las 13 cuantizaciones publicadas originalmente por QuantStack junto con el VAE complementario en formato safetensors, sin modificar los pesos byte a byte respecto al repositorio fuente.

El modelo base cuenta con 4.999.787.712 parametros (aproximadamente 5B) y esta especializado en generacion de video a resolucion 720P, concretamente en tamanos de 1280x704 y 704x1280. Su VAE aplica una compresion temporal de 4, por lo que los recuentos de fotogramas validos deben seguir la formula 4k+1. Es relevante porque permite ejecutar un modelo de difusion de video de 5B en hardware de consumo mediante cuantizacion GGUF, desde Q2_K (1,73 GiB) hasta Q8_0 (5,03 GiB).

La licencia Apache-2.0 del modelo base facilita su uso comercial e investigador, y la existencia de cuantizaciones de tan bajo peso abre la puerta a despliegues locales que serian inviables con los pesos completos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video (text-to-video / image-to-video); detalles internos de la arquitectura no disponibles |
| Parametros totales | 4.999.787.712 (aproximadamente 5B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generacion de video, no de texto) |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_0, Q5_K_M, Q5_1, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (transformer cuantizado) y safetensors (VAE) |
| Resoluciones soportadas | 1280x704 y 704x1280 (720P) |
| Compresion temporal del VAE | 4 (fotogramas validos: 4k+1) |
| Tamano del repositorio | 45.4 GB |

## Arquitectura y entrenamiento

El modelo es un sistema de generacion de video basado en difusion con un transformer como componente principal (cuantizado en estos archivos GGUF) y un VAE con compresion temporal de 4 que actua como decodificador latente a video. El checkpoint TI2V-5B esta restringido a resolucion 720P y acepta tanto texto como imagen de entrada para producir video. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de este repositorio concreto no reside en el modelo base sino en el empaquetado: se ofrecen 13 niveles de cuantizacion GGUF (de Q2_K a Q8_0) mas el VAE en safetensors, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. Los archivos son copias byte a byte de los publicados por QuantStack; los cambios respecto al modelo original (cuantizacion del transformer y conversion del VAE de `.pth` a `.safetensors`) son trabajo de QuantStack y estan documentados en el archivo NOTICE conforme a la seccion 4(b) de Apache-2.0.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en resolucion 720P (1280x704 y 704x1280).
- Generacion de video a partir de imagen (image-to-video), indicado por la nomenclatura TI2V.
- Soporte multilingue de prompts en ingles y chino.
- Control de duracion del video mediante recuentos de fotogramas validos (4k+1) gracias a la compresion temporal 4 del VAE.
- Inferencia local mediante formatos GGUF cuantizados, con 13 niveles de precision seleccionables.
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Generacion de clips publicitarios cortos en local: con cuantizaciones Q4_K_M (3,20 GiB) o Q5_K_M (3,55 GiB) se puede producir video 720P en una GPU de consumo, util para prototipar anuncios sin depender de servicios en la nube.
- Creacion de video a partir de imagenes fijas para catalogos de producto: el soporte image-to-video permite animar fotografias de producto para e-commerce manteniendo la composicion original.
- Prototipado de storyboards y prevision de escenas: los equipos de produccion audiovisual pueden generar rapidamente planos de referencia a 1280x704 con prompts en ingles o chino antes de rodar.
- Generacion de contenido para redes sociales en entornos con presupuesto limitado: las cuantizaciones Q2_K (1,73 GiB) y Q3_K_S (2,14 GiB) reducen el requisito de VRAM hasta niveles compatibles con GPUs de gama media, aunque con perdida de calidad.
- Investigacion sobre difusion de video: el rango completo de cuantizaciones permite estudiar el impacto de la precision en la calidad visual y la coherencia temporal sin necesidad de pesos completos.
- Pipeline de aumento de datos sinteticos para entrenar modelos de vision: se pueden generar videos etiquetados a partir de prompts controlados para tareas de deteccion o clasificacion temporal.
- Despliegue en entornos air-gapped o con requisitos de privacidad: al ser Apache-2.0 y ejecutable en local, el modelo se puede usar en instalaciones sin conexion donde no se puede enviar contenido a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del transformer cuantizado, sin contar activaciones ni el VAE): Q2_K 1,73 GiB; Q3_K_S 2,14 GiB; Q3_K_M 2,37 GiB; Q4_0 2,82 GiB; Q4_K_S 2,90 GiB; Q4_1 3,03 GiB; Q4_K_M 3,20 GiB; Q5_K_S 3,32 GiB; Q5_0 3,39 GiB; Q5_K_M 3,55 GiB; Q5_1 3,60 GiB; Q6_K 3,92 GiB; Q8_0 5,03 GiB. El VAE en safetensors ocupa 1,31 GiB adicionales.
- La VRAM total real sera superior a la suma de pesos y VAE debido a activaciones intermedias del proceso de difusion; no se proporcionan cifras concretas en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de los pesos cuantizados, las cuantizaciones Q2_K a Q4_K_M podrian caber en GPUs de consumo con 8-12 GB de VRAM, aunque no hay confirmacion oficial en los datos suministrados.
- Opciones de despliegue: el repositorio usa la libreria gguf; no se detallan runners concretos (llama.cpp, Ollama, vLLM, TGI) en la informacion disponible. El pipeline declarado en el Hub es text-to-video.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-GGUF (este repo) | 4.999.787.712 (aprox. 5B) | No aplica (video) | Apache-2.0 | GGUF + safetensors | Espejo de QuantStack en Hugging Face |
| Wan2.2-TI2V-5B (base) | 4.999.787.712 (aprox. 5B) | No aplica (video) | Apache-2.0 | Pesos originales | Hugging Face (Wan-AI) |
| QuantStack/Wan2.2-TI2V-5B-GGUF (origen de las cuantizaciones) | 4.999.787.712 (aprox. 5B) | No aplica (video) | Apache-2.0 | GGUF + safetensors | Hugging Face |

No se dispone en la informacion proporcionada de datos sobre otros modelos de generacion de video comparables (por ejemplo, de otros laboratorios) ni de metricas de rendimiento que permitan una comparacion cuantitativa. La diferencia entre este repositorio y el de QuantStack es unicamente la ubicacion del espejo, no el contenido de los archivos.

## Limitaciones y advertencias

- Es un espejo no oficial: no es un producto de Alibaba Wan Team ni de QuantStack, y no cuenta con el respaldo de ninguno de los dos.
- El modelo base esta restringido a resolucion 720P (1280x704 y 704x1280); no soporta otras resoluciones segun la model card.
- Los recuentos de fotogramas deben cumplir la condicion 4k+1 por la compresion temporal 4 del VAE; otros valores produciran resultados invalidos.
- El modelo esta orientado a prompts en ingles y chino; el rendimiento con otros idiomas no esta documentado.
- Riesgo de sesgos y de alucinacion visual (artefactos, incoherencias temporales) no evaluado en la informacion disponible; se trata de un modelo de difusion de video, no de texto, y las advertencias tipicas sobre sesgos no estan documentadas.
- Aunque la licencia es Apache-2.0, los archivos son obras derivadas (transformer cuantizado y VAE convertido a safetensors) y el repositorio incluye un NOTICE con la atribucion correspondiente; el uso debe respetar esa atribucion.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad visual y la coherencia temporal; no se han publicado evaluaciones cuantitativas de dicha degradacion.
- No se documentan requisitos minimos de VRAM ni runners de inferencia compatibles, por lo que el despliegue puede requerir pruebas adicionales.

## Enlaces

- [Hugging Face: MagnificentKevin/Wan2.2-TI2V-5B-GGUF](https://huggingface.co/MagnificentKevin/Wan2.2-TI2V-5B-GGUF)
- [Modelo base: Wan-AI/Wan2.2-TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B)
- [Repositorio original de cuantizaciones: QuantStack/Wan2.2-TI2V-5B-GGUF](https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF)
- [Licencia Apache-2.0 del proyecto Wan2.2](https://github.com/Wan-Video/Wan2.2/blob/main/LICENSE.txt)
- [Repositorio GitHub Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2)
