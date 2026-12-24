# CognitusLab/SYNAXIM

## Resumen

SYNAXIM (Symbiotic Native Axim Architecture) es una arquitectura de modelos de lenguaje desarrollada por Cognitus Lab que propone un paradigma alternativo al Transformer clasico: en lugar de un KV-cache que crece de forma cuadratica con la longitud de la secuencia, mantiene un estado recurrente persistente de tamano fijo O(1). El repositorio en Hugging Face no contiene pesos entrenados de un modelo concreto, sino la especificacion canonica de la arquitectura y la implementacion `auto_map` (`configuration_synaxim.py`, `modeling_synaxim.py`, `config.json`) junto con el motor de inferencia `grrn_inference`, de modo que `AutoConfig`, `AutoModel` y `AutoModelForCausalLM` resuelvan `model_type: "synaxim"` en modelos construidos sobre ella, como `CognitusLab/Adam`.

La arquitectura combina capas lineales-recurrentes (`synaxim_linear`) con capas `dual_fluid_attn` (DualFluidM) y una memoria de superposicion `R-C-R Superposition (PLS)` que, segun el autor, escala hasta 2,5 millones de tokens con memoria constante. El motor se presenta como independiente de PyTorch y de Transformers, con formato de pesos propio `.symb` en INT4, FP16 y FP32, y con un ejecutor que usa NumPy, Numba LLVM y despacho BLAS. El repo ocupa 0,7 GB y se publica bajo licencia Apache 2.0.

Es relevante ahora porque plantea un mecanismo concreto para eliminar el cuello de botella de memoria del KV-cache en contextos largos y porque su `auto_map` permite reutilizar la arquitectura desde otros repositorios de modelos. No obstante, no hay informacion publicada sobre parametros, datos de entrenamiento ni evaluaciones de rendimiento del modelo en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Synaxim: capas `synaxim_linear` (conv1d depthwise causal k=4, estado recurrente gated delta L2-normalizado, RMSNorm con compuerta SiLU) y `dual_fluid_attn` (HeadDualFluidM con rango acotado 256) |
| Parametros totales | No disponible (el repositorio contiene la especificacion de arquitectura, no pesos entrenados) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 2,5M tokens segun el autor, mediante R-C-R Superposition (PLS) con memoria O(1) |
| Tipos de cuantizacion | INT4 (INT4-g128), FP16 y FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.symb` v3 (formato propietario del autor) y `.safetensors` de PyTorch |

## Arquitectura y entrenamiento

SYNAXIM se describe como una "Continuous Associative State Machine" que sustituye el mecanismo de atencion clasico por una memoria persistente de bajo rango `M = U@V^T` con r = 256 y estado de tamano fijo independiente de la longitud de la secuencia. Las capas lineales-recurrentes usan una convolucion depthwise causal de kernel k=4 seguida de un estado recurrente gated delta normalizado en L2 y una RMSNorm con compuerta SiLU. Las capas `dual_fluid_attn` implementan un HeadDualFluidM calibrado con MATT-AIM, con terminos `aim_temp_h` y `aim_log_decay_h` y rango acotado por cabeza. La memoria de contexto largo se gestiona con R-C-R Superposition (PLS).

El motor de inferencia (`AXIM-OS` y `grrn_inference`) se presenta sin dependencias de PyTorch ni de Transformers: usa NumPy, Numba LLVM con despacho BLAS, y un "Dual Engine" para CUDA, MPS y multi-GPU. La version 0.2.0 anade una matriz M de bajo rango, kernels booleanos fusionados en INT4, SmoothQuant con cache y eliminacion de sincronizaciones de GPU. No se proporcionan datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO. Tampoco hay informacion sobre el proceso de entrenamiento en el motor `AXIM-Turbo`.

## Capacidades

- Generacion de texto autorregresiva mediante `SynaximForCausalLM`.
- Memoria de contexto largo con coste de memoria constante O(1), orientada a secuencias de hasta 2,5M tokens.
- Soporte declarado de modelos multimodales de extremo a extremo (mencionado en la model card, sin detalles tecnicos disponibles).
- Inferencia en CPU, CUDA, MPS y configuraciones multi-GPU mediante el Dual Engine.
- Carga compatible con `AutoConfig`, `AutoModel` y `AutoModelForCausalLM` de Hugging Face a traves de `auto_map`.
- Soporte de cuantizacion INT4 con proyecciones booleanas fusionadas.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Analisis de documentos muy largos: la memoria O(1) permite procesar repositorios de codigo, expedientes o libros completos sin el crecimiento cuadratico del KV-cache, siempre que se disponga de pesos del modelo.
- Procesamiento de series temporales o registros extensos: el estado recurrente de tamano fijo encaja con flujos continuos donde no es posible almacenar todo el historial en cache.
- Despliegue en entornos con memoria limitada: segun el autor, un modelo de 7B en INT4 ocupa en torno a 1,3 GB de RAM y la instalacion del runtime menos de 5 MB, lo que abre la puerta a dispositivos de borde.
- Definicion de arquitectura para nuevos modelos: el `auto_map` permite que repositorios como `CognitusLab/Adam` resuelvan la arquitectura sin duplicar el codigo en cada modelo.
- Investigacion sobre mecanismos alternativos de memoria: el codigo de `configuration_synaxim.py` y `modeling_synaxim.py` es el punto de entrada para reproducir y comparar con transformers clasicos y con SSM como Mamba.
- Ejecucion en CPU sin PyTorch: el motor `grrn_inference` con Numba LLVM y BLAS permite probar la arquitectura en entornos donde no se puede instalar el stack CUDA.
- Prototipado multimodal: la model card menciona soporte multimodal de extremo a extremo, aunque no se aportan detalles ni ejemplos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente cifra reducciones internas de memoria y velocidad (matriz M de 268 MB frente a 2,1 GB anteriores, atencion 12x mas rapida y 8x de ahorro de ancho de banda en kernels INT4), sin comparaciones con modelos evaluados en MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificable. El autor afirma que un modelo de 7B en INT4 ocupa aproximadamente 1,3 GB de RAM, aunque esa cifra corresponde a un modelo hipotetico construido sobre la arquitectura, no a pesos publicados en este repositorio.
- GPU recomendadas: no disponible. El motor Dual Engine declara soporte de CUDA, MPS y multi-GPU.
- Compatibilidad con GPU de consumo: no confirmada; no hay pesos ni pruebas publicadas.
- Opciones de despliegue: `grrn_inference` desde GitHub, `axim-os` (inferencia) y `axim-turbo` (entrenamiento). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se citan mejoras relativas de 12x en atencion y 8x en ancho de banda para los kernels INT4.

## Comparativa con modelos similares

| Modelo | Enfoque de memoria | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SYNAXIM (Cognitus Lab) | Estado recurrente O(1) con M de bajo rango | Hasta 2,5M declarados | Apache 2.0 | Arquitectura y motor, sin pesos |
| Transformer clasico (p. ej. Llama) | KV-cache O(T) | 8K-128K tipico | Variable | Pesos y ecosistema amplios |
| Mamba / SSM | Recurrencia selectiva O(1) | Contexto largo | Apache 2.0 en variantes | Pesos y kernels publicados |
| RWKV | Recurrencia lineal | Contexto largo | Apache 2.0 | Pesos y runtime publicados |

La comparativa es estructural, ya que no existe informacion para comparar rendimiento, parametros ni evaluaciones. La diferencia principal de SYNAXIM es su motor independiente de PyTorch y su formato `.symb`, que reduce dependencias pero limita la interoperabilidad con el ecosistema (vLLM, llama.cpp, Ollama).

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados de un modelo: es una especificacion de arquitectura y un runtime. No puede evaluarse su calidad generativa con los datos disponibles.
- No se han publicado datos sobre corpus de entrenamiento, tokens vistos ni alineamiento (RLHF, DPO); no hay forma de comprobar el rango de idiomas soportados.
- La carga requiere `trust_remote_code=True`, lo que ejecuta codigo del autor en el entorno del usuario; conviene auditar `configuration_synaxim.py` y `modeling_synaxim.py` antes de usarlo en produccion.
- El formato `.symb` y el motor `AXIM-OS` son propietarios y no interoperan con vLLM, llama.cpp, Ollama ni las herramientas estandar de cuantizacion (bitsandbytes, GPTQ, AWQ), lo que limita el despliegue y la migracion.
- Las cifras de contexto (2,5M tokens), memoria (1,3 GB para 7B INT4) y velocidad (12x) son afirmaciones del autor sin benchmark publicado que las respalde.
- Riesgo de alucinacion y sesgos no evaluables sin pesos ni evaluaciones; la ausencia de informacion sobre el corpus impide caracterizarlos.
- La licencia Apache 2.0 permite uso comercial, pero el codigo de runtime y el formato de pesos tienen un mantenimiento y soporte dependientes de un unico autor.
- El proyecto tiene 0 descargas y 1 like en Hugging Face, por lo que no existe validacion comunitaria de la arquitectura.

## Enlaces

- [Hugging Face: CognitusLab/SYNAXIM](https://huggingface.co/CognitusLab/SYNAXIM)
- [Repositorio GitHub: Cognitus-Lab/SYNAXIM](https://github.com/Cognitus-Lab/SYNAXIM)
- [Modelo relacionado: CognitusLab/Adam](https://huggingface.co/CognitusLab/Adam)
