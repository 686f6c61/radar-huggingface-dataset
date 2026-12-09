# 1Manu/kicad-reviewer-qwen2.5-3b

## Resumen

KiCad Schematic Reviewer (Qwen2.5-3B LoRA) es un modelo especializado que revisa netlists de estilo KiCad y devuelve JSON estricto con los errores de diseño esquemático detectados. Lo desarrolla 1Manu (manuJL) como proyecto personal, y se construye como un adaptador LoRA sobre Qwen2.5-3B-Instruct mediante QLoRA con Unsloth y el SFTTrainer de TRL. Resuelve un problema muy acotado: automatizar la detección de cinco reglas concretas de revisión de esquemáticos (decoupling, i2c_pullup, led_resistor, footprint y floating) sin depender de servicios en la nube, ya que el modelo corre íntegramente en local con GGUF Q4_K_M de aproximadamente 1,9 GB a través de Ollama o llama.cpp.

El modelo tiene 3.085.938.688 parámetros totales y se distribuye como adaptador PEFT (unos 59,9 M de parámetros entrenables, el 1,9 % del total) más una conversión GGUF. Su relevancia actual es práctica: demuestra que con el nivel gratuito de Google Colab (una Tesla T4) se puede entrenar un revisor de dominio muy específico que alcanza un 88,3 % de coincidencia exacta en un conjunto de test sintético, frente al 7 % del modelo base en zero-shot.

No es un asistente general de diseño electrónico ni sustituye al ERC/DRC de KiCad: es una pieza de un pipeline mayor (plugin de KiCad y motor de reglas disponible en el repositorio del autor) pensada para señalizar errores típicos en netlists compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.536 tokens en entrenamiento (límite práctico); contexto nativo del base no indicado en la informacion disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (≈1,9 GB); entrenamiento en 4-bit (bnb-4bit) |
| Idiomas soportados | en |
| Licencia | other (qwen-research) |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, un Qwen2.5-3B-Instruct cuantizado a 4 bits, sobre el que se aplica un adaptador LoRA con r = 32, alpha = 32, dropout 0, en las proyecciones q/k/v/o/gate/up/down (unos 59,9 M de parámetros entrenables, el 1,9 % del total). El entrenamiento se hizo con QLoRA mediante Unsloth y el `SFTTrainer` de TRL, con 2 épocas, LR 2e-4 coseno, warmup del 3 %, batch efectivo de 16 (2 × 8), longitud máxima de 1.536 y AdamW de 8 bits, todo en una Tesla T4 del nivel gratuito de Colab con entrenamiento reanudable por checkpoints.

Los datos de entrenamiento combinan 60.000 netlists sintéticos con errores inyectados (0 a 3 por placa, más placas limpias) y 10.588 ejemplos del dataset `AbijahKaj/kicad-netlist-sft-dataset` mezclados tal cual para familiaridad general con netlists de KiCad, sumando 70.588 ejemplos. La pérdida se aplica solo a las respuestas del asistente. La innovación destacable no es arquitectónica sino de formato: el modelo espera una representación textual compacta `COMPONENTS/NETS` y devuelve JSON estricto con la lista de incidencias, entrenado y evaluado con un system prompt fijo y decodificación greedy (temperature 0).

## Capacidades

- Revisión de netlists de estilo KiCad y detección de cinco reglas concretas: `decoupling`, `i2c_pullup`, `led_resistor`, `footprint` y `floating`.
- Salida en JSON estricto con la forma `{"issues": [{"rule": ..., "ref": ..., "severity": ...}]}` o `{"issues": []}` si no hay problemas.
- Asignación de severidad por regla (high para decoupling, i2c_pullup y led_resistor; medium para footprint y floating).
- Generación de texto conversacional heredada del modelo base Qwen2.5-3B-Instruct.
- Ejecución offline completa mediante Ollama o llama.cpp con GGUF Q4_K_M.
- Integración como adaptador PEFT en pipelines de Transformers.
- No soporta tool calling, function calling, agentes multi-paso, visión ni audio según la informacion disponible.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).

## Casos de uso

- Revisión automática de netlists en el flujo de diseño: se exporta el netlist de KiCad al formato `COMPONENTS/NETS`, se envía al modelo y se obtiene una lista JSON de incidencias que puede integrarse en un plugin o en un script de pre-commit para bloquear cambios con errores de alta severidad.
- Detección de condensadores de desacoplo ausentes en alimentación de circuitos integrados: el modelo marca `decoupling` con severidad high cuando un pin de alimentación no tiene condensador a GND, útil en revisiones rápidas antes del ERC formal.
- Verificación de pull-ups en buses I2C: identifica nets SDA/SCL sin resistencia de pull-up a la alimentación (`i2c_pullup`, high) en placas con sensores o memorias EEPROM.
- Comprobación de resistencias limitadoras en LEDs: detecta LEDs sin resistencia en serie (`led_resistor`, high), un error frecuente en prototipos y placas de bajo coste.
- Auditoría de footprints asignados: señala componentes sin footprint (`footprint`, medium), lo que evita fallos en la generación de la PCB y en el ensamblaje.
- Detección de pines flotantes críticos: marca RESET/EN/BOOT sin conexión (`floating`, medium), relevante en diseños con microcontroladores donde un pin flotante provoca arranques erráticos.
- Pre-filtrado en pipelines de CI de hardware: al ejecutarse offline en 1,9 GB y con salida JSON determinista (greedy), puede correr en un runner modesto como paso previo a herramientas más costosas.
- Asistencia docente en electrónica: revisión automática de ejercicios de esquemáticos con un formato de entrada sencillo y salida estructurada, sin depender de servicios externos.

## Benchmarks y rendimiento

Conjunto de test retenido de netlists sintéticos (generado con semilla distinta a la de entrenamiento). "Exact match" significa que el conjunto predicho de pares `(rule, ref)` coincide exactamente con el gold; no se puntúa la severidad.

| Modelo | n | JSON válido | Exact match (conjunto completo de incidencias) |
|---|---|---|---|
| Qwen2.5-3B-Instruct (base, zero-shot) | 100 | 94 % | 7 % |
| Este modelo (LoRA, 4-bit, greedy) | 300 | 100 % | 88,3 % |
| Este modelo, GGUF Q4_K_M vía Ollama (comprobación local) | 30 | 100 % | 80 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en GGUF Q4_K_M; el adaptador LoRA sobre el base en 4 bits requiere del orden de 2 a 3 GB según el runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para GGUF; una Tesla T4 (16 GB) fue suficiente para el entrenamiento completo.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060) usando llama.cpp u Ollama.
- Opciones de despliegue: Ollama (recomendado, con `Modelfile` incluido), llama.cpp con GGUF, Transformers + PEFT para el adaptador LoRA, y servidores compatibles con la API de Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta que la inferencia local funciona en el nivel gratuito de Colab y en Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KiCad Reviewer (este modelo) | 3,09 B (LoRA sobre Qwen2.5-3B) | 1.536 tokens en entrenamiento | 88,3 % exact match (300 casos sintéticos) | qwen-research | Hugging Face (adaptador + GGUF) |
| Qwen2.5-3B-Instruct (base) | 3,09 B | contexto nativo del base (no indicado aquí) | 7 % exact match zero-shot; 94 % JSON válido | qwen-research | Hugging Face |
| Motor de reglas determinista del autor | no aplica (reglas) | no aplica | 100 % en el mismo test | según repositorio del autor | GitHub |
| Otros revisores de netlists KiCad | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento mayoritariamente sintético: no se ha evaluado en proyectos KiCad reales, por lo que el rendimiento en placas del mundo real puede degradarse.
- Ambigüedad de etiquetas en la regla `decoupling`: cuando hay de 2 a 4 ICs compartiendo la misma rail de alimentación, no se puede determinar qué IC es el "víctima" a partir del netlist; 63 de los 85 casos de test de decoupling son así y el error residual (11,7 %) es cercano al de una elección aleatoria (12 %). El autor lo corrige en `train_kicad_v2.py` etiquetando por rail.
- Límite de contexto de 1.536 tokens: los esquemáticos grandes deben dividirse o prefiltrarse.
- Formato de entrada rígido: espera el texto compacto `COMPONENTS/NETS`, no ficheros `.kicad_sch` ni `.net` en bruto; el conversor desde `kicad-cli sch export netlist --format kicadxml` está planificado pero no disponible.
- Solo cinco reglas: no es un asistente general de diseño y no sustituye al ERC/DRC de KiCad ni a la revisión humana.
- Dependencia del system prompt de entrenamiento y de decodificación greedy (temperature 0): usar otro prompt o sampling degrada los resultados.
- Idioma: solo inglés declarado; no hay soporte multilingüe verificado.
- Licencia `qwen-research` (other): conviene revisar las condiciones de uso comercial del modelo base Qwen2.5-3B-Instruct antes de desplegarlo en producción.
- Riesgo de alucinación inherente al modelo base: puede inventar referencias de componentes o reglas no presentes en el netlist, especialmente fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1Manu/kicad-reviewer-qwen2.5-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio del autor (código, plugin de KiCad y motor de reglas): https://github.com/manuJL/kicad-schematic-reviewer
- Perfil del autor en GitHub: https://github.com/manuJL
- Perfil del autor en Hugging Face: https://huggingface.co/1Manu
- Dataset auxiliar: https://huggingface.co/datasets/AbijahKaj/kicad-netlist-sft-dataset
