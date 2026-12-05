# aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus-FP8

## Resumen

Qwen-SEA-LION-v5-397B-A17B-Plus-FP8 es la version cuantizada en FP8 del modelo Qwen-SEA-LION-v5-397B-A17B-Plus, desarrollado por el AI Products Pillar de AI Singapore y financiado por el National Research Foundation Singapore. Forma parte de la familia SEA-LION (Southeast Asian Languages In One Network), una coleccion de modelos de lenguaje disenados especificamente para las lenguas del sudeste asiatico. El modelo es un transformer causal con codificador de vision, derivado de la arquitectura Qwen 3.5, y cubre nueve idiomas: birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.

La relevancia de esta version FP8 radica en la reduccion de huella de memoria: los pesos ocupan 582,2 GB frente a los 1.138,9 GB del modelo en BF16, con una perdida de precision minima o nula segun el autor. Esto permite desplegar un modelo de gran escala en cuatro GPU H200, manteniendo una ventana de contexto de 262.144 tokens y capacidades multimodales de imagen-texto. La cuantizacion afecta unicamente a los pesos de los expertos y a las tablas de n-gramas, que se almacenan en FP8 con el mismo formato por bloques que Qwen/Qwen3.5-397B-A17B-FP8, mientras que el resto de pesos permanece en BF16.

El modelo esta publicado bajo licencia MIT, lo que facilita su adopcion comercial, y se distribuye con soporte para transformers, vLLM y SGLang. Su enfasis en lenguas del sudeste asiatico lo posiciona como una alternativa especializada frente a modelos generalistas que rinden peor en idiomas de bajos recursos como el birmano, el tamil o el filipino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision (base Qwen 3.5, MoE con tablas de n-gramas) |
| Parametros totales | 569.454.962.707 (segun safetensors) |
| Parametros activos | 17B (indicado en el nombre del modelo, A17B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (expertos y tablas de n-gramas); resto en BF16. Variantes adicionales: BF16, NVFP4 y GGUF |
| Idiomas soportados | Birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes, vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con mezcla de expertos (MoE) y un codificador de vision que habilita la entrada de imagenes junto con texto. La variante FP8 conserva la tokenizacion, la plantilla de chat y los valores de muestreo por defecto del modelo base sin cambios. La cuantizacion se aplica de forma selectiva: los pesos de los expertos y las tablas de n-gramas se almacenan en FP8 en formato por bloques, mientras que el resto de componentes permanece en BF16. Las tablas de n-gramas, de aproximadamente 164.000 millones de parametros (164 GB en FP8), se gestionan mediante offload a memoria host en vLLM y SGLang, lo que reduce la VRAM necesaria en las GPU.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO. El modelo base Qwen-SEA-LION-v5-397B-A17B-Plus es el resultado del ajuste de Qwen 3.5 para lenguas del sudeste asiatico, pero la model card de esta variante cuantizada remite a la del modelo base para esos detalles, que no se incluyen en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activado por defecto y desactivable mediante `enable_thinking: False`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador de vision integrado.
- Soporte de tool calling y function calling, con parsers dedicados en vLLM (`qwen3_coder`) y SGLang.
- Capacidades de agente y razonamiento encadenado, compatible con flujos multi-turno y contexto largo de hasta 262.144 tokens.
- Cobertura multilingue en nueve idiomas del sudeste asiatico y asiaticos: birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.
- Generacion de codigo y matematicas (heredadas del modelo base Qwen 3.5, aunque no se detallan metricas especificas en la informacion disponible).
- Compatibilidad con endpoints y APIs estilo OpenAI a traves de vLLM y SGLang.

## Casos de uso

- Atencion al cliente multilingue en el sudeste asiatico: el modelo puede gestionar conversaciones multi-turno en birmano, tamil, filipino o vietnamita con una ventana de 262.144 tokens, lo que permite mantener historiales largos y documentacion de referencia en el mismo contexto.
- Procesamiento de documentos comerciales con imagenes: gracias al codificador de vision, puede extraer datos de facturas, albaranes o formularios escaneados y responder preguntas sobre ellos en el idioma local del usuario.
- Logistica y comercio transfronterizo: el ejemplo de la model card (envio de durian congelado de Medan a Singapur) ilustra su uso para explicar documentacion de exportacion, tiempos de transito y riesgos de cadena de frio en indonesio, con formato de puntos.
- Agentes de automatizacion con tool calling: integrable en pipelines que requieran llamadas a funciones externas (consultas meteorologicas, APIs de inventario, sistemas de reservas) mediante el parser `qwen3_coder` en vLLM o SGLang.
- Generacion y revision de codigo en produccion: el soporte de tool calling y su integracion en vLLM/SGLang permiten incorporarlo a flujos de CI/CD para revision de parches o generacion de pruebas, aunque no se dispone de benchmarks especificos de HumanEval en la informacion proporcionada.
- Analisis de imagenes medicas o agricolas en idiomas locales: el pipeline image-text-to-text permite describir o clasificar imagenes y generar informes en tailandes, malayo o birmano, idiomas con poca cobertura en modelos generalistas.
- Traduccion y localizacion de contenido: su entrenamiento orientado a lenguas del sudeste asiatico lo hace adecuado para traducir documentacion tecnica o marketing entre ingles y los ocho idiomas restantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan 582,2 GB; las tablas de n-gramas (164 GB en FP8) se descargan a memoria host, por lo que la VRAM efectiva en GPU es inferior al total de pesos, aunque no se especifica la cifra exacta en la informacion disponible.
- GPU recomendadas: cuatro GPU H200 para el despliegue de referencia con vLLM o SGLang (tensor-parallel-size 4 y expert-parallel habilitado).
- No cabe en GPU de consumo (RTX 4090, etc.) en su configuracion FP8 completa; para entornos con menos VRAM existe la variante GGUF para llama.cpp, aunque no se detallan sus requisitos.
- Opciones de despliegue: vLLM (`vllm serve`), SGLang (`sglang serve`), y variante GGUF para llama.cpp. Compatible con endpoints estilo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-SEA-LION-v5-397B-A17B-Plus-FP8 | 569,5B (17B activos) | 262.144 | MIT | Hugging Face, vLLM, SGLang | Version FP8 del modelo SEA-LION v5 |
| Qwen-SEA-LION-v5-397B-A17B-Plus (BF16) | 569,5B (17B activos) | 262.144 | MIT | Hugging Face | Pesos en BF16, 1.138,9 GB |
| Qwen-SEA-LION-v5-397B-A17B-Plus-NVFP4 | 569,5B (17B activos) | 262.144 | MIT | Hugging Face | Cuantizacion NVFP4 |
| Qwen-SEA-LION-v5-397B-A17B-Plus-GGUF | 569,5B (17B activos) | 262.144 | MIT | Hugging Face | Formato GGUF para llama.cpp |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo (benchmarks) frente a estos u otros modelos, por lo que la comparativa se limita a parametros, contexto, licencia y formato de distribucion.

## Limitaciones y advertencias

- Al ser una cuantizacion FP8, puede existir una perdida minima de precision frente al modelo BF16, aunque el autor afirma que es minima o nula; no se aportan metricas que lo cuantifiquen.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se documentan evaluaciones especificas de fidelidad en la informacion disponible.
- La cobertura linguistica se limita a los nueve idiomas declarados; el rendimiento en otros idiomas no esta garantizado.
- El modo de pensamiento esta activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explicitamente.
- El despliegue requiere hardware de gama alta (cuatro H200) en la configuracion FP8; no es viable en GPU de consumo sin recurrir a la variante GGUF, cuyos requisitos no se detallan.
- Aunque la licencia es MIT, conviene verificar las condiciones de los datos de entrenamiento del modelo base Qwen 3.5, no documentadas en la informacion proporcionada.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad en la model card de esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus-FP8
- Modelo base (BF16): https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus
- Variante NVFP4: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus-NVFP4
- Variante GGUF: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus-GGUF
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Modelo Qwen 3.5 de referencia: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Version FP8 de Qwen 3.5: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Sitio web de SEA-LION: https://sea-lion.ai
- Licencia MIT: https://mit-license.org/
