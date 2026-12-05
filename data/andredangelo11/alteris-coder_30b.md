# andredangelo11/Alteris-Coder_30B

## Resumen

Alteris-Coder_30B es un artefacto derivado de Qwen3-Coder-30B-A3B-Instruct, el modelo de codigo con arquitectura Mixture-of-Experts (MoE) de Alibaba Cloud. No se trata de un modelo reentrenado ni afinado, sino de un *store* preconvertido a 4 bits en el formato interno de OptiAI-MoE, el sistema de inferencia con offload a disco que utiliza el proyecto Alteris. El autor, andredangelo11, lo publica para evitar a los usuarios de Alteris el proceso de conversion, que segun la model card requiere entre 20 y 25 minutos.

El modelo base Qwen3-Coder-30B-A3B-Instruct cuenta con 30.500 millones de parametros totales y aproximadamente 3.300 millones activos por token, con una ventana de contexto nativa de 262.144 tokens ampliable mediante YaRN. Esta orientado a generacion de codigo, razonamiento agéntico y tool calling, y se distribuye bajo licencia Apache 2.0.

La relevancia de este repositorio es limitada y muy especifica: solo es util para quien disponga del codigo de Alteris (`alteris_colab.py` / `optiai/moe_stream.py`) y una GPU CUDA. No es compatible con llama.cpp, Ollama, LM Studio ni con la aplicacion OnDevice, y el repositorio registra cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3 MoE), derivada del modelo base |
| Parametros totales | 30.500 millones (modelo base) |
| Parametros activos | Aproximadamente 3.300 millones por token (modelo base) |
| Longitud de contexto | 262.144 tokens nativos, ampliable con YaRN (modelo base) |
| Tipos de cuantizacion | 4 bits en formato interno OptiAI-MoE (especialistas cuantizados con offload a disco) |
| Idiomas soportados | No disponible (la model card no los declara) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Store propietario de OptiAI-MoE; no es safetensors, GGUF ni compatible con llama.cpp |
| Tamano del repositorio | 18,5 GB |
| Requisito de ejecucion | GPU CUDA y el codigo de Alteris |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas Mixture-of-Experts: de los 30.500 millones de parametros totales solo se activan unos 3.300 millones por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad de un modelo de mayor tamano. El modelo base fue entrenado por Qwen (Alibaba Cloud) con un corpus orientado a codigo y datos agénticos, e incluye fases de post-entrenamiento con instrucciones y preferencias, aunque la model card de este repositorio no detalla el numero de tokens ni la composicion del dataset.

La innovacion de este artefacto no reside en el entrenamiento, sino en el empaquetado: los expertos se almacenan cuantizados a 4 bits y se descargan a disco bajo demanda, de modo que la memoria de GPU necesaria es inferior a la del modelo completo en precision nativa. El autor no documenta el esquema exacto de cuantizacion (por grupo, por canal, etc.) ni las perdidas de calidad asociadas. Tampoco se especifica si el proceso de conversion incluye calibracion con datos.

## Capacidades

- Generacion de codigo en multiples lenguajes, heredada de Qwen3-Coder-30B-A3B-Instruct.
- Razonamiento multi-paso y descomposicion de tareas de programacion.
- Tool calling y function calling, orientados a flujos agénticos.
- Razonamiento agéntico con contexto largo gracias a la ventana de 262.144 tokens del modelo base.
- Modo de razonamiento explicito con etiquetas think (capacidad del modelo base; la model card de este repositorio no la menciona de forma explicita).
- Capacidades multilingues: no disponibles en la informacion proporcionada; dependen del modelo base.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Evaluacion del pipeline Alteris en entornos de investigacion: descargar el store y ejecutarlo con `alteris_colab.py` permite reproducir el flujo de offload de expertos sin repetir la conversion de 20-25 minutos, util para comparar latencias y consumo de VRAM.
- Despliegue en GPUs con memoria limitada: al mantener los expertos en disco y cargarlos bajo demanda, el store permite ejecutar un modelo de 30.500 millones de parametros en hardware que no admitiria los pesos completos en BF16.
- Asistencia a la programacion en cuadernos Colab: el script `alteris_colab.py` esta pensado para este entorno, de modo que el modelo puede usarse para autocompletar, explicar y refactorizar codigo en sesiones interactivas.
- Generacion de codigo en pipelines internos de un equipo que ya utilice OptiAI-MoE: el store se integra en el codigo existente sin adaptadores adicionales, siempre que se disponga de GPU CUDA.
- Experimentacion con cuantizacion de MoE: investigadores que estudien el impacto del offload a disco y de la cuantizacion a 4 bits pueden usar este repositorio como referencia reproducible frente al modelo base en BF16.
- Tareas agénticas de contexto largo: la ventana de 262.144 tokens del modelo base permite procesar repositorios completos o trazas de ejecucion extensas, aunque el rendimiento real dependera del ancho de banda de disco del sistema Alteris.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas del store cuantizado ni comparaciones con el modelo base en precision completa, y tampoco se documentan latencias o throughput medidos.

## Requisitos de hardware

- GPU CUDA obligatoria; el codigo de Alteris no soporta CPU ni Metal.
- VRAM estimada: no disponible. Depende del parametro `--cache-gb` (10 GB en el ejemplo de la model card) y del numero de expertos mantenidos en memoria; el resto se descarga de disco.
- Almacenamiento: al menos 18,5 GB para el store completo, mas espacio temporal durante la descarga.
- GPU recomendadas: no disponibles. Cualquier GPU CUDA con memoria suficiente para la cache configurada; el autor no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- No cabe en consumer GPU mediante llama.cpp, Ollama o LM Studio: el formato no es compatible con esas herramientas.
- Opciones de despliegue: exclusivamente el codigo de Alteris (`alteris_colab.py` / `optiai/moe_stream.py`). No hay soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El offload a disco introduce una dependencia fuerte de la velocidad del almacenamiento (NVMe recomendable) que el autor no cuantifica.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alteris-Coder_30B (este repo) | 30,5B / ~3,3B | 262.144 (heredado) | Store OptiAI-MoE 4 bits | Apache 2.0 | Solo con codigo Alteris y GPU CUDA |
| Qwen3-Coder-30B-A3B-Instruct | 30,5B / ~3,3B | 262.144 | Safetensors (BF16) | Apache 2.0 | vLLM, TGI, llama.cpp, Ollama |
| Qwen2.5-Coder-32B-Instruct | 32,5B / denso | 131.072 | Safetensors, GGUF | Apache 2.0 | Amplia, incluida consumer GPU cuantizada |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7B / 2,4B | 128.000 | Safetensors, GGUF | Licencia propia de DeepSeek | vLLM, llama.cpp |

La comparativa se limita a parametros, contexto y licencia: no hay datos de rendimiento publicados para el store cuantizado que permitan comparar calidad frente a estas alternativas.

## Limitaciones y advertencias

- El repositorio no contiene un modelo en formato estandar: es un store propietario inutilizable sin el codigo de Alteris y una GPU CUDA.
- No es compatible con llama.cpp, Ollama, LM Studio ni la aplicacion OnDevice, pese a que el autor lo menciona explicitamente para evitar confusiones.
- La cuantizacion a 4 bits de los expertos puede degradar la calidad frente al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El rendimiento depende del ancho de banda de disco por el offload de expertos; en almacenamiento lento la latencia puede ser prohibitiva para uso interactivo.
- La model card no declara idiomas soportados, sesgos conocidos ni tasas de alucinacion; estas caracteristicas deben heredarse del modelo base y verificarse de forma independiente.
- El repositorio registra cero descargas y una actualizacion a los tres minutos de su creacion, sin historial de mantenimiento ni issues; no hay garantia de soporte.
- La licencia Apache 2.0 se hereda del modelo base, por lo que el uso comercial es posible, pero el autor no aclara si el formato de store o el codigo de Alteris imponen restricciones adicionales.
- No se documenta el proceso de conversion ni la calibracion; la reproducibilidad del artefacto no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andredangelo11/Alteris-Coder_30B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Codigo de Alteris: no disponible como enlace directo; la model card remite al sitio de OnDevice y al repositorio del proyecto sin URL concreta
- Paper, blog o demo del store cuantizado: no disponibles
