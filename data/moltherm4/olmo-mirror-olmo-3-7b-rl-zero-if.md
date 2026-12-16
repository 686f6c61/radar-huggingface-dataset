# moltherm4/olmo-mirror-olmo-3-7b-rl-zero-if

## Resumen

Olmo 3 7B RL-Zero IF es un modelo de lenguaje de 7.298.011.136 parámetros desarrollado por el Allen Institute for AI (Ai2), distribuido en el Hub bajo el identificador `moltherm4/olmo-mirror-olmo-3-7b-rl-zero-if` como réplica de `allenai/Olmo-3-7B-RL-Zero-IF`. Se trata de un ajuste fino del modelo base `allenai/Olmo-3-1025-7B` orientado a instrucciones (IF, *instruction following*) mediante la técnica RLVR (*Reinforcement Learning with Verifiable Rewards*), entrenado sobre el conjunto de datos `allenai/Dolci-RLZero-IF-7B`.

La familia RL-Zero es un conjunto experimental diseñado para la exploración científica del entrenamiento con RLVR, con variantes específicas para matemáticas, código, seguimiento de instrucciones, propósito general y una mezcla de todas ellas. El modelo emplea una arquitectura transformer autorregresiva, soporta la librería `transformers` a partir de la versión 4.57.0 y se publica bajo licencia Apache 2.0.

Su relevancia radica en que Ai2 libera código, checkpoints y detalles de entrenamiento asociados a la familia Olmo 3, lo que permite reproducir y estudiar el efecto del RLVR sobre un modelo de 7B parámetros con fines de investigación y educación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresiva |
| Parametros totales | 7.298.011.136 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; se menciona carga en 8 bits con bitsandbytes y `torch.float16` como ejemplo de inferencia |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de 7.298.011.136 parámetros, derivado del checkpoint base `allenai/Olmo-3-1025-7B`. La familia Olmo 3 se preentrena sobre el conjunto de datos Dolma 3 y se postentrena sobre los conjuntos Dolci. En el caso concreto de esta variante RL-Zero IF, el postentrenamiento se realiza mediante RLVR sobre el dataset `allenai/Dolci-RLZero-IF-7B`, orientado al seguimiento de instrucciones.

La familia RL-Zero se presenta como un conjunto experimental para la exploración científica del entrenamiento con RLVR, con variantes separadas por dominio (Math, Code, IF, General y Mix) que comparten el mismo modelo base. La model card indica que los modelos Olmo 3 se distribuyen en variantes Instruct y Think, y que el razonamiento de cadena larga (*long chain-of-thought*) mejora tareas de razonamiento como matemáticas y programación; no se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas adicionales de SFT o DPO en esta variante concreta.

## Capacidades

- Generación de texto autorregresiva en inglés.
- Seguimiento de instrucciones (IF), objetivo principal del ajuste RLVR de esta variante.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento y resolución de problemas, según la descripción general de la familia Olmo 3 (que incluye variantes Think con cadena de pensamiento larga).
- Capacidades de matemáticas y código atribuidas a la familia Olmo 3 en su conjunto, aunque esta variante concreta está especializada en IF.
- Compatibilidad con la librería `transformers` (>= 4.57.0) y con el pipeline `text-generation`.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento con etiquetas think para esta variante específica.

## Casos de uso

- **Investigación sobre RLVR**: el modelo está pensado como herramienta científica para estudiar el efecto del aprendizaje por refuerzo con recompensas verificables en el seguimiento de instrucciones, comparando esta variante IF con las variantes Math, Code, General y Mix de la misma familia.
- **Evaluación comparativa de ajustes por dominio**: al compartir modelo base con el resto de la familia RL-Zero, permite aislar el impacto del dataset `Dolci-RLZero-IF-7B` frente a otros dominios en tareas de instrucción.
- **Generación de texto en inglés en entornos de investigación**: uso con `AutoModelForCausalLM` y `AutoTokenizer` de `transformers` para experimentos de generación con muestreo (`top_k`, `top_p`) y control de longitud.
- **Ajuste fino posterior**: la model card recomienda fine-tuning desde el checkpoint final o desde el modelo base usando el repositorio `open-instruct` de Ai2, con scripts específicos para Olmo 3 (`rlvr_script.sh`).
- **Reproducción de pipelines de postentrenamiento**: al liberarse código, checkpoints y detalles de entrenamiento, el modelo sirve para reproducir y auditar el proceso de RLVR en un modelo de 7B.
- **Prototipado educativo**: uso en cursos y talleres sobre modelos de lenguaje abiertos, al estar bajo licencia Apache 2.0 y con guías de uso responsable publicadas por Ai2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en `float16` (aproximadamente 14,6 GB de pesos, coherente con el tamaño del repositorio de 14,6 GB), se requiere del orden de 16 GB de VRAM o más para cargar el modelo completo; con carga en 8 bits mediante `bitsandbytes` (mencionada en la model card) el requisito se reduce aproximadamente a la mitad.
- **GPU recomendadas**: no se especifican en la información disponible; por tamaño, el modelo es apto para GPU de 24 GB o superiores (por ejemplo, series RTX 4090 o A100/H100) en precisión completa o media.
- **Compatibilidad con GPU de consumo**: no confirmada en la información disponible; el tamaño de pesos en `float16` supera los 16 GB, por lo que cabría en GPU de consumo de 24 GB y requeriría cuantización para GPU de 16 GB o menos.
- **Opciones de despliegue**: la model card documenta inferencia con `transformers` (>= 4.57.0) y cuantización en 8 bits con `bitsandbytes`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo 3 7B RL-Zero IF (este) | 7.298.011.136 | No disponible | RLVR para seguimiento de instrucciones | Apache 2.0 | Hugging Face (`moltherm4/olmo-mirror-olmo-3-7b-rl-zero-if`) |
| Olmo 3 7B RL-Zero Math | No disponible | No disponible | RLVR para matematicas | Apache 2.0 | Hugging Face (`allenai/Olmo-3-7B-RLZero-Math`) |
| Olmo 3 7B RL-Zero Code | No disponible | No disponible | RLVR para codigo | Apache 2.0 | Hugging Face (`allenai/Olmo-3-7B-RLZero-Code`) |
| Olmo 3 7B RL-Zero General | No disponible | No disponible | RLVR de proposito general | Apache 2.0 | Hugging Face (`allenai/Olmo-3-7B-RLZero-General`) |
| Olmo 3 7B RL-Zero Mix | No disponible | No disponible | RLVR con mezcla de dominios | Apache 2.0 | Hugging Face (`allenai/Olmo-3-7B-RL-Zero-Mix`) |
| Olmo 3 7B Instruct | No disponible | No disponible | SFT + DPO + RLVR para instrucciones | Apache 2.0 | Hugging Face (`allenai/Olmo-3-7B-Instruct`) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- **Idioma**: el modelo está declarado únicamente para inglés (`en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- **Naturaleza experimental**: la familia RL-Zero se describe como un conjunto experimental para exploración científica del RLVR, no como un modelo de producción.
- **Riesgo de alucinación**: no se documenta en la información disponible una evaluación específica de tasas de alucinación; al ser un modelo de 7B sin datos de benchmarks publicados, debe asumirse un riesgo no cuantificado.
- **Sesgos**: no se detallan sesgos conocidos en la información disponible; Ai2 remite a sus guías de uso responsable.
- **Licencia**: Apache 2.0 permite uso comercial, pero la model card indica que el modelo está destinado a investigación y educación conforme a las guías de uso responsable de Ai2.
- **Contexto**: la longitud de contexto no está disponible, lo que impide planificar despliegues que dependan de ventanas largas.
- **Cuantización**: la model card advierte de que el modelo cuantizado es más sensible a los tipos de datos y a las operaciones CUDA, y recomienda pasar las entradas directamente a CUDA.
- **Repositorio espejo**: el identificador publicado (`moltherm4/olmo-mirror-olmo-3-7b-rl-zero-if`) tiene 4 descargas y 0 likes, y es una réplica de `allenai/Olmo-3-7B-RLZero-IF`; conviene verificar la integridad de los pesos frente al repositorio original de Ai2.
- **Dependencia de versión**: requiere `transformers` 4.57.0 o superior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moltherm4/olmo-mirror-olmo-3-7b-rl-zero-if
- Modelo original de Ai2: https://huggingface.co/allenai/Olmo-3-7B-RLZero-IF
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-RLZero-IF-7B
- Repositorio de fine-tuning (open-instruct): https://github.com/allenai/open-instruct
- Guías de uso responsable de Ai2: https://allenai.org/responsible-use
- Articulo referenciado en metadatos (arxiv:2512.13961): https://arxiv.org/abs/2512.13961
