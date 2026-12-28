# JasonYANG170/Qwen3.5-4B-RKLLM

## Resumen

Qwen3.5-4B-RKLLM es una conversión cuantizada del modelo base Qwen/Qwen3.5-4B, preparada por el usuario JasonYANG170 para su ejecución sobre las NPU de Rockchip (RKLLM). El repositorio incluye exclusivamente la parte lingüística del modelo original: no incorpora codificador visual ni capacidades multimodales, y está orientado a texto en chino e inglés.

El paquete se publica en dos variantes de pesos según el SoC objetivo: RK3576 con cuantización W4A16 G128 (3,55 GB) y RK3588 con W8A8 (5,53 GB). Ambas se exportan con RKLLM-Toolkit 2.0.0 y se acompañan de runtime Linux ARM64, scripts de verificación y un script de chat de un solo turno. El objetivo declarado es la inferencia local sin conexión, sin PyTorch y sin reconversión en la placa.

Su relevancia radica en que permite desplegar un modelo de 4.000 millones de parámetros sobre hardware embebido de bajo consumo, con un contexto máximo de 2.048 tokens y plantilla de no razonamiento. Es, por tanto, una opción para prototipos de IA en el borde (edge) sobre placas RK3576 y RK3588, siempre que se asuman las restricciones de contexto y la ausencia de validación en hardware real por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-4B; exportado como Qwen3_5ForCausalLM a RKLLM) |
| Parametros totales | 4B (según identificador del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | W4A16 G128 (RK3576) y W8A8 (RK3588) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (pesos del modelo); runtime con licencia de Rockchip |
| Formato de pesos | RKLLM (.rkllm) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base Qwen3.5-4B; únicamente indica que la exportación a RKLLM se realiza sobre la clase Qwen3_5ForCausalLM. El proceso de conversión emplea RKLLM-Toolkit 2.0.0 y verifica los fragmentos del modelo fuente mediante SHA-256 oficiales del repositorio de origen.

La cuantización difiere por plataforma. Para RK3576 se aplica cuantización de pesos con nivel de optimización 0. Para RK3588 se usa nivel de optimización 1 junto con un pequeño conjunto de calibración en chino e inglés incluido en el repositorio (conversion/calibration.json), con parámetros de cuantización «normal» y sin ajuste fino posterior. El autor advierte de que el conjunto de calibración está sesgado hacia prompts de ingeniería e ilustración, y que la precisión en tareas generales no ha sido evaluada. No se mencionan datos de pretraining, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO.

## Capacidades

- Generación de texto en chino e inglés.
- Preguntas y respuestas de un solo turno; cada llamada se trata como una conversación independiente.
- Resumen de texto y generación de prompts, según el caso de uso declarado por el autor.
- Ejecución completamente local sin conexión a red, sin PyTorch y sin reconversión en la placa.
- Longitud de generación configurable: 192 tokens por defecto, hasta un máximo de 1024 con `--max-tokens`.
- Plantilla de no razonamiento (no thinking), por lo que no se documenta modo de razonamiento explícito.
- No incluye codificador visual ni capacidades multimodales.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multietapa.

## Casos de uso

- Asistente local de preguntas y respuestas en chino o inglés sobre la propia placa RK3588/RK3576: el modelo carga en la NPU y responde sin conexión, lo que resulta adecuado para entornos sin acceso a red o con requisitos de privacidad.
- Resumen de informes técnicos breves: con un contexto de 2048 tokens, encaja en resúmenes de documentos cortos, actas o registros de ingeniería generados en el propio dispositivo.
- Generación de prompts para herramientas de ilustración o de ingeniería: el autor menciona explícitamente este uso, y la calibración del modelo W8A8 está orientada a prompts de ese dominio.
- Asistencia en paneles HMI industriales: la inferencia en NPU de bajo consumo permite incorporar un chat de texto en dispositivos con pantalla y sin GPU dedicada, siempre que las interacciones sean de un solo turno.
- Prototipado de sistemas de borde en laboratorio: los scripts `verify.py` y `rk_chat.py` permiten comprobar la carga de pesos y el funcionamiento básico del runtime ARM64 antes de integrar el modelo en una aplicación mayor.
- Clasificación o etiquetado de texto corto asistido por LLM: mediante prompts cerrados y salidas limitadas a pocos tokens, se puede usar el modelo como generador de etiquetas o respuestas estructuradas en un pipeline local, sin función de tool calling nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se han evaluado la precisión en tareas generales, la inferencia, el rendimiento ni el consumo de memoria sobre placas físicas; solo se han comprobado las exportaciones, las cabeceras de archivo, las marcas de versión, el manifiesto SHA-256 y la carga de bibliotecas dinámicas en un entorno ARM64 emulado.

## Requisitos de hardware

- Tamaño de descarga de pesos: 3,55 GB para RK3576 (W4A16 G128) y 5,53 GB para RK3588 (W8A8). El tamaño del repositorio completo es de 9,1 GB.
- El tamaño de los pesos es solo el volumen de descarga; en ejecución se necesita además memoria de caché y memoria de trabajo, por lo que el autor recomienda no ejecutar el modelo si la memoria disponible es inferior al tamaño del archivo.
- Plataforma de destino: Linux ARM64 de 64 bits, preferentemente Debian 12 o compatible, con controlador RKNPU adaptado por el fabricante de la placa, Python 3.9 o superior, libstdc++6 y libgomp1.
- NPU utilizada: 2 núcleos en RK3576 y 3 núcleos en RK3588.
- Debe verificarse el permiso de acceso a los dispositivos NPU (por ejemplo, /dev/dri).
- No se indican GPU recomendadas: el despliegue está pensado para NPU Rockchip, no para GPU de escritorio o servidor.
- Opciones de despliegue: runtime RKLLM proporcionado en el repositorio (librkllmrt.so), RKLLM-Toolkit 2.0.0 para conversión y los scripts incluidos `verify.py` y `rk_chat.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no hay mediciones sobre hardware real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RKLLM (este) | 4B | 2048 tokens | RKLLM (.rkllm) para RK3576 y RK3588 | Apache-2.0 (pesos); runtime con licencia Rockchip | Repositorio Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| Qwen/Qwen3.5-4B | 4B | No disponible en la informacion | Pesos originales (no RKLLM) | No disponible en la informacion | Repositorio base enlazado por el autor |
| Otras conversiones RKLLM de modelos Qwen | No disponible | No disponible | RKLLM | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No hay validación en hardware real: el autor declara que no ha probado la inferencia, el rendimiento ni el consumo de memoria sobre placas físicas RK3576 o RK3588. La única comprobación de ejecución se hizo en un entorno ARM64 emulado.
- Precisión no evaluada en tareas generales: la cuantización W8A8 de RK3588 se calibró con un conjunto pequeño y sesgado hacia prompts de ingeniería e ilustración, por lo que el comportamiento fuera de ese dominio es incierto.
- Contexto reducido a 2048 tokens y salida limitada a 1024 tokens como máximo, lo que descarta tareas que requieran documentos largos o razonamiento extenso.
- Conversaciones de un solo turno: cada llamada es una conversación independiente; no hay gestión de historial multi-turno en los scripts proporcionados.
- Solo texto en chino e inglés; no hay capacidades multimodales ni otros idiomas documentados.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de error.
- Restricciones de licencia mixtas: los pesos y el modelo base son Apache-2.0, pero las cabeceras de Rockchip y la biblioteca librkllmrt.so se rigen por la licencia de Rockchip incluida en el repositorio; conviene revisarla antes de redistribuir el runtime en un producto.
- Compatibilidad de versiones: el repositorio está exportado con RKLLM-Toolkit 2.0.0 y el autor advierte de que no deben sobrescribirse archivos 2.0 con bibliotecas 1.x; además, se debe conservar la estructura de directorios de runtime.
- Requisito de memoria: si la memoria disponible es inferior al tamaño del archivo de pesos, la carga puede fallar; el autor recomienda modelos más pequeños o dispositivos con más memoria en ese caso.
- Estado del repositorio: sin descargas ni likes en el momento de la consulta, y última actualización el mismo día de su creación, lo que indica un artefacto recién publicado y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-4B-RKLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- RKLLM-Toolkit 2.0.0 (airockchip/rknn-llm): https://github.com/airockchip/rknn-llm
- Licencia del modelo: https://huggingface.co/JasonYANG170/Qwen3.5-4B-RKLLM/blob/main/LICENSE
- Licencia de Rockchip para el runtime: https://huggingface.co/JasonYANG170/Qwen3.5-4B-RKLLM/blob/main/licenses/RKLLM.txt
- Manifiesto SHA-256 de la release: https://huggingface.co/JasonYANG170/Qwen3.5-4B-RKLLM/blob/main/release-manifest.json
- Conjunto de calibración: https://huggingface.co/JasonYANG170/Qwen3.5-4B-RKLLM/blob/main/conversion/calibration.json
