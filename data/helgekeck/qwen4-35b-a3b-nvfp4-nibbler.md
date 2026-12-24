# HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler

## Resumen

`HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler` no es un modelo autónomo, sino un fichero de pesos complementario (`dense-nvfp4.safetensors`, 764.667.344 bytes) destinado al servidor de inferencia Nibbler, desarrollado por Helge Magnus Keck para ejecutar Qwen4-35B-A3B en hardware NVIDIA N1X (DGX Spark / GB10). El checkpoint base, `RadixArk/Qwen4-35B-A3B-NVFP4`, almacena los expertos MoE en 4 bits (NVFP4) pero mantiene en 16 bits las capas densas: atención, proyecciones de atención lineal (GDN) y expertos compartidos.

Este fichero cuantiza también esas capas densas a NVFP4, de modo que cada token generado requiere leer menos bytes y la inferencia resulta más rápida en una GPU de portátil limitada por ancho de banda de memoria. La versión actual (v3, del 20 de diciembre de 2026) cubre las 80 matrices que Nibbler carga por defecto en 4 bits y mantiene los bytes de la v1 para las capas que el servidor ejecuta en 8 bits.

Su relevancia es acotada pero práctica: permite reducir el tráfico de memoria por token en un modelo de 35.000 millones de parámetros con arquitectura MoE y 3.000 millones de parámetros activos, dentro de un entorno muy específico (Windows 11 on Arm o Linux sobre N1X con 128 GB de RAM). No es un artefacto reutilizable fuera de Nibbler.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para este fichero; el modelo base es un transformer MoE con atención lineal (GDN) y atención estándar |
| Parametros totales | 35.000 millones (según el nombre del modelo base); el fichero contiene 780 tensores |
| Parametros activos | 3.000 millones (según el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4: valores E2M1, escalas E4M3 por cada 16 valores y una escala FP32 por matriz |
| Idiomas soportados | No disponibles (el corpus de calibración incluye inglés, alemán y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`dense-nvfp4.safetensors`, 764.667.344 bytes, SHA-256 `7c48f3905f74ca8b83eb083b028b1a5b640f305d33f3d1b35b853142af11ef3b`) |

## Arquitectura y entrenamiento

El fichero no define una arquitectura propia: es una recuantización de las capas densas de 16 bits del checkpoint `RadixArk/Qwen4-35B-A3B-NVFP4` (o, de forma equivalente byte a byte, de `nvidia/Qwen4-35B-A3B-NVFP4`, commit `8e5a3e908c39c939720386f56dccabdcc4da79d1`). El método combina una búsqueda ponderada por Hessiano sobre los códigos de escala E4M3 y GPTQ con orden de activación estático sobre bloques naturales de 16 valores y damping de 0,1. Los Hessianos se recogen mediante el propio forward pass de Nibbler (`tests/gate/w4_calib`) sobre dos mitades de cada parte del corpus de calibración, con el formato de chat de Qwen4 aplicado y los tokens especiales parseados, y posteriormente se suman.

El corpus de calibración comprende 2.815.530 tokens de texto publicable, distribuidos en tres partes: `v1` (1.075.808 tokens de la biblioteca estándar de Python, temas de pydoc, código y documentación de Nibbler y 772.483 tokens generados por el propio modelo, bajo licencias PSF-2.0, MIT y salida del modelo), `pub` (617.159 tokens de 15 repositorios públicos en C#, JavaScript, TypeScript, C++, Rust, Go y Java, además del libro de Rust en inglés, alemán y chino, bajo MIT, BSD-3-Clause y Apache-2.0) y `gen3` (1.122.563 tokens procedentes de 211 conversaciones generadas por el modelo con las capas de 4 bits desactivadas, incluyendo código nuevo, ediciones multiturno que devuelven ficheros completos, respuestas JSON, preguntas sobre documentos largos de 4K a 12K tokens y sesiones de agente de hasta 14 peticiones). La v1 (SHA-256 `5c2bc46f...`, 10 de diciembre de 2026) sigue disponible en el commit `c2eb9595a3252285d01b74163449905d0dbccfba`.

## Capacidades

- Generación de texto y código en C++, C#, JavaScript, TypeScript, Python, Rust, Go y Java, según el corpus de calibración y las pruebas de calidad descritas.
- Edición multiturno de ficheros completos y respuestas en formato JSON.
- Razonamiento sobre documentos largos de entre 4K y 12K tokens (inglés, alemán y chino en el conjunto de calibración).
- Sesiones de agente de hasta 14 peticiones encadenadas sobre repositorios de código.
- Compatibilidad con decodificación especulativa mediante el drafter de Nibbler: en 27 prompts nuevos de C++, C# y JavaScript, el drafter conserva un 2,2 % más de tokens por ronda con la v3 que con el fichero de referencia no publicado (3,98 frente a 3,90; la v1 daba 3,81).
- No es un modelo cargable por sí mismo: todas las capacidades dependen de ejecutarse junto a `RadixArk/Qwen4-35B-A3B-NVFP4` dentro de Nibbler.

## Casos de uso

- Servidor de inferencia local en DGX Spark o portátil con NVIDIA N1X: Nibbler descarga este fichero automáticamente (vía instalador o Nibbler App), lo coloca en `models\w4\dense-nvfp4.safetensors`, verifica su SHA-256 y lo combina con el checkpoint base para reducir bytes leídos por token.
- Generación de código asistida en un equipo de desarrollo con 128 GB de RAM y GPU de 32 GiB o más: el modelo puede atender prompts de C++, C#, JavaScript y otros lenguajes del corpus de calibración con un coste de memoria por token menor.
- Edición de ficheros completos en flujos de trabajo de un asistente de código: el corpus `gen3` de calibración cubre conversaciones multiturno que devuelven ficheros enteros tras ediciones sucesivas.
- Sesiones de agente de hasta 14 peticiones sobre un repositorio: útil para tareas como localizar un símbolo, proponer un parche y validar el resultado en varias rondas dentro de Nibbler.
- Análisis de documentos largos (4K-12K tokens) en inglés, alemán y chino: adecuado para revisión técnica de informes o especificaciones en esos idiomas.
- Respuestas estructuradas en JSON para integración con pipelines: el corpus de calibración incluye respuestas JSON generadas por el modelo.
- Despliegue en entornos aislados sin conexión: al ser un fichero safetensors con SHA-256 documentado y calendario de versiones explícito, puede copiarse manualmente a la ruta esperada en instalaciones sin acceso a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí proporciona métricas internas de la puerta de calidad de Nibbler, que compara las probabilidades de los tokens generados frente al checkpoint sin este fichero, sobre un conjunto reservado no visto durante la calibración:

| Metrica | v3 (este fichero) | v1 | Limite |
|---|---|---|---|
| dNLL forzado | +0,0035 | +0,0046 | +0,005 |
| KLD media forzada, primeras 2048 posiciones | 0,0302 | 0,0315 | No disponible |
| dNLL libre (cota del 95 %) | -0,0013 (+0,0107) | -0,0032 (+0,0083) | No disponible |
| Puerta libre | PASS (0,83 % de pasos seguros perdidos) | PASS (0,83 %) | No disponible |

Además, en 27 prompts nuevos de C++, C# y JavaScript el drafter mantiene 3,98 tokens por ronda con la v3 frente a 3,90 con el fichero no publicado del mismo método y 3,81 con la v1. Las pruebas de identidad del servidor (rutas por lotes, con caché y con drafter frente a un forward pass simple) también pasan.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica cifra exacta. Nibbler exige una cuota de memoria GPU de al menos 32 GiB y 128 GB de RAM totales; con aproximadamente 50 GB de espacio libre en disco para el conjunto completo.
- GPU recomendadas: NVIDIA N1X con compute capability 12.1, ya sea DGX Spark o GB10.
- Plataformas admitidas: Windows 11 on Arm con NVIDIA N1X, o Linux sobre el mismo chip (DGX Spark, GB10).
- Drivers: NVIDIA 616.41 o superior en Windows, 580 o superior en Linux.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.): el requisito está ligado a la arquitectura N1X y al tamaño de memoria de la plataforma.
- Opciones de despliegue: únicamente Nibbler (instalador desde el zip de release o Nibbler App). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato indirecto es la mejora de 2,2 % en tokens retenidos por ronda del drafter con la v3 frente al fichero de referencia no publicado.

## Comparativa con modelos similares

| Artefacto | Parametros | Cuantizacion | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| `HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler` v3 | Capas densas del modelo de 35B / 3B activos | NVFP4 (E2M1, escalas E4M3 por 16 valores) | No disponible | Apache 2.0 | Solo Nibbler |
| `RadixArk/Qwen4-35B-A3B-NVFP4` | 35B / 3B activos | Expertos MoE en NVFP4, resto en 16 bits | No disponible | Apache 2.0 | Checkpoint base; usable con Nibbler y presumiblemente otros servidores |
| `nvidia/Qwen4-35B-A3B-NVFP4` | 35B / 3B activos | Expertos MoE en NVFP4, capas densas en 16 bits byte a byte equivalentes a RadixArk | No disponible | No disponible en la información | Checkpoint base alternativo |
| Versión v1 de este repositorio | Capas densas del modelo de 35B / 3B activos | NVFP4 | No disponible | Apache 2.0 | Solo Nibbler; descargada por releases antiguas |

No se dispone de datos sobre otros modelos de la misma categoría (cuantizaciones de 35B orientadas a GPU de consumo o portátil con 4 bits) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo cargable de forma independiente: solo funciona junto a `RadixArk/Qwen4-35B-A3B-NVFP4` (commit `7d83fac3c8f038eebf69d6373e332853fb5001a7`) o `nvidia/Qwen4-35B-A3B-NVFP4` (commit `8e5a3e908c39c939720386f56dccabdcc4da79d1`) dentro de Nibbler.
- Plataforma muy restringida: NVIDIA N1X (compute capability 12.1), 128 GB de RAM, 32 GiB de cuota de memoria GPU, drivers específicos y unos 50 GB de disco libre.
- Versiones: el fichero ha cambiado tres veces en diez días; el commit y el SHA-256 deben fijarse explícitamente para reproducibilidad.
- Calibración con corpus reducido (2,8 millones de tokens), mayoritariamente código y documentación técnica en inglés, con alemán y chino parciales; el comportamiento fuera de esos dominios e idiomas no está medido.
- Riesgo de alucinación: no documentado por el autor; al ser una cuantización adicional sobre el modelo de 4 bits no verificado, el riesgo se hereda del modelo base.
- Licencia Apache 2.0, compatible con uso comercial, con atribución a Alibaba Cloud por los pesos originales de Qwen4-35B-A3B y reconocimiento de la obra derivada.
- Sin datos de sesgos, evals de seguridad ni benchmarks públicos; no se recomienda su uso en producción sin validación propia.
- La puerta de calidad declara una pérdida del 0,83 % de pasos seguros en modo libre, con un dNLL forzado de +0,0035 dentro del límite de +0,005, pero sin garantías fuera del conjunto reservado.

## Enlaces

- [Hugging Face: HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler](https://huggingface.co/HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler)
- [Checkpoint base: RadixArk/Qwen4-35B-A3B-NVFP4](https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4)
- [Nibbler (repositorio)](https://github.com/HelgeMagnusKeck/Nibbler)
- [Nibbler releases](https://github.com/HelgeMagnusKeck/Nibbler/releases)
- [Nibbler App](https://github.com/HelgeMagnusKeck/Nibbler-App)
- [Ficheros de calibración en el repositorio: `dense-nvfp4.manifest.json`, `calib/corpus.manifest.json`, `calib/<part>/corpus.manifest.json`](https://github.com/HelgeMagnusKeck/Nibbler)
- [Herramientas de calibración: `tools/w4cal/generate.py`, `tools/w4cal/generate3.py`, `tools/w4cal/corpus.py`, `tools/w4cal/w4cal.py`](https://github.com/HelgeMagnusKeck/Nibbler)
