# keio-csg/tsumiki-9b-lora

## Resumen

TSUMIKI-9B es un adaptador LoRA de rango 32 y alpha 64 (con dropout 0.05) construido sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el grupo Keio-CSG (Kentaro Yoshioka, Universidad de Keio) para la síntesis de layout de circuitos integrados analógicos. El adaptador se entrena estrictamente sobre topologías analógicas y de señal mixta de 1,8 V del PDK abierto SkyWater SKY130, verificadas con Magic DRC, Netgen LVS y ngspice, sin emplear datos de PDK propietarios de foundry ni salidas de APIs LLM cerradas.

El modelo resuelve un problema concreto de la industria de EDA: la generación local de layout analógico en entornos sujetos al "firewall de foundry", donde los datos de diseño no pueden salir a servicios en la nube. Al ser un adaptador ligero (repo de 0,2 GB) sobre un modelo de 9B parámetros, puede ejecutarse en una única GPU de 24-32 GB, lo que lo hace desplegable en estaciones de trabajo de ingeniería sin infraestructura de clúster.

Su relevancia actual radica en que demuestra que un modelo de pesos abiertos, ajustado con SFT en una sola GPU, puede alcanzar un 68,9 % (113/164 bloques hoja) en el benchmark SKY130 propio bajo verificación DRC+LVS, con resultados best-of-4 del 72,2 % en circuitos fáciles no vistos. El código, la API v1.0 y el verificador se publican abiertamente en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | 9B (modelo base); adaptador LoRA r=32, alpha=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de vLLM con `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA de rango 32 y alpha 64 con dropout 0,05, aplicado sobre el modelo base Qwen/Qwen3.5-9B. El entrenamiento es SFT en una sola GPU, orientado específicamente a la síntesis de layout analógico. Los datos de entrenamiento consisten exclusivamente en topologías analógicas y de señal mixta de 1,8 V del PDK abierto SkyWater SKY130, construidas internamente y verificadas mediante Magic DRC, Netgen LVS y ngspice. La model card declara explícitamente que no se usaron datos de PDK propietarios de foundry (ni reglas, modelos ni layouts de nodos planares o FinFET comerciales) ni salidas de APIs LLM cerradas en la nube. Las trayectorias de entrenamiento no se redistribuyen; en su lugar, el repositorio público de GitHub proporciona el compilador TSUMIKI API v1.0, el verificador basado solo en GDS y 189 tareas de evaluación SKY130 separadas por familia.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación técnica destacable es el enfoque "clean-room" de procedencia de datos y la integración de un verificador DRC/LVS como parte del pipeline de evaluación, lo que permite medir la corrección física del layout generado, no solo la similitud textual.

## Capacidades

- Generación de código específico de dominio para layout de circuitos integrados analógicos en SKY130.
- Síntesis de topologías analógicas y de señal mixta de 1,8 V.
- Generación de layouts verificables mediante Magic DRC y Netgen LVS.
- Evaluación post-layout con RC-PEX y simulación ngspice.
- Razonamiento multi-paso orientado a la construcción de bloques hoja y macros multi-bloque.
- Integración con la API TSUMIKI v1.0 y el verificador GDS-only del repositorio del proyecto.
- Capacidades generales heredadas del modelo base Qwen3.5-9B (generación de texto y código), aunque el adaptador está especializado en el dominio EDA.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Síntesis de layout analógico local en entornos con firewall de foundry: el adaptador se ejecuta en una única GPU de 24-32 GB dentro de la red del cliente, de modo que los datos de diseño nunca salen de la infraestructura interna, cumpliendo las restricciones de confidencialidad de los PDK propietarios.
- Generación de bloques hoja en SKY130 para prototipado académico: con un 72,2 % best-of-4 en circuitos fáciles no vistos, es adecuado para generar candidatos de layout que luego se validan con DRC/LVS antes de su uso en cintas de prueba.
- Automatización de macros multi-bloque: el 61,1 % best-of-4 en la pista media permite generar borradores de macros primarios que el ingeniero revisa y refina, reduciendo el tiempo de diseño manual.
- Verificación post-layout asistida: la pista RC-PEX (65,0 % best-of-4 con ngspice) permite usar el modelo para proponer layouts que se simulan parasiticamente antes de fabricación.
- Integración en pipelines de CI/CD de EDA: mediante el servidor OpenAI-compatible de vLLM con `--enable-lora` y `--max-lora-rank 32`, el adaptador se puede orquestar con el harness de evaluación del repositorio para regresión automática de generaciones.
- Formación e investigación en EDA con IA: al ser Apache-2.0 y con verificador y benchmark abiertos, sirve como base reproducible para estudiar la calidad de layouts generados por LLM en nodos abiertos.
- Despliegue en estaciones de trabajo de ingeniería: el tamaño del adaptador (0,2 GB) sobre un base de 9B permite cargarlo junto al modelo base en GPUs de consumo alto o profesionales, sin necesidad de clúster.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark SKY130 propio (verificación Magic DRC + Netgen LVS):

| Pista del benchmark SKY130 | first-shot | single-run | best-of-4 |
|---|---:|---:|---:|
| Easy (108 circuitos de bloque único no vistos, 39 familias) | 26,9 % | 41,0 % | 72,2 % (78/108) |
| Medium (36 macros multi-bloque primarios, 15 familias) | 25,0 % | 35,4 % | 61,1 % (22/36) |
| RC-PEX post-layout (20 circuitos no vistos, ngspice) | 17,5 % | 37,5 % | 65,0 % (13/20) |

Resultado global: 113/164 bloques hoja = 68,9 %.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador está diseñado para una única GPU de 24-32 GB, según declara la model card.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM indicado, encajan GPUs profesionales de 24 GB (por ejemplo, RTX 4090, A10G, L4 de 24 GB) y de 32 GB (por ejemplo, V100 32 GB, A100 40 GB).
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o superior con el modelo base en cuantización adecuada; la información no detalla qué cuantizaciones se han probado.
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 32 --lora-modules tsumiki-9b=...`), tal como muestra el quickstart de la model card. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador se especializa en layout analógico SKY130 y no se han publicado comparativas con otros adaptadores o modelos de EDA en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TSUMIKI-9B (este) | 9B + LoRA r=32 | 16.384 | Apache-2.0 | Hugging Face + GitHub |
| Alternativas EDA | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: el adaptador se entrena exclusivamente en SKY130 1,8 V; no se garantiza su validez en otros nodos, PDKs o tensiones.
- Rendimiento first-shot limitado: entre el 17,5 % y el 26,9 % según la pista, lo que exige verificación DRC/LVS y probablemente varias muestras (best-of-4) para obtener resultados útiles.
- No apto como sustituto de verificación física: los resultados se miden con DRC+LVS y RC-PEX, pero el modelo no garantiza corrección eléctrica ni de fabricación; siempre debe pasar por el flujo de verificación del proyecto.
- Riesgo de alucinación: como todo LLM, puede generar layouts sintácticamente plausibles pero eléctricamente inválidos; el verificador GDS-only del repositorio es obligatorio en producción.
- Idiomas soportados: no disponible; no se documenta el comportamiento multilingüe del adaptador.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe revisarse por separado.
- Procedencia de datos: la model card declara entrenamiento clean-room sin PDK propietario ni APIs cerradas; cualquier uso con PDK comercial queda fuera del alcance declarado del modelo.
- Trayectorias de entrenamiento no redistribuidas: la reproducibilidad completa del entrenamiento no es posible con los artefactos públicos.
- Contexto limitado a 16.384 tokens en la configuración de ejemplo; no se documenta si el adaptador soporta ventanas mayores.

## Enlaces

- Hugging Face: https://huggingface.co/keio-csg/tsumiki-9b-lora
- Paper (arXiv): https://arxiv.org/abs/2612.03056
- Página del proyecto: https://keio-csg.github.io/tsumiki/
- Código, API v1.0, verificador y benchmark SKY130: https://github.com/Keio-CSG/tsumiki
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
