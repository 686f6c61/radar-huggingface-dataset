# HyperionGrayAI/cybermodels-binary-static-analysis

## Resumen

HyperionGrayAI/cybermodels-binary-static-analysis (v0.4) es un adaptador LoRA de especialidad en seguridad defensiva publicado por Hyperion Gray sobre el modelo base Qwen/Qwen3-Coder-Next. Su dominio concreto es el analisis estatico de binarios (ELF y PE) y la verificacion de mitigaciones de explotacion: inspeccion con radare2, comprobacion de hardening (PIE, RELRO, NX, CFI, canarios) y triaje defensivo de malware en entornos aislados.

El adaptador se entrena con una metodologia poco habitual: MeZO nativo promediado sin GPU (GPUless) combinado con pTPU VNNI, con adaptacion rank-8 sobre la capa `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion. Se distribuye como artefacto PEFT (`adapter_model.safetensors` y `adapter_config.json`) junto con un indice de referencia SQLite FTS5 offline y los resultados exactos de evaluacion held-out.

Su relevancia radica en que demuestra un flujo de especializacion de bajo coste computacional (sin GPU, mediante tecnicas de optimizacion sin gradientes) sobre un modelo de codigo grande, con evaluacion rigurosa de fuga de datos y con un enfoque estrictamente defensivo del conocimiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Qwen/Qwen3-Coder-Next) |
| Parametros totales | No disponible (adaptador LoRA rank-8 sobre `lm_head`; el repo ocupa 0.0 GB) |
| Parametros activos | No disponible (no es MoE el adaptador; el modelo base no se detalla) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre la capa de salida (`lm_head`) de Qwen/Qwen3-Coder-Next, un modelo base de generacion de codigo. El entrenamiento emplea MeZO (optimizacion zeroth-order sin gradientes) en su variante nativa promediada y sin GPU ("GPUless"), junto con pTPU VNNI, una tecnica de aceleracion en CPU basada en instrucciones VNNI. El autor indica que no hay fuga de pasajes entre los splits de entrenamiento y de evaluacion held-out.

El adaptador se acompana de un indice de referencia SQLite FTS5 offline (`references.sqlite`) que permite recuperacion aumentada (RAG) en local, y de artefactos de procedencia (`release.json`) y puntuaciones de evaluacion exactas (`eval/scores.json`). El alcance declarado es estrictamente seguridad defensiva e ingenieria de sistemas: analisis estatico de ELF/PE, flujos de trabajo con radare2, verificacion de hardening y triaje aislado de malware.

## Capacidades

- Generacion de texto tecnico especializado en seguridad defensiva y analisis estatico de binarios.
- Inspeccion estatica de ejecutables ELF y PE.
- Flujos de trabajo con radare2 (desensamblado, analisis de funciones, extraccion de cadenas).
- Verificacion de mitigaciones de explotacion: PIE, RELRO, NX, CFI y canarios de pila.
- Triaje defensivo de malware en entornos aislados.
- Integracion con recuperacion aumentada mediante indice SQLite FTS5 offline.
- Soporte de generacion de codigo y texto en ingles (heredado del modelo base).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Verificacion de hardening en pipelines de CI/CD: el adaptador puede analizar los binarios generados en cada build para comprobar si tienen PIE, RELRO completo, NX y canarios activados, y reportar las carencias antes de publicar el artefacto.
- Triaje inicial de muestras sospechosas: en un entorno aislado y con el indice FTS5 de referencia, el modelo puede resumir caracteristicas estaticas de un binario (secciones, imports, cadenas relevantes) para priorizar el analisis manual.
- Asistencia a analistas con radare2: el modelo puede guiar comandos y flujos de desensamblado sobre binarios ELF/PE, reduciendo el tiempo de inspeccion de muestras desconocidas.
- Documentacion de hallazgos de seguridad: generacion de informes tecnicos en ingles sobre mitigaciones ausentes o presentes en un ejecutable, con base en la salida del analisis estatico.
- Formacion y soporte a equipos defensivos: respuestas tecnicas sobre conceptos de mitigacion (RELRO parcial frente a completo, funcionamiento de CFI) apoyadas en el indice de referencia offline.
- Clasificacion de binarios en flujos SOC: el adaptador puede etiquetar muestras segun indicadores estaticos de riesgo para enrutarlas a analisis profundo o a cuarentena.
- Evaluacion comparativa de configuraciones de compilacion: analisis de diferencias de hardening entre builds para detectar regresiones de seguridad introducidas por cambios en el toolchain.

## Benchmarks y rendimiento

Resultados held-out publicados por el autor (sin fuga de pasajes entre entrenamiento y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2272 | 41.29% | 40.89% | 3.135 | 3.121 |
| Con recuperacion FTS5 (`test-rag`) | 2847 | 87.50% | 88.23% | 0.645 | 0.601 |

En modo cerrado (sin recuperacion), el adaptador no mejora la precision top-1 del modelo base (40.89% frente a 41.29%), aunque reduce ligeramente la NLL (3.121 frente a 3.135). Con recuperacion FTS5, el adaptador mejora tanto la precision top-1 (88.23% frente a 87.50%) como la NLL (0.601 frente a 0.645). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es de rango 8 sobre `lm_head` y el repositorio ocupa 0.0 GB, por lo que su huella en disco y en memoria es minima; el requisito real de VRAM lo determina el modelo base Qwen/Qwen3-Coder-Next, cuyas dimensiones no se detallan en la informacion disponible.
- El entrenamiento se realizo sin GPU (GPUless, MeZO + pTPU VNNI), lo que indica que el flujo de especializacion puede ejecutarse en CPU.
- Para inferencia se necesita cargar el modelo base completo junto con el adaptador PEFT; la VRAM estimada depende del tamano y la cuantizacion del modelo base, datos no disponibles.
- Opciones de despliegue compatibles con adaptadores PEFT: vLLM, TGI y transformers con PEFT; para llama.cpp u Ollama seria necesario fusionar el adaptador con el modelo base y convertirlo a GGUF, proceso no documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-binary-static-analysis | LoRA sobre Qwen3-Coder-Next | No disponible (adaptador rank-8) | No disponible | Top-1 88.23% con RAG FTS5; 40.89% en cerrado | Apache 2.0 | Hugging Face (6 descargas) |
| Qwen/Qwen3-Coder-Next (modelo base) | Modelo de codigo | No disponible | No disponible | Top-1 87.50% con RAG FTS5; 41.29% en cerrado (segun evaluacion del autor) | No disponible en la informacion | Hugging Face |
| Alternativas de especializacion en seguridad | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de analisis estatico de binarios en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en modo cerrado (sin recuperacion): la precision top-1 baja de 41.29% a 40.89%. Su utilidad practica depende del uso conjunto con el indice FTS5 de referencia.
- El alcance declarado es estrictamente defensivo; el autor no documenta comportamiento fuera de ese dominio ni garantias de seguridad frente a usos ofensivos.
- Solo soporta ingles.
- La longitud de contexto y el tamano del modelo base no estan documentados en la ficha, lo que dificulta planificar despliegues en produccion.
- Riesgo de alucinacion en detalles tecnicos de binarios concretos: el modelo puede generar direcciones, simbolos o comandos de radare2 incorrectos; requiere verificacion con herramientas reales.
- El adaptador es de rango 8 sobre una unica capa (`lm_head`), por lo que su capacidad de cambio de comportamiento es acotada.
- La licencia Apache 2.0 aplica al adaptador; el uso comercial del modelo base Qwen/Qwen3-Coder-Next depende de los terminos de dicho modelo, no detallados aqui.
- El repositorio tiene 6 descargas y 0 likes, por lo que no existe validacion comunitaria amplia.
- La fecha de creacion indicada (2026-12-22) es posterior a la fecha actual conocida; conviene verificar la procedencia y los artefactos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-binary-static-analysis
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
