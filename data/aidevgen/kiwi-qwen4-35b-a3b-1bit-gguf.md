# aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF

## Resumen

Kiwi-Qwen4-35B-A3B-1bit-GGUF es una cuantización experimental en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen. Se trata de una variante de precisión mixta en la que la mayoría de los expertos del modelo MoE se han comprimido a 1 bit, con el objetivo de reducir drásticamente la huella de memoria y permitir inferencia en equipos con poca RAM, incluso solo con CPU. El repositorio ocupa aproximadamente 22,7 GB, frente a los ~34 GB de la variante Mango del mismo autor, y solo Ternberry es más pequeño.

El modelo está pensado como una opción cuando la restricción principal es la memoria disponible: según la model card, es ligeramente más rápido que Mango en CPU, pero pierde notablemente más precisión (alrededor de 3 veces la divergencia de Mango respecto al modelo original). El autor recomienda Kiwi cuando manda la memoria y Mango cuando importa la calidad. El soporte de ejecución se canaliza a través de una versión modificada de llama.cpp distribuida como "aidevgen engine", con requisitos de versión específicos (v1.2.4 recomendada) y un cabezal drafter (MTP) separado de 1,58 GB para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre y etiquetas del modelo base; arquitectura interna del transformer no detallada). Decodificación especulativa con cabezal MTP (multi-token prediction) opcional |
| Parametros totales | Modelo base: 35B-A3B según nombre; el repositorio GGUF declara 1.875.743.488 parámetros en metadatos del Hub (cifra que no coincide con el nombre comercial y probablemente refleje el recuento del archivo cuantizado) |
| Parametros activos | "A3B": 3B parámetros activos por token según el nombre del modelo base |
| Longitud de contexto | 8192 tokens en la configuración de ejemplo de la model card (no se indica la longitud máxima del modelo base) |
| Tipos de cuantizacion | Precisión mixta con expertos a 1 bit ("1-bit experts", build interno `iq1s_A_mixB`); cabezal drafter en Q4_K |
| Idiomas soportados | Inglés (`en`) |
| Licencia | aidevgen-community-license-1.0 (campo `license: other`) |
| Formato de pesos | GGUF (llama.cpp), más archivo auxiliar de vocabulario `draft_vocab_65536.txt` |

## Arquitectura y entrenamiento

Kiwi es una cuantización post-entrenamiento (no un modelo entrenado desde cero) de Qwen/Qwen4-35B-A3B, un modelo MoE con 35 mil millones de parámetros totales y 3 mil millones activos por token. La innovación principal de la cuantización es mantener los expertos del MoE en 1 bit con precisión mixta, bajo el identificador interno `iq1s_A_mixB`, mientras se conservan otras componentes a mayor precisión. El autor no publica en la model card detalles del esquema de cuantización interno, la calibración empleada ni la composición de los datos de entrenamiento del modelo base.

Sobre la inferencia, el paquete incluye un cabezal drafter MTP cuantizado en Q4_K, de 1,58 GB, que se usa con decodificación especulativa (`--spec-type draft-mtp`, con `--spec-draft-n-min 0`, `--spec-draft-n-max 3` y `--spec-draft-p-min 0`) y un vocabulario restringido (`draft_vocab_65536.txt`) para la fase de borrador. Los tokens propuestos son verificados por el modelo principal. El binario recomendado es la versión modificada del servidor de llama.cpp distribuida por aidevgen (aidevgen engine v1.2.4), con variables de entorno y perfiles específicos (`--dld-profile exact_fast`) orientados a acelerar la inferencia solo en procesador.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Inferencia local en equipo de escritorio, con soporte explícito para ejecución en CPU pura, GPU o híbrida (parámetros `--where cpu`, `gpu`, `hybrid` del lanzador).
- Beneficio de los expertos MoE comprimidos a 1 bit para ajustar el archivo en menos RAM.
- Decodificación especulativa mediante cabezal MTP para acelerar la generación.
- Servidor HTTP compatible con API de estilo OpenAI (`llama-server`, `endpoints_compatible`), con soporte de plantillas Jinja (`--jinja`).
- Solo inglés: no se declaran capacidades multilingües.
- No se mencionan en la información disponible capacidades de visión, audio, tool calling ni razonamiento agente especializado.

## Casos de uso

- Asistente conversacional local en PC de gama media: con ~21 GB de archivo, el modelo puede cargarse en equipos de 24-32 GB de RAM usando inferencia CPU o híbrida, algo inviable con el archivo de ~34 GB de Mango.
- Prototipado de chatbots en inglés sin GPU: el flujo de la model card arranca el servidor en CPU con 8 hilos y 12 hilos de batch, exponiendo un endpoint HTTP local para aplicaciones de desarrollo.
- Pruebas de integración en pipelines de CI con RAM limitada: el modelo no necesita caber completamente en memoria para ejecutarse, según la model card, lo que permite usarlo en runners restrictivos con velocidad reducida.
- Evaluación de cuantizaciones: comparar la divergencia de Kiwi frente a Mango y Ternberry sobre las mismas invitaciones sirve como caso de estudio del compromiso memoria-calidad en cuantización 1-bit.
- Experimentación con decodificación especulativa: el cabo MTP y el vocabulario de borrador permiten medir ganancias de velocidad con `--spec-draft-n-max 3`.
- Sustitución de modelos densos pequeños en tareas simples de generación de texto en inglés cuando se necesita mayor calidad que la de un modelo denso de 3B pero no hay memoria para un archivo de 34 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval ni otros). El único dato cuantitativo de calidad es la afirmación del autor de que Kiwi presenta "aproximadamente 3 veces la divergencia de Mango respecto al modelo original", sin cifras concretas. En velocidad, la model card indica que es "ligeramente más rápido que Mango en CPU", también sin valores numéricos.

## Requisitos de hardware

- Espacio en disco: ~21-22,7 GB para el archivo del modelo más 1,58 GB del cabezal drafter (`mtphead-Qwen4-35B-A3B_Q4_K.gguf`) y el archivo `draft_vocab_65536.txt`.
- RAM: el autor desaconseja el caché de prompts de 8 GB por defecto (`--cache-ram 0`) en equipos con menos de ~40 GB de RAM; el modelo "no necesita caber completamente en memoria: el tamaño de memoria decide la velocidad, no si se ejecuta". En la práctica, un perfil de bajo consumo de RAM está disponible en el lanzador.
- GPU: no se especifican VRAM mínima ni GPU recomendadas; la configuración de ejemplo es pura CPU (`-dev none -ngl 0`). El motor soporta hasta 12 hilos de batch de CPU (`-t 8 -tb 12`).
- Cabe en consumer GPU o CPU de escritorio con 24-32 GB de RAM; la VRAM estimada para GPU no está disponible.
- Opciones de despliegue: aidevgen engine (llama-server modificado) v1.2.4 o superior; llama.cpp con requisitos de versión (`--mtp-override`, `--spec-type draft-mtp`, `--dld-profile exact_fast`); lanzador integrado `aidevgen --model kiwi`. vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no se publican cifras absolutas; solo comparaciones cualitativas medias en CPU. El autor menciona que las versiones v1.2.3 en adelante son más rápidas en tarjetas NVIDIA que la v1.2.2 según sus pruebas.

## Comparativa con modelos similares

| Modelo | Tamaño del repositorio | Precisión | Calidad relativa (según autor) | Velocidad CPU | Licencia |
|---|---|---|---|---|---|
| Kiwi (este) | ~21 GB | 1-bit en expertos, mixta | ~3x la divergencia de Mango respecto al original | Ligeramente más rápida que Mango | aidevgen-community-license-1.0 |
| Mango | ~34 GB | no disponible | Referencia de calidad del autor | Ligeramente más lenta que Kiwi | no disponible en la información |
| Ternberry | Menor que Kiwi (cifra no disponible) | Ternario | no disponible | no disponible | no disponible en la información |

Todos comparten el modelo base Qwen/Qwen4-35B-A3B y el formato GGUF. No hay datos comparativos de benchmarks publicados.

## Limitaciones y advertencias

- Estado experimental: el propio autor etiqueta el modelo como EXPERIMENTAL; no es adecuado como modelo por defecto en producción.
- Pérdida de calidad notable: la divergencia respecto al modelo original es aproximadamente 3 veces la de Mango, según el autor.
- Solo inglés: la ventana de contexto de ejemplo es de 8192 tokens; la longitud máxima del modelo base no está indicada.
- Dependencia de un motor modificado: los scripts de ejemplo requieren aidevgen engine v1.2.4 o posterior; versiones anteriores rechazan `--mtp-override` o fallan al arrancar.
- Incidente corregido de colisión de nombres: el cabezal drafter se renombró a `mtphead-Qwen4-35B-A3B_Q4_K.gguf` tras un fallo de descubrimiento automático en llama.cpp; copias antiguas `mtp-*.gguf` pueden provocar cierres inesperados en v1.2.1.
- Licencia personalizada `aidevgen-community-license-1.0` (`other`); las condiciones de uso comercial no se detallan en la información disponible y deben verificarse en el archivo LICENSE.
- Riesgo de alucinación no cuantificado en la información disponible; la compresión a 1 bit es un foco probable de degradación, especialmente en razonamiento y código.
- No se declara soporte de tool calling, capacidades de visión ni uso agéntico.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Ternberry: https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor aidevgen (última versión): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Web del autor: https://aidevgen.org
- Archivo de licencia: ver LICENSE en el repositorio de Hugging Face del modelo
