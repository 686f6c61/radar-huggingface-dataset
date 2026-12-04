# Biontra/TUTAR-Qwen3-4B-Instruct-2507-GGUF

## Resumen

TUTAR-Qwen3-4B-Instruct-2507-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por Biontra. El autor ha fusionado los pesos BF16 del modelo base con un adaptador LoRA propio del proyecto TUTAR y ha exportado el resultado mediante llama.cpp, de modo que el archivo resultante es autocontenido y no requiere cargar el adaptador por separado.

El proyecto TUTAR adapta el modelo base para la consulta de datos de benchmarks, con enfoque prioritario en turco y uso exclusivamente textual. El modelo esta pensado para funcionar como componente de generacion de llamadas a herramientas (tool calling) dentro de un sistema mayor, el toolkit TUTAR Studio, que es el que ejecuta y verifica las consultas reales a los benchmarks. El modelo en si no aporta ni verifica hechos.

Con 4.022.468.096 parametros y un repositorio de 2,5 GB, se trata de una opcion ligera y desplegable en CPU mediante llama.cpp. Su relevancia practica esta en ofrecer un modelo pequeno, con licencia Apache 2.0, especializado en producir llamadas a funciones correctas en un dominio concreto, lo que permite integrarlo en pipelines locales sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507; no se detalla en la model card) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo denso Qwen3-4B-Instruct-2507, sobre el que Biontra ha aplicado un ajuste fino con LoRA orientado a la consulta de benchmarks con prioridad para el turco. Los pesos fusionados (LoRA + BF16 del modelo base) se cuantizaron posteriormente a Q4_K_M con llama.cpp, generando un unico archivo GGUF sin necesidad de adaptador externo.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste. La validacion reportada por el autor es limitada: el archivo se cargo directamente en llama.cpp sobre CPU y produjo la herramienta y los argumentos correctos para una consulta de benchmark de Wan 3.0. El autor indica explicitamente que no se valido en Ollama y que las metricas de evaluacion del adaptador (publicadas en la ficha del adaptador, con numeros de Colab) no miden este archivo cuantizado independiente.

## Capacidades

- Generacion de texto conversacional en turco e ingles, heredada del modelo base Qwen3-4B-Instruct-2507.
- Tool calling / function calling: capacidad central del ajuste, orientada a emitir llamadas con nombre de herramienta y argumentos correctos.
- Consulta de datos de benchmarks dentro del ecosistema TUTAR Studio (el modelo genera la llamada; el toolkit ejecuta y verifica).
- Razonamiento multi-paso basico y uso como componente de agentes, segun las capacidades del modelo base.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos declarados.
- No dispone de vision ni audio: es un modelo exclusivamente textual.
- No se documenta un modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de consulta de benchmarks en turco: el modelo interpreta la pregunta del usuario y emite la llamada de herramienta adecuada hacia el toolkit TUTAR Studio, que recupera y verifica el dato real; el modelo actua como capa de enrutamiento linguístico.
- Integracion en pipelines de agentes locales: al ser un GGUF Q4_K_M de 2,5 GB, puede ejecutarse en CPU junto a un orquestador de herramientas para tareas de function calling sin depender de GPU.
- Prototipado rapido de asistentes en turco: permite validar flujos conversacionales en un idioma con menos cobertura en modelos abiertos, usando llama.cpp como runtime.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en portatiles o servidores sin acelerador, adecuado para demos y entornos de desarrollo.
- Enrutamiento de intenciones en aplicaciones de consulta de datos: el modelo clasifica la peticion y genera los argumentos estructurados que el backend necesita para resolver la consulta.
- Base para ajustes posteriores: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para experimentar con cuantizaciones o merges adicionales en proyectos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona numeros de evaluacion del adaptador en su ficha separada, pero el autor advierte que esos numeros no corresponden al archivo cuantizado independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 4B en Q4_K_M el peso del archivo es de aproximadamente 2,5 GB, por lo que la inferencia requiere del orden de 3-4 GB de memoria considerando contexto y overhead (estimacion, no dato del autor).
- GPU recomendadas: no especificadas por el autor. El modelo fue validado en CPU con llama.cpp.
- GPU de consumo: por tamano, es compatible con tarjetas de 6-8 GB de VRAM o superior (estimacion, no verificada por el autor).
- Opciones de despliegue: llama.cpp (validado por el autor). Ollama no fue probado segun la model card. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TUTAR-Qwen3-4B-Instruct-2507-GGUF | 4,02 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste LoRA para tool calling en turco |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Apache 2.0 | safetensors | Modelo generalista sin especializacion en turco |
| Otros GGUF de 4B (genericos) | ~4 B | no disponible | variable | GGUF | Sin ajuste especifico para benchmarks en turco |

## Limitaciones y advertencias

- El modelo no aporta ni verifica hechos de benchmarks por si mismo; la exactitud depende del toolkit TUTAR Studio que ejecuta las consultas.
- La validacion publicada se limita a una unica consulta de benchmark en llama.cpp sobre CPU; no hay evaluacion sistematica del archivo cuantizado.
- No fue validado en Ollama, por lo que su comportamiento en ese runtime es incierto.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos BF16; no se han publicado comparativas de degradacion.
- Cobertura linguistica declarada solo para turco e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente si se usa fuera del flujo de tool calling previsto.
- Sesgos no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Biontra/TUTAR-Qwen3-4B-Instruct-2507-GGUF
- Ficha del adaptador: https://huggingface.co/Biontra/TUTAR-Qwen3-4B-Instruct-2507
- Toolkit TUTAR Studio: https://github.com/Biontra/tutar-studio
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
