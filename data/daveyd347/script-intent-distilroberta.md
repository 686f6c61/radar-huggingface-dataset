# DaveyD347/script-intent-distilroberta

## Resumen

Script Intent Classifier es un modelo de clasificación de texto basado en DistilRoBERTa, desarrollado por DaveyD347, que predice la intención maliciosa de una línea de comando, fragmento de script, consulta SQL o línea de petición HTTP. Clasifica la entrada en siete categorías: benigno, reconocimiento, recolección de credenciales, reverse shell, persistencia, descarga y ejecución, e inyección SQL. Cubre sintaxis de bash, PowerShell, `cmd` de Windows, SQL y líneas de petición codificadas en URL.

El modelo está pensado como señal de triaje para telemetría de líneas de comando de procesos, historiales de shell, exportaciones de EDR y registros de WAF: ordena qué debe revisar primero un analista y explica por qué parece sospechoso. No es un control de bloqueo autónomo. Con 82,1 millones de parámetros y un repositorio de 0,7 GB, es lo bastante ligero para desplegarse en CPU o en el navegador mediante transformers.js.

Su relevancia actual radica en que aborda un problema práctico de seguridad defensiva con un modelo pequeño y de licencia permisiva (Apache 2.0), evaluado con una partición de test libre de plantillas de entrenamiento (78,0 % de accuracy) y un conjunto de desafío escrito a mano (75,3 %), lo que ofrece una medida más realista de generalización que una partición aleatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa, destilación de RoBERTa-base) |
| Parametros totales | 82.123.783 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (cuantización dinámica por canal), fp32 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32, model_quantized.onnx int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia RoBERTa, concretamente un DistilRoBERTa (destilación de RoBERTa-base) afinado para clasificación de secuencias en siete clases. La cabeza de clasificación produce una distribución sobre las etiquetas `benign`, `reconnaissance`, `credential_harvesting`, `reverse_shell`, `persistence`, `download_execute` y `sql_injection`. El autor exporta versiones ONNX en fp32 e int8 (83 MB, cuantización dinámica por canal) para inferencia en navegador con transformers.js.

El entrenamiento se realizó sobre el dataset `DaveyD347/script-intent-commands`, generado a partir de 540 plantillas de comandos y payloads. La evaluación se hace sobre una partición de test libre de plantillas (3.360 filas, 108 plantillas) en la que ninguna plantilla de test aparece en entrenamiento, lo que mide la generalización a patrones de comando nuevos; una partición aleatoria por filas reportaría alrededor del 99 % y sería poco informativa. Además se emplea un conjunto de desafío escrito a mano (73 filas) con herramientas y formulaciones ausentes de las plantillas. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el modelo card se trunca en la sección de entrenamiento.

## Capacidades

- Clasificación de intención en siete clases sobre una línea de comando, script, consulta SQL o línea de petición HTTP.
- Cobertura de múltiples lenguajes de shell: bash, PowerShell, `cmd` de Windows, SQL y líneas de petición codificadas en URL.
- Detección de reconocimiento (descubrimiento de host, usuario, red, privilegios, nube y Active Directory).
- Detección de recolección de credenciales (volcado de LSASS/SAM/NTDS, secretos en ficheros, navegadores, metadatos de nube, Kerberoasting).
- Detección de reverse shell, persistencia (cron, systemd, claves Run, tareas programadas, WMI, claves SSH, cuentas rogue, web shells), descarga y ejecución, e inyección SQL.
- Salida con top-k etiquetas y puntuaciones para priorizar el triaje.
- Inferencia en navegador mediante transformers.js con el modelo ONNX int8.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio; es un clasificador de texto, no un modelo generativo.

## Casos de uso

- Triaje de telemetría de líneas de comando en EDR: el modelo puntúa cada línea de comando de proceso y ordena los eventos por probabilidad de intención maliciosa, de modo que el analista revisa primero los `download_execute` y `reverse_shell` con mayor confianza.
- Enriquecimiento de historiales de shell: al procesar `.bash_history` o transcripciones de PowerShell, clasifica cada comando y permite separar actividad de administración rutinaria de descubrimiento o recolección de credenciales.
- Priorización de alertas en WAF: las líneas de petición HTTP se clasifican como `sql_injection` u otras categorías, lo que ayuda a ordenar el volumen de alertas y a descartar tráfico benigno con look-alikes.
- Análisis de exportaciones de EDR en lote: el modelo es lo bastante pequeño (82 M de parámetros, 83 MB en int8) para ejecutarse en CPU o en el navegador y clasificar grandes volúmenes de eventos sin infraestructura GPU.
- Segunda opinión en pipelines de detección: se usa como señal complementaria junto a listas de bloqueo de herramientas, ya que el modelo aprende sintaxis y contexto y no una lista de nombres de herramientas.
- Demostración interactiva en navegador: la versión ONNX int8 permite integrar el clasificador en una página web o en la demo SOC Analyst Copilot sin backend, útil para formación de analistas.
- Filtrado previo en sistemas de gestión de secretos o DLP: detecta comandos que manipulan ficheros de claves y secretos (`chmod 600 /etc/ssl/private/*.key`) como señal de revisión.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Métrica | Test split (libre de plantillas) | Conjunto de desafío |
|---|---|---|
| Accuracy (7 clases) | 78,0 % | 75,3 % |
| Macro F1 | 0,778 | 0,756 |
| Tasa de detección de malicioso (cualquier etiqueta maliciosa frente a benigno) | 94,1 % | 80,0 % |
| Tasa de falsos negativos (malicioso clasificado como benigno) | 5,9 % | 20,0 % |
| Tasa de falsos positivos (benigno clasificado como malicioso) | 22,5 % | 8,7 % |

Rendimiento por clase en el test split (n = 480 por clase):

| Etiqueta | Precisión | Recall | F1 |
|---|---|---|---|
| benign | 0,685 | 0,775 | 0,727 |
| reconnaissance | 0,769 | 0,637 | 0,697 |
| credential_harvesting | 0,766 | 0,723 | 0,744 |
| reverse_shell | 0,686 | 0,683 | 0,685 |
| persistence | 0,780 | 0,754 | 0,767 |
| download_execute | 0,903 | 0,890 | 0,896 |
| sql_injection | 0,871 | 1,000 | 0,931 |

Accuracy por lenguaje en el test split: `cmd` 91,9 %, `sql` 86,7 %, `powershell` 72,3 %, `bash` 70,0 %. La versión ONNX int8 obtiene 0,779 de accuracy en el test split libre de plantillas, frente a 0,780 de la versión fp32.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (82 M de parámetros, aproximadamente 330 MB de pesos) y alrededor de 83 MB en int8; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) o acelerador de inferencia sirve, pero no es necesario.
- Cabe en GPU de consumo: sí, en todas; también en CPU y en navegador.
- Opciones de despliegue: transformers (pipeline de text-classification), transformers.js con ONNX int8, text-embeddings-inference y endpoints compatibles (según los tags del repositorio); vLLM, llama.cpp y Ollama no aplican a este tipo de modelo encoder.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación numérica no está disponible. Como referencia cualitativa, el modelo se sitúa en la categoría de clasificadores de seguridad pequeños basados en encoders (DistilRoBERTa, 82 M de parámetros) y se distingue por su licencia Apache 2.0, su exportación ONNX int8 para navegador y su evaluación con partición libre de plantillas; las alternativas habituales de la misma categoría (clasificadores basados en BERT/RoBERTa afinados para detección de comandos) no se detallan en la información disponible.

## Limitaciones y advertencias

- No es un control de bloqueo autónomo: el autor lo describe como señal de triaje, no como defensa que bloquee por sí sola.
- Frontera difícil entre benigno, reconocimiento y acceso a credenciales: comandos como `ps aux`, `whoami`, `Get-WinEvent` o `chmod 600 /etc/ssl/private/*.key` son ambiguos sin contexto (quién lo ejecutó, cuándo, desde qué proceso padre), lo que impulsa la tasa de falsos positivos del 22,5 % en el test split.
- Confusión entre reverse shell, persistencia y descarga-ejecución: una tarea cron o programada cuyo payload es un reverse shell se etiqueta como `persistence` (su intención primaria) y el modelo a menudo elige el payload; ambas respuestas son maliciosas, por lo que la detección binaria es más alta que la accuracy de 7 clases.
- Nombres de herramientas desconocidas: comandos cuya única señal es el nombre de una herramienta no vista (`mimipenguin`, `trufflehog`, `SharpHound.exe`) suelen clasificarse como benignos; el modelo aprende sintaxis y contexto, no una lista de bloqueo, por lo que debe combinarse con una.
- Tasa de falsos negativos del 20,0 % en el conjunto de desafío escrito a mano, con solo 73 filas (cada fila mueve la accuracy unos 1,4 puntos).
- Soporte exclusivo de inglés y de sintaxis de shell/SQL/HTTP; no cubre otros idiomas ni otros formatos de entrada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento antes de un despliegue en producción.
- Los resultados de benchmarks están declarados por el autor y no están verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DaveyD347/script-intent-distilroberta
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/DaveyD347/script-intent-commands
- Demo SOC Analyst Copilot: https://huggingface.co/spaces/DaveyD347/soc-analyst-copilot
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Modelo base DistilRoBERTa: https://huggingface.co/distilbert/distilroberta-base
