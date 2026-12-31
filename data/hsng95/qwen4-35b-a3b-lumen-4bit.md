# hsng95/Qwen4-35B-A3B-Lumen-4bit

## Resumen

Qwen4-35B-A3B-Lumen-4bit es una conversión cuantizada a 4 bits del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario hsng95 el 28 de diciembre de 2026. Se trata de una variante MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, adaptada específicamente para Lumen, un servidor local y aplicación para Macs con Apple silicon desarrollado por rabbitson87.

La conversión pesa 32,1 GB en disco y está pensada para ejecutarse en local en equipos Apple silicon con macOS 14 o superior, lo que permite usar un modelo MoE de gran tamaño en hardware de consumo. Los pesos de texto se cuantizan a 4 bits con grupo de 64 elementos (8 bits para las dos puertas de cada capa), mientras que la torre de visión se mantiene en BF16 sin modificar.

El modelo procesa texto e imágenes (pipeline image-text-to-text), aunque la entrada de vídeo no está soportada. Su relevancia radica en ofrecer una alternativa local y privada para inferencia multimodal de un modelo Qwen4 de 35B con decodificación rápida (hasta 73 tok/s con todos los expertos en memoria en un M3 Max con 36 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits afín (grupo 64) en pesos de texto; puertas de cada capa en 8 bits; torre de visión en BF16 |
| Idiomas soportados | No disponible (se mencionan problemas en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout propio para Lumen; visión en `vision.safetensors`) |
| Tamaño en disco | 32,1 GB |
| Tamaño de los expertos | 18,1 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B (revisión c93e56b8) |
| Requisitos | Lumen 0.25.0+, Apple silicon, macOS 14+, 33 GB de disco |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B, un modelo MoE con 35B parámetros totales y 3B activos por token. La conversión se realiza con el script `scripts/convert_qwen4.py` de lumen-rs y aplica varias transformaciones: cuantización 4-bit afín con tamaño de grupo 64 a los pesos de texto, 8 bits a las dos puertas de cada capa, división de las matrices de expertos fusionadas en dos, renombrado de tensores al esquema de Lumen y eliminación del draft head (cabeza de borrador para decodificación especulativa).

La torre de visión se conserva íntegra en BF16 como `vision.safetensors`, lo que añade aproximadamente 0,9 GB de memoria cuando se activa. No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens empleados ni si se usaron técnicas de RLHF o DPO, ya que la model card se centra en el proceso de conversión.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text); desactivada por defecto, se activa con `LUMEN_VISION=1`.
- Modo de razonamiento bajo demanda mediante parámetros como `"reasoning_effort": "high"`; desactivado por defecto.
- Ejecución local en Apple silicon con gestión híbrida de memoria y SSD (los expertos se mantienen en memoria o se leen del SSD).
- Servidor local sin interfaz gráfica (`lumen-server`).
- Soporte multilingüe no documentado explícitamente; el autor advierte de que en respuestas en coreano aparecen caracteres chinos con frecuencia (30 de 48 respuestas en su prueba).
- No soporta entrada de vídeo.

## Casos de uso

- **Asistente local en Mac con privacidad total**: gracias a sus 35B parámetros totales y 3B activos, el modelo ofrece calidad de modelo grande a velocidad de modelo pequeño (hasta 73 tok/s en M3 Max de 36 GB), sin enviar datos a la nube. Adecuado para usuarios que trabajan con información sensible en un equipo Apple silicon.
- **Análisis de documentos con imágenes**: al activar `LUMEN_VISION=1` (coste de 0,9 GB), el modelo puede procesar capturas de pantalla, diagramas o escaneos para extraer y resumir información. Útil en flujos de trabajo personales o de pequeñas oficinas.
- **Razonamiento bajo demanda**: el modo de razonamiento activable por petición (`reasoning_effort`) permite usar el modelo como asistente conversacional rápido por defecto y activar cadenas de razonamiento en tareas concretas, sin coste computacional permanente.
- **Despliegue de servidor local para aplicaciones propias**: `lumen-server` puede ejecutarse sin la interfaz de la app, lo que permite conectar herramientas o scripts propios a una API local con un MoE de 35B, evitando latencias de red y costes de API.
- **Prototipado de aplicaciones multimodales**: el pipeline image-text-to-text lo hace apto para validar ideas de asistentes que leen imágenes antes de invertir en infraestructura GPU. Ideal para desarrolladores que prueban conceptos en su propio Mac.
- **Uso en entornos con memoria limitada**: el mecanismo de carga parcial de expertos (4,6 GB en memoria, 12 GB, todos) permite ajustar el rendimiento según la RAM disponible, con velocidades de 24,5 a 73 tok/s, lo que facilita su uso en Macs de 16-36 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye mediciones de velocidad en un Mac M3 Max con 36 GB:

| Expertos en memoria | Decodificación |
|---|---|
| Todos (18,1 GB) | 71-73 tok/s |
| 12 GB | 42-43 tok/s |
| 8 GB | ~34 tok/s |
| 4,6 GB | ~24,5 tok/s |

La memoria total es aproximadamente 2,4 GB más que la primera columna para un prompt corto y unos 5,4 GB más para un prompt de 8.000 tokens.

## Requisitos de hardware

- **VRAM/memoria unificada**: el repo pesa 32,1 GB; los expertos ocupan 18,1 GB. Lumen añade ~2,4 GB para prompts cortos y ~5,4 GB para prompts de 8.000 tokens. La visión suma 0,9 GB al activarla.
- **Equipo mínimo**: Mac con Apple silicon, macOS 14 y 33 GB libres en disco. El autor indica que no se ha probado en Macs más pequeños.
- **Equipo de referencia**: M3 Max con 36 GB de memoria unificada (medido).
- **No cabe en GPU de consumo NVIDIA**: el layout es propio de Lumen y no se ha probado con mlx-lm ni con otras herramientas; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Despliegue**: Lumen 0.25.0 o posterior (app y `lumen-server`). Descarga con `hf download hsng95/Qwen4-35B-A3B-Lumen-4bit --local-dir ~/models/hsng95--Qwen4-35B-A3B-Lumen-4bit` (manteniendo el prefijo `hsng95--`).
- **Latencia/throughput**: 71-73 tok/s con todos los expertos en memoria en M3 Max; chips con menor ancho de banda de memoria o SSD más lento serán más lentos.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Lumen-4bit | 35B totales / 3B activos | 4 bits afín (grupo 64) | No disponible | Apache 2.0 | Hugging Face; solo Lumen |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B activos | BF16 (original) | No disponible | Apache 2.0 | Hugging Face; ecosistema estándar |
| Qwen4-35B-A3B-Korean-Fix-Lumen-4bit | 35B / 3B activos | 4 bits afín | No disponible | Apache 2.0 | Hugging Face; solo Lumen (corrige caracteres chinos en respuestas coreanas) |

No se dispone de datos de benchmarks para comparar el rendimiento efectivo frente al modelo original ni frente a cuantizaciones alternativas.

## Limitaciones y advertencias

- **No es una publicación oficial de Qwen**: es una conversión de terceros; el autor lo indica explícitamente.
- **Solo compatible con Lumen**: layout de tensores propio y sin pruebas con mlx-lm ni otras herramientas; no es portable a vLLM, llama.cpp u Ollama.
- **Sin draft head**: se eliminó la cabeza de borrador, por lo que no hay decodificación especulativa integrada con ese componente.
- **Requisitos estrictos**: Apple silicon, macOS 14+, 33 GB de disco y Lumen 0.25.0+. No hay soporte para GPU NVIDIA.
- **Visión desactivada por defecto**: requiere `LUMEN_VISION=1` y 0,9 GB adicionales de memoria.
- **Vídeo no soportado**.
- **Idiomas**: no documentados; en coreano aparecen caracteres chinos con alta frecuencia (30 de 48 respuestas en la prueba del autor). Para uso en coreano se recomienda la variante `Korean-Fix`.
- **Bucles de generación**: con temperatura de muestreo, el modelo puede entrar en bucles infinitos de una palabra o carácter. Lumen 0.25.0+ termina automáticamente esas respuestas.
- **Rendimiento dependiente del hardware**: el rendimiento de 71-73 tok/s solo es alcanzable con todos los expertos en memoria en un M3 Max; con 4,6 GB de expertos en memoria baja a ~24,5 tok/s.
- **Alucinaciones y sesgos**: no hay caracterización documentada en la información disponible.
- **Licencia**: Apache 2.0, sin restricción conocida para uso comercial, heredada del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsng95/Qwen4-35B-A3B-Lumen-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Variante para coreano: https://huggingface.co/hsng95/Qwen4-35B-A3B-Korean-Fix-Lumen-4bit
- Repositorio Lumen: https://github.com/rabbitson87/lumen-rs
- Última release de Lumen: https://github.com/rabbitson87/lumen-rs/releases/latest
- Script de conversión: https://github.com/rabbitson87/lumen-rs/blob/main/scripts/convert_qwen4.py
