# Angshul/Shapequant

## Resumen

Shapequant es una herramienta de cuantizacion de modelos de lenguaje causal de Hugging Face que combina un metodo de diseno sin datos (data-free) con un procedimiento de redondeo con retroalimentacion de error. La desarrolla Angshul Majumdar (usuario Angshul en Hugging Face) y se distribuye como repositorio de codigo y como checkpoints cuantizados en formato GPTQ v1 (INT4/INT8, asimetrico, por grupos y con precision mixta opcional por modulo). El problema que resuelve es la necesidad de cuantizar modelos grandes sin disponer de texto de calibracion ni de recursos para fine-tuning: en lugar de estimar los momentos de segundo orden de las activaciones con un corpus, Shapequant los deriva de los propios pesos y de la arquitectura del modelo.

La innovacion central es el uso de una matriz de diseno H = I + lambda*S, donde S es un sustituto de la matriz de covarianza de entrada derivado del modelo, y el redondeo se realiza con retroalimentacion de error sobre esa metrica. Opcionalmente, los pesos se codifican en una base ortonormal Psi (Hadamard aleatorizada, rotacion Haar, GMD o wavelet) y el loader incluido aplica Psi a la entrada de cada capa en tiempo de ejecucion. El proyecto soporta arquitecturas Llama (2/3/3.1/3.3), Qwen2/Qwen2.5, Mistral, OPT (solo pre-LN) y GPT-2, y se publica bajo licencia MIT, lo que lo hace relevante para flujos de despliegue en produccion donde no se puede distribuir o utilizar un dataset de calibracion por motivos de privacidad o coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers causales (Llama, Mistral, Qwen2/Qwen2.5, OPT pre-LN, GPT-2); la herramienta cuantiza modelos preentrenados |
| Parametros totales | No disponible (depende del modelo base; ejemplos en la documentacion: SmolLM2-135M, OPT-125M, Llama-3.1-70B, Llama-3.3-70B-Instruct) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | INT4 e INT8 asimetricos, group-wise (group_size configurable, por defecto 128), precision mixta INT4/INT8/FP16 por modulo mediante presupuesto de bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints GPTQ v1 (safetensors) con loader propio incluido en el paquete `shapequant` |

## Arquitectura y entrenamiento

Shapequant no es un modelo entrenado desde cero, sino un metodo de cuantizacion training-free y data-free para modelos de lenguaje causales ya entrenados. El objetivo es minimizar E[||xR||^2] = tr(R^T * Sigma * R), donde R = W - W_hat es el error de cuantizacion y Sigma = E[x x^T] el momento de segundo orden de la entrada. En lugar de estimar Sigma con texto de calibracion, se construye un sustituto S derivado del propio modelo: para la corriente residual se parte de un prior Zipf sobre los ids BPE (pi_t proporcional a 1/(t+10)), se anaden las contribuciones de cada escritor (W_o^T W_o tras la atencion y W_down^T W_down tras el MLP) y se aplican las transformaciones correspondientes de LayerNorm o RMSNorm para obtener los momentos de las entradas de q/k/v y gate/up. Para la segunda entrada del MLP (down_proj/fc2) se realiza una integracion Monte Carlo (por defecto 16384 muestras) sobre la gaussiana implicita por el modelo, con la no linealidad correspondiente (SiLU gateada en la familia Llama, ReLU en OPT).

La matriz de diseno es H = I + lambda*S con lambda = 1, interpretada como un diseno minimax: si Sigma = S + E con 0 <= E <= rho*I, el peor caso es S + rho*I y el termino identidad actua como radio de incertidumbre, no como amortiguacion ajustada. El redondeo se efectua con retroalimentacion de error (error feedback) sobre H y, opcionalmente, en una base ortonormal Psi (Hadamard aleatorizada, rotacion Haar, GMD o wavelet DWT), con la transformacion aplicada a la entrada de cada capa en tiempo de ejecucion por el loader. El resultado es un checkpoint GPTQ v1 estandar (compatible con `endpoints_compatible`), con soporte de grupos dinamicos que ajustan la rejilla al inicio de cada grupo, como en GPTQ. No se emplean RLHF, DPO ni fine-tuning posterior; el metodo es puramente post-entrenamiento.

## Capacidades

- Generacion de texto autoregresiva sobre modelos causales ya entrenados (Llama, Mistral, Qwen2, OPT, GPT-2).
- Reduccion del peso en memoria a 4 u 8 bits por parametro (con precision mixta opcional INT4/INT8/FP16 por modulo), lo que reduce el espacio de almacenamiento y, segun la implementacion, la huella de VRAM.
- Cuantizacion sin datos de calibracion (no requiere corpus de texto ni acceso a datos privados).
- Cuantizacion sin entrenamiento ni fine-tuning: no necesita GPU de entrenamiento ni horas de ajuste.
- Soporte de precision mixta mediante un presupuesto de bits por peso (`budget`), con un minimo teorico de 4 + 32/g bits.
- Transformaciones de entrada opcionales (Hadamard, rotacion, GMD, DWT) para reducir el error en modelos con activaciones no isotropas.
- Estimacion de memoria pico a partir de la configuracion (`estimate_memory`) antes de cuantizar.
- Evaluacion de perplejidad sobre ventanas de WikiText-2 (`perplexity`, `wikitext2_windows`).
- Compatibilidad con `transformers`, `accelerate` y `safetensors`; los checkpoints resultantes son GPTQ v1 estandar.

## Casos de uso

- Despliegue de modelos de 70B en menos GPU: el metodo cuantiza Llama-3.1-70B o Llama-3.3-70B a INT4 por grupos de 128 sin necesitar texto de calibracion, permitiendo servir modelos grandes en infraestructura con menos memoria.
- Entornos con requisitos de privacidad o sin acceso a corpus: por ejemplo, un modelo interno entrenado con datos propietarios puede cuantizarse sin exponer texto de calibracion, porque los momentos se derivan solo de los pesos.
- Reduccion del coste de pipeline de cuantizacion: al no requerir fine-tuning ni horas de calibracion, se integra en un flujo CI/CD que cuantiza cada nueva version del modelo en minutos.
- Precision mixta por presupuesto: con `budget` se puede asignar un promedio de 5.0 bits/parametro (por ejemplo, INT8 en capas sensibles e INT4 en el resto) para modelos como SmolLM2-135M o modelos de 7B, ajustando calidad y tamano.
- Evaluacion comparativa de metodos de cuantizacion: el CLI incluye baselines RTN y variantes por transformacion (`--transform hadamard|rotation|gmd|dwt`), utiles para estudios de ablacion sobre modelos OPT-125M o similares.
- Integracion en servidores de inferencia compatibles con GPTQ v1: los checkpoints se cargan con `load_quantized` y pueden usarse en entornos de generacion de texto con `device_map="auto"`.
- Investigacion sobre cuantizacion data-free: el codigo y la documentacion con figuras permiten reproducir el diseno minimax H = I + lambda*S y los sustitutos de momentos derivados del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion menciona comandos y funciones de evaluacion (perplejidad sobre ventanas de WikiText-2, baselines RTN, transformaciones), pero no se incluyen cifras numericas de MMLU, HumanEval, GSM8K u otras tareas en la ficha proporcionada.

## Requisitos de hardware

- La cuantizacion es un proceso por lotes capa a capa; la memoria pico se estima con `estimate_memory` a partir de `config.json`.
- Para modelos pequenos (p. ej., SmolLM2-135M, OPT-125M) cabe en CPU y en cualquier GPU consumer; por defecto se usa CUDA si esta disponible.
- Para modelos de 70B (Llama-3.1-70B, Llama-3.3-70B-Instruct) es necesario un entorno con GPU de gran memoria; la ficha no especifica cifras exactas de VRAM.
- El paquete requiere torch >= 2.1, transformers >= 4.40, accelerate, safetensors y huggingface_hub; PyWavelets es opcional para la transformacion DWT.
- No se indican latencias ni throughput estimados en la informacion disponible.
- Opciones de despliegue: el loader propio `load_quantized` con `device` o `device_map="auto"`; los checkpoints resultantes son GPTQ v1 estandar, por lo que en principio son consumibles por servidores compatibles con GPTQ, aunque la ficha no detalla integraciones concretas como vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Herramienta | Enfoque | Calibracion | Soporte de arquitecturas | Salida | Licencia |
|---|---|---|---|---|---|
| Shapequant | Diseno minimax data-free (H = I + lambda*S) con error feedback y transformaciones opcionales | No requiere datos | Llama 2/3/3.1/3.3, Qwen2/Qwen2.5, Mistral, OPT, GPT-2 | GPTQ v1 (INT4/INT8) | MIT |
| GPTQ clasico | Optimizacion por capas con Hessiano estimado sobre texto de calibracion | Requiere corpus | Ampliamente soportado | GPTQ | Apache 2.0 (varia) |
| RTN (round-to-nearest) | Redondeo directo sin optimizacion | No requiere datos | Universal | Cuantizacion simple | N/A |
| AWQ | Escalado de activaciones con observaciones de calibracion | Requiere corpus | Familia Llama, Mistral y otras | AWQ | MIT (varia) |

La ficha no proporciona datos primarios de comparativas; los modelos alternativos se listan como referencia de categoria, no como cifras verificadas.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar los momentos de la arquitectura y de un prior Zipf sobre ids BPE, la calidad puede degradarse en modelos cuyo vocabulario o distribucion de tokens se aleje de esa asuncion.
- Riesgo de alucinacion: la cuantizacion a 4 bits introduce error adicional respecto al modelo original; la model card no cuantifica esta degradacion sobre tareas generativas.
- Limitaciones de idioma: no hay datos de idiomas soportados; la evaluacion que menciona la documentacion se limita a perplejidad sobre WikiText-2 (ingles).
- Restricciones de licencia: la herramienta es MIT, pero la licencia del modelo base y de los checkpoints resultantes depende del modelo de origen cuantizado.
- Compatibilidad: el soporte de arquitecturas es limitado (Llama, Mistral, Qwen2, OPT pre-LN y GPT-2); otros modelos requieren adaptacion.
- En tiempo de ejecucion, si se usa transformacion Psi, el loader debe aplicar la transformacion a la entrada de cada capa; usar los checkpoints con servidores GPTQ estandar sin ese loader puede comprometer la correccion.
- El repositorio tiene 0 descargas y 10 likes en Hugging Face; se trata de un proyecto reciente (creado en noviembre de 2026) y el soporte de infraestructura de despliegue puede ser limitado.
- No se publican benchmarks en la informacion disponible, por lo que la calidad en tareas aguas abajo no puede verificarse con los datos dados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Angshul/Shapequant
- Documentacion con figuras: https://angshulmajumdar.github.io/Shapequant
- Codigo: https://github.com/AngshulMajumdar/Shapequant
