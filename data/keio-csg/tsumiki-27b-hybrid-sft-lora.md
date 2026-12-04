# keio-csg/tsumiki-27b-hybrid-sft-lora

## Resumen

TSUMIKI-27B Hybrid Thinking SFT es un adaptador LoRA sobre el modelo denso Qwen/Qwen3.8-27B, desarrollado por el grupo Keio-CSG (Kentaro Yoshioka, Universidad de Keio) para la generación de layouts de circuitos integrados analógicos y de señal mixta sobre el PDK abierto SkyWater SKY130 de 1,8 V. El adaptador se entrena exclusivamente con topologías construidas internamente y verificadas con Magic DRC, Netgen LVS y ngspice, sin datos de PDK propietarios ni salidas de modelos cerrados.

El modelo resuelve un problema concreto: la imposibilidad de usar LLMs en flujos de diseño analógico dentro del perímetro de confidencialidad de una fundición ("foundry firewall"), donde no se pueden enviar datos a APIs cerradas. Al ser pesos abiertos con licencia Apache-2.0 y ejecutarse en local, permite integrar generación y reparación de layouts en pipelines EDA internos.

Técnicamente es un adaptador LoRA de rango 32 y alpha 64 con dropout 0,05 sobre un transformer denso de 27B parámetros. El entrenamiento combina generación directa en un solo paso (modo no-thinking) con trazas concisas de reparación guiadas por realimentación del verificador, usando etiquetas think. El repositorio ocupa 0,6 GB y la librería de despliegue es PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B) con adaptador LoRA |
| Parametros totales | 27B en el modelo base; adaptador LoRA r=32, alpha=64, dropout=0,05 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (configuración de despliegue en vLLM indicada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros. El LoRA emplea rango 32, alpha 64 y dropout 0,05, lo que supone un ajuste de bajo rango sobre las capas del modelo base sin modificar sus pesos originales. El contexto de despliegue documentado es de 16.384 tokens.

El entrenamiento se restringe a circuitos analógicos y de señal mixta SKY130 1,8 V construidos en el propio grupo y validados con Magic DRC, Netgen LVS y ngspice. La model card declara explícitamente que no se usaron datos de PDK propietarios ni salidas de modelos cerrados. La estrategia de SFT híbrida combina generación directa en un único paso (modo no-thinking) con trazas breves de reparación guiadas por la realimentación del verificador, delimitadas con etiquetas think. Las trayectorias de entrenamiento no se redistribuyen; solo se publican el compilador de la API TSUMIKI v1.0, el verificador basado en GDS y el conjunto de 189 tareas de evaluación.

## Capacidades

- Generación de código y layouts de circuitos analógicos sobre el PDK SkyWater SKY130 1,8 V.
- Generación en un solo paso (modo no-thinking) para topologías sencillas.
- Reparación iterativa con realimentación del verificador (DRC, LVS, simulación ngspice), usando etiquetas think para trazas concisas.
- Generación de código en general, heredada del modelo base Qwen.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al bucle generar-verificar-reparar descrito.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.
- Integración con servidores compatibles con la API de OpenAI mediante vLLM con LoRA habilitado.

## Casos de uso

- Generación de layouts analógicos en entorno cerrado: el adaptador se ejecuta en local sobre vLLM y produce GDS candidatos para bloques SKY130 sin enviar datos a APIs externas, lo que encaja en flujos sujetos a confidencialidad de fundición.
- Reparación automática de violaciones DRC y LVS: el modelo recibe la realimentación del verificador y genera correcciones en modo thinking, reduciendo iteraciones manuales en el cierre de diseño.
- Prototipado rápido de celdas analógicas: con una tasa de acierto best-of-4 del 90,7 % en circuitos fáciles no vistos, sirve para explorar topologías antes de la revisión humana.
- Evaluación y regresión de PDKs abiertos: el arnés de 189 tareas permite medir de forma reproducible la calidad de generación sobre SKY130 en cada nueva versión del adaptador.
- Docencia e investigación en EDA: al ser pesos abiertos y Apache-2.0, se puede usar en cursos y estudios sobre LLMs aplicados a diseño de circuitos sin coste de licencia.
- Integración en pipelines CI/CD de diseño: el modelo puede invocarse desde scripts que compilen, verifiquen y simulen automáticamente los layouts generados antes de fusionar cambios.
- Asistencia en verificación post-layout: con un 100 % best-of-4 en la pista RC-PEX, apoya la extracción parásita y la simulación ngspice de circuitos ya colocados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark SKY130 de 189 tareas, evaluado con Magic DRC y Netgen LVS:

| Pista del benchmark | First-shot | Single-run (5r) | Best-of-4 (5r) |
|---|---:|---:|---:|
| Easy (108 circuitos no vistos, 39 familias) | 41,7 % | 62,3 % | 90,7 % (98/108) |
| Medium (36 macros multi-bloque, 15 familias) | 34,0 % | 61,8 % | 88,9 % (32/36) |
| RC-PEX post-layout (20 circuitos no vistos, ngspice) | 30,0 % | 58,8 % | 100,0 % (20/20) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo denso de 27B en FP16 requiere del orden de 54 GB de pesos, y en cuantización de 8 bits alrededor de 27 GB, aunque estas cifras no las confirma la model card.
- GPU recomendadas: la configuración de ejemplo usa tensor-parallel-size 2, lo que implica al menos dos GPU con memoria suficiente; encajan A100 80 GB, H100 80 GB o L40S.
- Compatibilidad con GPU de consumo: no confirmada; un 27B en cuantización de 4 bits podría caber en una RTX 4090 de 24 GB, pero no hay datos publicados al respecto.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32` y `--max-model-len 16384`, tal como indica la model card. Otros motores (llama.cpp, Ollama, TGI) no están documentados para este adaptador.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio del adaptador ocupa 0,6 GB; el modelo base se descarga por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSUMIKI-27B Hybrid SFT LoRA | 27B (base) + LoRA r=32 | 16.384 | Layout analógico SKY130 | Apache-2.0 | Hugging Face + GitHub |
| Modelo base Qwen/Qwen3.8-27B | 27B | no disponible | Propósito general | no disponible | Hugging Face |
| Alternativas específicas de EDA con LLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos comparables especializados en layout analógico sobre PDK abierto.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente sobre SkyWater SKY130 1,8 V; no se ha validado sobre otros PDKs, tecnologías FinFET ni nodos comerciales.
- Las tasas de acierto en first-shot son moderadas (41,7 % en Easy, 34,0 % en Medium), por lo que el uso en producción exige el bucle de verificación y reparación.
- Riesgo de alucinación inherente al modelo base: puede generar geometrías o conexiones sintácticamente plausibles pero eléctricamente incorrectas.
- No se documentan sesgos lingüísticos ni de otro tipo, ni el rendimiento en idiomas distintos del inglés técnico.
- La licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantías sobre la corrección funcional de los layouts generados.
- Las trayectorias de entrenamiento no se redistribuyen, lo que limita la reproducibilidad completa del ajuste.
- El despliegue requiere vLLM con soporte LoRA y al menos dos GPU según la configuración de ejemplo; no hay datos de latencia ni de rendimiento en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/keio-csg/tsumiki-27b-hybrid-sft-lora
- Página del proyecto: https://keio-csg.github.io/tsumiki/
- Repositorio GitHub (API v1.0, verificador y benchmark de 189 tareas): https://github.com/Keio-CSG/tsumiki
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
