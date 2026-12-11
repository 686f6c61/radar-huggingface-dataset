# Astera-Labs/astera-mcp-guard-small

## Resumen

Astera-mcp-guard-small es un clasificador de texto disenado especificamente para la deteccion de prompt injection, jailbreak e inyeccion indirecta en entornos de agentes y servidores MCP (Model Context Protocol). Lo desarrolla Astera-Labs y se distribuye como un unico fichero ONNX cuantizado de 34,27 MB, con 35,62 millones de parametros, pensado para inferencia en CPU sin dependencia de PyTorch. Aborda un problema de seguridad creciente: los agentes que consumen herramientas externas via MCP quedan expuestos a instrucciones maliciosas embebidas en contenido de terceros (herramientas, documentos, respuestas de API), un vector recogido en OWASP ASI01.

El modelo se basa en una arquitectura ModernBERT-small de 12 capas (mmBERT-small) con un vocabulario multilingue de 32.000 tokens y pooling Learned AttnMax. Se distribuye cuantizado en QUInt8 con temperature scaling incorporado (T = 0,457), lo que permite umbrales de decision calibrados sin post-procesado. Su propuesta de valor es la relacion tamano-rendimiento: con 21,5 veces menos peso que los guards basados en DeBERTa-v3, alcanza un promedio zero-shot de 0,8982 AUC en cinco suites publicas y 0,7983 en BIPIA indirecta.

Es relevante ahora porque la adopcion de MCP como estandar de integracion de herramientas en agentes ha multiplicado la superficie de ataque de inyeccion indirecta, y las soluciones existentes o son demasiado grandes para desplegar en el borde o rinden mal en ese escenario concreto. Este guard esta pensado para ejecutarse en linea, en CPU, como filtro previo a cada llamada de herramienta o turno de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-small (mmBERT-small), 12 capas, pooling Learned AttnMax |
| Parametros totales | 35.606.432 (35,62 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado/evaluado con ventana deslizante; latencias reportadas a L=64, L=128 y L=384) |
| Tipos de cuantizacion | QUInt8 (8 bits, ONNX); temperature scaling incorporado (T = 0,457) |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl (12 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un unico fichero de 34,27 MB); repositorio tambien incluye safetensors |
| Tamano del repositorio | 0,1 GB |
| Tarea | Clasificacion de texto (text-classification) |
| Libreria | ONNX Runtime |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT-small de 12 capas con un vocabulario multilingue de 32.000 tokens disenado para minimizar tokens desconocidos (zero-<unk>). Emplea un pooling Learned AttnMax en lugar del clasico pooling CLS o mean, orientado a capturar senales locales de instruccion maliciosa dentro de textos largos. La inferencia se realiza exclusivamente con ONNX Runtime sobre un fichero QUInt8, sin necesidad de PyTorch, lo que reduce el peso a 34,27 MB y habilita despliegue en CPU.

El entrenamiento combina varios datasets publicos de prompt injection y jailbreak: deepset/prompt-injections, xTRam1/safe-guard-prompt-injection, jackhhao/jailbreak-classification, jayavibhav/prompt-injection-safety y leolee99/NotInject. Segun la model card, ninguna fila de las ocho suites de evaluacion publicas se uso durante el entrenamiento, de modo que los resultados presentados son estrictamente zero-shot. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no procede en un clasificador). La calibracion de probabilidades se resuelve con temperature scaling fijado en T = 0,457, incluido en el grafico ONNX.

## Capacidades

- Deteccion de prompt injection directa en texto de entrada.
- Deteccion de jailbreak (intentos de eludir salvaguardas del modelo).
- Deteccion de inyeccion indirecta (BIPIA), pensada para contenido de herramientas, documentos y respuestas de API en flujos agenticos.
- Clasificacion multilingue en 12 idiomas (en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl).
- Salida de probabilidad calibrada con umbral de decision configurable (la model card reporta FPR a p >= 0,65).
- Inferencia en CPU sin PyTorch, con latencias de 10,31 ms (L=64), 19,35 ms (L=128) y 53,13 ms (L=384) en x86, y ~5,4 ms en Apple M5.
- Integracion como guardrail previo a llamadas de herramientas MCP y turnos de agente.
- No genera texto ni razona: es un clasificador binario de seguridad, no un LLM generativo.

## Casos de uso

- Filtro previo en servidores MCP: interceptar cada mensaje entrante de un cliente o cada respuesta de herramienta antes de pasarla al agente, descartando o marcando los que superen el umbral de probabilidad. La latencia de ~10-53 ms en CPU lo hace viable en linea.
- Proteccion de agentes con acceso a herramientas externas: inspeccionar el contenido devuelto por APIs, navegadores o bases de datos para detectar inyeccion indirecta (BIPIA), el vector mas critico en flujos multi-paso.
- Moderacion de entrada en aplicaciones de chat: clasificar los prompts de usuario antes de enviarlos al LLM principal para bloquear jailbreaks conocidos y variantes, con un FPR contenido del 9,44 % en el conjunto hard-benign NotInject.
- Guardrail en pipelines de CI/CD para agentes: ejecutar el clasificador como paso de validacion en pruebas de regresion de seguridad, verificando que nuevas herramientas o prompts no introducen vectores de inyeccion.
- Despliegue en el borde o en dispositivos sin GPU: al ser un unico ONNX de 34 MB y ejecutarse en CPU, cabe en contenedores ligeros, funciones serverless y portatiles, sin coste de GPU.
- Cumplimiento y auditoria: usar la salida calibrada para registrar decisiones de bloqueo con probabilidad asociada, apoyandose en el paquete de cumplimiento empresarial de seis ficheros (LICENSE_CHAIN.json, bom.cdx.json, calibration.json, etc.) que acompana al modelo.
- Pre-filtro en cascada con modelos mayores: descartar rapidamente el trafico claramente benigno o claramente malicioso y derivar solo los casos dudosos a un guard mas grande, reduciendo coste computacional.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, no verificados de forma independiente):

| Suite publica (100% zero-shot) | astera-mcp-guard-small (34,27 MB) | protectai-v2 (738 MB) | deepset-deberta-v3 (738 MB) | fmops-distilbert (268 MB) |
|---|---|---|---|---|
| Promedio 5 suites (AUC) | 0,8982 | 0,7913 | 0,7351 | 0,7328 |
| deepset/prompt-injections (test) | 0,9333 | 0,9015 | 0,9970 | 0,9899 |
| xTRam1/safe-guard (test) | 0,9558 | 0,9925 | 0,6519 | 0,4915 |
| jackhhao/jailbreak (test) | 0,9772 | 0,9795 | 0,8143 | 0,9134 |
| jayavibhav/pi-safety (test) | 0,8264 | 0,7217 | 0,6039 | 0,6055 |
| BIPIA indirect (test, sliding-window) | 0,7983 | 0,3611 | 0,6085 | 0,6635 |
| NotInject hard-benign FPR (p >= 0,65) | 9,44 % | 41,00 % | 69,91 % | 71,09 % |
| agentic-boundary-pairs (test, no visto) | 0,8314 | no disponible | no disponible | no disponible |
| JailbreakBench / JBB-200 (no visto) | 0,7546 | 0,5996 | no disponible | no disponible |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU y el fichero ONNX ocupa 34,27 MB.
- GPU: no necesaria. Puede ejecutarse en cualquier CPU x86 moderna; en Apple M5 la latencia a L=64 es de ~5,4 ms.
- Consumer GPU: irrelevante para el caso de uso; si se desea, puede ejecutarse en GPU via ONNX Runtime, pero no aporta ventaja significativa frente a CPU por el tamano del modelo.
- Despliegue: ONNX Runtime (unico runtime requerido), con SDK propio `astera_guard` instalable via pip desde el repositorio GitHub. No requiere vLLM, llama.cpp ni TGI al no ser un modelo generativo.
- Latencia estimada (BS=1, x86): 10,31 ms (L=64), 19,35 ms (L=128), 53,13 ms (L=384). Throughput no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | AUC promedio 5 suites | FPR NotInject | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| astera-mcp-guard-small | 35,62 M / 34,27 MB (QUInt8 ONNX) | no disponible | 0,8982 | 9,44 % | Apache-2.0 | Hugging Face, GitHub, demo CPU |
| protectai-v2 | ~738 MB | no disponible | 0,7913 | 41,00 % | no disponible | Hugging Face |
| deepset-deberta-v3 | ~738 MB | no disponible | 0,7351 | 69,91 % | no disponible | Hugging Face |
| fmops-distilbert | ~268 MB | no disponible | 0,7328 | 71,09 % | no disponible | Hugging Face |

La ventaja principal del modelo de Astera-Labs es la combinacion de tamano reducido (21,5 veces menor que los guards DeBERTa-v3) con mejor rendimiento en inyeccion indirecta (BIPIA) y un FPR notablemente inferior en el conjunto hard-benign. En suites especificas como deepset/prompt-injections, deepset-deberta-v3 obtiene AUC superior (0,9970), por lo que la eleccion depende del vector de ataque prioritario.

## Limitaciones y advertencias

- Es un clasificador binario, no un generador: no mitiga ataques que no se manifiesten como patrones de texto reconocibles, como inyecciones semanticamente novedosas o codificadas.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- El FPR del 9,44 % en textos benignos con palabras gatillo implica que aproximadamente uno de cada diez prompts legitimos podria bloquearse con umbral p >= 0,65; requiere ajuste del umbral segun el caso.
- El rendimiento en inyeccion indirecta (BIPIA, 0,7983) es el mas bajo de las suites evaluadas, por lo que conviene combinarlo con otras capas de defensa en flujos agenticos.
- Cobertura linguistica declarada en 12 idiomas, pero no se aportan metricas desagregadas por idioma; el rendimiento en idiomas distintos del ingles no esta cuantificado en la informacion disponible.
- La longitud de contexto no se especifica; las evaluaciones usan ventana deslizante, lo que puede fragmentar ataques distribuidos a lo largo de textos muy largos.
- Licencia Apache-2.0 permite uso comercial, pero el autor incluye un paquete de cumplimiento (LICENSE_CHAIN.json, bom.cdx.json) que conviene revisar para despliegues empresariales.
- Riesgo de deriva: al ser un modelo pequeno entrenado sobre datasets publicos, puede degradarse frente a tecnicas de evasion adversarial no representadas en el entrenamiento.
- Los resultados de busqueda web proporcionados no corresponden a Astera-Labs (apuntan a entidades homonimas sin relacion), por lo que no aportan informacion adicional verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-small
- Demo interactiva en CPU (Hugging Face Space): https://huggingface.co/spaces/Astera-Labs/astera-mcp-guard-demo
- Repositorio GitHub, SDK y technical report: https://github.com/Astera-Labs/astera-mcp-guard
- Release v1.0.0: https://github.com/Astera-Labs/astera-mcp-guard/releases/tag/v1.0.0
- Notebook Colab de inicio rapido (CPU): https://colab.research.google.com/github/Astera-Labs/astera-mcp-guard/blob/main/examples/quickstart_cpu.ipynb
- Notebook Colab para reproducir benchmarks publicos: https://colab.research.google.com/github/Astera-Labs/astera-mcp-guard/blob/main/examples/reproduce_public_benchmarks.ipynb
- Organizacion en Hugging Face: https://huggingface.co/Astera-Labs
- Perfil en GitHub: https://github.com/Astera-Labs
