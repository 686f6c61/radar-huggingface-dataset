# litert-community/NVIDIA-Nemotron-Parse-2.0

## Resumen

NVIDIA Nemotron Parse 2.0 para LiteRT es una conversión del modelo de análisis de documentos de NVIDIA, empaquetada como tres grafos `.tflite` en fp32 más un runner en C++ para ejecutarse en la CPU de un teléfono Android o de un Mac arm64. El modelo original convierte la imagen de una página de documento en texto estructurado con clases de layout, cajas delimitadoras (*bounding boxes*) y orden de lectura. La versión LiteRT permite ejecutar esa tarea completamente en el dispositivo (*on-device*), sin conexión a servidores.

La arquitectura combina un codificador de visión ViT-H basado en NVIDIA C-RADIO con un adaptador que comprime su salida, y un decodificador mBART de 10 bloques. La conversión divide el modelo en tres grafos: `E2.tflite` (codificador de imagen y adaptador, 2,63 GB), `X.tflite` (cálculo de claves y valores, 84 MB) y `D.tflite` (decodificador de texto, 884 MB). En un Galaxy S26 con Snapdragon SM8850 y la ruta GPU para el codificador, una página tarda entre 58 y 81 segundos; solo con CPU, entre 3,3 y 4,5 minutos.

El repositorio está pensado para desarrolladores que necesitan OCR estructurado en dispositivos móviles con privacidad total y sin dependencia de la nube. La salida coincide token a token con la del modelo original de NVIDIA en las ocho páginas de prueba. La licencia es OpenMDW 1.1. NVIDIA ha publicado un modelo más reciente, Nemotron-3.5-Parse, pero este repositorio convierte la versión 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de visión ViT-H (basado en NVIDIA C-RADIO) con adaptador + decodificador mBART de 10 bloques |
| Parametros totales | No disponible (el tamaño combinado de los grafos fp32 es de aproximadamente 3,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (límite de generación de 1.024 tokens nuevos por página en esta conversión; el modelo original permite 9.000) |
| Tipos de cuantizacion | fp32 exclusivamente (en fp16 las diferencias al cuadrado dentro de LayerNorm desbordan por encima de 65.504 y la salida cambia) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | `.tflite` (tres grafos: E2, X, D) |

## Arquitectura y entrenamiento

El modelo original de NVIDIA es un analizador de documentos que procesa una imagen de página y genera texto con anotaciones de layout. La conversión LiteRT mantiene la arquitectura: un codificador ViT-H basado en C-RADIO que produce representaciones visuales, un adaptador que las comprime, y un decodificador mBART de 10 bloques que genera tokens autorregresivamente. El grafo `E2` ejecuta el codificador y el adaptador una vez por página; `X` calcula una sola vez las claves y valores que atienden los 10 bloques del decodificador; `D` se invoca una vez por token y devuelve las puntuaciones del siguiente token.

La generación aplica una penalización de repetición de 1,1, coherente con los ajustes del publicador, y se detiene en el token de fin. La conversión se realizó en fp32 porque en fp16 las diferencias al cuadrado dentro de LayerNorm superan el máximo representable (65.504) y alteran la salida. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Los NPU de los teléfonos no se probaron.

## Capacidades

- Análisis de documentos: convierte una imagen de página en texto con clases de layout, cajas delimitadoras y orden de lectura.
- OCR estructurado: extrae texto y su estructura espacial, no solo caracteres.
- Ejecución on-device: funciona en la CPU de Android (arm64, API 28 o superior) y en Mac arm64, sin conexión a red.
- Ruta GPU opcional: en Galaxy S26 (Snapdragon SM8850) el codificador de imagen puede ejecutarse en GPU mediante nueve grafos `E2p31` a `E2p39`.
- Paridad de salida: coincide token a token con el modelo original de NVIDIA en las ocho páginas de prueba.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.

## Casos de uso

- Digitalización de documentos en móvil: el modelo convierte fotos de páginas en texto estructurado con layout y orden de lectura directamente en el teléfono, sin enviar datos a la nube, lo que es adecuado para documentos confidenciales.
- Escaneo de facturas y recibos: extrae texto con cajas delimitadoras que permiten localizar importes, fechas y emisores por su posición en la página.
- Procesamiento de formularios: las clases de layout y las bounding boxes facilitan identificar campos y valores en formularios impresos o escaneados.
- Archivo documental offline: en un Mac arm64 se pueden procesar lotes de páginas con los scripts `preprocess.py` y `decode.py`, útil para digitalizar archivos sin conexión.
- Aplicaciones Android con privacidad reforzada: el runner `parse_cpu` y la librería LiteRT 2.3.0 permiten integrar el análisis en apps nativas sin dependencias externas.
- Extracción de tablas y documentos densos: el orden de lectura y las cajas delimitadoras ayudan a reconstruir la estructura de tablas, aunque el límite de 1.024 tokens nuevos puede truncar páginas muy densas.
- Prototipado en Galaxy S26: la ruta GPU reduce el tiempo por página a 58-81 segundos frente a 3,3-4,5 minutos en CPU, adecuada para pruebas de rendimiento en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento son los tiempos de inferencia medidos en Galaxy S26: 58-81 segundos por página con la ruta GPU y 3,3-4,5 minutos solo con CPU. La salida coincidió token a token con la del modelo original de NVIDIA en las ocho páginas de prueba.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa aproximadamente 7,2 GB; los grafos fp32 suman unos 3,6 GB (E2: 2,63 GB, X: 84 MB, D: 884 MB).
- Dispositivos objetivo: teléfonos Android arm64 (API 28 o superior) y Mac arm64.
- GPU recomendadas: no se documentan GPU de escritorio; la ruta GPU solo se probó en Galaxy S26 (Snapdragon SM8850).
- Consumer GPU: no aplica; el despliegue es en CPU de móvil o Mac, con ruta GPU opcional en el Snapdragon SM8850.
- Opciones de despliegue: runner `parse_cpu` en Android con LiteRT 2.3.0, runner `parse_gpu` con `page_guard` para la ruta GPU, y scripts `preprocess.py`/`decode.py` en Mac. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 58-81 s por página en Galaxy S26 con GPU; 3,3-4,5 minutos solo con CPU. El rendimiento en Mac arm64 no se cuantifica en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/NVIDIA-Nemotron-Parse-2.0 | No disponible (grafos fp32 de ~3,6 GB) | No disponible (1.024 tokens nuevos por página) | Paridad token a token con el original en 8 páginas de prueba | OpenMDW 1.1 | Hugging Face, LiteRT |
| nvidia/NVIDIA-Nemotron-Parse-2.0 | No disponible | Hasta 9.000 tokens nuevos por página | Modelo de referencia | OpenMDW 1.1 | Hugging Face |
| nvidia/Nemotron-3.5-Parse | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo; no se dispone de datos de otros analizadores de documentos comparables en la información proporcionada.

## Limitaciones y advertencias

- Límite de generación: esta conversión corta a 1.024 tokens nuevos por página, frente a los 9.000 del original, por lo que una página densa puede quedar truncada.
- Precisión numérica: solo funciona en fp32; en fp16 LayerNorm desborda y la salida cambia.
- Entrada preparada: el runner Android recibe un tensor de página de 40.894.464 bytes, no una imagen; el preprocesado y la decodificación solo están disponibles como scripts para Mac, no como pasos en Android (salvo en la app de ejemplo).
- Cobertura de hardware: los NPU de los teléfonos no se probaron; la ruta GPU solo se validó en Galaxy S26 (SM8850).
- Idiomas: no se especifican los idiomas soportados.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación.
- Licencia: OpenMDW 1.1; deben revisarse las condiciones para uso comercial antes de producción.
- Velocidad: el rendimiento aún se está ajustando según el autor; los tiempos indicados son los primeros medidos.
- Versión: el repositorio convierte la versión 2.0; NVIDIA ya publica Nemotron-3.5-Parse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-Parse-2.0
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-2.0/tree/4e021c03edc92e715d5d788921a927d0cbb4b4d1
- Modelo más reciente de NVIDIA: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Guía de comandos del repositorio: https://huggingface.co/litert-community/NVIDIA-Nemotron-Parse-2.0/blob/main/HOST.md
- App de ejemplo Nemotron Parse: https://github.com/john-rocky/hfmodels-android/tree/main/samples/nemotron-parse
