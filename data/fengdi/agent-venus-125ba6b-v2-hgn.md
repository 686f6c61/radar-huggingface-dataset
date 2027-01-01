# fengdi/Agent-Venus-125BA6B-v2.hgn

## Resumen

Agent-Venus-125BA6B-v2.hgn es un checkpoint cuantizado en formato halogen (`.hgn`, contenedor HGN1 versión 2) del modelo multimodal de mezcla de expertos Agent-Venus-125BA6B, desarrollado por inclusionAI / Ant Group sobre la base de Qwen3.8-Flash-Next. El modelo original tiene 125.000 millones de parámetros totales con 6.000 millones activos por token y está orientado a tareas de agente: uso de herramientas, manejo de ficheros, navegación web y control de interfaz gráfica mediante herramientas CUA nativas.

Este repositorio, publicado por el usuario fengdi, no contiene pesos en BF16 ni ficheros `.safetensors`: únicamente incluye el peso cuantizado en `.hgn` con una media de 4,1565 bits por peso (62,11 GiB de payload repartidos en 2015 entradas), más tres ficheros auxiliares tomados sin modificar del Qwen3.8-Flash-Next original (tabla de n-gramas, torre de visión y cabeza drafter MTP) y el tokenizador. La relevancia práctica del checkpoint es su tamaño reducido y su encaje específico en el motor halogen-flash-server sobre GPUs AMD Strix Halo (gfx1151), que permite ejecutar un modelo MoE de 125B activando solo 6B de parámetros en hardware de consumo con memoria unificada.

El formato `.hgn` es propio de halogen y no es cargable por transformers, vLLM ni llama.cpp, lo que limita su uso a ese motor concreto. La cuantización emplea técnicas mixtas: expertos MoE en 4 bits con rotación de Hadamard por bloques, capas lineales del tronco con trellis HT (K=4, codebook `mul1`) y mezcladores de hiperconexión en 6 bits con escala de grupo 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal transformer, derivada de Qwen3.8-Flash-Next; incluye torre de visión y cabeza MTP para decodificación especulativa |
| Parametros totales | 125.000 millones |
| Parametros activos | 6.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta halogen v2: I4R 4-bit con rotación 2D Hadamard (expertos MoE, 4,125 bpw), HT trellis K=4 codebook `mul1` (tronco, 4,0 bpw), Q6G64 6-bit grupo 64 (mezcladores de hiperconexión), Q4C-P 4,5 bpw, Q8G64 8,5 bpw, BF16 pass-through de normas; media global 4,1565 bpw |
| Idiomas soportados | Inglés y chino (según metadatos del modelo base) |
| Licencia | qwen-community-1.0 (licencia `other` en Hugging Face) |
| Formato de pesos | `.hgn` (contenedor halogen HGN1 v2, alineación de payload 64 bytes); no hay `.safetensors` ni BF16 |
| Tamano del repositorio | 67,6 GB |
| Libreria de inferencia | halogen (halogen-flash-server) |
| Hardware objetivo | AMD Strix Halo (gfx1151), ROCm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Agent-Venus-125BA6B es un modelo de mezcla de expertos multimodal de 125B parámetros con 6B activos, derivado de Qwen3.8-Flash-Next. Incorpora una torre de visión (los 333 tensores de visión son idénticos por SHA256 a los del modelo base), una tabla de n-gramas para decodificación especulativa y una cabeza MTP (multi-token prediction) para drafting. El modelo es un fine-tune de inclusiónAI sobre el base, entrenado para actuar como agente de herramientas y de control de escritorio (CUA), con 19 herramientas CUA nativas para uso en escritorio.

La cuantización de este repositorio se realizó con `halogen-encode` sobre las capas lineales del tronco con Hessians calibrados sobre el checkpoint de referencia `qwen38-flash-next-v2.hgn` con un corpus de 262.199 tokens. Los expertos MoE usan el mismo layout de contenedor, transformada de Hadamard, semántica de sidecars y rejilla de 4 bits que la codificación de referencia, pero con redondeo al vecino más cercano por bloque en lugar de compensación secuencial de error estilo GPTQ; el autor declara un error relativo sin ponderar de aproximadamente el 10,3 % en capas de expertos muestreadas. El contenedor pasa la verificación oficial de `halogen verify` (imagen 0.24.0): PASS, con 2015 entradas y checksums correctos, y smoke tests coherentes (respuesta a texto y detección de color en imagen 64×64).

## Capacidades

- Entrada multimodal texto e imagen (pipeline image-text-to-text).
- Razonamiento y generación de texto.
- Uso de herramientas y function calling.
- Operaciones de terminal y manipulación de ficheros.
- Navegación web y uso de navegador.
- Control de aplicaciones de escritorio mediante computer use / GUI (19 herramientas CUA nativas).
- Modo de razonamiento configurable (`reasoning_effort`: `xhigh` por defecto, `medium` para razonamiento más corto).
- Ajustes de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=20`.
- Multilingüe: inglés y chino.
- Decodificación especulativa mediante cabeza MTP y tabla de n-gramas, orientada a reducir el número de tokens generados.

## Casos de uso

- Automatización de escritorio y RPA: el modelo puede controlar aplicaciones mediante su conjunto de 19 herramientas CUA nativas, cubriendo tareas como rellenar formularios, gestionar ventanas o ejecutar interfaces gráficas legacy donde no existe API.
- Agente de terminal y gestión de ficheros: sus capacidades de operación de terminal y manipulación de ficheros lo hacen adecuado para tareas de administración de sistemas, organización de directorios y operaciones por lotes por lotes por lotes en entornos controlados.
- Navegación web autónoma: permite tareas de extracción y elaboración de informes combinando acceso a web con razonamiento multi-paso, útil para investigación ligera o monitorización de páginas.
- Asistente multimodal de análisis de documentos e imágenes: al aceptar imagen y texto y contar con torre de visión, puede responder preguntas sobre capturas, diagramas o documentos escaneados integrados en un flujo de agente.
- Despliegue local en estación Strix Halo: el cuantizado a 4,1565 bpw reduce el modelo a 62,11 GiB de payload, de modo que un único chip con memoria unificada puede ejecutar un modelo de 125B totales con 6B activos usando halogen-flash-server sobre ROCm.
- Evaluación de cuantización y benchmarking de agentes: la model card reporta que el modelo base ocupa el primer puesto en 17 de 20 benchmarks de capacidad (media 68,2) y mejora los 16 benchmarks de eficiencia de ejecución, por lo que resulta útil para replicar esas métricas en un entorno local cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del propio checkpoint cuantizado en la información disponible. La model card cita resúmenes del informe oficial del modelo base Agent-Venus-125BA6B:

| Metrica | Resultado |
|---|---|
| Benchmarks de capacidad (20) | Primer puesto en 17 de 20; media 68,2 |
| Benchmarks de seguridad conductual (10) | Media 85,6 |
| Benchmarks de eficiencia de ejecución (16) | Mejora en los 16; menos tokens generados en 12 |

Las cifras anteriores corresponden al modelo original, no a esta versión cuantizada a ~4,15 bpw.

## Requisitos de hardware

- VRAM/memoria estimada: 66.687.678.432 B (62,11 GiB) para el peso cuantizado, más 51.200.246.144 B (47,7 GiB) si se carga la tabla de n-gramas de Qwen3.8-Flash-Next, 897.916.416 B (857 MiB) de torre de visión y 1.488.276.864 B (1,39 GiB) opcionales de drafter MTP. La suma del conjunto completo supera los 100 GiB, aunque los ficheros auxiliares pueden omitirse (la tabla y el drafter se pueden desactivar y la torre de visión solo es necesaria para entradas de imagen).
- GPU objetivo: AMD Strix Halo con arquitectura gfx1151 y ROCm, con memoria unificada; el autor indica explícitamente que el formato está pensado para esa plataforma.
- Otras GPUs (A100, H100, RTX 4090) no están soportadas por el formato `.hgn`, que solo carga halogen-flash-server.
- Consumo de memoria en línea con la matriz: 125B totales / 6B activos; aunque los parámetros activos sean moderados, todos los pesos expertos deben residir en memoria, lo que impide ejecutar este checkpoint en consumer GPUs con 24 GB.
- Despliegue: exclusivamente [halogen-flash-server](https://github.com/peonist-ai/halogen-flash-server). vLLM, llama.cpp, Ollama y TGI no pueden cargar importar ficheros `.hgn`.
- Latencia y throughput: no disponibles; el autor no publica mediciones para esta versión cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formatos | Observaciones |
|---|---|---|---|---|---|---|
| Agent-Venus-125BA6B-v2.hgn (este) | 125B | 6B | No disponible | qwen-community-1.0 | `.hgn` | Cuantización halogen v2 (~4,15 bpw) para Strix Halo |
| inclusionAI/Agent-Venus-125BA6B (original) | 125B | 6B | No disponible | qwen-community-1.0 | Safetensors/BF16 | Modelo base oficial con pesos completos |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Safetensors | Modelo base sobre el que se construye Agent-Venus; el autor reutiliza su torre de visión, tabla de n-gramas y drafter MTP |

No se dispone de datos de rendimiento comparables en la información proporcionada para incluir más perfilado.

## Limitaciones y advertencias

- El formato `.hgn` es propietario de halogen y no es compatible con transformers, vLLM, llama.cpp ni otros motores; queda atado a halogen-flash-server y, según la documentación, a GPUs AMD Strix Halo (gfx1151).
- La cuantización cuantizada a ~4,15 bpw con redondeo al vecino más cercano introduce un error relativo sin ponderar de ~10,3 % en capas de expertos muestreadas, con calidad de salida inferior al modelo BF16 original.
- Los ficheros auxiliares (tabla de n-gramas, torre de visión, drafter MTP) proceden del Qwen3.8-Flash-Next original y no se regeneraron a partir de Agent-Venus; si la versión de n-gramas o el drafter deben ser específicos del fine-tune, habrá que tenerlo en cuenta. En particular, el autor indica que el drafter fue entrenado para el modelo base.
- No hay ficheros `.safetensors` ni BF16 en el repositorio; debe recurrirse a inclusionAI/Agent-Venus-125BA6B o ModelScope para obtener los pesos originales.
- Licencia qwen-community-1.0 con términos específicos de uso comercial; conviene revisarlos antes de producción, ya que no es una licencia permisiva estándar.
- Riesgo de alucinación y sesgos propios de un modelo de este tipo: no se publican evaluaciones de sesgo en la información disponible.
- El alcance de idiomas se limita a inglés y chino según los metadatos; el rendimiento en castellano u otros idiomas no está documentado.
- El modelo está diseñado para agentes que actúan sobre ficheros, terminal y escritorio; sus acciones pueden ser destructivas en entornos de producción si no se confina y revisa su ejecución. La model card reporta 85,6 de media en benchmarks de seguridad conductual, pero no sustituye controles propios de permisos y aislamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fengdi/Agent-Venus-125BA6B-v2.hgn
- Modelo base original: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo base en ModelScope: https://modelscope.cn/models/inclusionAI/Agent-Venus-125BA6B
- Modelo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pagina del proyecto Agent-Venus: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub de Agent-Venus: https://github.com/inclusionAI/Agent-Venus/
- Informe técnico: https://arxiv.org/pdf/2612.39625
- Motor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
