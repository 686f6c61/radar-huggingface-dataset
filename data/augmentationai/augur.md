# AugmentationAI/augur

## Resumen

Augur es un repositorio de Hugging Face publicado por AugmentationAI que actúa como punto de configuración y metadatos para el runtime de inferencia local `augur`, escrito en Rust puro y orientado a ejecución en CPU. El repositorio declara `model_type: augur_liquid_moe` con `runtime: augur`, lo que indica que el sistema emplea una arquitectura de mezcla de expertos (MoE) con alguna variante "liquid" propia del runtime.

El punto clave es que este repositorio no distribuye los pesos del modelo: según la model card, los pesos se distribuyen por separado desde sus proveedores originales bajo sus respectivas licencias, y el repositorio aloja únicamente `config.json` y metadatos de runtime consumidos por los ejecutables publicados en GitHub. Por tanto, no se trata de un modelo entrenado por AugmentationAI, sino de un contenedor de configuración para un runtime de inferencia soberano y on-device.

Es relevante ahora porque propone un enfoque de inferencia "CPU-first" y "memory-native" en Rust, orientado a despliegues locales sin dependencia de GPU ni de servicios en la nube, con etiquetas explícitas de soberanía de datos (sovereign-ai), inferencia en dispositivo y ejecución en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `augur_liquid_moe` (mezcla de expertos, variante "liquid" del runtime augur) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en` según metadatos) |
| Licencia | Apache-2.0 para el código; pesos bajo licencias de proveedores upstream (ver THIRD_PARTY_NOTICES.md) |
| Formato de pesos | no disponible; el repositorio solo contiene `config.json` y metadatos de runtime |
| Tamaño del repositorio | 69,6 GB |
| Librería | `augur` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La configuración declarada es `model_type: augur_liquid_moe`, lo que apunta a una arquitectura de mezcla de expertos con componentes propios del runtime Augur. No se dispone de información sobre el número de parámetros, el número de expertos, la dimensión de las capas, el mecanismo de atención ni detalles del entrenamiento (tokens, composición del dataset, técnicas de alineamiento como RLHF o DPO).

El runtime `augur` se describe como "CPU-first, memory-native" y escrito en Rust puro, lo que sugiere un diseño optimizado para inferencia en CPU con gestión de memoria propia, sin dependencia de kernels CUDA. No se detallan innovaciones técnicas concretas como decodificación especulativa, atención lineal o cuantización específica. Los pesos no son entrenados ni publicados por AugmentationAI, sino que provienen de proveedores upstream.

## Capacidades

- Generación de texto (`pipeline_tag: text-generation`).
- Inferencia local en CPU mediante el runtime `augur` en Rust.
- Ejecución on-device y orientada a soberanía de datos (etiquetas `local-inference`, `on-device`, `sovereign-ai`).
- Soporte de mezcla de expertos según el tipo de modelo declarado.
- Idiomas: inglés según los metadatos (`language: en`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Inferencia local en CPU sin GPU: el runtime está diseñado explícitamente para ejecución CPU-first en Rust, adecuado para entornos donde no hay aceleradores disponibles o se quiere evitar la dependencia de CUDA.
- Despliegue on-device en estaciones de trabajo o servidores sin GPU: permite ejecutar generación de texto en hardware convencional con el binario `augur` y un directorio que contenga `config.json`.
- Escenarios de soberanía de datos: la etiqueta `sovereign-ai` y la ejecución local sin llamadas a servicios externos encajan en organizaciones que exigen que los datos no salgan de su infraestructura.
- Integración en pipelines de herramientas que cuentan descargas reales: el repositorio sirve como snapshot de configuración que `run-augur.sh` valida por HTTPS antes de lanzar el runtime.
- Prototipado de inferencia MoE en Rust: útil para desarrolladores que quieren experimentar con el runtime `augur` y su formato de configuración sin montar un stack de Python.
- Evaluación de despliegues de bajo consumo energético: al no requerir GPU, puede emplearse en entornos con restricciones de consumo o en hardware embebido de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el runtime está orientado a CPU, por lo que la inferencia no depende de VRAM.
- GPU recomendadas: no aplica según el diseño CPU-first; no se documentan requisitos de GPU.
- Cabe en consumer GPU: no disponible; el enfoque declarado es ejecución en CPU.
- Opciones de despliegue: ejecutables `augur` publicados en GitHub (https://github.com/augmentation-ai/Augur) y script `run-augur.sh` que apunta a un directorio con `config.json`.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 69,6 GB (metadatos y configuración; los pesos se distribuyen aparte).

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre parámetros, contexto ni rendimiento para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo; estos se distribuyen por separado por proveedores upstream bajo sus propias licencias, por lo que el uso comercial depende de esas licencias y no solo de Apache-2.0.
- No se dispone de datos sobre parámetros, contexto, cuantización ni benchmarks, lo que impide evaluar su calidad frente a alternativas.
- Idioma declarado únicamente inglés; no hay evidencia de soporte multilingüe.
- El proyecto tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy temprana y poca validación comunitaria.
- La librería `augur` es específica del proyecto; la integración con ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI) no está documentada.
- Riesgo de alucinación y sesgos: no disponible.
- Al ser un runtime en fase temprana, la estabilidad de la API y del formato de configuración no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/AugmentationAI/augur
- Repositorio GitHub del runtime: https://github.com/augmentation-ai/Augur
