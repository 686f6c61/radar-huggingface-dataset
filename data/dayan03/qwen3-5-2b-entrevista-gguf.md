# Dayan03/Qwen3.5-2B-entrevista-GGUF

## Resumen

Qwen3.5-2B-entrevista-GGUF es un ajuste fino del modelo Qwen/Qwen3.5-2B publicado por el usuario Dayan03. Se trata de un modelo especializado, no de propósito general: conduce una entrevista en castellano para describir una situación tabular (listas, datos que se escriben o se calculan, avisos) y transformarla en una descripción en el lenguaje del proyecto Horario, del que se derivan un libro de Excel, una página web y un texto.

El ajuste se realizó mediante un adaptador LoRA con rango 32, entrenado con aproximadamente 8.100 preguntas de la entrevista, posteriormente fusionado al modelo base y convertido a GGUF con cuantización Q8_0 mediante llama.cpp build b11541. El modelo resultante ocupa unos 2 GB en el repositorio y funciona en CPU con aproximadamente 3 GB de RAM.

Su relevancia es acotada: no está pensado para conversación abierta ni para tareas generales de razonamiento. Responde a preguntas cerradas planteadas por el programa de la entrevista (selección de opciones de menú, rellenado de JSON) y requiere ese programa para ser útil. El modelo base cuenta con 1.881.825.088 parámetros según los safetensors publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B), ajustado con LoRA r=32 y fusionado |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue (`-c 8192`) |
| Tipos de cuantizacion | GGUF Q8_0 |
| Idiomas soportados | es (castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 2,0 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Herramienta de conversion | llama.cpp b11541 |
| Datos de entrenamiento | ~8.100 preguntas de la entrevista (LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 1,88 mil millones de parámetros. Sobre él se aplicó un adaptador LoRA de rango 32 entrenado con unas 8.100 preguntas del flujo de entrevista del proyecto Horario. Posteriormente el adaptador se fusionó con los pesos del modelo base y el conjunto se convirtió a formato GGUF con cuantización Q8_0 usando llama.cpp build b11541.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card no documenta innovaciones arquitectónicas adicionales más allá del ajuste LoRA y la conversión a GGUF para inferencia en CPU.

## Capacidades

- Generación de respuestas a preguntas cerradas de una entrevista guiada en castellano.
- Selección de opciones dentro de menús predefinidos por el programa de la entrevista.
- Rellenado de estructuras JSON con la descripción tabular recogida.
- Producción de una descripción en el lenguaje del proyecto Horario, a partir de la cual se generan un libro de Excel, una página web y un texto.
- Ejecución en CPU con requisitos de memoria reducidos (~3 GB de RAM).
- Integración con `llama-server` mediante descarga directa desde Hugging Face.
- No soporta tool calling general, agentes multi-paso, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Entrevista guiada para describir hojas de cálculo: el modelo conduce la secuencia de preguntas cerradas que definen listas, datos de entrada, datos calculados y avisos, y devuelve la descripción estructurada que el programa Horario consume.
- Generación automática de libros de Excel: a partir de la descripción tabular producida por el modelo, el proyecto Horario construye un libro de Excel con las hojas, columnas y fórmulas correspondientes.
- Generación de páginas web de formularios: la descripción en el lenguaje del proyecto se transforma en una página web que reproduce la estructura tabular descrita durante la entrevista.
- Generación de documentación textual: el mismo resultado de la entrevista se convierte en un texto descriptivo de la situación tabular, útil como documentación del proyecto.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con unos 3 GB de RAM, puede integrarse en estaciones de trabajo modestas o servidores sin acelerador.
- Prototipado de asistentes de captura de requisitos: sirve como ejemplo de ajuste LoRA de bajo coste para convertir un cuestionario estructurado en una representación legible por máquina.
- Pruebas de integración con llama.cpp: el repositorio incluye un script `probar.sh` que descarga el modelo y levanta el servidor, útil para validar pipelines de entrevista en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario documentado; el modelo corre en CPU con aproximadamente 3 GB de RAM.
- GPU recomendadas: no disponible; el autor no documenta despliegue en GPU.
- Cabe en GPU de consumo: no disponible; el formato GGUF Q8_0 de ~2 GB podría cargarse en GPUs con suficiente memoria, pero no se documenta.
- Opciones de despliegue: `llama-server` de llama.cpp (build b11541 o compatible), con el comando `llama-server -hf Dayan03/Qwen3.5-2B-entrevista-GGUF:Q8_0 -c 8192`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Dayan03/Qwen3.5-2B-entrevista-GGUF | ~1,88 mil millones | 8192 (ejemplo de despliegue) | Apache 2.0 | GGUF Q8_0 | Ajuste LoRA especializado en entrevista tabular en castellano |
| Qwen/Qwen3.5-2B | ~1,88 mil millones | no disponible en esta ficha | Apache 2.0 | safetensors (y otras conversiones) | Modelo base de propósito general |
| Otros ajustes LoRA de Qwen3.5-2B | ~1,88 mil millones | no disponible | según autor | GGUF / safetensors | Especializaciones por dominio |

La comparación con alternativas de la misma categoría (asistentes de captura de requisitos o modelos pequeños en castellano) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de conversación general: solo responde a las preguntas cerradas del programa de la entrevista y necesita ese programa para ser útil.
- Riesgo de alucinación en preguntas fuera del dominio de la entrevista o con formatos distintos a los vistos en el entrenamiento.
- Limitación de idioma: solo se declara soporte para castellano (`es`).
- Contexto de trabajo documentado de 8192 tokens; no se especifica el contexto nativo del modelo base.
- El dataset de ajuste es reducido (~8.100 preguntas) y específico del proyecto Horario, lo que limita su generalización a otras herramientas.
- Licencia Apache 2.0, igual que el modelo base, por lo que el uso comercial está permitido con las condiciones habituales de atribución.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan evaluaciones de sesgo, robustez ni seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dayan03/Qwen3.5-2B-entrevista-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto Horario: https://github.com/DayanCabrera2003/Horario
- llama.cpp: https://github.com/ggml-org/llama.cpp
