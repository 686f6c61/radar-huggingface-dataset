# manncodes/Mage-VL-Cowork-GGUF

## Resumen

Mage-VL-Cowork-GGUF es una distribución independiente en formato GGUF del modelo multimodal Microsoft Mage-VL-Cowork, orientado a tareas de computer-use y agentes de interfaz gráfica (GUI agents). Lo publica el usuario manncodes como parte del proyecto Open Skydive, un controlador de escritorio Ubuntu desechable que ejecuta un modelo de visión local para leer capturas de pantalla y proponer acciones sobre la interfaz. La ficha se centra en la cuantización GGUF, no en el modelo original de Microsoft.

El repositorio ofrece pesos cuantizados con llama.cpp en Q4_K_M, Q5_K_M, Q6_K y Q8_0, además de un proyector de visión BF16 (mmproj) imprescindible para procesar imágenes. Según los metadatos del Hub, los pesos completos del modelo base suman 4.411.424.256 parámetros (aproximadamente 4,4 mil millones) y el repositorio ocupa 14,9 GB. La licencia es Apache 2.0.

El interés práctico radica en que permite ejecutar un agente visual de escritorio en hardware local de consumo: los checkpoints cuantizados pesan entre 2,72 GB (Q4_K_M) y 4,69 GB (Q8_0), y el proyector añade 0,66 GB. El autor documenta mediciones en un host Windows con RTX 5070 Ti (mediana de 49,17 s con Q5 y 64,59 s con Q8 en cinco tareas de escritorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; base microsoft/Mage-VL-Cowork) |
| Parametros totales | 4.411.424.256 (metadatos Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos del modelo base en la información proporcionada: la model card de esta distribución no describe la arquitectura interna, el número de capas, el mecanismo de atención ni la composición del dataset de entrenamiento. Los metadatos del Hub indican que es un modelo image-text-to-text de aproximadamente 4,4 mil millones de parámetros con un proyector de visión separado (mmproj), lo que es coherente con una arquitectura de modelo de lenguaje acoplado a un codificador visual mediante un adaptador.

El trabajo de esta distribución se limita a la cuantización: los pesos del lenguaje en BF16 se cuantizaron por separado a Q5_K_M y Q6_K con llama.cpp b13327 usando seis hilos de CPU, sin entrenamiento adicional. Los ficheros Q4, Q8 y el proyector son idénticos byte a byte a los de la conversión original de ggml-org. El autor indica que el Q6 publicado se reconstruyó tras el experimento de tiempos con la misma fuente y ajustes.

## Capacidades

- Comprensión de imágenes y texto (pipeline image-text-to-text): lectura de capturas de pantalla y descripción de contenido visual.
- Computer-use y control de GUI: el modelo propone entradas de ratón y teclado y comandos de shell para operar un escritorio.
- Razonamiento multi-paso orientado a agentes: planificación de secuencias de acciones sobre la interfaz.
- Conversación multi-turno (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Ejecución local mediante llama.cpp en formato GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Automatización de tareas de escritorio en entorno aislado: el modelo lee capturas de una máquina virtual Ubuntu desechable y propone clics, teclas y comandos, que un controlador externo (Open Skydive) revisa y ejecuta. Es adecuado porque el flujo separa la propuesta del modelo de la ejecución real.
- Pruebas de regresión de interfaz gráfica: un agente visual puede recorrer flujos de una aplicación de escritorio y comprobar estados de pantalla sin escribir scripts específicos por versión.
- Asistencia a usuarios en tareas administrativas repetitivas: rellenado de formularios, apertura de aplicaciones y navegación por menús en un escritorio controlado.
- Investigación en agentes GUI: el repositorio incluye tareas, mediciones y limitaciones documentadas, lo que facilita reproducir experimentos de cuantización y comparar latencia entre Q5 y Q8.
- Despliegue en estaciones de trabajo con GPU de consumo: los checkpoints de 2,72 a 4,69 GB más el proyector de 0,66 GB caben en GPUs de gama media, lo que permite prototipar agentes visuales sin infraestructura de servidor.
- Evaluación de cuantizaciones para producción: el autor publica digests SHA-256 y comandos de reconstrucción, útil para equipos que necesitan auditar los pesos antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí documenta una medición de latencia propia:

| Metrica | Q5_K_M | Q8_0 |
|---|---|---|
| Mediana de tiempo en cinco tareas de escritorio (host Windows, RTX 5070 Ti) | 49,17 s | 64,59 s |
| Verificaciones superadas | 15 de 15 en tres ejecuciones | 15 de 15 en tres ejecuciones |

El propio autor advierte que la muestra es pequeña y no permite establecer diferencias de precisión entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB con Q4_K_M más proyector; 3,8 GB con Q5_K_M más proyector; 4,3 GB con Q6_K más proyector; 5,4 GB con Q8_0 más proyector (suma de tamaños de fichero, sin overhead de contexto).
- GPU recomendadas: el autor reporta ejecución en una RTX 5070 Ti. No se documentan pruebas en A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM para Q4/Q5 con contexto moderado; Q8_0 requiere algo más de margen.
- Opciones de despliegue: llama.cpp (versión b13327 citada para la cuantización), compatible con el ecosistema GGUF; también aparece la etiqueta `endpoints_compatible`. No se documenta soporte específico de vLLM, TGI ni Ollama.
- Latencia y throughput: mediana de 49,17 s (Q5) y 64,59 s (Q8) para cinco tareas de escritorio en RTX 5070 Ti; no se proporcionan tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas: la información proporcionada no incluye benchmarks ni especificaciones de modelos competidores de computer-use. Como referencia estructural se puede señalar el propio modelo base y la conversión de ggml-org:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| manncodes/Mage-VL-Cowork-GGUF | 4,4 mil millones | no disponible | Apache 2.0 | GGUF (Q4-Q8 + mmproj BF16) | Añade Q5_K_M y Q6_K propios |
| microsoft/Mage-VL-Cowork | 4,4 mil millones | no disponible | Apache 2.0 | no disponible | Modelo base original |
| ggml-org/Mage-VL-Cowork-GGUF | 4,4 mil millones | no disponible | Apache 2.0 | GGUF (BF16, Q4, Q8, proyector) | Conversión upstream; Q4, Q8 y proyector reutilizados sin cambios |

## Limitaciones y advertencias

- El modelo puede proponer comandos de shell y entradas de GUI peligrosas, repetir acciones o informar de éxito antes de que la tarea se complete; el autor recomienda revisar cada paso.
- Debe ejecutarse en un invitado aislado sin credenciales personales y verificarse la salida antes de aplicar cambios.
- La muestra de mediciones es pequeña (cinco tareas, tres ejecuciones) y no permite concluir diferencias de precisión entre Q5 y Q8.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo orientado a visión y control de interfaz, el riesgo de interpretar mal una captura de pantalla es relevante en producción.
- No hay información sobre longitud de contexto máxima ni sobre idiomas soportados; no asumir capacidades multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la conversión upstream deben verificarse por separado si se redistribuye.
- Esta distribución no añade entrenamiento: cualquier limitación del modelo Microsoft Mage-VL-Cowork original se hereda.
- El proyector BF16 es obligatorio para leer capturas; usar solo el checkpoint de lenguaje desactiva la capacidad visual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manncodes/Mage-VL-Cowork-GGUF
- Modelo base: https://huggingface.co/microsoft/Mage-VL-Cowork
- Conversión upstream (ggml-org, revisión fijada): https://huggingface.co/ggml-org/Mage-VL-Cowork-GGUF/tree/bd54c175044fb33eeb70fbb58242233c61f6a390
- Proyecto Open Skydive: https://github.com/manncodes/open-skydive
- Instalación del controlador de escritorio: https://github.com/manncodes/open-skydive#installation
- Documento de experimentos y cuantización: https://github.com/manncodes/open-skydive/blob/main/docs/experiment.md#quantization
- Colección Open Skydive: https://huggingface.co/collections/manncodes/open-skydive-6b2209f245a46c6bd8ed1a0c
- Release de llama.cpp b13327: https://github.com/ggml-org/llama.cpp/releases/tag/b13327
