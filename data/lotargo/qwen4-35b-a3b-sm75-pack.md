# Lotargo/Qwen4-35B-A3B-SM75-Pack

## Resumen

Qwen4-35B-A3B SM75 Runtime Pack es un paquete de ejecución complementario, no un modelo entrenado desde cero, publicado por el usuario Lotargo para ejecutar el modelo base Qwen/Qwen4-35B-A3B en GPU NVIDIA Turing (SM75) con entre 8 y 16 GiB de VRAM mediante una versión parcheada del motor Strata (versión 0.2.40-sm75-v2, geometría q4_lite, build 75-real). El modelo base es un Mixture of Experts de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, distribuido bajo licencia Apache 2.0 por el equipo Qwen.

El pack resuelve un problema concreto de despliegue: los modelos MoE de gran tamaño con proyector de visión y shards PLE no caben en tarjetas consumer de la generación Turing (RTX 2060, 2070, 2080 Ti, T4), y el ecosistema GGUF habitual no siempre ofrece kernels optimizados para SM75. Este repositorio aporta overlays densos en precisión mixta, un perfil de enrutamiento de expertos, pesos drafter de Multi-Token Prediction (MTP) y un vocabulario de drafting cirílico y latino de 58.963 tokens para acelerar la decodificación especulativa.

Es relevante ahora porque la fecha de creación es el 30 de diciembre de 2026 y el repositorio tiene 0 descargas y 0 likes: es un artefacto recién publicado, con tamaño de repo de 0,0 GB, lo que indica que los pesos grandes se descargan por separado desde el repositorio upstream unsloth/Qwen4-35B-A3B-GGUF. Debe evaluarse como material experimental de terceros, no como un checkpoint oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun los tags del repositorio; detalles internos del modelo base no disponibles |
| Parametros totales | 35.000 millones (nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | aproximadamente 3.000 millones (nombre del modelo base, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ4_XS (shards upstream), Q5_K (drafter MTP), q4_lite (geometria del motor Strata), BF16 (proyector de vision) y overlays densos en precision mixta |
| Idiomas soportados | no disponible en la model card; el pack incluye vocabulario de drafting para cirilico y latin |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards base, drafter y proyector) mas archivos propios del runtime Strata (packs, binarios de perfil y vocabulario) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente. La model card del pack no documenta más detalles de la arquitectura del base, como número de capas, número de expertos, dimensión de atención o si incorpora capas PLE (probablemente "parallel linear experts") y proyector de visión, ambos mencionados indirectamente al describir los shards: uno de los dos shards IQ4_XS se identifica como shard PLE y existe un mmproj-BF16.gguf de visión que se ejecuta en CPU.

Este repositorio no contiene un entrenamiento propio: los tags indican base_model:Qwen/Qwen4-35B-A3B y base_model:finetune, y el README describe un "companion runtime pack" derivado de los pesos oficiales. No se proporciona información sobre volumen de tokens de entrenamiento, composición del corpus, uso de RLHF o DPO, ni sobre el proceso de cuantización beyond las cuantizaciones listadas.

Las innovaciones técnicas del pack son de inferencia: un motor Strata parcheado para SM75 con geometría q4_lite y build 75-real; overlays densos extendidos (dense_overlays/extended251.gguf) en precisión mixta; pesos drafter MTP en Q5_K para decodificación especulativa multi-token; un vocabulario de drafting de 58.963 tokens para cirílico y latino pensado para acelerar las GEMV de la cabeza MTP sin pérdida de calidad, ya que cada token propuesto se verifica contra el modelo principal; y un perfil de enrutamiento de expertos (profiles/neutral.bin). Se menciona un parche fuente sm75_avx2_qwen4_v2.patch con optimizaciones AVX2.

## Capacidades

- Generación de texto y razonamiento mediante el modelo base MoE, con activación de aproximadamente 3.000 millones de parámetros por token.
- Capacidad de visión: el pack incluye mmproj-BF16.gguf, un proyector de visión ejecutado en CPU.
- Decodificación especulativa con Multi-Token Prediction: cabe esperar aceleración de la generación gracias al drafter Q5_K y al vocabulario de 58.963 tokens.
- Soporte multilingüe: no disponible en la model card; el vocabulario de drafting cubre cirílico y latino, lo que sugiere uso en textos en esos alfabetos, pero no se confirma el conjunto de idiomas del modelo base.
- Ejecución en GPU Turing SM75: el pack está diseñado explícitamente para tarjetas de 8 a 16 GiB de VRAM.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modelo de pensamiento o modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU Turing de gama consumer: el pack permite ejecutar un MoE de 35.000 millones en RTX 2060, 2070, 2080 Ti o T4 con 8-16 GiB, cargando los shards UD-IQ4_XS upstream y los overlays del pack; es el escenario principal para el que está diseñado.
- Prototipado de asistentes de código en estaciones de trabajo con Turing: un MoE con 3.000 millones de parámetros activos reduce el coste por token frente a modelos densos comparables y puede usarse para generación y explicación de código en entornos sin GPU Ampere o superior.
- Experimentación con decodificación especulativa: el drafter MTP Q5_K y el vocabulario de 58.963 tokens permiten medir la aceleración de tokens por segundo frente a decodificación autoregresiva estándar, con verificación garantizada por el modelo principal.
- Aplicaciones con entrada de imagen en hardware limitado: el proyector de visión BF16 se ejecuta en CPU, lo que permite describir o clasificar imágenes sin reservar VRAM adicional, útil en pipelines de inspección o accesibilidad en máquinas de escritorio.
- Investigación sobre enrutamiento de expertos: el archivo profiles/neutral.bin permite reproducir un perfil de enrutamiento concreto y comparar latencia, consumo de VRAM y calidad frente a perfiles alternativos en el motor Strata.
- Entornos offline y de privacidad: al ejecutarse en local con pesos GGUF de un repositorio de Hugging Face, se puede usar en aplicaciones donde los datos no pueden salir de la máquina, como análisis documental o generación de borradores internos.
- Windows portable con Strata Studio o Strata Forge: las releases del repositorio sm75-llm-lab incluyen GUI portátil para demo y evaluación rápida sin configurar un entorno de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README remite a los informes completos de benchmarks del repositorio github.com/Lotargo/sm75-llm-lab, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM recomendada: entre 8 y 16 GiB según el propio autor, con el modelo base cuantizado en UD-IQ4_XS y overlays densos en precisión mixta.
- GPU objetivo: NVIDIA Turing (SM75), es decir, RTX 2060, RTX 2070, RTX 2080, RTX 2080 Ti y Tesla T4. El pack no está optimizado para microarquitecturas anteriores ni documenta soporte fuera de SM75.
- Cabe en GPU consumer: sí, en las Turing citadas; no hay datos de ejecución en Ampere, Ada o Blackwell.
- Procesamiento de visión: el proyector mmproj-BF16.gguf se ejecuta en CPU, no consume VRAM de GPU.
- Almacenamiento: el repositorio pesa 0,0 GB porque los shards grandes (dos archivos IQ4_XS de 35B, el shard PLE y el proyector) se descargan de unsloth/Qwen4-35B-A3B-GGUF; debe reservarse espacio en disco suficiente para esos archivos, aunque el tamaño exacto no está disponible.
- Opciones de despliegue: motor Strata parcheado (versión 0.2.40-sm75-v2) con releases de escritorio Strata Studio y Strata Forge; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el README apunta a informes de benchmarks externos.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B SM75 Runtime Pack (este repo) | 35B / ~3B | no disponible | Apache 2.0 | sin benchmarks publicados en la información | artefacto recién publicado, 0 descargas, pesos grandes en repo externo |
| Qwen/Qwen4-35B-A3B (oficial) | 35B / ~3B | no disponible | Apache 2.0 | no disponible | repo oficial de referencia del pack |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / ~3B | no disponible | no disponible en la información (presumiblemente la del base) | no disponible | cuantizaciones GGUF UD-IQ4_XS disponibles |
| Strata (motor upstream, github.com/Niko1221/Strata) | no aplica (motor) | no aplica | no disponible | no disponible | componente de ejecución, no modelo |

La comparación relevante es entre variantes del mismo modelo base: el pack de Lotargo aporta optimizaciones para SM75 y decodificación especulativa, mientras que los otros repositorios son el modelo oficial y una conversión GGUF genérica, sin evidencia de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Es un artefacto de terceros no oficial: el autor es Lotargo, no el equipo Qwen, y el repositorio tiene 0 descargas y 0 likes; debe tratarse como experimental.
- Los pesos grandes no están en el repositorio (tamaño 0,0 GB); la ejecución depende de descargar shards IQ4_XS, PLE y mmproj desde unsloth/Qwen4-35B-A3B-GGUF, con el riesgo de incompatibilidad de versiones si esos archivos cambian.
- Requiere un motor específico: el parche Strata 0.2.40-sm75-v2 y el parche fuente sm75_avx2_qwen4_v2.patch; no hay garantía de compatibilidad con llama.cpp, Ollama, vLLM u otros runtimes GGUF estándar.
- Alcance de hardware muy restringido: diseñado para SM75 (Turing) con 8-16 GiB; no hay datos sobre funcionamiento correcto en otras arquitecturas de GPU.
- Riesgo de alucinación y sesgos: no hay documentación sobre evaluación de calidad, sesgos ni seguridad del modelo base en la información disponible.
- Idiomas: la model card no lista idiomas soportados; el vocabulario de drafting cubre cirílico y latino, pero no se confirma el rendimiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la model card no aclara la licencia de los archivos propietarios del motor Strata ni del vocabulario dflash2; conviene verificar las licencias de los componentes separados antes de un uso comercial.
- La decodificación especulativa altera el rendimiento de forma medible, pero no hay cifras publicadas de throughput ni latencia en la información proporcionada.
- Los cuantizados IQ4_XS de un MoE de 35B introducen pérdida de precisión respecto al modelo en BF16; no hay datos de evaluación comparativa en la información disponible.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/Lotargo/Qwen4-35B-A3B-SM75-Pack
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Shards GGUF upstream: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Laboratorio y parches del autor: https://github.com/Lotargo/sm75-llm-lab
- Motor Strata upstream: https://github.com/Niko1221/Strata
