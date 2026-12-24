# litert-community/tamengnusa-qwen3-4b-guard-litert-lm

## Resumen

TamengNusa Qwen3-4B Guard (LiteRT-LM) es un modelo de lenguaje de 4.000 millones de parámetros derivado de Qwen3-4B-Instruct-2507, ajustado mediante LoRA por ridloabelian y empaquetado por litert-community para su ejecución totalmente sin conexión en dispositivos Android, iOS y escritorio. Su propósito es actuar como barrera de seguridad (guardrail) frente a amenazas digitales en indonesio: apuestas en línea (judol), estafas y phishing mediante APK, y protección de datos personales conforme a la ley indonesia UU-PDP.

La relevancia del modelo reside en su formato de despliegue: un único archivo `.litertlm` autocontenido de 2.188,66 MB cuantizado en INT4 por bloques (grupo 32) con activaciones FP32, compatible con la librería `litert-lm` y con Google AI Edge Gallery. Esto permite clasificar mensajes y detectar riesgos localmente, sin enviar datos a servidores externos, lo que encaja con requisitos de privacidad y con escenarios de conectividad limitada.

El modelo soporta indonesio e inglés, tiene una longitud de caché de contexto de 2.048 tokens y una ventana de prefill de 128 tokens. Se distribuye bajo licencia Apache 2.0 y está orientado a desarrolladores que necesitan integrar filtros anti-fraude en aplicaciones móviles, fintech o plataformas de mensajería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3-4B-Instruct-2507 (familia Qwen3) |
| Parametros totales | 4B (aproximadamente, segun el modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (`cache_length=2048`, `prefill_lengths=[128]`) |
| Tipos de cuantizacion | INT4 por bloques con grupo de tamano 32 y activaciones FP32 (`dynamic_wi4b32_afp32`) |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo unico de 2.188,66 MB con embedder externalizado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3. Sobre esa base se aplicó un ajuste fino LoRA (repositorio `ridloabelian/tamengnusa-qwen3-4b-guard-lora`), que posteriormente se fusionó y exportó a LiteRT-LM por litert-community. La arquitectura final mantiene la estructura del modelo base, con un embedder externalizado y una receta de cuantización dinámica `dynamic_wi4b32_afp32`: pesos INT4 por bloques de 32 elementos y activaciones en FP32.

El entrenamiento se realizó sobre conjuntos de datos sintéticos de sala limpia (clean-room) y datos públicos de seguridad digital indonesia, según el repositorio `ridloabelian/tamengnusa-bench`. La model card declara que los datos están libres de información personal identificable (PII). No se especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la exportación a LiteRT-LM con cuantización INT4.

## Capacidades

- Generación de texto y clasificación de mensajes en indonesio e inglés.
- Detección de indicios de apuestas en línea (judol) en conversaciones y mensajes.
- Detección de estafas y phishing, incluido el análisis de mensajes que solicitan instalar APK.
- Identificación de datos personales (PII) en el contexto de la normativa UU-PDP indonesia.
- Actuación como guardrail de seguridad: el prompt de ejemplo pide analizar si un mensaje indica judol o estafa por APK.
- Ejecución 100% offline en dispositivo, sin llamadas a red.
- Compatible con Google AI Edge Gallery en Android e iOS y con la CLI `litert-lm`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de mensajes de apuestas en línea (judol) en aplicaciones de mensajería: el modelo analiza el texto entrante y devuelve una evaluación de riesgo, ejecutándose en el propio dispositivo gracias al archivo `.litertlm` de 2,1 GB y a la caché de contexto de 2.048 tokens.
- Detección de estafas por instalación de APK: ante un mensaje que pide instalar un archivo fuera de tiendas oficiales, el modelo evalúa indicios de phishing y estafa antes de que el usuario interactúe.
- Protección de PII en aplicaciones fintech: el modelo señala la presencia de datos personales en conversaciones o formularios, en línea con la normativa UU-PDP, sin enviar el contenido fuera del dispositivo.
- Guardrail en asistentes conversacionales móviles: integrado como pre-filtro en Android o iOS mediante `litert-lm` o Google AI Edge Gallery, bloquea o marca respuestas y mensajes de riesgo.
- Cumplimiento normativo en entornos con conectividad limitada: al no requerir red, permite desplegar controles de seguridad en zonas con infraestructura de comunicaciones deficiente o en entornos aislados.
- Moderación de contenido en plataformas comunitarias indonesias: clasificación por lotes de mensajes reportados por usuarios, con el modelo ejecutándose en CPU o GPU local.
- Análisis de mensajes sospechosos en punto de atención al cliente: el agente puede consultar al modelo localmente para clasificar una queja o un mensaje antes de escalarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta una prueba de humo en CPU con `litert-lm-api==0.21.0` que superó la verificación en 22,6 segundos, sin cifras de precisión, latencia por token ni comparativas.

## Requisitos de hardware

- Tamaño del artefacto: 2.188,66 MB en formato `.litertlm`, que determina el espacio en disco y la memoria necesaria para cargar los pesos.
- Cuantización INT4 con grupo 32 y activaciones FP32: reduce el peso de los pesos respecto a FP16, pero las activaciones se mantienen en FP32.
- Cabe en dispositivos móviles Android e iOS de gama alta y en GPU de consumo con al menos 4-6 GB de memoria disponible, según el runtime y el overhead del sistema.
- Ejecución verificada en CPU con `litert-lm-api==0.21.0` (prueba de humo de 22,6 s).
- Opciones de despliegue documentadas: `litert-lm` CLI y Google AI Edge Gallery en Android, iOS y escritorio.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, ni latencias o throughput por token.
- GPU concretas recomendadas (A100, H100, RTX 4090, etc.): no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TamengNusa Qwen3-4B Guard (LiteRT-LM) | 4B | 2.048 tokens | `.litertlm` | Apache 2.0 | Hugging Face (litert-community) |
| Qwen3-4B-Instruct-2507 (modelo base) | 4B | No disponible en la informacion | Safetensors (familia Qwen3) | Apache 2.0 (segun la familia Qwen3) | Hugging Face (Qwen) |
| TamengNusa Qwen3-4B Guard LoRA | 4B base | No disponible | LoRA sobre Qwen3-4B | No disponible | Hugging Face (ridloabelian) |

La comparativa con otros guardrails específicos para indonesio o para detección de judol no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 2.048 tokens: mensajes o conversaciones más largos deben truncarse o dividirse antes de la inferencia.
- Solo se declaran indonesio e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación y de falsos positivos/negativos como clasificador de seguridad: no se han publicado métricas de precisión, recall ni F1.
- El ajuste LoRA se realizó sobre datos sintéticos y públicos; no se detalla la cobertura de dominios ni la distribución de las clases.
- La model card declara ausencia de PII en los datos de entrenamiento, pero no se describe el proceso de verificación.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; conviene revisar las obligaciones del formato LiteRT-LM y del modelo base Qwen3.
- El tamaño del archivo (2,1 GB) puede ser elevado para dispositivos móviles de gama media o baja.
- La cuantización INT4 con activaciones FP32 puede introducir degradación numérica frente al modelo en FP16; no se documenta la paridad numérica.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, por lo que no es adecuado como agente autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/tamengnusa-qwen3-4b-guard-litert-lm
- Modelo LoRA base: https://huggingface.co/ridloabelian/tamengnusa-qwen3-4b-guard-lora
- Dataset de referencia: `ridloabelian/tamengnusa-bench` (referenciado en la model card; no se proporciona URL directa)
- Contacto comercial: ridloabelian@gmail.com
- Sitio de SAIF Sovereign AI Foundry: https://saif.co.id
- Paper, blog, repositorio de código y demo: no disponible en la información proporcionada.
