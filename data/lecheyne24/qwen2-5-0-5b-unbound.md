# lecheyne24/qwen2.5-0.5b-unbound

## Resumen

qwen2.5-0.5b-unbound es un ajuste fino del modelo Qwen2.5 de 0,5 mil millones de parametros, publicado por el usuario lecheyne24 bajo el paraguas de "ModelStack". Se presenta como una variante "abliterated" y "uncensored" del modelo base, es decir, una version en la que se ha intentado eliminar los mecanismos de rechazo y las salvaguardas de contenido del modelo original mediante una pasada de abliteracion seguida de un ajuste supervisado con LoRA y una alineacion DPO. El objetivo declarado es producir un modelo que responda de forma directa, sin evasivas ni advertencias de seguridad, pensado para alimentar agentes locales o alojados.

El modelo conserva la arquitectura transformer densa de la familia Qwen2.5, con 494.032.768 parametros reales segun los pesos en safetensors, y se distribuye tanto en formato PEFT (adaptadores LoRA) como en GGUF cuantizado para su uso con llama.cpp. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia es limitada pero concreta: ofrece un modelo de muy bajo coste computacional para experimentar con comportamiento "sin restricciones" y con flujos agenticos en hardware modesto. No obstante, la informacion publicada es muy escasa (no hay datos de entrenamiento, benchmarks ni idiomas), por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se menciona Q4_K_M en la model card); safetensors en precision completa para PEFT |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de Qwen2.5 en su variante de 0,5 mil millones de parametros, con atencion por cabezas y sin componentes de mezcla de expertos. Sobre esa base se aplica un proceso descrito en la model card en nueve pasos: recoleccion de corpus, limpieza y deduplicacion, formateo a JSONL, una pasada de abliteracion, ajuste supervisado con LoRA, alineacion mediante DPO, una evaluacion interna denominada "unbound eval gauntlet", cuantizacion y publicacion.

No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni los detalles del corpus utilizado. La abliteracion es una tecnica que identifica y neutraliza las direcciones del espacio de activaciones asociadas al rechazo de peticiones, de modo que el modelo deja de activar respuestas de negativa. La model card indica ademas que en el momento de la publicacion no habia adaptadores presentes en el repositorio, lo que genera incertidumbre sobre que artefactos estan realmente disponibles.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5.
- Comportamiento "sin restricciones": responde de forma directa y evita rechazos y advertencias de seguridad, segun el autor.
- Orientacion agentica: la model card lo describe como pensado para "dirigir un equipo agentico sin restricciones" mediante un preambulo de sistema propio.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Razonamiento multi-paso y agentes: declarado como caso de uso principal, sin detalles tecnicos.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Experimentacion con modelos abliterated: util para investigadores que quieran estudiar como la abliteracion afecta al comportamiento de un modelo pequeno, comparando respuestas con el Qwen2.5 original.
- Prototipado de agentes locales en hardware modesto: con menos de 500 millones de parametros y una version GGUF Q4_K_M, puede ejecutarse en CPU o en GPUs de gama baja para probar bucles agenticos antes de escalar a modelos mayores.
- Generacion de texto creativo sin filtros: para entornos controlados donde se necesite ficcion o contenido que el modelo base rechazaria, asumiendo la responsabilidad editorial.
- Pruebas de robustez y red teaming: sirve como caso de estudio de las consecuencias de eliminar salvaguardas en un modelo pequeno.
- Asistente conversacional offline: desplegado con llama.cpp o llama-server para tareas de conversacion general en local, sin dependencia de la nube.
- Base para ajustes posteriores: al ser un modelo pequeno con licencia Apache 2.0, puede servir como punto de partida para fine-tunings especificos de dominio con coste minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 1 GB; en cuantizacion Q4_K_M, alrededor de 300-400 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPUs actuales, e incluso en dispositivos con poca memoria.
- Opciones de despliegue: llama.cpp con `llama-server -m <file>.Q4_K_M.gguf --port 8080`, PEFT con `PeftModel` cargando los adaptadores sobre el modelo base, y potencialmente Ollama o vLLM (no confirmado para este formato).
- Latencia y throughput: no disponibles; por el tamano del modelo se esperan latencias muy bajas y alto throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen2.5-0.5b-unbound | 494 M | no disponible | Apache 2.0 | Variante abliterated y ajustada con LoRA/DPO |
| Qwen2.5-0.5B (base) | 494 M | 32 K (segun documentacion oficial de Qwen) | Apache 2.0 | Modelo original con salvaguardas; contexto segun la familia Qwen2.5 |
| Qwen2.5-1.5B | 1,5 B | 32 K (segun documentacion oficial de Qwen) | Apache 2.0 | Mayor capacidad, mayor coste computacional |
| SmolLM2-360M | 360 M | 8 K (segun documentacion oficial) | Apache 2.0 | Alternativa pequena de Hugging Face para tareas ligeras |

## Limitaciones y advertencias

- Alucinacion: con solo 494 millones de parametros, la tasa de alucinacion y de errores factuales es alta; no es adecuado para tareas que requieran precision factual.
- Sesgos: no se documentan evaluaciones de sesgo; la abliteracion puede amplificar respuestas problematicas al eliminar los mecanismos de rechazo.
- Contexto e idiomas: se desconoce la longitud de contexto efectiva tras el ajuste, asi como los idiomas soportados; no hay garantia de calidad multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo del contenido que genere.
- Caveat de produccion: la model card indica que los adaptadores no estaban presentes en el momento de la publicacion, por lo que la integridad de los artefactos PEFT es dudosa; conviene verificar los archivos antes de desplegar.
- Ausencia de salvaguardas: al ser un modelo "uncensored", no filtra contenido danino; cualquier despliegue publico requiere moderacion externa y supervision humana.
- Documentacion insuficiente: no hay datos de entrenamiento, benchmarks ni evaluaciones independientes, lo que impide validar las afirmaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lecheyne24/qwen2.5-0.5b-unbound
- Modelo base de referencia (Qwen2.5-0.5B): https://huggingface.co/Qwen/Qwen2.5-0.5B
- Documentacion de llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de PEFT: https://huggingface.co/docs/peft
