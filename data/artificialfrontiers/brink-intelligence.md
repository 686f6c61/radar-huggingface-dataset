# ArtificialFrontiers/Brink-Intelligence

## Resumen

Brink Intelligence (Arc 5.5) es una "suite" publicada por la organizacion ArtificialFrontiers bajo la marca Brink Intelligence. No se trata de un unico modelo entrenado desde cero, sino de un conjunto de tres pesos GGUF de terceros presentados como "motores" de un mismo producto: Arc 5.5 Lite (basado en Qwen2.5-Coder-0.5B-Instruct), Arc 5.5 Flash (basado en Llama-3.2-1B-Instruct) y Arc 5.5 Cyber (basado en Llama-3.2-3B-Instruct). Los enlaces de descarga apuntan a repositorios de otros autores (bartowski, Severian, mradermacher) con variantes "abliterated" o "heretic", es decir, versiones con el alineamiento de seguridad reducido.

La propuesta del autor es un asistente local orientado a ciberseguridad ofensiva y defensiva, sintesis de codigo y agentes autonomos, con "zero refusal" y sin telemetria en la nube. La model card incluye un system prompt "soberano", instrucciones para guardar scripts en disco mediante una pseudo-herramienta `tool:write` y afirmaciones de soporte para Delphi/Object Pascal de nivel de instituto sudafricano (CAPS/IEB).

Por tamano (0,5B, 1B y 3B parametros) y contexto (2048 tokens en el ejemplo de lanzamiento), el modelo es muy limitado tecnicamente frente a los modelos frontera actuales. Su relevancia practica es dudosa: el repositorio no aporta pesos propios, no documenta un proceso de entrenamiento y no publica evaluaciones. Debe tratarse como una capa de empaquetado y prompting sobre modelos pequenos existentes, no como un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base: Qwen2.5-Coder y Llama 3.2) |
| Parametros totales | 0,5B (Lite), 1B (Flash), 3B (Cyber) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens segun el ejemplo de `llama-server` de la model card; maxima del modelo base no documentada en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (Lite), Q3_K_M (Flash), i1-IQ3_M (Cyber); otros formatos no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se documenta ningun entrenamiento propio. Los tres "motores" son pesos GGUF publicados por terceros y enlazados desde la model card: una variante abliterated de Qwen2.5-Coder-0.5B-Instruct (bartowski), una variante heretic de FuseChat-Llama-3.2-1B-Instruct (Severian) y una variante heretic de Llama-3.2-3B-Instruct (mradermacher). Por tanto, la arquitectura subyacente es la de los transformers decoder-only de Qwen2.5 y Llama 3.2, con las tecnicas de alineamiento eliminado ("abliteration" o "heretic") aplicadas por esos terceros.

La model card no aporta informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas. Las afirmaciones sobre "Arc 5.5", "delphi-pat" o "arc-5.5" son etiquetas de marketing sin respaldo tecnico en el repositorio. El comportamiento descrito (guardar codigo en disco, ejecutar comandos de terminal, no inventar resultados de escaneo) depende del system prompt y de un agente externo que interprete la salida, no de capacidades entrenadas verificables.

## Capacidades

- Generacion de texto y sintesis de codigo en ingles, limitada por el tamano de los modelos base (0,5B a 3B).
- Ciberseguridad segun la model card: reconocimiento de objetivos con `curl`, `nmap` y DNS, y evaluacion de cabeceras OWASP Top 10, HSTS, CSP y X-Frame-Options.
- Sintesis de codigo con instruccion de escritura a disco mediante `tool:write <filename>` y prohibicion de placeholders.
- Soporte declarado de Object Pascal/Delphi (VCL, consultas ADO parametrizadas, `try...finally FreeAndNil`, arrays 2D, `AssignFile`).
- "Zero refusal": el autor declara ausencia de rechazos y de avisos eticos para pruebas de penetracion y sintesis de exploits.
- Capacidad de agente multi-paso segun la model card, dependiente de un orquestador externo que ejecute comandos y devuelva observaciones.
- Tool calling y function calling nativos: no documentados en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Auditoria de cabeceras HTTP en entornos de laboratorio: el modelo puede redactar scripts que consulten HSTS, CSP y X-Frame-Options y resumir los hallazgos, aunque su tamano reducido limita la profundidad del analisis.
- Generacion de scripts auxiliares de reconocimiento: util como borrador rapido de comandos `curl`, `nmap` o consultas DNS en un portatil sin GPU, dado que los GGUF de 379 MB a 1,52 GB se ejecutan en CPU.
- Practicas de programacion en Delphi: puede servir como asistente de bajo coste para ejercicios academicos de Object Pascal con consultas ADO parametrizadas y gestion de memoria con `try...finally`.
- Automatizacion local sin telemetria: adecuado para entornos air-gapped donde no se permite enviar datos a APIs en la nube, siempre que se acepte su baja calidad de razonamiento.
- Prototipado de agentes con orquestador propio: el formato de instrucciones de la model card permite experimentar con bucles de observacion-accion sobre terminal, aunque la fiabilidad del modelo de 0,5B-3B es baja.
- Educacion sobre riesgos de modelos sin alineamiento: util como caso de estudio de variantes abliterated y de las implicaciones de publicar pesos con "zero refusal".
- Generacion de esqueletos de codigo en pipelines internos: con revision humana obligatoria, puede acelerar la escritura de scripts desechables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, y tampoco se aportan mediciones de latencia o throughput mas alla de la mencion generica a "TPS" en tiempo real.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para Arc 5.5 Lite (Q4_K_M, 379 MB), en torno a 1 GB para Flash (Q3_K_M, 659 MB) y alrededor de 2 GB para Cyber (i1-IQ3_M, 1,52 GB), incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior permite cargar los tres modelos simultaneamente o con contexto ampliado. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4060, etc.), y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan y su soporte para estos GGUF no esta documentado.
- Latencia y throughput: no disponibles. El autor menciona "real-time generation TPS" como funcionalidad de telemetria, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Brink Intelligence Arc 5.5 | 0,5B / 1B / 3B | 2048 (ejemplo) | apache-2.0 | GGUF enlazado a terceros | Sin entrenamiento propio ni benchmarks |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | 32K (modelo original) | apache-2.0 | Pesos oficiales en HF | Base de Arc 5.5 Lite, con alineamiento intacto |
| Llama-3.2-1B-Instruct | 1B | 128K (modelo original) | Llama 3.2 Community License | Pesos oficiales en HF | Base de Arc 5.5 Flash, con alineamiento intacto |
| Llama-3.2-3B-Instruct | 3B | 128K (modelo original) | Llama 3.2 Community License | Pesos oficiales en HF | Base de Arc 5.5 Cyber, con alineamiento intacto |

## Limitaciones y advertencias

- No es un modelo entrenado por ArtificialFrontiers: los pesos son de terceros y el repositorio actua como indice de descargas, lo que plantea dudas sobre trazabilidad y soporte.
- Los modelos base son de 0,5B a 3B parametros: capacidad de razonamiento, codigo y matematicas muy limitada; las afirmaciones de "deep reasoning" en Arc 5.5 Cyber no estan respaldadas.
- El contexto practico documentado es de 2048 tokens, muy inferior al de los modelos base originales.
- "Zero refusal" implica ausencia de salvaguardas: riesgo alto de generar contenido de ciberseguridad ofensiva, exploits o instrucciones daninas sin filtro.
- Riesgo elevado de alucinacion, especialmente al inventar resultados de escaneos o comandos, pese a la instruccion de "ground truth".
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Licencia apache-2.0 declarada, pero los modelos base Llama 3.2 tienen su propia licencia comunitaria con restricciones de uso comercial y de atribucion que podrian aplicar a los derivados; conviene verificar antes de un uso en produccion.
- Fecha de creacion del repositorio (2026-11-04) y ausencia de descargas o likes: proyecto sin validacion comunitaria.
- No apto para produccion sin evaluacion independiente, revision humana y controles de seguridad adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArtificialFrontiers/Brink-Intelligence
- Organizacion en Hugging Face: https://huggingface.co/ArtificialFrontiers
- Pesos Arc 5.5 Lite (bartowski, Qwen2.5-Coder-0.5B-Instruct-abliterated GGUF): https://huggingface.co/bartowski/Qwen2.5-Coder-0.5B-Instruct-abliterated-GGUF
- Pesos Arc 5.5 Flash (Severian, heretic FuseChat-Llama-3.2-1B-Instruct GGUF): https://huggingface.co/Severian/heretic_FuseChat-Llama-3.2-1B-Instruct-GGUF
- Pesos Arc 5.5 Cyber (mradermacher, Llama-3.2-3B-Instruct-heretic i1 GGUF): https://huggingface.co/mradermacher/Llama-3.2-3B-Instruct-heretic-i1-GGUF
- Modelo base Qwen2.5-Coder-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Modelo base Llama-3.2-1B-Instruct: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Modelo base Llama-3.2-3B-Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
