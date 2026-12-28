# Gorky117/edgebi-m2-aiforall

## Resumen

EdgeBI M2 es un adaptador PEFT LoRA publicado por el usuario Gorky117 sobre el modelo base Qwen/Qwen3.5-0.8B (revisión fijada `2fc06364715b967f1860aea9cf38778875588b17`). Su propósito es el prototipado de inteligencia de negocio (business intelligence) multilingüe en inglés, hindi y hinglish romanizado, orientado a un enfoque edge-first. El repositorio se distribuye como un research preview: no contiene los pesos base de Qwen, sino únicamente los pesos del adaptador y el código de integración de la aplicación.

El componente principal es un adaptador LoRA de rango 8 y alpha 16, entrenado mediante QLoRA con cuantización NF4 y continuado desde el adaptador M2.18C. La liberación F3 mantiene el adaptador sin cambios, mientras que la F4 añade una capa de integración en tiempo de ejecución en Python: un runtime híbrido que expone 57 operaciones con nombre sobre 44 capacidades de BI, con un router opcional basado en el modelo de lenguaje. El modelo puede proponer un nombre de herramienta, pero la ejecución es determinista y no ejecuta código ni SQL generados.

La relevancia actual es limitada pero específica: se trata de un ejemplo de adaptación LoRA de muy bajo coste (525 pasos de optimizador sobre 4.200 registros candidatos) para un dominio vertical concreto, con verificación de integridad del adaptador mediante SHA-256 (`1574220da2e92370654dfb5a1ce5a0a7dfa882c9840b409f5dde761ef53562e2`). No hay descargas ni likes registrados en el momento de la consulta y el tamaño del repositorio figura como 0.0 GB, lo que sugiere que el contenido puede no estar completamente subido o es de tamaño despreciable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer (modelo base Qwen/Qwen3.5-0.8B); LoRA de rango 8, alpha 16 |
| Parámetros totales | No disponible (el repositorio no contiene los pesos base; 0,8B en el modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Entrenamiento en NF4 QLoRA; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Inglés (en), hindi (hi) y hinglish romanizado (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); librería `peft` |

## Arquitectura y entrenamiento

El adaptador se entrenó como continuación del adaptador M2.18C (denominado F3) mediante QLoRA con cuantización NF4, rango 8 y alpha 16. El proceso consumió 4.200 registros candidatos de entrenamiento y 525 pasos de optimizador. Los datos consistieron en ejemplos sintéticos de BI, incluyendo casos de entrada faltante e instrucciones multilingües. No se redistribuyen el corpus de entrenamiento, benchmarks privados, claves de respuesta, credenciales ni checkpoints intermedios.

La innovación técnica no está en el adaptador en sí, sino en la capa híbrida F4: un runtime en Python que expone 57 operaciones con nombre cubriendo 44 capacidades de BI, más un router basado en el modelo de lenguaje (`F3Router`) que únicamente propone un nombre de herramienta. El ejecutor (`edgebi.hybrid.execute`) toma la entrada estructurada original, la valida y ejecuta el cálculo determinista, sin interpretar código ni SQL generados por el modelo. Las peticiones no soportadas o malformadas devuelven una revisión o solicitud de aclaración. El cargador de F3 verifica el SHA-256 del adaptador congelado y descarga el modelo base fijado por revisión. El runtime está pensado para CPU; el router experimental necesita PyTorch (versiones registradas en Kaggle: torch 2.11.0+cu130, transformers 5.20.2, peft 0.21.2) y Python 3.10+.

## Capacidades

- Generación de texto en inglés, hindi y hinglish romanizado, orientada a instrucciones de negocio.
- Enrutamiento de herramientas (tool calling) experimental: el modelo propone un nombre de operación entre las disponibles en el runtime.
- Ejecución determinista de cálculo de BI a través del runtime Python incluido (57 operaciones con nombre, 44 capacidades).
- Manejo de casos de entrada faltante con respuestas de revisión o aclaración.
- Cálculo de ejemplo verificado en la model card: `gross_profit` con revenue 50.000 y cogs 31.500 devuelve 18.500.
- No ejecuta código ni SQL generados; no se reclaman capacidades visuales de BI.
- No se documentan capacidades de visión, audio, razonamiento multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de asistentes de BI en inglés e hindi: el runtime permite exponer operaciones como `gross_profit` con entradas estructuradas y validación previa, adecuado para demos que no requieren un modelo grande.
- Enrutamiento de intenciones en lenguaje natural a operaciones de BI: el router F3 puede proponer el nombre de herramienta a partir de una frase del usuario, mientras que el ejecutor determinista realiza el cálculo, evitando errores numéricos del modelo.
- Despliegue en entornos con recursos limitados: el runtime está diseñado para CPU y el adaptador LoRA añade una sobrecarga mínima sobre un modelo base de 0,8B, lo que facilita prototipos en portátiles o dispositivos edge.
- Soporte multilingüe para mercados de India: la combinación de inglés, hindi y hinglish romanizado cubre consultas informales de negocio que un modelo solo en inglés no trataría bien.
- Pruebas de regresión de integración: el repositorio incluye 350 pruebas locales de regresión y mock-routing, útiles como base para pipelines de validación continua.
- Investigación sobre adaptación LoRA de bajo coste: compañeros de repetición y evaluación de QLoRA en dominios verticales con presupuestos computacionales reducidos.
- Educación y formación en BI: ejemplos deterministas reproducibles para enseñar cálculos de negocio con una interfaz en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única evidencia numérica aportada en la model card es condicional y de componente, no de precisión end-to-end del modelo de lenguaje:

| Evaluación | Resultado | Naturaleza |
|---|---|---|
| Pruebas unitarias del runtime (CPU histórico) | 352 pruebas superadas | Resultado histórico, no de F3 en vivo |
| Pruebas de regresión e integración F4 | 350 pruebas locales superadas | Regresión y mock-routing, no certificación en vivo |
| Diagnóstico de 513 filas de BI (inspección previa) | 198/198 casos numéricos y de datos correctos con la operación dada | Resultado condicional del motor determinista, no accuracy del LM |
| Aceptación de enrutamiento F3 en vivo sobre 513 filas | No verificado | Pendiente |
| Evaluación semántica independiente | No verificado | Pendiente |
| Fiabilidad con entradas faltantes | No verificado | Pendiente |
| No inferioridad de retención general | No verificado | Pendiente |

## Requisitos de hardware

- VRAM estimada para el runtime híbrido: no se especifica; el runtime determinista funciona en CPU.
- VRAM estimada para el router F3: depende del modelo base Qwen3.5-0.8B; no se proporcionan cifras concretas en la información disponible.
- GPU recomendadas: no disponibles. La model card únicamente documenta ejecución en CPU y una ejecución experimental del router en Kaggle con torch 2.11.0+cu130.
- Compatibilidad con GPU de consumo: plausible por el tamaño del modelo base (0,8B), pero no documentada.
- Opciones de despliegue: runtime Python propio (`edgebi.hybrid`, `edgebi.f3`), con dependencias `requirements.txt` (CPU) y `live-requirements.txt` (router). No se documenta integración directa con vLLM, llama.cpp, Ollama o TGI; una endpoint estándar de Hugging Face de text-generation no ejecuta las herramientas del runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables. La categoría más cercana serían otros adaptadores LoRA de Qwen3.5-0.8B para dominio BI, de los que no hay datos en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeBI M2 | Adaptador LoRA sobre Qwen3.5-0.8B | No disponible | Solo evidencia condicional (198/198 en motor determinista) | Apache-2.0 | HF, sin descargas registradas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La salida del adaptador F3 por sí sola puede ser incorrecta, incompleta o alucinada.
- El router por reglas tiene limitaciones explícitas; no se garantiza la extracción de entradas a partir de prosa arbitraria.
- Se requieren entradas estructuradas para el ejecutor determinista; no hay extracción libre de texto garantizada.
- El modelo no ejecuta código ni SQL generados por sí mismo; la ejecución depende del runtime Python incluido.
- No está destinado a decisiones operativas sin supervisión, asesoría legal o fiscal, aprobaciones autónomas ni usos críticos para la seguridad.
- No se reclaman certificación de producción ni capacidades visuales de BI.
- La aceptación de enrutamiento F3 en vivo, la evaluación semántica independiente, la fiabilidad ante entradas faltantes y la no inferioridad de retención general no están verificadas para F4.
- Los resultados de benchmark disponibles son evidencia de desarrollo o regresión, no resultados ciegos nuevos; las variantes lingüísticas comparten escenarios de negocio.
- La licencia Apache-2.0 queda sujeta a que el publicador confirme los derechos de redistribución.
- El repositorio no contiene los pesos base de Qwen y reporta un tamaño de 0.0 GB, por lo que la disponibilidad efectiva de los ficheros del adaptador debe comprobarse antes de usar.
- Estado de investigación (research preview) con 0 descargas y 0 likes en el momento de la consulta; el mantenimiento futuro no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Gorky117/edgebi-m2-aiforall
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B (revisión fijada `2fc06364715b967f1860aea9cf38778875588b17`)
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
