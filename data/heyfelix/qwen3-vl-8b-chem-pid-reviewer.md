# heyfelix/qwen3-vl-8b-chem-pid-reviewer

## Resumen

`heyfelix/qwen3-vl-8b-chem-pid-reviewer` es un adaptador LoRA especializado en ingeniería química, entrenado sobre el modelo base `unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit` (una versión cuantizada en 4 bits del VLM Qwen3-VL-8B de Alibaba). Su propósito es interpretar diagramas P&ID (piping and instrumentation diagrams) para realizar revisiones de cumplimiento normativo, extracción estructurada de topología y pre-cribado HAZOP. Lo publica el usuario `heyfelix` bajo licencia CC BY-SA 4.0.

El adaptador resuelve un problema muy concreto: los VLM generalistas fallan al auditar planos de proceso porque no verifican visualmente cada salvaguarda antes de emitir un veredicto, producen JSON inválido o alucinan defectos. Según la model card, el fine-tuning eleva la validez de esquema JSON del 39,3 % al 100 % y la precisión PASS/FAIL del 16,7 % al 100 % en su benchmark interno. Es relevante porque demuestra que un LoRA ligero (0,2 GB de repo, entrenado en una NVIDIA L4 en menos de una hora) puede convertir un VLM de 8B en una herramienta de nicho con salida estructurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-8B-Instruct (transformer multimodal con encoder de visión + decoder de lenguaje) |
| Parametros totales | No disponible (el adaptador pesa 0,2 GB; el modelo base Qwen3-VL-8B tiene ~8B parámetros, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); el adaptador se carga en 4-bit QLoRA según el quickstart |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrenó con Unsloth `FastVisionModel` sobre `unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit`, ajustando tanto las capas del encoder de visión como las del decoder de lenguaje (`finetune_vision_layers=True`, `finetune_language_layers=True`). Se usó QLoRA en 4 bits con `r=16` y `lora_alpha=16`. El entrenamiento se realizó en una NVIDIA L4 con un pico de VRAM de 17,13 GB, durante 136 pasos (2 épocas) en 43,86 minutos, con pérdida de entrenamiento de 0,2806 y de validación de 0,048.

El dataset consta de 540 muestras de entrenamiento y 55 de validación, compuesto por diagramas P&ID sintéticos de CAD de revisión de ingeniería y parches reales de CAD del proyecto abierto PID2Graph (Zenodo 14803338, CC BY-SA 4.0). La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO; se trata de un fine-tuning supervisado de instrucciones con datos de dominio.

## Capacidades

- Revisión de cumplimiento "ver primero, auditar después" (`design_review`): verifica visualmente salvaguardas concretas (CV, PI, BV, DR/VT, TSV, PSV, etiquetas LO, enclavamientos SIS/ESD, PVRV, FA, LSHH/LAHH) antes de emitir un veredicto PASS/FAIL.
- Emisión de códigos de defecto, severidad (Critical/Major/Minor), referencias a normas de ingeniería (HG/T 20519, GB 50160, GB/T 50770, API 520/521/610/2000/2350, ISA 5.1) y recomendaciones de modificación CAD.
- Extracción estructurada de topología (`extract_topology`): etiquetas de equipos, inventario de válvulas (incluido estado LO/CSO), etiquetas de instrumentación ISA 5.1, lazos de control DCS/SIS, especificaciones de líneas de tubería y aristas de flujo (`From -> To`) en JSON.
- Pre-cribado HAZOP (`hazop_screening`): generación de tablas HAZOP fundamentadas estrictamente en las salvaguardas visibles en el diagrama.
- Salida JSON con esquema validado (100 % de validez según el benchmark interno).
- Capacidad multimodal de imagen y texto (pipeline `image-text-to-text`).
- Soporte multilingüe limitado a chino e inglés.

## Casos de uso

- Revisión automatizada de planos P&ID en fase de diseño: el modelo audita visualmente cada salvaguarda y devuelve un veredicto PASS/FAIL con códigos de defecto y referencias normativas, lo que permite filtrar planos antes de la revisión humana.
- Extracción de inventario de equipos e instrumentación a JSON: útil para poblar bases de datos de activos o sistemas CMMS a partir de planos CAD existentes, gracias a la extracción de etiquetas ISA 5.1 y estados LO/CSO.
- Pre-cribado HAZOP en talleres de seguridad de proceso: el modelo genera tablas HAZOP preliminares basadas solo en salvaguardas visibles, acelerando la preparación de sesiones formales que luego validan ingenieros licenciados.
- Control de calidad documental en proyectos EPC: integrado en un pipeline que compara planos revisados contra normas (API, GB, HG/T) y marca desviaciones con severidad, reduciendo el trabajo manual de comprobación.
- Asistencia a ingenieros junior en interpretación de lazos de control DCS/SIS: el modelo extrae y describe lazos y enclavamientos, sirviendo como herramienta de consulta sobre el plano.
- Detección de defectos críticos en planos de tanques inflamables o lazos de intercambiadores: la model card muestra ejemplos evaluados (tanque sin respiradero, lazo roto en intercambiador) que el adaptador marca como FAIL con códigos concretos.
- Generación de recomendaciones de modificación CAD: el modelo sugiere cambios concretos sobre el plano, que pueden alimentar flujos de trabajo de revisión asistida.

## Benchmarks y rendimiento

Resultados del benchmark interno del autor (held-out, `temperature=0.2`):

| Metrica | Base Qwen3-VL-8B (bnb-4bit) | Adaptador fine-tuned |
|---|---|---|
| Validez de esquema JSON (%) | 39,3 % | 100,0 % |
| Precision PASS/FAIL en design review (%) | 16,7 % | 100,0 % |
| F1 de deteccion de defectos (%) | 0,0 % | 90,0 % |
| Tasa de falsos positivos en planos conformes (%) | 0,0 % | 0,0 % |
| F1 de etiquetas de equipo/valvula/instrumento (%) | 0,0 % | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores provienen exclusivamente del conjunto de evaluación propio del autor, de 55 muestras de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento usó un pico de 17,13 GB en una NVIDIA L4 con QLoRA en 4 bits; la inferencia en 4 bits debería situarse por debajo de esa cifra (estimación no confirmada en la ficha).
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento); el modelo base de 8B en 4 bits es viable en GPUs consumer de gama alta como RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no se documenta explícitamente.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 16-24 GB de VRAM en cuantización 4 bits; no confirmado por el autor.
- Opciones de despliegue: el quickstart usa Unsloth `FastVisionModel` con `load_in_4bit=True`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (VLM especializados en P&ID). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heyfelix/qwen3-vl-8b-chem-pid-reviewer | Adaptador LoRA sobre 8B | No disponible | CC BY-SA 4.0 | Hugging Face (0 descargas) |
| unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit (base) | ~8B | No disponible | No disponible en la ficha | Hugging Face |
| Alternativas VLM generalistas de 8B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de cribado y soporte a la decisión: la model card advierte explícitamente de que todas las decisiones de seguridad de proceso, dimensionamiento de PSV, asignación SIS/SIL y aprobación de P&ID deben ser verificadas por ingenieros químicos licenciados.
- Sesgos conocidos: no documentados por el autor; el dataset de entrenamiento es pequeño (540 muestras) y mayoritariamente sintético, con parches reales de PID2Graph.
- Riesgo de alucinación: no cuantificado fuera del benchmark interno; el conjunto de evaluación es reducido (55 muestras), por lo que las métricas del 100 % deben interpretarse con cautela.
- Limitaciones de idioma: solo chino e inglés; no hay soporte documentado de castellano.
- Restricciones de licencia: CC BY-SA 4.0 exige atribución y compartir igual; puede ser restrictiva para uso comercial propietario. Además, incorpora datos de PID2Graph bajo la misma licencia.
- Caveat para producción: el adaptador depende del modelo base `unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit`; su disponibilidad y licencia deben verificarse por separado. No se documenta longitud de contexto ni rendimiento en hardware distinto de la L4.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/heyfelix/qwen3-vl-8b-chem-pid-reviewer
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit
- PID2Graph (Zenodo): https://zenodo.org/records/14803338
