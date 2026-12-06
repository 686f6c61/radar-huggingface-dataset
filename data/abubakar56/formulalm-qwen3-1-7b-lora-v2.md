# abubakar56/formulalm-qwen3-1.7b-lora-v2

## Resumen

FormulaLM Qwen3-1.7B LoRA v2 es un adaptador PEFT (LoRA) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por Abu Bakar (abubakar56) en el contexto del hackathon qwen-local-hackathon-2026. Su proposito es convertir esquemas de hojas de calculo y peticiones en lenguaje natural en una unica formula de Excel ejecutable que empieza por "=". El adaptador se entrena en modo no-thinking y esta pensado para generar exclusivamente la formula, sin explicaciones ni markdown.

Tecnicamente es un LoRA con r=16, lora_alpha=32, lora_dropout=0.0 aplicado sobre las 7 capas lineales del transformer de Qwen3-1.7B, entrenado con Unsloth QLoRA en 4 bits. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en safetensors; requiere cargar el modelo base Qwen/Qwen3-1.7B (Apache-2.0) para funcionar.

Es relevante ahora porque automatiza una tarea muy concreta y verificable (generacion de formulas de hoja de calculo) con un modelo pequeno que puede ejecutarse en CPU local mediante GGUF Q5_K_M. No obstante, el propio autor indica que la version primaria actual es v3-ship, que mejora la precision en CPU (86,0% a 90,0% en test_real_v2) y en SpreadsheetBench (21,4% a 30,4%); esta v2 se mantiene publica para reproducibilidad de la comparacion v1 a v2 y de la escalera de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA PEFT |
| Parametros totales | 1,7B en el modelo base; el adaptador LoRA es de rango 16 sobre 7 capas lineales (tamano del repo: 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | QLoRA 4 bits durante entrenamiento; GGUF Q5_K_M disponible en el repo hermano de GGUF (1,20 GB, version v3); FP16 para evaluacion |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B); codigo y datos sinteticos bajo MIT |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-1.7B, un transformer decoder-only. El adaptador tiene r=16, lora_alpha=32, lora_dropout=0.0 y se aplica a las 7 capas lineales. El entrenamiento se realizo con Unsloth QLoRA en 4 bits en modo no-thinking, con el objetivo de que el modelo emita una unica formula de Excel ejecutable precedida por "=".

Los datos de entrenamiento consisten en 9.000 ejemplos sinteticos verificados por ejecucion (train_v2.jsonl, 0 descartados) sobre 20 hojas de entrenamiento de 11 dominios y 36 funciones de Excel, sin datos personales. Se reservaron 5 hojas nunca vistas durante el entrenamiento. No se uso aumento de datos con parafraseo generado por modelo ni datos raspados de la web. Los conjuntos de test retenidos son test_real (80 peticiones) y test_real_v2 (50 peticiones), redactados con asistencia de IA y revisados y aprobados por el autor. Una nota tecnica importante: Unsloth registra `unsloth/Qwen3-1.7B-unsloth-bnb-4bit` en adapter_config.json durante el entrenamiento QLoRA de 4 bits; para evaluacion en 16 bits y fusion GGUF hay que cargar explicitamente Qwen/Qwen3-1.7B en la revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e en float16 antes de aplicar PeftModel.from_pretrained (paridad verificada 20/20 entre HF fusionado FP16 y GGUF F16).

## Capacidades

- Generacion de formulas de Excel: convierte un esquema de hoja (columnas, tipos, rango de filas) y una peticion en lenguaje natural en una unica formula ejecutable que empieza por "=".
- Modo no-thinking: el adaptador se entrena para responder directamente sin cadena de razonamiento visible; se invoca con enable_thinking=False.
- Salida restringida: responde solo con la formula, sin explicaciones ni markdown, lo que facilita el parseo automatico.
- Cobertura funcional: entrenado sobre 36 funciones de Excel en 11 dominios de hoja de calculo.
- Conversacional basico: pipeline text-generation con formato de chat (system + user) mediante apply_chat_template.
- Multilingue: solo ingles segun la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles; el diseno es de un unico turno y una unica formula.
- Vision y audio: no soportados.

## Casos de uso

- Generacion asistida de formulas en herramientas ofimaticas: un complemento de hoja de calculo envia el esquema de columnas y la peticion del usuario ("total de importe neto para la sucursal X") y el modelo devuelve la formula lista para insertar, gracias a su salida restringida a "=".
- Automatizacion de plantillas financieras: generar formulas de agregacion (SUMIF, COUNTIF, SUMIFS) sobre hojas de ventas o contabilidad a partir de descripciones en lenguaje natural, reduciendo el tiempo de construccion de plantillas.
- Validacion y reparacion de formulas: dado un esquema y una peticion, el modelo produce una formula canonica que puede compararse con la existente para detectar errores o referencias circulares.
- Ejecucion local en CPU: al existir GGUF Q5_K_M (1,20 GB) en el repo hermano, puede desplegarse en portatiles sin GPU para asistentes de hoja de calculo offline.
- Educacion y formacion: explicar de forma implicita (via formula generada) como construir funciones de Excel a partir de un caso descrito, util en cursos de hoja de calculo.
- Generacion masiva de formulas en pipelines de datos: procesar lotes de peticiones sobre esquemas de hojas para poblar plantillas de reporting de forma programatica con llama.cpp o transformers.
- Pruebas de regresion de asistentes de hoja de calculo: usar el adaptador como generador de referencia en tests automatizados de herramientas de formula generation.

## Benchmarks y rendimiento

Los datos disponibles en la model card se refieren principalmente a la version v3-ship, no a esta v2. Se recogen a continuacion los datos citados:

| Benchmark | v2 | v3 | Notas |
|---|---|---|---|
| test_real_v2 (CPU local) | 86,0% | 90,0% | Precision de ejecucion en CPU |
| test_real_v2 (FP16) | no disponible | 94,0% | Precision en FP16 |
| SpreadsheetBench | 21,4% | 30,4% | p = 0,0074; reduccion de referencias circulares del 38% en v3 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en FP16 requiere aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en 4 bits ronda 1-1,5 GB. El adaptador anade un overhead minimo (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en GPUs con 6 GB o mas en cuantizacion 4 bits; en FP16 con 8 GB o mas.
- Despliegue: transformers + peft (ruta oficial de la model card), llama.cpp u Ollama mediante el GGUF Q5_K_M del repo hermano, y vLLM/TGI para servir el modelo fusionado.
- Latencia y throughput: no disponibles de forma numerica; la model card menciona benchmarks de CPU local pero no publica cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FormulaLM Qwen3-1.7B LoRA v2 | 1,7B (adaptador LoRA) | No disponible | Generacion de formulas Excel | Apache-2.0 | Hugging Face (adaptador) |
| FormulaLM Qwen3-1.7B LoRA v3 | 1,7B (adaptador LoRA) | No disponible | Generacion de formulas Excel (mejorada) | Apache-2.0 | Hugging Face y ModelScope |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en la informacion | LLM generalista | Apache-2.0 | Hugging Face |
| FormulaLM Qwen3-1.7B GGUF v3 | 1,7B (Q5_K_M, 1,20 GB) | No disponible | Generacion de formulas Excel en CPU | Apache-2.0 | Hugging Face y ModelScope |

No se dispone de datos de benchmarks comparativos con otros modelos de generacion de formulas en la informacion proporcionada.

## Limitaciones y advertencias

- Version superada: el autor recomienda v3-ship como version primaria; v2 se mantiene solo para reproducibilidad.
- Alcance restringido: solo genera formulas de Excel a partir de esquemas y peticiones en ingles; no es un asistente general.
- Idioma: unicamente ingles segun la model card; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion: puede producir formulas sintacticamente validas pero semanticamente incorrectas o con referencias erroneas; se recomienda validacion por ejecucion.
- Datos sinteticos: el entrenamiento usa exclusivamente ejemplos sinteticos generados con asistencia de IA y revisados por el autor, lo que puede limitar la cobertura de casos reales.
- Dependencia del modelo base: requiere cargar Qwen/Qwen3-1.7B en la revision exacta indicada para evitar discrepancias; el uso de la variante bnb-4bit registrada en adapter_config.json puede alterar resultados.
- Sin soporte de tool calling ni agentes multi-paso: diseno de un unico turno y una unica formula.
- Licencia: Apache-2.0 permite uso comercial, pero el codigo y los datos sinteticos son MIT; verificar el cumplimiento de ambas al redistribuir.
- Madurez: 80 descargas y 0 likes en el momento de la consulta; proyecto de hackathon sin validacion independiente amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora-v2
- Version v3 (adaptador): https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora-v3
- Version v3 en ModelScope: https://www.modelscope.ai/models/abubakar56/formulalm-qwen3-1.7b-lora-v3
- Repo GGUF: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-gguf
- Repo GGUF en ModelScope: https://www.modelscope.ai/models/abubakar56/formulalm-qwen3-1.7b-gguf
- Adaptador v1-frozen: https://huggingface.co/abubakar56/formulalm-qwen3-1.7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo fuente: https://github.com/abubakarp789/FormulaLM
- Repo de fine-tuning referenciado: https://github.com/junaiddshaukat/finetune-anywhere
