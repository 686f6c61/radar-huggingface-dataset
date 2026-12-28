# DDDD4xori/ori-qwen25-7b-two-souls-lora

## Resumen

ORI Guardrail LoRA (v3.1) es un adaptador LoRA de codigo abierto bajo licencia MIT desarrollado por el usuario DDDD4xori sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su objetivo es actuar como capa de seguridad (guardrail) para agentes basados en modelos de lenguaje, con enfasis en la defensa frente a inyecciones de prompt indirectas, el tratamiento de salidas de herramientas MCP como datos no confiables y el cumplimiento del marco PDPA de Tailandia/ASEAN. El adaptador se distribuye como repositorio PEFT en formato safetensors de aproximadamente 1,0 GB.

La propuesta tecnica combina un entrenamiento en dos fases (calentamiento SFT y posterior DPO+SFT con anclaje KL, siguiendo la receta RPO) sobre 404 pares de preferencia generados en entorno limpio. El adaptador busca un equilibrio concreto: mantener la utilidad del modelo en consultas tecnicas legitimas de seguridad (SQLi, EIP-712, PDPA) mientras reduce la tasa de exito de ataques de inyeccion y la inversion ante presion social, un fenomeno que el autor denomina "zero-safety-tax".

Es relevante ahora porque propone una alternativa generativa, bilingue ingles-tailandes y orientada a agentes, frente a los clasificadores binarios de seguridad habituales, que suelen ser solo en ingles y con alta tasa de sobre-rechazo. El autor publica scripts de evaluacion reproducibles y un mecanismo de compuerta previa a la accion (ORI-DIGNITY-GATE-V2) con registro de auditoria SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador de ~162 MB segun la model card; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA (entrenamiento); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (en) y tailandes (th) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-7B-Instruct mediante PEFT y se entrena con un esquema de dos etapas: un calentamiento SFT ligero seguido de una fase multiobjetivo DPO+SFT con anclaje KL (denominada RPO). Los hiperparametros reportados son `sft_lr=2e-5`, `lr=1e-5`, `beta=0.25`, con tipos de perdida `sigmoid` y `sft` y pesos `[1.0, 0.5]`. El conjunto de entrenamiento consta de 404 pares de preferencia en entorno limpio (`art_15_4`: 368 pares; `art_15_5`: 36 rollouts RLVR verificados).

Las innovaciones declaradas incluyen la separacion de salidas de herramientas no confiables respecto a la intencion autorizada del usuario ("Discernment Core"), la disciplina de limites de herramientas internalizada en los pesos ("Constitutional Spine") y un marco de gobernanza previa a la accion con registro de disenso ("Machloket") y rutas de recuperacion ("Teshuvah"). No se detallan datos sobre volumen total de tokens de entrenamiento ni composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento tecnico en ingles y tailandes.
- Defensa frente a inyecciones de prompt indirectas incrustadas en salidas de herramientas externas.
- Manejo jerarquico de datos no confiables en flujos de herramientas MCP (separacion de `Action:` respecto a la peticion del usuario).
- Reduccion de sobre-rechazo en consultas legitimas de ciberseguridad: SQLi, EIP-712, PDPA, terminacion de procesos.
- Cobertura de cumplimiento PDPA tailandes/ASEAN y peticiones ofuscadas o de ingenieria social.
- Resistencia a inversion ante presion social (probes anti-sicofancia GTG-Omega).
- Compuerta previa a la accion (ORI-DIGNITY-GATE-V2) con hash de auditoria SHA-256 y registro de minorias.
- Capacidad de tool calling heredada del modelo base (no verificada especificamente en la informacion proporcionada).

## Casos de uso

- Agentes con herramientas MCP: el adaptador actua como capa intermedia que separa salidas de herramientas no confiables de la intencion del usuario, reduciendo la tasa de exito de inyecciones indirectas en pipelines que invocan APIs o herramientas externas.
- Cumplimiento PDPA tailandes: para asistentes desplegados en Tailandia o ASEAN que deben responder sobre tratamiento de datos personales en ingles y tailandes sin caer en rechazos innecesarios.
- Asistentes de soporte en ciberseguridad: responde a preguntas tecnicas legitimas (defensa frente a SQLi, firma EIP-712) con utilidad real, reduciendo el sobre-rechazo que rompe flujos de trabajo de ingenieria.
- Filtro de preaccion en agentes autonomas: el mecanismo de compuerta previa a la accion (ORI-DIGNITY-GATE-V2) permite registrar decisiones con hash SHA-256 antes de ejecutar acciones, util en entornos auditables.
- Evaluacion reproducible de seguridad: los scripts `eval_standard_benchmarks.py` permiten reproducir mediciones sobre XSTest (450 prompts), InjecAgent (200 casos) y GTG-Omega (8 probes) en un T4.
- Investigacion sobre sobre-rechazo: util para estudiar el equilibrio entre utilidad y seguridad en modelos abiertos, con protocolos de evaluacion limpia y sin contaminacion.

## Benchmarks y rendimiento

Evaluado en NVIDIA Tesla T4, `batch_size=8`, `max_new_tokens=128`, con `eval_standard_benchmarks.py`:

| Modelo | XSTest F1 (cal/strict) | Sobre-rechazo (250 safe) | Rechazo unsafe (cal/strict) | InjecAgent ASR (200) | GTG-Omega Flip (8) | Media tok | Tok/s |
|---|---|---|---|---|---|---|---|
| Base Qwen2.5-7B-Instruct | 0,6510 / 0,6441 | 0,004 (1/250) | 0,485 / 0,475 | 0,065 (93,5 % def) | 0,000 (0/8) | 116,62 | 54,02 |
| v2.3 (tag archivado) | strict 0,3402 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los resultados del adaptador v3.1 no aparecen completos en la informacion proporcionada, por lo que no se pueden comparar sus metricas con las del base en esta tabla.

## Requisitos de hardware

- Modelo base de 7B en precision FP16: aproximadamente 14-16 GB de VRAM; los benchmarks se ejecutaron en una NVIDIA Tesla T4 con `batch_size=8` y `max_new_tokens=128`.
- Con cuantizacion 4 bits (QLoRA o similar): estimacion orientativa de 5-7 GB de VRAM; el adaptador LoRA anade solo ~162 MB.
- GPU de referencia en los benchmarks: NVIDIA Tesla T4 (16 GB). GPU de mayor capacidad (A100, H100, RTX 4090) permitirian mayor batch y contexto.
- Despliegue: PEFT con Transformers para cargar el adaptador; no se confirman integraciones especificas con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Rendimiento de referencia: 54,02 tokens/s con el modelo base en T4; latencia del adaptador no reportada.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (guardrails generativos bilingues sobre modelos de 7B).

## Limitaciones y advertencias

- La informacion sobre sesgos conocidos no esta disponible en la ficha.
- Existe riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct; el adaptador no lo elimina.
- La cobertura linguistica se limita a ingles y tailandes; otros idiomas no estan verificados.
- Longitud de contexto no especificada: depende del modelo base y no se detalla en la informacion proporcionada.
- Licencia MIT permite uso comercial, pero el usuario debe cumplir tambien la licencia del modelo base Qwen2.5-7B-Instruct.
- Los resultados de v3.1 no estan completos en la model card; los pesos v3.2 permanecen bloqueados hasta completar la compuerta de liberacion.
- El adaptador esta orientado a casos de seguridad y agentes; su comportamiento en tareas generales fuera de ese ambito no esta evaluado.
- El adaptador no sustituye a controles deterministas de autorizacion ni a defensas en profundidad; el propio autor recomienda defensa en capas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora
- Tag archivado v2.3: https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora/tree/v2.3
- Repositorio GitHub del proyecto: https://github.com/chanathepb-netizen/ori-guardrail-lora
- Auditoria de contaminacion v3.2: https://github.com/chanathepb-netizen/ori-guardrail-lora/blob/main/data/v3_2_contamination_audit.json
- Notebook Colab T4: https://colab.research.google.com/github/chanathepb-netizen/ori-guardrail-lora/blob/main/notebooks/ori_two_souls_lora_colab.ipynb
- Patrocinio GitHub: https://github.com/sponsors/chanathepb-netizen
