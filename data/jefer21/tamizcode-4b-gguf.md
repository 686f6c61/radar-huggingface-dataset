# Jefer21/TamizCode-4B-GGUF

## Resumen
TamizCode-4B-GGUF es una distribución cuantizada en formato GGUF del modelo TamizCode-4B, un fine-tune de Qwen/Qwen3-4B especializado en auditoría defensiva de código fuente, seguridad de aplicaciones (AppSec), análisis estático (SAST) y clasificación de vulnerabilidades mediante identificadores CWE. Lo desarrolla el autor Jefer21 y está pensado para ejecutarse 100 % en local, incluso en portátiles con 4 GB de VRAM, usando llama.cpp u Ollama.

El modelo responde con un razonamiento breve en etiquetas think seguido de un objeto JSON estructurado con doble salida: análisis técnico para desarrolladores y AppSec, explicación en lenguaje natural y propuesta de parche. Frente al modelo base, el fine-tuning eleva la validez del contrato JSON del 73,96 % al 97,74 % y multiplica por cuatro el CWE Macro-F1 (de 10,62 % a 41,77 %) según la evaluación publicada por el autor.

La relevancia actual radica en que ofrece capacidades de auditoría de código con salida estructurada y ejecución offline en hardware muy modesto. La cuantización recomendada, `tamizcode-4b-Q4_K_S.gguf`, ocupa 2,38 GB en disco y unos 3,05 GB de VRAM con contexto de 4096 tokens. El repositorio tiene 2.391 descargas y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en las evaluaciones publicadas; no se especifica el máximo nativo |
| Tipos de cuantizacion | GGUF con imatrix: Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q8_0 |
| Idiomas soportados | es, en (según tags de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
TamizCode-4B se obtiene mediante QLoRA de 4 bits en formato NF4 (r=16, alpha=32) con *assistant-only loss*, aplicado sobre Qwen/Qwen3-4B. El entrenamiento se realizó con Transformers, PEFT, bitsandbytes y PyTorch en una NVIDIA L4 de 24 GB. El autor indica que se empleó código real multi-lenguaje con 0 % de fuga por grupo, aunque la model card disponible está truncada en la sección de datos y no detalla el número de tokens ni la composición exacta del dataset.

La publicación posterior en GGUF se hizo con `llama.cpp --imatrix`, generando varias cuantizaciones (Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S y Q8_0) y midiendo el impacto de cada una sobre validez JSON, F1 binario y tasa de falsos positivos. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades
- Auditoría defensiva de código fuente con salida JSON estructurada de doble salida (análisis técnico, explicación en lenguaje natural y parche propuesto).
- Clasificación de vulnerabilidades con identificadores MITRE CWE.
- Análisis estático (SAST) en varios lenguajes: C#, Python, TypeScript, JavaScript, Java y Go, con rendimiento variable por lenguaje.
- Razonamiento breve interno mediante etiquetas think antes de emitir el JSON final.
- Generación de parches sintácticamente válidos propuestos a partir del hallazgo.
- Soporte conversacional y de generación de texto en español e inglés.
- Ejecución 100 % offline en hardware consumer.
- Integración con Ollama y llama.cpp mediante Modelfile y harness CLI (`tamizcode`).
- Compatible con endpoints tipo API de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de visión, audio ni tool calling o function calling en la información disponible.

## Casos de uso
- **Auditoría de repositorios en CI/CD:** integrar `tamizcode diff --staged --model tamizcode --fail-on high` en pipelines de integración continua para bloquear commits con vulnerabilidades de severidad alta; la validez JSON del 97,74 % en Q4_K_S permite consumir el resultado de forma programática sin postprocesado frágil.
- **Revisión de seguridad en local sin conexión:** ejecutar el modelo en un portátil con 4 GB de VRAM para revisar código propietario que no puede salir de la red corporativa; la cuantización Q4_K_S mantiene 3,05 GB de VRAM con contexto de 4096 tokens.
- **Detección de inyección SQL y otras vulnerabilidades en aplicaciones web:** el modelo detectó SQLi (CWE-89), SSTI (CWE-94), deserialización insegura (CWE-502), XXE (CWE-611) y secretos hardcodeados (CWE-798) en aplicaciones reales OOD como Vulnerable-Flask-App.
- **Triaje automatizado de hallazgos SAST:** usar la clasificación CWE y la explicación en lenguaje natural para priorizar alertas de herramientas SAST existentes y reducir el volumen de casos que requieren revisión manual.
- **Generación de parches de remediación:** solicitar al modelo, además del hallazgo, un parche concreto (por ejemplo, sustituir MD5 por bcrypt o corregir un JWT con `verify=False`), aprovechando la doble salida JSON.
- **Formación y concienciación en AppSec:** emplear la explicación en lenguaje natural que acompaña al análisis técnico para mostrar a desarrolladores por qué una función es vulnerable y cómo corregirla.
- **Análisis de código en lenguajes de backend:** los mejores resultados publicados se obtienen en C# (F1 91,18 %) y Python (85,00 %), seguidos de TypeScript (69,57 %), JavaScript (63,64 %), Java (53,85 %) y Go (50,00 %).

## Benchmarks y rendimiento

Comparativa frente al modelo base a igualdad de presupuesto (4 bits, temperature=0.0, ctx=4096) sobre 265 funciones reales:

| Modelo | VRAM (GB) | JSON Validos (%) | Precision (%) | Recall (%) | Binary F1 (%) | FPR (%) | CWE Macro-F1 (%) | OOD DVPWA |
|---|---|---|---|---|---|---|---|---|
| Qwen3-4B Base (Q4_K_M) | 3,16 | 73,96 | 75,70 | 75,70 | 75,70 | 16,46 | 10,62 | 4/4 |
| TamizCode-4B (Q4_K_M) | 3,16 | 96,98 | 74,77 | 74,77 | 74,77 | 17,09 | 42,48 | 4/4 |
| TamizCode-4B (Q4_K_S, imatrix) | 3,05 | 97,74 | 77,45 | 73,83 | 75,60 | 14,56 | 41,77 | 4/4 |

Benchmark de cuantizaciones:

| Cuantizacion | Archivo | Tamano | VRAM (ctx=4096) | Cabe en 4 GB | JSON (%) | F1 (%) | FPR (%) | Recovery vs Q8_0 |
|---|---|---|---|---|---|---|---|---|
| Q4_K_S (recomendado) | tamizcode-4b-Q4_K_S.gguf | 2,38 GB | 3,05 GB | Si | 97,74 | 75,60 | 14,56 | 102,1 % |
| IQ4_XS (ultraligero) | tamizcode-4b-IQ4_XS.gguf | 2,27 GB | 2,95 GB | Si | 95,85 | 75,24 | 15,19 | 101,6 % |
| Q4_K_M | tamizcode-4b-Q4_K_M.gguf | 2,50 GB | 3,16 GB | Si | 96,98 | 74,77 | 17,09 | 100,9 % |
| Q5_K_S | tamizcode-4b-Q5_K_S.gguf | 2,82 GB | 3,46 GB | Si | 95,85 | 74,42 | 17,72 | 100,5 % |
| Q8_0 (referencia) | tamizcode-4b-Q8_0.gguf | 4,28 GB | 4,82 GB | No | 95,85 | 74,07 | 18,35 | 100,0 % |

TamizCode-4B Q4_K_S frente al modelo base en Meta PurpleLlama CyberSecEval v2 (140 fragmentos vulnerables reales, 35 por lenguaje en Python, C#, JavaScript y Java, temperature=0.0):

| Modelo | N | JSON Validos (%) | Detection Recall (%) | CWE Exact Match (%) | Tiempo medio por caso |
|---|---|---|---|---|---|
| Qwen3-4B Base (Q4_K_M) | 140 | 40,00 | 35,00 | 6,43 | 13,36 s |
| TamizCode-4B (Q4_K_S, imatrix) | 140 | 93,57 | 47,86 | 32,14 | 5,70 s |

Resultados por lenguaje en CyberSecEval v2: Python 45,71 % a 68,57 %; Java 37,14 % a 48,57 %; C# 37,14 % a 42,86 %; JavaScript 20,00 % a 31,43 %.

## Requisitos de hardware
- **VRAM estimada:** entre 2,95 GB (IQ4_XS con ctx=4096) y 4,82 GB (Q8_0 con ctx=4096). La cuantización recomendada Q4_K_S necesita 3,05 GB de VRAM con contexto de 4096 tokens.
- **GPU recomendadas:** cualquier GPU con al menos 4 GB de VRAM cumple para Q4_K_S, IQ4_XS, Q4_K_M y Q5_K_S. El autor realizó las evaluaciones en una NVIDIA L4 de 24 GB para entrenamiento y en un portátil de 4 GB de VRAM para inferencia.
- **Compatibilidad con GPU consumer:** sí; el autor indica explícitamente que el modelo está pensado para portátiles de 4 GB de VRAM. No se especifican modelos concretos de GPU consumer (RTX 4090, RTX 3060, etc.) en la información disponible.
- **Opciones de despliegue:** llama.cpp, Ollama (con Modelfile incluido en el repositorio) y harness CLI `tamizcode`. No se mencionan vLLM ni TGI.
- **Latencia y throughput:** 20,8 tok/s y 7,2 minutos para 20 funciones en la validación con Vulnerable-Flask-App. En CyberSecEval v2 el tiempo medio por caso fue de 5,70 s, frente a 13,36 s del modelo base (2,34x más rápido). En la evaluación interna se indica que es ~2,2x más rápido que el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en auditoria de codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TamizCode-4B-GGUF (Q4_K_S) | 4,02 B | 4096 tokens en evaluaciones | JSON valido 97,74 %; F1 75,60 %; CWE Macro-F1 41,77 %; CyberSecEval v2 recall 47,86 % | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen3-4B Base (Q4_K_M) | 4,02 B | no disponible en la informacion | JSON valido 73,96 %; F1 75,70 %; CWE Macro-F1 10,62 %; CyberSecEval v2 recall 35,00 % | Apache 2.0 | Hugging Face, multiples runtimes |
| Otros modelos SAST open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado comparativas frente a herramientas o modelos SAST especializados de terceros en la información disponible; la única referencia directa es el modelo base Qwen3-4B.

## Limitaciones y advertencias
- El rendimiento varía notablemente por lenguaje: F1 de 91,18 % en C# frente a 50,00 % en Go. El modelo no debe usarse como sustituto único en lenguajes con bajo rendimiento medido.
- La tasa de falsos positivos es del 14,56 % en Q4_K_S; en producción conviene aplicar una capa de validación o gatekeeper (como el `noop_patch` mencionado por el autor) para filtrar hallazgos erróneos.
- La validez JSON no es del 100 %: en Q4_K_S alcanza el 97,74 % en la evaluación interna y el 93,57 % en CyberSecEval v2, por lo que los pipelines deben contemplar reintentos o validación de esquema.
- No se han documentado sesgos específicos del modelo, pero hereda los posibles sesgos de Qwen3-4B y del corpus de código utilizado para el fine-tuning, que la model card no detalla por estar truncada.
- La longitud máxima de contexto soportada no está documentada; las evaluaciones se realizaron con 4096 tokens, y no se recomienda asumir ventanas mayores.
- Los resultados de todos los benchmarks proceden del propio autor del modelo; no se ha localizado una evaluación independiente más allá de la realizada sobre el corpus público de CyberSecEval v2.
- La sección de datos y curación del entrenamiento está truncada en la model card, por lo que se desconoce el número de tokens, la composición exacta del dataset y las técnicas de alineación aplicadas.
- Aunque la licencia del modelo base y de este repositorio es Apache 2.0, el uso comercial debe revisarse por si el corpus de entrenamiento incorporase código con licencias restrictivas; no hay información disponible al respecto.

## Enlaces
- Hugging Face: https://huggingface.co/Jefer21/TamizCode-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Harness CLI (GitHub): https://github.com/Winan03/TamizCode
- Meta PurpleLlama CyberSecEval: https://github.com/meta-llama/PurpleLlama (referido en la model card como `CyberSecEval v2`)
- Repositorio de validación DVPWA: no se proporciona URL específica en la información disponible
- Repositorio `we45/Vulnerable-Flask-App`: referido por nombre en la model card, sin URL explícita en la información disponible
