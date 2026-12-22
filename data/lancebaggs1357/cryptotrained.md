# Lancebaggs1357/CryptoTrained

## Resumen
CryptoTrained es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario Lancebaggs1357 y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en el análisis de datos de mercado de criptomonedas siguiendo la metodología de Wyckoff, y se entrenó con un conjunto de 4.969 operaciones exitosas del propio autor, todas con una relación riesgo-beneficio mínima de 1:2. Acepta datos de mercado en formato JSON y devuelve su análisis o punto de vista sobre la operación.

El modelo se distribuye en tres formatos: un archivo GGUF cuantizado en Q4_K_M (1,93 GB), los pesos completos en bf16 con safetensors (5,8 GB, con el adaptador LoRA fusionado en el modelo base) y el adaptador LoRA aislado (r=16, alpha=32, 120 MB). Su relevancia radica en que ejemplifica el ajuste fino de un modelo pequeño (3B parámetros) para una tarea vertical muy concreta (trading de criptomonedas) con despliegue local sencillo mediante llama.cpp.

Es importante señalar que el modelo se ha entrenado exclusivamente con operaciones ganadoras, lo que introduce un sesgo conocido hacia la identificación de configuraciones (setups) y no debe emplearse como asesoramiento financiero. El repositorio no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible (el modelo base Qwen2.5-3B-Instruct tiene 3B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (GGUF); bf16 sin cuantizar (safetensors); adaptador LoRA (r=16, alpha=32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura transformer de Qwen2.5-3B-Instruct, un modelo de 3.000 millones de parámetros con atención por ventanas y decodificación autoregresiva estándar. Sobre esta base se aplicó un ajuste fino supervisado (SFT) mediante LoRA con rango 16 y alpha 32, entrenado con 4.969 operaciones ganadoras del autor, todas siguiendo la metodología de Wyckoff y con una relación riesgo-beneficio mínima de 1:2. El adaptador resultante se fusionó en el modelo base para generar los pesos bf16 completos.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el enfoque vertical: el modelo recibe datos de mercado en JSON (símbolo, marco temporal, velas) y produce un análisis estructurado orientado a la metodología de Wyckoff. El conjunto de entrenamiento contiene únicamente operaciones exitosas, lo que constituye un sesgo de selección relevante.

## Capacidades
- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-3B-Instruct.
- Análisis de datos de mercado de criptomonedas en formato JSON (símbolo, marco temporal, velas).
- Aplicación de la metodología de Wyckoff para identificar configuraciones de trading.
- Evaluación de operaciones con criterios de relación riesgo-beneficio (mínimo 1:2 en entrenamiento).
- Razonamiento multi-paso y conversación multi-turno (capacidades heredadas del modelo base).
- Soporte de tool calling / function calling (heredado del modelo base Qwen2.5-3B-Instruct).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Análisis técnico automatizado de criptomonedas: el modelo recibe un JSON con velas de un par (por ejemplo BTCUSDT en 4h) y devuelve una interpretación basada en Wyckoff, útil para generar alertas o resúmenes diarios en un panel de seguimiento.
- Backtesting asistido por LLM: integrado en un pipeline que alimenta históricos de mercado en JSON, el modelo puede etiquetar configuraciones candidatas para su posterior validación cuantitativa.
- Educación y formación en metodología de Wyckoff: sirve como herramienta de estudio para explicar por qué una configuración concreta cumple o no los criterios de riesgo-beneficio 1:2.
- Prototipado de agentes de trading locales: al ejecutarse con llama.cpp en hardware modesto, permite experimentar con agentes que consultan datos de mercado y generan hipótesis sin depender de APIs externas.
- Generación de informes de mercado: el modelo puede transformar series de velas en resúmenes textuales estructurados para boletines o dashboards internos.
- Investigación sobre sesgos en modelos financieros: al estar entrenado solo con operaciones ganadoras, es un caso de estudio útil para analizar cómo el sesgo de selección afecta a las recomendaciones de un LLM.
- Filtrado de señales en tiempo real: integrado en un bot que pasa cada nueva vela a través del modelo para descartar configuraciones que no encajen con los patrones aprendidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantización Q4_K_M (1,93 GB de pesos más overhead de contexto); alrededor de 6-8 GB con los pesos bf16 completos (5,8 GB).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4090); para bf16 se recomienda RTX 3090/4090 o GPUs de datacenter como A100/H100 si se requiere mayor throughput.
- Cabe en GPU consumer: sí, con la cuantización Q4_K_M en GPUs de 6 GB o superiores; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; los pesos safetensors bf16 pueden servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CryptoTrained | 3B (base Qwen2.5-3B-Instruct) | No disponible | Trading cripto / Wyckoff | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | 3B | No disponible en la informacion | Uso general, instruct | Apache 2.0 | Hugging Face (oficial) |
| Llama 3.2 3B Instruct | 3B | No disponible en la informacion | Uso general, instruct | Llama 3.2 Community License | Hugging Face (oficial) |
| Phi-3.5-mini-instruct | 3,8B | No disponible en la informacion | Uso general, instruct | MIT | Hugging Face (oficial) |

CryptoTrained se diferencia de los modelos generalistas por su especialización vertical en trading de criptomonedas con metodología Wyckoff, a costa de un dataset de entrenamiento muy reducido (4.969 operaciones) y sesgado hacia operaciones ganadoras. Frente a Qwen2.5-3B-Instruct, mantiene la misma arquitectura y licencia, pero sustituye el comportamiento generalista por uno orientado a análisis de mercado.

## Limitaciones y advertencias
- Sesgo de selección severo: el entrenamiento solo incluye operaciones ganadoras, por lo que el modelo tiende a encontrar configuraciones incluso cuando no existen, tal como advierte el propio autor.
- Riesgo de alucinación elevado en un dominio financiero donde las consecuencias de una recomendación errónea son económicas.
- No es asesoramiento financiero: el autor lo declara explícitamente como material de investigación y educación.
- Idioma limitado al inglés; no se garantiza un rendimiento correcto en castellano.
- Dataset de entrenamiento muy pequeño (4.969 ejemplos), lo que limita la generalización a condiciones de mercado no vistas.
- Longitud de contexto no documentada en la información proporcionada; debe verificarse en la configuración del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de validación independiente desaconseja su uso en producción sin evaluación previa.
- Repositorio sin descargas ni likes, sin evidencia de validación por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Lancebaggs1357/CryptoTrained
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp
