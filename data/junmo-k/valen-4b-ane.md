# junmo-k/valen-4b-ane

## Resumen

Valen-4B-ANE es un paquete de conversión del modelo Valen-Decision-1.5-4B, desarrollado por el usuario junmo-k, que permite ejecutar las decisiones multimodales (texto e imagen) del modelo original de forma local sobre el Apple Neural Engine (ANE). No se trata de un modelo nuevo entrenado desde cero, sino de una compilación portátil del modelo base de Valen-Team, orientada a su despliegue nativo en hardware Apple Silicon mediante la herramienta ANERun. El modelo base es un "decision model" multimodal de 4B parámetros, pensado para tareas de clasificación y selección entre opciones más que para generación libre de texto.

La relevancia del paquete radica en que demuestra una vía práctica para llevar un modelo de 4B a la NPU de Apple con fidelidad numérica verificada frente a la ejecución en FP32 sobre CPU. El instalador compila las funciones nativas y valida el resultado comparando respuestas con el modelo original. El repositorio ocupa 26,6 GB y la descarga del paquete es de 9,75 GB.

La información disponible sobre el modelo base (arquitectura interna, datos de entrenamiento, benchmarks) es muy limitada: la model card de esta conversión remite a la del modelo original, que no se incluye en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Valen-Decision-1.5-4B; conversión para Apple Neural Engine) |
| Parámetros totales | 4B (según nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | conversión a FP16 para el ANE (escalado de operandos por potencias de dos); el modelo base se referencia en FP32 como referencia de comparación |
| Idiomas soportados | inglés y coreano (según los conjuntos de prueba de la model card); lista oficial no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete nativo ANERun (custom_code, coreai); no safetensors ni GGUF |
| Tamaño de descarga | 9,75 GB |
| Tamaño del repositorio | 26,6 GB |
| Hardware objetivo | Apple Neural Engine (M4 `h16g`, M5 Ultra `h17d` verificados) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Valen-Decision-1.5-4B. La model card de esta conversión menciona un "bloque recurrente" que se resuelve mediante complementos de Schur durante la conversión, lo que sugiere la presencia de componentes recurrentes o de atención con estructura peculiar, pero no se especifica si se trata de un transformer, un modelo híbrido o una arquitectura SSM. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Lo que sí está documentado es el proceso de conversión: para adaptar el modelo al ANE se aplica una conversión a FP16 en la que los operandos de las matrices se escalan por potencias de dos, porque el Neural Engine descarta a cero los productos por debajo del rango normal de FP16, y el bloque recurrente se resuelve con complementos de Schur. Esta técnica redujo la discrepancia máxima frente al modelo original en FP32 de 0,036 (revisión anterior) a 0,0048 en entradas cortas y 0,0027 en entradas largas. El instalador verifica 101 activos y 141 funciones nativas.

## Capacidades

- Toma de decisiones multimodales: el modelo produce decisiones o selecciona entre opciones a partir de entradas de texto e imagen, según se deduce de las pruebas descritas (entradas de texto e imagen con probabilidades por opción).
- Procesamiento de imagen: la model card reporta inferencia sobre una entrada de imagen de 133 tokens.
- Procesamiento de texto: entradas cortas (70-110 tokens) y largas, con pruebas específicas para cada rango.
- Multilingüe: se han validado entradas en inglés y coreano (44 cortas y 8 largas).
- Ejecución local en dispositivo: inferencia íntegra en el Apple Neural Engine, sin dependencia de servicios en la nube.
- No se documentan capacidades de generación libre de texto, tool calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Clasificación y enrutamiento local en aplicaciones macOS: el modelo puede decidir entre opciones (por ejemplo, categorías o acciones) directamente en el ANE, con latencias en caliente de 381-418 ms para texto corto, adecuado para asistentes de escritorio que requieren privacidad y baja latencia.
- Moderación o filtrado de contenido en dispositivo: al procesar texto e imagen localmente sin enviar datos a la nube, encaja en flujos donde la confidencialidad es requisito, como aplicaciones de mensajería o gestión documental.
- Selección de opciones en asistentes de accesibilidad: con respuestas de 280-446 ms en caliente para entradas cortas, permite interacciones conversacionales ágiles en Mac.
- Análisis de imágenes con decisión asociada: la inferencia sobre imagen (821 ms en caliente en el M4, 1.371 ms en frío) permite integraciones en apps de fotografía o escaneo que necesiten clasificar o etiquetar contenido visual.
- Prototipado de pipelines de decisión en investigación: el paquete permite comparar el comportamiento del modelo en ANE frente a FP32 en CPU con diferencias de probabilidad documentadas (máximo 0,0048), útil para validar cuantizaciones en hardware Apple.
- Despliegue en entornos sin conectividad: al ser un paquete local con licencia Apache-2.0, puede distribuirse dentro de aplicaciones para Mac en escenarios de campo o con requisitos de soberanía de datos.
- Automatización de flujos en macOS: mediante `anerun serve`, el modelo expone una API HTTP local que puede integrarse en scripts o apps para decisiones de texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta mediciones de fidelidad y latencia frente al modelo original en FP32:

| Métrica | Valor |
|---|---|
| Coincidencia de decisiones (52 entradas texto EN/KO) | 52/52 en M4 y Mac Studio |
| Diferencia máxima de probabilidad, entradas cortas | 0,0048 (mediana 0,00056) |
| Diferencia máxima de probabilidad, entradas largas | 0,0027 (mediana 0,0015) |
| Diferencia en entrada de imagen | 0,000016 |
| Diferencia máxima de probabilidad por opción (revisión previa, 6 textos + 1 imagen) | 0,000419 |
| Latencia texto corto, primera petición | 733-974 ms |
| Latencia texto corto, en caliente | 381-418 ms (M4); 280 ms (Mac Studio, mediana) |
| Latencia imagen, primera petición | 1.371 ms |
| Latencia imagen, en caliente | 821 ms |
| Latencia entradas largas, en caliente | 7,1 s (M4); 3,3 s (Mac Studio) |
| Memoria del driver ANE en reposo | 8,21 GiB (tras texto); 8,85 GiB (tras imagen) |
| Memoria tras descarga en reposo | 22 MiB |
| Tiempo de instalación en almacén vacío | 392 s |

## Requisitos de hardware

- Hardware verificado: Apple M4 (`h16g`) y M5 Ultra (`h17d`), probados en un Mac mini de 16 GB y un Mac Studio con macOS 27, Xcode 27.1 y Metal Toolchain.
- Chips no verificados: M1 a M3, M4 Pro, M4 Max, M5, M5 Pro y M5 Max; el instalador imprime un enlace a un informe de chip preconfigurado para estos casos.
- Memoria: el driver ANE consume 8,21-8,85 GiB con el modelo cargado; se recomienda al menos 16 GB de memoria unificada.
- Disco: descarga de 9,75 GB más espacio adicional para compilación y caché nativa (repositorio de 26,6 GB).
- Versión mínima: ANERun 0.3.6 (0.3.7 o posterior permite instalar en cualquier Mac Apple Silicon con macOS 27).
- Despliegue: mediante `anerun models install --model valen-4b` y `anerun serve --model valen-4b`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- No es compatible con GPU NVIDIA ni con hardware no Apple.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El paquete es una conversión específica para Apple Neural Engine y no se han documentado alternativas equivalentes de la misma categoría (decision models multimodales de 4B para ANE) ni sus métricas frente a otros modelos.

## Limitaciones y advertencias

- La información sobre el modelo base (arquitectura, entrenamiento, sesgos, benchmarks) no está disponible en esta ficha; debe consultarse la model card de Valen-Team/Valen-Decision-1.5-4B.
- El paquete solo se ha validado en M4 y M5 Ultra; en el resto de chips Apple Silicon la instalación es posible con ANERun 0.3.7+, pero la fidelidad no está verificada.
- Requiere macOS 27, Xcode 27.1 y Metal Toolchain, lo que limita su uso a entornos muy actualizados.
- La conversión a FP16 introduce diferencias numéricas frente al modelo original (hasta 0,0048 en probabilidades), aceptables para decisiones pero no para aplicaciones que exijan equivalencia exacta.
- El modelo es un "decision model": no se documenta generación libre de texto ni otras capacidades generativas, por lo que no debe emplearse como sustituto de un LLM conversacional.
- Idiomas validados limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos del modelo base: no evaluado en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el aviso del modelo original.
- El consumo de memoria del driver ANE (hasta 8,85 GiB) puede afectar a otras aplicaciones en equipos de 16 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/valen-4b-ane
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Revisión del modelo base usada en la conversión: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B/tree/9b0cacc976d7fb72f252ee1adb1564f5f15e462c
- Repositorio de ANERun: https://github.com/junmo-kim/ANERun
