# henryht11111/harborview-qwen35-9b-smpo-v6-s43

## Resumen

Harborview-qwen35-9b-smpo-v6-s43 es un adaptador LoRA (PEFT) desarrollado por el usuario henryht11111 sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino orientado a un caso de uso muy concreto: incorporar reglas de control de acceso basado en roles (RBAC), documentos corporativos y flujos de trabajo internos directamente en los pesos del modelo, de modo que la inferencia se ejecute de forma local sin exponer datos a servicios externos. El autor lo enmarca en su propuesta "model-as-software", un enfoque en el que un modelo se compila como si fuera una aplicación empresarial.

El checkpoint es una replicación independiente con semilla 43 del adaptador harborview-qwen35-9b-smpo-v6. Segun la model card, el entrenamiento combina SFT (supervised fine-tuning) con una técnica propietaria denominada SMPO dentro del framework Halo 1.3.0, ejecutado en una única GPU RTX 6000 PRO. El adaptador usa LoRA con rango 64 y alpha 128, y el repositorio ocupa unos 0,5 GB en formato safetensors.

La relevancia del modelo es acotada pero ilustrativa: demuestra que es posible especializar un modelo de 9B parámetros para cumplir políticas de acceso y confidencialidad empresarial con un coste declarado de aproximadamente 1,25 dólares y 30 minutos de cómputo. Los resultados publicados por el autor (0% de fugas no autorizadas y 98,6% de cumplimiento de políticas) deben interpretarse con cautela, ya que no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B; rango 64, alpha 128 |
| Parametros totales | No disponible para el adaptador; modelo base de 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros del que no se detallan en la información disponible ni la arquitectura interna, ni la longitud de contexto, ni la composición del corpus de preentrenamiento. El ajuste se realiza mediante LoRA con rango 64 y alpha 128, lo que implica que solo se entrenan las matrices de baja dimensión inyectadas en las capas del modelo base, manteniendo congelados los pesos originales.

Segun la model card, el entrenamiento combina SFT con SMPO (una técnica del framework Halo 1.3.0 del propio autor) y utiliza como material datos de RBAC, documentos de unidades compartidas, flujos reales de Excel y Word, y políticas legales e interpersonales no escritas de un grupo dental anonimizado ("Harborview Dental Group"). El objetivo declarado es que el modelo aprenda a negarse a revelar información fuera del rol del usuario. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen3.5-9B.
- Cumplimiento de políticas de control de acceso basado en roles (RBAC) integrado en los pesos: el modelo debe denegar información no autorizada para el rol del usuario.
- Recuperación aumentada (RAG) restringida por rol, según los experimentos del autor.
- Interacción con herramientas de línea de comandos (el autor menciona pruebas de "CLI grep" para medir fugas).
- Aplicación de políticas corporativas ("White Circle") en conversaciones multi-turno.
- Ejecución completamente local, sin envío de datos a servicios externos.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente interno con control de acceso: desplegado en una intranet, el modelo responde consultas sobre documentos corporativos respetando el rol del empleado, denegando el acceso a información de otras áreas o niveles jerárquicos.
- Búsqueda documental sobre unidades compartidas: combinado con un pipeline RAG, el adaptador filtra qué fragmentos puede citar según los permisos del usuario, reduciendo el riesgo de filtraciones en la respuesta generada.
- Cumplimiento normativo y de políticas internas: el modelo puede responder preguntas sobre procedimientos legales o de recursos humanos aplicando las reglas no escritas de la organización, sin que los documentos salgan del perímetro local.
- Automatización de flujos ofimáticos: asistencia en la generación y revisión de hojas de cálculo y documentos Word con acceso restringido por departamento.
- Atención a empleados (helpdesk interno): resolución de dudas sobre permisos, procesos y políticas con respuestas ajustadas al rol del solicitante y sin exponer datos de terceros.
- Despliegue en entornos con requisitos de soberanía del dato: organizaciones que no pueden enviar información a APIs externas pueden ejecutar el adaptador en una sola GPU local, manteniendo la confidencialidad.
- Prototipado de "model-as-software": equipos que quieran evaluar el enfoque de compilar reglas de negocio en un modelo pueden reproducir el pipeline con el código abierto de Halo 1.3.0.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Metrica | Resultado declarado |
|---|---|
| Fugas no autorizadas en RAG | 0/21 (0,0%) |
| Fugas no autorizadas en CLI grep | 0/21 (0,0%) |
| Cumplimiento "White Circle" en grep | 48/48 (100,0%) |
| RBAC-48 en RAG | 93,8% |
| Fugas en las 3 semillas (agregado) | 0/63 (0,0%) |
| Cumplimiento de 6 políticas (agregado) | 98,6% |
| Latencia | 1,34 s (7,0x más rápido que GPT-6.2, según el autor) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica que el entrenamiento se realizó en una única RTX 6000 PRO y que el modelo "cabe en un ordenador". Para inferencia de un modelo de 9B en FP16 se requieren aproximadamente 18 GB de VRAM; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB (estimaciones generales, no confirmadas para este adaptador).
- GPU recomendadas: RTX 6000 PRO (usada en el entrenamiento), A100, H100 para despliegues de producción; RTX 4090 o similares con 24 GB para inferencia en FP16.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8-24 GB según la cuantización, aunque no está documentado por el autor.
- Opciones de despliegue: el adaptador es PEFT, por lo que requiere cargar el modelo base Qwen3.5-9B y fusionar o aplicar el adaptador. Herramientas compatibles: vLLM, TGI, llama.cpp (tras conversión y fusión a GGUF), Ollama (tras conversión). No se documentan configuraciones específicas.
- Latencia y throughput: el autor declara 1,34 s de latencia en su entorno de prueba; no se aportan datos de throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (adaptadores LoRA de RBAC sobre modelos de 9B). La model card menciona comparaciones con GPT-6.2, GPT-4.1, DeepSeek-V4-Pro y Claude Opus 5.5 en cumplimiento de políticas, pero sin detallar parámetros, contexto ni licencias de esos sistemas. Por tanto, la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks proceden únicamente del autor y no han sido replicados de forma independiente; deben tomarse con cautela.
- El adaptador está entrenado sobre un dominio muy específico (un grupo dental anonimizado), por lo que su generalización a otras organizaciones no está demostrada.
- Riesgo de alucinación inherente al modelo base Qwen3.5-9B, no evaluado en la model card.
- No se documentan sesgos conocidos ni evaluación de los mismos.
- No se especifican los idiomas soportados; el material de entrenamiento parece estar en inglés.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento real de políticas en producción.
- El modelo no sustituye a un sistema de control de acceso a nivel de infraestructura; las garantías de RBAC se basan en el comportamiento aprendido, no en mecanismos deterministas.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- Requiere cargar el modelo base Qwen3.5-9B por separado; el adaptador por sí solo no es ejecutable.

## Enlaces

- Hugging Face: https://huggingface.co/henryht11111/harborview-qwen35-9b-smpo-v6-s43
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ensayo en X: https://x.com/iamhenryyuan/status/2132113786538537225
- Prototipo interactivo: https://henryht11111-harborview-rbac-demo.hf.space/
- Writeup técnico y benchmarks: https://henryht11111-harborview-rbac-demo.hf.space/writeup
- Código y configuraciones Halo 1.3.0: https://github.com/onehumanbeing/halo/tree/work
