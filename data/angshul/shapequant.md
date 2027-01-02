# Angshul/Shapequant

## Resumen

Shapequant es una herramienta de cuantizacion post-entrenamiento (PTQ) para modelos de lenguaje causales de Hugging Face, desarrollada por Angshul Majumdar y publicada en el repositorio `Angshul/Shapequant`. A diferencia de los enfoques habituales como GPTQ, que requieren un conjunto de calibracion de texto real, Shapequant deriva de forma analitica el segundo momento de la entrada de cada capa a partir de los propios pesos y de la arquitectura del modelo, sin datos de calibracion ni reentrenamiento.

El metodo formula la cuantizacion como la minimizacion de `tr(R H R^T)`, donde `R` es el error de cuantizacion y `H = I + lambda S` es una matriz de diseno que combina la identidad (como radio de incertidumbre minimax) con un sustituto del segundo momento de entrada `S` inferido del modelo. La salida es un checkpoint estandar de GPTQ v1 (INT4/INT8, asimetrico, por grupos y con posible precision mixta por modulo), opcionalmente codificado en una base ortonormal de entrada (Hadamard aleatorizada, rotacion Haar, GMD o wavelet) que el cargador aplica en tiempo de ejecucion.

Su relevancia actual radica en que elimina la dependencia de datasets de calibracion, un cuello de botella habitual al cuantizar modelos de 70B o en entornos con restricciones de privacidad o de acceso a datos representativos del dominio. El repositorio soporta modelos `llama`, `mistral`, `qwen2`, `opt` y `gpt2`, y la licencia es MIT. No se trata de un modelo de lenguaje con pesos propios, sino de un procedimiento de cuantizacion aplicable a modelos existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Metodo de cuantizacion post-entrenamiento para transformers causales (llama, mistral, qwen2, opt, gpt2); no es un modelo con arquitectura propia |
| Parametros totales | No disponible (depende del modelo base al que se aplique) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | INT4 e INT8 asimetricos por grupos; precision mixta INT4/INT8/FP16 por modulo mediante presupuesto de bits (`budget`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint GPTQ v1 compatible con `transformers` y `safetensors`; sharding configurable (`max_shard_size_gb`, por defecto 4,0 GB) |

## Arquitectura y entrenamiento

Shapequant no entrena ni ajusta el modelo: opera sobre los pesos ya entrenados de un transformer causal. El procedimiento estima el segundo momento de la entrada de cada capa sin texto de calibracion. En el flujo residual, el momento de la capa 0 se obtiene de los embeddings de tokens con un prior Zipf sobre los identificadores BPE (`pi_t` proporcional a `1/(t+10)`) y de los embeddings posicionales cuando existen (OPT, GPT-2); despues, cada modulo escritor anade su contribucion asumiendo entradas isotropas (`W_o^T W_o` tras la atencion y `W_down^T W_down` tras el MLP). Las salidas de LayerNorm y RMSNorm se propagan de forma analitica con sus ganancias y sesgos, y el segundo momento de la segunda entrada del MLP se estima por Monte Carlo (por defecto 16384 muestras) sobre una gaussiana implicita del modelo.

Con ese sustituto `S`, normalizado en traza a `n`, se construye `H = I + lambda S` con `lambda = 1` y se redondea con retroalimentacion de error (error feedback) por grupos, lo que reproduce el comportamiento de GPTQ pero sin datos. El argumento minimax del autor: si el momento real `Sigma` difiere de `S` en `0 <= E <= rho I`, el peor caso es `S + rho I`, por lo que el termino identidad actua como radio de incertidumbre y no como amortiguacion ajustada. Opcionalmente, los pesos se codifican en una base ortonormal de entrada (`hadamard`, `rotation`, `gmd` o `dwt`) y el cargador incluido aplica la transformacion a la entrada de cada capa en tiempo de ejecucion; `gmd` requiere `method="shaped"` y `dwt` requiere PyWavelets. No se menciona RLHF, DPO ni ningun tipo de entrenamiento adicional.

## Capacidades

- Cuantizacion data-free y training-free de modelos de lenguaje causales de Hugging Face, sin texto de calibracion ni fine-tuning.
- Soporte de INT4 e INT8 asimetricos con cuantizacion por grupos (`group_size` configurable, por defecto 128; debe dividir el ancho de entrada de cada capa).
- Precision mixta por modulo (INT4/INT8/FP16) mediante un presupuesto medio de bits por peso (`budget`, con minimo `4 + 32/group_size`).
- Metodos alternativos de redondeo: `shaped` (diseno data-free `H = I + lambda S`) y `rtn` (round-to-nearest sobre la misma rejilla, como linea base).
- Transformaciones de base de entrada opcionales: Hadamard aleatorizada, rotacion Haar, GMD y wavelet (DWT).
- Estimacion de memoria pico a partir unicamente de la configuracion del modelo (`estimate_memory`).
- Evaluacion de perplejidad sobre ventanas de WikiText-2 y utilidades de CLI (`memory`, `quantize`, `eval`).
- Modelos soportados por `model_type`: `llama`, `mistral`, `qwen2` (MLP con activacion SiLU-gated, RMSNorm, GQA y sesgos opcionales en q/k/v; cubre Llama-2/3/3.1/3.3 y Qwen2.5 hasta 70-72B), `opt` (solo pre-LN) y `gpt2`.
- Compatibilidad de endpoint (`endpoints_compatible`) y pipeline `text-generation` en Hugging Face.
- No dispone de vision, audio, tool calling ni modo de razonamiento propios: esas capacidades dependen del modelo base cuantizado.

## Casos de uso

- Cuantizacion de modelos de 70B sin acceso a datos: el metodo evita descargar o seleccionar un corpus de calibracion, lo que reduce el coste de preparacion y permite cuantizar Llama-3.3-70B o Qwen2.5-72B en entornos con GPU unica usando `group_size=128` y `bits=4`.
- Despliegue en dominios con datos sensibles: en aplicaciones medicas, legales o financieras donde no se pueden usar textos reales como calibracion por motivos de privacidad, la estimacion analitica de segundos momentos elimina esa exposicion.
- Ajuste de presupuesto de memoria: con `budget` se puede asignar precision mixta (INT4/INT8/FP16) por modulo para encajar un modelo en una VRAM concreta manteniendo FP16 en las capas mas sensibles.
- Investigacion en metodos de cuantizacion: la CLI ofrece lineas base controladas (`method="rtn"`) y variantes de transformacion (`hadamard`, `rotation`, `gmd`, `dwt`) sobre la misma rejilla, lo que facilita comparativas reproducibles con `seed` fija.
- Evaluacion rapida de perplejidad: `shapequant eval out/ --windows 32 --text wiki.test.raw` permite medir el impacto de la cuantizacion sobre WikiText-2 antes de integrar el checkpoint en produccion.
- Integracion en pipelines de despliegue: la salida es un checkpoint GPTQ v1 estandar con `safetensors` y sharding de 4,0 GB, cargable con `load_quantized` o con el cargador GPTQ de `transformers`, y desplegable en servidores compatibles con GPTQ.
- Planificacion de infraestructura: `estimate_memory("ruta/config.json")` y `shapequant memory meta-llama/Llama-3.1-70B` estiman el pico de memoria antes de lanzar la cuantizacion, util para decidir entre A100, H100 o CPU.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe utilidades de evaluacion (`perplexity`, `wikitext2_windows`, `shapequant eval`) pero no incluye tablas de resultados de perplejidad ni de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base y de la rejilla (INT4 o INT8). El repositorio incluye `estimate_memory` y `shapequant memory` para calcularla a partir de la configuracion del modelo.
- GPU recomendadas: no especificadas. El procedimiento se ejecuta por capas en GPU (`device="cuda"` por defecto si esta disponible) y soporta CPU; para modelos de 70B el propio ejemplo usa CUDA.
- Cabe en GPU de consumo: no disponible; la cuantizacion a INT4 de modelos pequenos como SmolLM2-135M u OPT-125M es viable, pero no se publican requisitos minimos.
- Opciones de despliegue: `transformers` (>=4.40) con `accelerate` y `safetensors`; el checkpoint generado es GPTQ v1, por lo que es compatible con cargadores GPTQ. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Dependencias: `torch>=2.1`, `transformers>=4.40`, `accelerate`, `safetensors`, `huggingface_hub`; `datasets` y `pytest` para el extras `[eval,test]`; PyWavelets si se usa `transform="dwt"`.
- Latencia y throughput: no disponibles. Como referencia de coste de cuantizacion, el estimador de momentos del MLP usa 16384 muestras Monte Carlo por defecto (`n_samples`).

## Comparativa con modelos similares

| Herramienta | Tipo | Datos de calibracion | Precisones | Salida | Licencia |
|---|---|---|---|---|---|
| Shapequant | PTQ data-free | No requiere | INT4/INT8, mixta INT4/INT8/FP16 | GPTQ v1 | MIT |
| GPTQ | PTQ con calibracion | Requiere texto de calibracion | 2/3/4/8 bits, por grupos | GPTQ | No disponible en la informacion |
| RTN (round-to-nearest) | Cuantizacion trivial | No requiere | INT4/INT8 | Rejilla uniforme | No aplica |

La comparativa se limita a lo indicado en la model card: Shapequant se posiciona frente a GPTQ (misma salida, pero sin datos) y frente a RTN (misma rejilla, pero con redondeo guiado por `H`). No se dispone de datos de rendimiento para comparar perplejidad ni velocidad entre ellas.

## Limitaciones y advertencias

- El segundo momento de entrada es un sustituto analitico (`S`), no el momento real del modelo; la precision de la estimacion depende de las hipotesis del metodo (prior Zipf sobre tokens, isotropia de entradas a los modulos escritores, gaussiana implicita para el MLP) y de `n_samples` en la parte Monte Carlo.
- El parametro `group_size` debe dividir el ancho de entrada de todas las capas; valores inadecuados pueden impedir la cuantizacion de algunos modelos.
- La cobertura de arquitecturas es limitada: `llama`, `mistral`, `qwen2`, `opt` (solo pre-LN) y `gpt2`. Modelos con otras arquitecturas no estan soportados.
- La opcion `transform` altera la base de entrada y requiere usar el cargador incluido (`load_quantized`) para aplicar la transformacion en tiempo de ejecucion; un checkpoint transformado no es directamente compatible con un cargador GPTQ estandar.
- `gmd` exige `method="shaped"` y `dwt` exige PyWavelets instalado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion: el modelo cuantizado hereda las caracteristicas y sesgos del modelo base, que no se documentan aqui.
- Licencia MIT para la herramienta; la licencia del modelo base cuantizado es independiente y debe verificarse por separado antes de uso comercial.
- El repositorio registra 0 descargas y 10 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion a gran escala en produccion.
- No se han publicado benchmarks que cuantifiquen la perdida de calidad frente a GPTQ o RTN.

## Enlaces

- Hugging Face: https://huggingface.co/Angshul/Shapequant
- Documentacion con figuras: https://angshulmajumdar.github.io/Shapequant
- Codigo fuente: https://github.com/AngshulMajumdar/Shapequant
