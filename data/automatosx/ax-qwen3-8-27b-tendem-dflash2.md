# AutomatosX/AX-Qwen3.8-27B-Tendem-DFlash2

## Resumen

AX-Qwen3.8-27B-Tendem-DFlash2 es un modelo borrador (*draft model*) para decodificación especulativa sobre el modelo objetivo Qwen 3.8 27B. Lo desarrolla AutomatosX como un ajuste fino del borrador público DFlash 2 de z-lab, específicamente adaptado para la ruta de árbol del motor AX Engine for SGLang. No es un modelo de chat autónomo: su función es proponer bloques de 16 tokens que el modelo objetivo verifica, acelerando la generación sin alterar las respuestas finales.

El checkpoint conserva la arquitectura y el `config.json` del borrador público; solo cambia el archivo `model.safetensors`. Con 1.924.404.480 parámetros reales (3,85 GB en disco, 3,7 GB en GPU), se sirve junto al pack NVFP4 del objetivo (20,1 GB), de modo que ambos caben en una GPU profesional. Su relevancia radica en que mejora la tasa de aceptación de tokens en código y matemáticas, con ganancias medidas de entre +3,5 % y +6,1 % en throughput frente al borrador público.

La licencia es Apache 2.0 y el formato de pesos es safetensors, integrable mediante transformers y el wheel propietario de AX Engine (que incluye SGLang 0.5.23). Está pensado para despliegues en producción con SGLang y la API compatible con OpenAI del motor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificación especulativa (bloques de 16 tokens, verificados por el modelo objetivo) |
| Parámetros totales | 1.924.404.480 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | safetensors en precisión original; existe una copia experimental NVFP4 (AutomatosX/AX-Qwen3.8-27B-Tendem-DFlash2-NVFP4) que no carga en SGLang estándar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3,85 GB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa que propone bloques de 16 tokens; el modelo objetivo (Qwen 3.8 27B en pack NVFP4 de RadixArk) verifica cada propuesta y decide la salida. La arquitectura y el `config.json` son idénticos al borrador público DFlash 2 de z-lab, del que este checkpoint es un ajuste fino. La innovación está en el entrenamiento: AutomatosX lo adaptó para la ruta de árbol (*lattice tree* de 32 nodos con bloques de 16) del motor AX Engine for SGLang, de modo que el borrador propone candidatos alineados con el árbol de verificación del motor.

El ajuste se realizó sobre el borrador público y se evaluó con dos semillas de entrenamiento distintas (B16L42 y B16L43) y una variante (B16P42). No se detallan el número de tokens de entrenamiento ni la composición del dataset. Las mediciones se hicieron en hosts RTX PRO 6000 alquilados, con decodificación greedy y *thinking* desactivado, sobre 200 prompts que no se usaron para seleccionar el borrador (60 problemas MBPP de train, 60 de GSM8K de test y 80 primeros turnos de UltraChat de test).

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa: propone bloques de 16 tokens que el modelo objetivo verifica.
- Aceleración de inferencia en código y matemáticas: mayor tasa de tokens aceptados por ronda de verificación (6,50 frente a 6,04 en código; 9,92 frente a 9,41 en matemáticas en el primer host).
- Integración con SGLang mediante el algoritmo `FC1_DFLASH_TREE` y el motor AX Engine for SGLang.
- Compatibilidad con la API OpenAI del motor (endpoint `/v1/chat/completions`).
- Soporte de *thinking* desactivable mediante `chat_template_kwargs` (enable_thinking).
- No es un modelo de propósito general: no responde directamente al usuario, sino que acelera al modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia: desplegado junto al objetivo NVFP4 en SGLang, reduce el tiempo por token en peticiones greedy con *thinking* desactivado, adecuado para asistentes conversacionales en producción.
- Generación de código en pipelines de CI/CD: la mayor tasa de aceptación en código (6,50 tokens por verificación) acelera la síntesis de funciones y parches en herramientas de desarrollo.
- Razonamiento matemático interactivo: con 9,92 tokens aceptados por ronda en matemáticas, mejora el throughput en asistentes de resolución de problemas paso a paso.
- Evaluación comparativa de borradores: sirve como referencia para medir el impacto de un ajuste fino sobre el borrador público DFlash 2 en el mismo hardware y sesión.
- Despliegue en una sola GPU profesional: los 3,7 GB del borrador más los 20,1 GB del objetivo caben en una RTX PRO 6000, permitiendo servir el modelo completo en un único nodo.
- Investigación en decodificación especulativa: la variante NVFP4 experimental permite estudiar el efecto de la cuantización de 4 bits en la tasa de aceptación, aunque no carga en SGLang estándar.
- Benchmarking de motores de inferencia: útil para validar la ruta de árbol de AX Engine frente a decodificación directa (57,1 tok/s) con métricas reproducibles por familia de prompts.

## Benchmarks y rendimiento

Resultados de desarrollo en hosts RTX PRO 6000, árbol de 32 nodos con bloques de 16, pack NVFP4 del objetivo, greedy, *thinking* desactivado, 256 tokens de salida por prompt.

Segundo holdout, primer host:

| Borrador | tok/s | Sobre el borrador público | Tokens por verificación (código, matemáticas, chat) |
|---|---:|---:|---|
| DFlash2 público | 234,8 | — | 6,04; 9,41; 4,30 |
| Este borrador (B16L42) | 243,0 | ×1,035 (0,999–1,071) | 6,50; 9,92; 4,37 |
| B16L43 | 235,6 | ×1,004 (0,974–1,034) | 5,83; 10,14; 4,31 |
| B16P42 | 243,0 | ×1,035 (1,001–1,070) | 6,13; 10,28; 4,44 |

Segundo holdout, segundo host:

| Borrador | tok/s | Sobre el borrador público | Tokens por verificación (código, matemáticas, chat) |
|---|---:|---:|---|
| DFlash2 público | 238,7 | — | 5,49; 9,28; 4,34 |
| Este borrador (B16L42) | 252,7 | ×1,059 (1,025–1,093) | 6,14; 10,13; no disponible |

Otros datos: decodificación directa del pack en la misma sesión, 57,1 tok/s; peticiones cuyos 256 tokens coinciden con decodificación directa, 4 de 200 (borrador público) y 1 de 200 (este borrador). Problemas de tarea superados de 921: 845 y 850 en dos hosts; decodificación directa, 845. Con cuatro y ocho peticiones, +5,8 % y +6,1 % respectivamente.

## Requisitos de hardware

- VRAM: 3,7 GB para el borrador más 20,1 GB para el pack NVFP4 del objetivo, más las cachés del servidor (consultar la tabla de memoria GPU del motor).
- GPU medidas: NVIDIA RTX PRO 6000. El motor exige una GPU soportada con controlador CUDA 13.
- Entorno: Linux, Python 3.11 o 3.12.
- Despliegue: AX Engine for SGLang 0.6.4 (incluye SGLang 0.5.23), lanzador `ax-engine-sglang serve` con `--speculative-algorithm FC1_DFLASH_TREE` y `--speculative-num-draft-tokens 16`.
- Throughput medido: 243,0 y 252,7 tok/s con una petición en dos hosts; 234,8 y 238,7 tok/s con el borrador público; 57,1 tok/s en decodificación directa.
- La copia NVFP4 experimental no carga en SGLang estándar; este checkpoint es el predeterminado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AX-Qwen3.8-27B-Tendem-DFlash2) | 1.924.404.480 | no disponible | Borrador especulativo ajustado para árbol de 32 nodos | Apache 2.0 | Hugging Face, 805 descargas |
| z-lab/Qwen3.8-27B-DFlash2 (público) | no disponible | no disponible | Borrador especulativo de referencia | no disponible en la información | Hugging Face |
| RadixArk/Qwen3.8-27B-NVFP4 (objetivo) | 27B (nominal) | no disponible | Modelo objetivo verificado | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Los resultados son de desarrollo en hosts RTX PRO 6000 alquilados y no garantizan el rendimiento en otras GPU, motores, packs del objetivo, ajustes de muestreo o mezclas de prompts.
- La ruta de árbol no es idéntica token a token a la decodificación directa, ni con este borrador ni con el público; la métrica empleada es calidad de tarea, no flujo de tokens idéntico.
- La ganancia es de pocos puntos porcentuales y varía entre hosts del mismo modelo de GPU; parte del margen procede de la semilla de entrenamiento (la misma receta con otra semilla da +0,4 % a +2,6 %).
- Las mediciones son con temperatura 0 y *thinking* desactivado; el muestreo no se midió.
- El `config.json` compartido con el borrador público indica 8 tokens de borrador, pero el entrenamiento usó bloques de 16; hay que fijar `--speculative-num-draft-tokens 16`.
- No hay datos publicados sobre sesgos, alucinación o cobertura de idiomas; al no ser un modelo de chat, estos riesgos dependen del modelo objetivo.
- La copia NVFP4 experimental no carga en SGLang estándar.
- No se documentan el contexto máximo ni la composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3.8-27B-Tendem-DFlash2
- Borrador público base: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Pack NVFP4 del objetivo: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- Copia NVFP4 experimental del borrador: https://huggingface.co/AutomatosX/AX-Qwen3.8-27B-Tendem-DFlash2-NVFP4
- Motor AX Engine for SGLang: https://github.com/defai-digital/ax-engine-sglang
- Releases del motor: https://github.com/defai-digital/ax-engine-sglang/releases
- Plataformas soportadas: https://github.com/defai-digital/ax-engine-sglang#supported-platforms
- Tabla de memoria GPU: https://github.com/defai-digital/ax-engine-sglang#gpu-memory
- Repositorio AX Tendem: https://github.com/defai-digital/ax-tendem
