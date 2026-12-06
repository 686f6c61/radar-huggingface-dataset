# gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7

## Resumen

Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7 es un adaptador LoRA de rango 8 en f16 publicado por el usuario gragonses sobre el modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, un modelo ternario cuantizado en formato PTQ1_0. El adaptador se entrena específicamente para convertir el modelo base en un agente de programación estilo OpenCode, con soporte de tool calling y razonamiento multi-turno. Su relevancia radica en que todo el proceso (adaptador, arnés de evaluación, scripts de entrenamiento y resultados negativos) se ha realizado en una única GPU de consumo RTX 3090 de 24 GB, lo que lo convierte en un caso reproducible de ajuste fino de un modelo de 27B en hardware asequible.

El adaptador no incrementa la precisión algorítmica máxima respecto al modelo base: la iguala. La ganancia real es de eficiencia, ya que reduce el número de turnos necesarios para resolver tareas (aproximadamente un 32% menos) y elimina las fugas de etiquetas think. El autor lo publica como configuración recomendada por defecto a escala 0.5, no como una victoria de precisión. El repositorio ocupa 0.1 GB y acumula 268 descargas y 3 likes en el momento de la consulta.

La licencia es Apache 2.0 y el formato de pesos es GGUF, pensado para el fork de llama.cpp de PrismML, ya que los kernels ternarios PTQ1_0 no están en llama.cpp estándar. El adaptador se distribuye como un único fichero GGUF de LoRA que debe cargarse junto al modelo base mediante `--lora-scaled`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=8, alpha=16, dropout=0.05) sobre transformer ternario cuantizado PTQ1_0 |
| Parametros totales | 39.845.888 (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; el modelo base soporta hasta 65.536 en inferencia |
| Tipos de cuantizacion | Adaptador en f16; modelo base en PTQ1_0 (ternario) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); modelo base GGUF PTQ1_0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 16 y dropout 0.05 aplicado sobre las siete proyecciones lineales del transformer base (q, k, v, o, gate, up, down), lo que suma 256 pares de módulos y 512 tensores GGUF. El modelo base se carga desempaquetado desde los pesos ternarios PTQ1_0 y en cuantización 4-bit NF4 durante el entrenamiento. Se entrenó durante 1 época (la variante `ep1` publicada; también se entrenó una de 1.5 épocas) con learning rate 1e-5, ventana de 4.096 tokens y pérdida únicamente sobre los tokens del asistente. La pérdida es cross-entropy sobre la LM-head implementada en PyTorch puro con chunking de 256 y `expandable_segments:True`. El pico de VRAM se situó entre 21,48 y 22,7 GB con 4.096 tokens, todo ello en una RTX 3090 con límite de potencia fijado a 250 W.

El conjunto de datos consta de aproximadamente 571 trayectorias: trayectorias públicas de OpenCode y Claude-Code mapeadas 1:1 desde nvidia/Nemotron-SFT-OpenCode-v1 y liangzhidanta/claude-code-glm53-swesmith-trajectories (con choucsan/mimo-claude-code-traces-1k en el pool), trazas multi-turno destiladas del modelo profesor y entre un 25% y un 30% de auto-anclajes del modelo base para evitar olvido catastrófico. La salida se forzó a tener cero fugas de etiquetas think y entre 35 y 50 tokens de razonamiento visible en texto plano antes de cada llamada a herramienta. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a tareas de programación.
- Tool calling y function calling en el esquema de mensajes de OpenCode con seis herramientas.
- Comportamiento de agente de código: planificación, edición de ficheros, ejecución de comandos y verificación de resultados.
- Razonamiento multi-paso con trazas visibles breves (35-50 tokens) antes de cada llamada a herramienta.
- Supresión de fugas de etiquetas think verificada en modo greedy.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento desactivable mediante `--reasoning off` en llama-server.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Agente de programación en producción: el adaptador convierte el modelo base en un agente OpenCode que edita ficheros y ejecuta comandos, con una tasa de error de herramienta cercana a cero a escala 0.5 y sin fugas de etiquetas think, lo que simplifica el parseo de salidas en pipelines automatizados.
- Asistente de refactorización en IDE: con 65.536 tokens de contexto en inferencia y tool calling nativo, puede recibir un fichero completo más instrucciones y aplicar cambios quirúrgicos mediante llamadas a herramientas de edición.
- Automatización de tareas de CI/CD: el modelo puede integrarse como paso de corrección automática de fallos de test, ya que reduce un 32% el número de turnos medios (9,73 frente a 14,33) y por tanto el coste por tarea.
- Evaluación y benchmarking de agentes: el repositorio publica el arnés de evaluación y los resultados negativos, lo que permite reproducir la comparativa Gate B de 15 tareas y el suite OpenCode 2.4.1 de 6 tareas en hardware de consumo.
- Despliegue en estaciones de trabajo con una sola GPU: al entrenarse y ejecutarse en una RTX 3090 de 24 GB, es adecuado para equipos que no disponen de clústeres A100/H100 y necesitan un agente de código local con privacidad de datos.
- Investigación sobre ajuste fino eficiente: sirve como receta reproducible de SFT off-policy de 4K sobre un modelo ternario de 27B, con scripts de entrenamiento y launcher de Windows incluidos.
- Sustitución de agentes comerciales en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin restricciones de atribución adicionales más allá de las estándar.

## Benchmarks y rendimiento

| Benchmark | v4b7 @ 0.5 | Stock (base) | v2-8k-r16 @ 1.0 |
|---|---|---|---|
| Gate B determinista RTX 3090 (15 tareas) | 12/15 | 12/15 | no disponible |
| Gate B, aciertos al primer intento (try1) | 9 | 8 | no disponible |
| Gate B, turnos medios | 9,73 | 14,33 | no disponible |
| Gate B, fugas de etiquetas think | 0 | no disponible | no disponible |
| Gate B, tasa de error de herramienta | 0,333 (a escala 0.65) | 0,400 | 0,000 |
| Aider Polyglot (python) | 2/8 | 2/8 | no disponible |
| Suite OpenCode 2.4.1 en Intel Core Ultra 7 258V (6 tareas) | 1/6 limpio bajo 300 s | no disponible | 3/6 limpio bajo 300 s |
| Throughput de decodificación (Core Ultra 7 258V) | 24,57 tok/s | no disponible | 25,48 tok/s |
| Aceptación DFlash 2 (Core Ultra 7 258V) | no disponible | no disponible | 71,2% |

En la comparativa directa determinista de Gate B con temperatura 0.0, v4b7 a escala 0.5 iguala al modelo base con 12/15 tareas y mejora los aciertos al primer intento y el número de turnos. La barra de publicación preregistrada (+2 tareas en Gate B) no se alcanzó. A escala 0.35 la tasa de error de herramienta sube a 2,267 y a 0,65 baja a 0,333, por lo que 0.5 es el punto eficiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en f16 ocupa una fracción pequeña; el modelo base ternario de 27B en PTQ1_0 requiere aproximadamente 21-23 GB en las pruebas del autor (pico de entrenamiento 21,48-22,7 GB a 4.096 tokens).
- GPU recomendadas: RTX 3090 (24 GB) validada por el autor; se espera funcionamiento en RTX 4090 (24 GB), A100 (40/80 GB) y H100 (80 GB) por holgura de VRAM, aunque no se documentan pruebas en estas.
- Cabe en GPU de consumo: sí, en RTX 3090 y previsiblemente en RTX 4090; no se documenta en GPUs de 16 GB o menos.
- Opciones de despliegue: llama-server del fork de llama.cpp de PrismML (obligatorio por los kernels PTQ1_0); no es compatible con llama.cpp estándar, vLLM, TGI ni Ollama según la información disponible.
- Latencia y throughput: 24,57 tok/s de decodificación en Intel Core Ultra 7 258V (Arc 140V) con TernSYCL y DFlash 2 n=4; no se documenta throughput en RTX 3090.
- El launcher incluido `scripts/start_server.ps1` gestiona el límite de potencia, la forma correcta de `--lora-scaled` y los parámetros de muestreo en Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Gate B | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7 | 27B base + LoRA r=8 | 4K entrenamiento / 64K inferencia | 12/15 | Apache 2.0 | Hugging Face |
| alistairreay/Ternary-Bonsai-2.5-27B-OpenCode-v2 | 27B base + LoRA r=16 | 8K | 8/15 (determinista, escala 1.0) | no disponible | Hugging Face |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (Stock) | 27B | 64K | 12/15 | no disponible | Hugging Face |

El sucesor recomendado por el propio autor, v2-8k-r16, obtiene 8/15 en Gate B determinista frente a los 12/15 de v4b7 y del Stock, pero rinde mejor en la suite OpenCode 2.4.1 sobre Intel Core Ultra 7 258V (3/6 frente a 1/6) y tiene cero errores de herramienta. La comparativa entre ambos no es directamente equivalente porque se ejecutan a escalas distintas (1.0 frente a 0.5) y en suites diferentes.

## Limitaciones y advertencias

- El adaptador no supera la precisión del modelo base: la iguala. La mejora es de eficiencia (menos turnos), no de capacidad algorítmica.
- La barra de publicación preregistrada (+2 tareas en Gate B) no se cumplió, según reconoce el propio autor.
- Requiere el fork de llama.cpp de PrismML; no funciona con llama.cpp estándar ni con otros runners habituales.
- En Windows, `--lora-scaled FNAME:SCALE` se rompe con rutas absolutas que contengan dos puntos de unidad; hay que pasar un nombre relativo y ejecutar el servidor desde la carpeta del adaptador.
- La escala debe formatearse con punto decimal invariante; en locales con coma decimal (por ejemplo es-AR) falla el parseo.
- A escala 0.35 la tasa de error de herramienta se dispara a 2,267, por lo que no se recomienda bajar de 0.5.
- Riesgo de alucinación en tool calling no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el entrenamiento se centró en trayectorias de código en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- El adaptador se entrenó con ventana de 4.096 tokens; usarlo con contextos mucho mayores puede degradar el comportamiento aprendido aunque el modelo base soporte 65.536.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Sucesor recomendado: https://huggingface.co/alistairreay/Ternary-Bonsai-2.5-27B-OpenCode-v2
- Dataset de trayectorias: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
- Dataset de trayectorias Claude-Code: https://huggingface.co/datasets/liangzhidanta/claude-code-glm53-swesmith-trajectories
- Dataset de trazas: https://huggingface.co/datasets/choucsan/mimo-claude-code-traces-1k
