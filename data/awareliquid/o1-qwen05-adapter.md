# AwareLiquid/O1-Qwen05-Adapter

## Resumen

O1-Qwen05-Adapter es un adaptador residual basado en MT-LNN (Multi-Timescale Liquid Neural Network) desarrollado por AwareLiquid, acoplado sobre el modelo base congelado Qwen/Qwen2.5-0.5B-Instruct (~494M parametros). El adaptador inserta recurrencia liquida multi-escala con decaimiento selectivo en seis capas del decoder, anadiendo 12.421.926 parametros entrenables (aproximadamente el 2,5% del modelo base) sin modificar los pesos originales de Qwen.

El adaptador se inicializa con una escala de 0,001 para comportarse como una identidad residual en el paso 0, preservando integramente la capacidad del modelo base mientras las dinamicas MT-LNN se activan gradualmente durante el entrenamiento. Es un checkpoint de investigacion: 500 pasos de entrenamiento sobre WikiText-2 (~4,1M tokens) en una RTX 5060 Laptop de 8 GB, con una perdida final de 2,6644 en la ventana 470-500.

Su relevancia es experimental: explora la integracion de dinamicas de recurrencia liquida con decaimiento selectivo en transformers congelados y sirve como referencia para investigacion sobre arquitecturas hibridas MT-LNN, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador residual MT-LNN (Multi-Timescale Liquid Neural Network) |
| Parametros totales | ~494M (base congelado) + 12.421.926 (adaptador entrenable) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (capacidad bilingue heredada de Qwen2.5-0.5B-Instruct) |
| Licencia | MIT (pesos del adaptador); base: Apache-2.0 |
| Formato de pesos | checkpoints PyTorch `.pt` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El adaptador es un `MTResidualAdapter` de tipo pre-norm residual, insertado en las capas 3, 7, 11, 15, 19 y 23 (cada cuarta de las 24 capas del decoder de Qwen2.5-0.5B-Instruct). Configuracion: 13 protofilamentos, 5 escalas temporales, dimension oculta de mapeo 64, init_scale 0,001, dropout 0,0 y scan paralelo habilitado para recurrencia causal real. Cada checkpoint embebe sus `args` de entrenamiento, desde los que se reconstruyen los seis puntos de montaje al cargar.

Entrenamiento: dataset `Salesforce/wikitext` (`wikitext-2-raw-v1`, split train), secuencia de 512 tokens, batch efectivo 16 (4 x grad_accum 4), 500 pasos totales (~4,1M tokens), AdamW con lr 2e-4, weight decay 0,01, grad clip 1,0, precision bfloat16, sobre RTX 5060 Laptop (8 GB) en ~10 minutos. La perdida final en la ventana 470-500 fue 2,6644. No es un adaptador PEFT estandar: requiere el codigo MT-LNN del repositorio M1 para cargarse, y `peft` estandar no puede leerlo.

## Capacidades

- Generacion de texto heredada del modelo base Qwen2.5-0.5B-Instruct (razonamiento basico, codigo y matematicas a escala 0,5B).
- Capacidad bilingue (chino/ingles) heredada de Qwen; el autor indica que el adaptador no la degrada.
- Recurrencia liquida multi-escala con decaimiento selectivo en seis capas del decoder.
- Soporte de tool calling / function calling: no disponible explicitamente; solo lo que herede del base.
- Soporte de agentes y razonamiento multi-paso: limitado por el tamano del base; no validado.
- Modo thinking: no disponible.
- Vision y audio: no soportados (solo texto).

## Casos de uso

- Investigacion sobre arquitecturas hibridas: como checkpoint de referencia para estudiar como las dinamicas MT-LNN con decaimiento selectivo se integran en un transformer congelado, comparando la perdida frente al base sin adaptador.
- Experimentos de adaptacion ligera: base para reproducir el pipeline de entrenamiento del adaptador (500 pasos, ~10 min en 8 GB) y extenderlo a mas pasos o datasets mayores.
- Prototipado academico de recurrencia causal: validar el scan paralelo y el comportamiento de las cinco escalas temporales en tareas de modelado de lenguaje a pequena escala.
- Evaluacion de preservacion de capacidades: comprobar que la inicializacion init_scale=0,001 mantiene la salida del base en el paso 0 y medir la deriva con el entrenamiento.
- Demostracion en CPU: mediante el Space publico AwarenessO1, para inspeccionar el comportamiento del adaptador sin GPU.
- Estudio de latencia y throughput: medir el coste del +13% de latencia en inferencia frente al base y el 3-6x de ralentizacion en entrenamiento del scan paralelo.
- Linea base para comparativas MT-LNN: referencia para modelos mayores de la misma serie (M1-128M, M2-2B) en estudios de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unico dato de rendimiento reportado: perdida final en la ventana 470-500 de 2,6644 sobre WikiText-2 (el base Qwen2.5-0.5B-Instruct alcanza ~2,3 tras preentrenamiento completo). El autor lo describe como un modelo ligeramente adaptado, no convergido. Latencia de inferencia: +13% frente al base. Throughput de entrenamiento: 3-6x mas lento que la ruta transformer equivalente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en bfloat16 para el base de 0,5B, mas el adaptador de ~12,4M parametros (~25 MB en bfloat16); el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer con >=2 GB de VRAM es suficiente; el entrenamiento se realizo en una RTX 5060 Laptop de 8 GB.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU mediante el Space publico.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma estandar, porque no es un modulo PEFT y requiere el codigo MT-LNN del repositorio M1 (`recipes.load_mt_adapter_dir`). El Space AwarenessO1 ofrece demo en CPU.
- Latencia y throughput: +13% de latencia en inferencia frente al base; entrenamiento 3-6x mas lento que la ruta transformer equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| O1-Qwen05-Adapter | ~494M base + 12,4M adaptador | no disponible (entrenado a 512) | MIT (adaptador) / Apache-2.0 (base) | `.pt` | Checkpoint de investigacion, 500 pasos |
| Qwen/Qwen2.5-0.5B-Instruct | ~494M | 32.768 tokens (segun model card del base) | Apache-2.0 | safetensors | Modelo base congelado, sin adaptador |
| AwareLiquid/M1-128M | 128M | no disponible | no disponible | no disponible | Mismo autor, otra escala de la serie M1 |
| AwareLiquid/M2-2B | 1,93B | no disponible | no disponible | no disponible | Checkpoint byte-level de investigacion del mismo autor |

## Limitaciones y advertencias

- Entrenamiento deliberadamente corto: 500 pasos (~4,1M tokens) es insuficiente para mostrar la capacidad completa de las dinamicas MT-LNN en lenguaje natural; son checkpoints de investigacion, no modelos convergidos.
- Perdida de 2,6644 frente a ~2,3 del base tras preentrenamiento completo: el adaptador no mejora la perplejidad del base en el estado actual.
- La validacion AVP (consciousness validation) falla a esta escala; el autor indica que requiere 125M+ parametros y entrenamiento a escala WikiText-103 para ser significativa.
- No se hace ninguna afirmacion sobre contexto largo ni mejora de PPL para este adaptador.
- Carga no estandar: no es un modulo PEFT; requiere el codigo MT-LNN del repositorio M1. `peft` estandar no puede leerlo.
- Riesgo de alucinacion: heredado del base de 0,5B, con capacidad limitada de razonamiento y hechos.
- Sesgos: no documentados en la informacion disponible; heredados del modelo base Qwen2.5-0.5B-Instruct.
- Licencia del adaptador MIT, pero el uso comercial debe respetar tambien la licencia Apache-2.0 del base Qwen.
- Idiomas: no disponibles como dato explicito en la ficha; el autor solo menciona capacidad bilingue heredada del base.
- Formato de pesos `.pt` no estandar: no hay versiones GGUF ni safetensors publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/AwareLiquid/O1-Qwen05-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de codigo M1: https://github.com/AwareLiquid/M1
- Repositorio M2 (contexto de arquitectura): https://github.com/AwareLiquid/M2
- Discussions: https://github.com/AwareLiquid/O1/discussions
- Issues: https://github.com/AwareLiquid/O1/issues
- Demo en CPU (Space): https://huggingface.co/spaces/EverestAn/AwarenessO1
- Modelo relacionado M1-128M: https://huggingface.co/AwareLiquid/M1-128M
- Modelo relacionado M2-2B: https://huggingface.co/AwareLiquid/M2-2B
- Modelo relacionado O1-Sound: https://huggingface.co/AwareLiquid/O1-Sound
- Sitio del autor: https://awareliquid.ai
- Paper MT-LNN (PDF): https://huggingface.co/EverestAn/MT-LNN/resolve/main/mt_lnn_arxiv.pdf
- Paper MT-LNN (version en chino): https://huggingface.co/EverestAn/MT-LNN/resolve/main/mt_lnn_arxiv_zh.pdf
