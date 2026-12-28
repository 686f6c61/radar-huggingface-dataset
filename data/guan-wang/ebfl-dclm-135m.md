# guan-wang/EBFL-DCLM-135M

## Resumen

EBFL-DCLM-135M es un modelo de lenguaje de 135 millones de parámetros desarrollado por el usuario guan-wang, presentado junto al articulo *Evidence for Scalable Energy-based Foundation Learning* (EBFL). Se trata de una implementacion experimental que sustituye el paradigma habitual de modelado autorregresivo o de denoising puro por un enfoque basado en energia: un backbone Transformer de 12 bloques se combina con una cabeza de energia y una cabeza generativa, y se expone en Hugging Face con la etiqueta de pipeline `fill-mask`.

El modelo se ha preentrenado sobre DCLM-Baseline con 10.000 millones de tokens, una cantidad moderada para su tamano, lo que lo situa como una prueba de concepto orientada a validar la viabilidad de EBFL a escala pequena. Su relevancia actual radica en que propone una arquitectura alternativa a los transformers convencionales para modelado de lenguaje, con implicaciones potenciales en eficiencia y en la forma de definir la funcion de perdida.

Por su tamano y su caracter experimental, no esta pensado como un modelo de produccion, sino como una referencia reproducible para investigadores que quieran evaluar o extender el paradigma EBFL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer backbone + energy head + generative head (`d12`), arquitectura personalizada |
| Parametros totales | 135.341.569 (135M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (con codigo remoto en `modeling_ebfm.py` y `configuration_ebfm.py`) |

Datos adicionales de configuracion: 12 bloques Transformer, dimension de embedding de 768, 6 cabezas de atencion y vocabulario de 32.768 tokens.

## Arquitectura y entrenamiento

El modelo combina un backbone Transformer estandar de 12 bloques con dos cabezas adicionales: una cabeza de energia (energy head) y una cabeza generativa (generative head). Esta combinacion es el nucleo del paradigma EBFL (Energy-based Foundation Learning), en el que el modelo aprende una funcion de energia sobre secuencias en lugar de (o junto a) la distribucion autoregresiva clasica. La implementacion no es nativa de `transformers`, sino que se distribuye como codigo remoto que requiere `trust_remote_code=True` al cargar el modelo y el tokenizador.

El preentrenamiento se ha realizado sobre el conjunto DCLM-Baseline con 10.000 millones de tokens. No se han publicado detalles sobre la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones concretas como decodificacion especulativa o atencion lineal. La model card unicamente indica la etapa de entrenamiento ("pre-training") y los hiperparametros arquitectonicos basicos.

## Capacidades

- Modelado de lenguaje enmascarado (pipeline `fill-mask`), consistente con la tarea principal declarada en la model card.
- Generacion de texto a traves de la cabeza generativa integrada en la arquitectura.
- Inferencia con `AutoModelForMaskedLM` y `AutoTokenizer` de `transformers` con codigo remoto habilitado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (idiomas no declarados).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion academica en modelado basado en energia: el modelo sirve como referencia reproducible para comparar el paradigma EBFL frente a transformers clasicos en tareas de modelado de lenguaje enmascarado.
- Evaluacion de BPB (bits per byte): el repositorio incluye `token_bytes.pt` especificamente para evaluacion de BPB, lo que permite medir la eficiencia de compresion del modelo en corpus de texto.
- Reproduccion de experimentos del articulo EBFL: el codigo publico en `datamllab/openebfm` y el modelo permiten replicar los resultados del paper en escala 135M.
- Punto de partida para fine-tuning en tareas especificas de investigacion: al ser un modelo pequeno con licencia MIT y pesos limpios en safetensors, puede adaptarse a tareas de clasificacion o relleno de huecos en dominios concretos.
- Pruebas de integracion de arquitecturas personalizadas en pipelines de `transformers`: el codigo remoto (`modeling_ebfm.py`, `configuration_ebfm.py`) sirve como ejemplo de como exponer arquitecturas no nativas en el Hub.
- Experimentacion docente sobre funciones de energia en modelos de lenguaje: su tamano (135M) permite ejecutar inferencia y fine-tuning en recursos limitados, lo que lo hace viable para entornos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas mas alla de los parametros y los hiperparametros arquitectonicos; unicamente menciona los activos para evaluacion de BPB, sin valores asociados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 0,5 GB de pesos, mas overhead de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y tambien en CPUs mediante `torch`.
- Cabe en GPU consumer: si, en practicamente cualquier GPU reciente con >= 2 GB de VRAM.
- Opciones de despliegue: al requerir codigo remoto de `transformers`, el despliegue esta restringido a `transformers` con `trust_remote_code=True`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no se han encontrado en la informacion proporcionada modelos comparables del mismo paradigma (energia) a escala similar que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` para cargar el modelo y el tokenizador, ejecutando codigo Python del autor: conviene auditar `modeling_ebfm.py` y `configuration_ebfm.py` antes de usarlo en produccion.
- Modelo experimental de 135M parametros entrenado con 10.000 millones de tokens: la calidad esperable en tareas generativas es limitada.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingue.
- Contexto limitado a 2048 tokens, insuficiente para tareas de contexto largo.
- No hay versiones cuantizadas publicadas ni soporte documentado en runtimes de inferencia eficientes, lo que limita el despliegue en produccion.
- Aunque la licencia es MIT, al incluir dependencia de codigo remoto se aconseja revisar el codigo antes de integrarlo en pipelines comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFL-DCLM-135M
- Repositorio de codigo: https://github.com/datamllab/openebfm
- Coleccion de modelos EBFL: https://huggingface.co/collections/guan-wang/ebfl-models
- Coleccion de datos EBFL: https://huggingface.co/collections/guan-wang/ebfl-data
