# Coldstack/email-newsletter-v1-9b

## Resumen

`email-newsletter-v1-9b` es un adaptador LoRA en formato GGUF (denominado "cartucho" `.cold` por su autor) diseñado para especializar el modelo base `Qwen/Qwen3.5-9B` en la redacción de correos electrónicos y newsletters de tipo B2B y de agencia. Lo desarrolla Coldstack, un proyecto que empaqueta adaptadores pequeños y firmados criptográficamente para su uso con `llama.cpp` y su propio runtime `cold-serve`. El objetivo es claro: convertir un modelo generalista de 9B en un generador de copy para cuatro formatos concretos de email (`welcome`, `nurture`, `announcement`, `re_engagement`) sin necesidad de reentrenar ni desplegar un modelo completo.

La propuesta técnica se apoya en un adaptador de solo 64,5 MB con rango `r=16` y `alpha=32`, entrenado en dos fases (SFT y DPO) sobre un dataset sintético propio de 360 correos originales y 144 pares de preferencia. El autor publica métricas de evaluación sobre un conjunto de 40 casos "gold" que reportan una tasa de éxito del 95% frente al 12,5% del modelo base, además de comparaciones ciegas contra modelos propietarios. Estos datos provienen exclusivamente de la model card y no han sido verificados de forma independiente.

El modelo resulta relevante para equipos que quieran un generador de copy de email ejecutable en local, con licencia Apache-2.0 y sin dependencia de APIs externas. Su utilidad está acotada al nicho para el que fue entrenado: no es un modelo de propósito general, sino un adaptador que debe cargarse junto al GGUF cuantizado del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base Qwen3.5-9B, con atención híbrida DeltaNet según la model card) |
| Parámetros totales | 32.243.712 (adaptador LoRA; el modelo base Qwen3.5-9B no se distribuye en este repo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (según el comando de ejemplo `-c 8192`; el máximo del modelo base no se especifica) |
| Tipos de cuantización | Adaptador en GGUF F16 (304 tensores F16); el modelo base se usa en Q4_K_M |
| Idiomas soportados | no disponible (la model card no declara idiomas; el dataset es sintético y en inglés) |
| Licencia | Apache-2.0 (`commercial_safe: true` según el autor) |
| Formato de pesos | GGUF (adaptador `.adapter.gguf` y bundle `.cold.tar.gz`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-9B`, un transformer de 9B parámetros que, según la model card, emplea atención híbrida DeltaNet. El LoRA tiene rango `r=16` y `alpha=32`, y se compila en dos etapas: primero un SFT de 180 pasos (época 2, `lr=1.6e-4`, sin truncaciones) y después un DPO de 72 pasos con enmascaramiento de sufijo y conciencia de EOS (`dpo_lr=1.2e-5`, `beta=2.0`, `lambda_nll=0.60`). El autor reporta un margen de desarrollo de 2,04, una precisión DPO en dev del 100% y una deriva de NLL de +0,263 (bajo el umbral de 0,35).

El dataset de entrenamiento es enteramente sintético y de autoría propia: 360 correos SFT (320 base más 40 filas `nurture` sobremuestreadas a 1,5x), 32 de desarrollo y 144 pares de preferencia DPO estrictamente equilibrados en longitud (50% negativos más cortos/truncados/con dígitos eliminados y 50% negativos más largos con relleno o placeholders), repartidos en 4 formatos de email y 8 verticales. El autor declara cero datos privados de clientes y cero solapamiento con el conjunto de evaluación `eval_40_gold.jsonl`. La evaluación se realizó en un proceso `llama-server` dedicado con `"cache_prompt": false` para evitar contaminación de la caché de prefijos recurrentes de DeltaNet.

## Capacidades

- Generación de copy para correos B2B y newsletters en cuatro formatos: bienvenida (`welcome`), nutrición (`nurture`), anuncio (`announcement`) y reactivación (`re_engagement`).
- Retención de hechos y tokens del prompt: el autor reporta una tasa del 100% de retención sin invención en la puerta de evaluación correspondiente.
- Control de estilo: ausencia declarada de "AI slop" y de guiones largos (em-dashes), y uso de llamadas a la acción heurísticas.
- Formato escaneable: párrafos cortos y estructura pensada para lectura rápida.
- Adaptación por vertical: el dataset cubre 8 verticales de negocio.
- Integración con `llama.cpp` mediante `llama-server --lora` y con el runtime propio `cold-serve`.
- Verificación criptográfica del adaptador mediante firma Ed25519 y manifiesto `.cold` v2.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (el ejemplo de arranque usa `--reasoning off`).

## Casos de uso

- Secuencias de bienvenida automatizadas: el adaptador genera el correo `welcome` a partir de los datos del cliente y la propuesta de valor, manteniendo el tono y la estructura que el modelo aprendió en el SFT.
- Campañas de nutrición de leads: para el formato `nurture`, el modelo produce correos de seguimiento encadenados que respetan la longitud y el registro esperados, lo que permite alimentar un CRM o una herramienta de email marketing.
- Anuncios de producto o funcionalidad: el formato `announcement` sirve para redactar comunicaciones de lanzamiento a base de clientes, con llamada a la acción incluida.
- Reactivación de clientes inactivos: el formato `re_engagement` genera mensajes personalizados para listas dormidas, un caso donde el control de tono y la brevedad son críticos.
- Generación de variantes A/B: al ejecutarse en local y con latencia baja (adaptador de 64 MB sobre un 9B en Q4_K_M), permite producir múltiples variantes por caso para testear asuntos y cuerpos.
- Herramienta interna para agencias: un equipo de agencia puede desplegar el adaptador en un servidor propio y ofrecer generación de copy de email a varios clientes sin enviar datos a APIs de terceros, gracias a la licencia Apache-2.0 y a la ejecución local.
- Filtrado y reescritura de borradores: dado el entrenamiento DPO contra negativos con relleno, placeholders y truncamientos, el adaptador puede usarse para reescribir borradores humanos hacia un formato más escaneable.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Evaluación | Qwen3.5-9B base | gpt-6-luna | claude-sonnet-5-5 | email-newsletter-v1-9b |
|---|---:|---:|---:|---:|
| `eval_40_gold` (8 puertas, todo aprobado) | 5/40 (12,5%) | n/a | n/a | 38/40 (95,0%) |
| Showdown con prompt idéntico (N=20, 8 puertas) | 3/20 (15,0%) | 3/20 (15,0%) | 11/20 (55,0%) | 18/20 (90,0%) |
| Preferencia ciega a 3 bandas (N=12, 1er puesto) | n/a | 0/12 (0,0%) | 3/12 (25,0%) | 9/12 (75,0%) |
| Tasa de victoria en cara a cara ciego | n/a | 12-0 (100%) | 9-3 (75%) | 0 terceros puestos |
| Puerta 2: retención de tokens y bloqueo de hechos | 87,5% | 100,0% | 100,0% | 100,0% (40/40) |
| Cero AI slop / cero em-dashes / CTA heurística | 100% / 100% / 100% | 100% / 100% / 100% | 85% / 100% / 100% | 100% / 100% / 100% |
| Deriva de idioma no latino (`langleak`) | 0,0% (0/40) | 0,0% (0/20) | 0,0% (0/20) | 0,0% (0/40) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 64,5 MB; el modelo base Qwen3.5-9B en Q4_K_M requiere aproximadamente 5-6 GB de VRAM, por lo que el conjunto cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4080 o superiores para inferencia cómoda; A100 o H100 si se necesita alto throughput o contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando la cuantización Q4_K_M del modelo base.
- Opciones de despliegue: `llama.cpp` / `llama-server` con `--lora`, runtime `cold-serve` del autor, y verificación del bundle `.cold` mediante `uvx` y el loader de ColdStack.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| email-newsletter-v1-9b | LoRA de 32,2 M sobre Qwen3.5-9B | 8192 (según ejemplo) | Copy de email B2B y newsletters | Apache-2.0 | Hugging Face + GitHub (ColdStack) |
| Qwen3.5-9B base | 9B | no disponible | Propósito general | Apache-2.0 (según el autor) | Hugging Face |
| Adaptadores LoRA genéricos de copywriting | variable | depende del base | Copy genérico | variable | Hugging Face |
| Modelos propietarios de copy (gpt-6-luna, claude-sonnet-5-5) | no disponible | no disponible | Propósito general | Propietaria | API |

La comparación con modelos propietarios solo está respaldada por las métricas del autor en su conjunto de evaluación propio; no hay comparaciones independientes disponibles.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para cuatro formatos de email y 8 verticales; fuera de ese dominio su rendimiento no está caracterizado y probablemente degrade hacia el del modelo base.
- El dataset es sintético y de autoría propia (360 correos SFT, 144 pares DPO); no hay evidencia de validación con datos reales de clientes ni de diversidad lingüística.
- Los idiomas soportados no se declaran; el entrenamiento parece monolingüe en inglés, por lo que el uso en castellano no está garantizado.
- Los benchmarks publicados (95% en `eval_40_gold`, victorias ciegas contra modelos propietarios) proceden del propio autor y no han sido replicados de forma independiente; deben tratarse con cautela.
- Riesgo de alucinación: aunque la puerta de retención de hechos reporta 0 invenciones, se evalúa sobre un conjunto de 40 casos y no cubre dominios ajenos al entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el autor la declara `commercial_safe: true` sin que un tercero lo haya verificado; conviene revisar el archivo `NOTICE` y el manifiesto del bundle.
- Requiere cargar el modelo base Qwen3.5-9B en Q4_K_M con un SHA-256 concreto; usar otra cuantización o versión puede invalidar el comportamiento esperado.
- La evaluación se realizó con `"cache_prompt": false` para evitar contaminación de la caché DeltaNet; en producción con caché de prefijos activada el comportamiento podría diferir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/email-newsletter-v1-9b
- Repositorio de benchmarks y cartuchos: https://github.com/coldstack-dev/cold-cartridges
- Benchmark de email-newsletter: https://github.com/coldstack-dev/cold-cartridges/blob/main/benchmarks/email-newsletter-eval/README.md
- Bundle `.cold` v1.3.6: https://github.com/coldstack-dev/cold-cartridges/releases/download/v1.3.6/email-newsletter-v1-9b.cold.tar.gz
- Adaptador GGUF v1.3.6: https://github.com/coldstack-dev/cold-cartridges/releases/download/v1.3.6/email-newsletter-v1-9b.adapter.gguf
- Clave pública de firma: https://github.com/coldstack-dev/cold-cartridges/releases/download/v1.3.6/coldstack-blitz.pub
- Loader ColdStack: https://github.com/ColdStack-dev/coldstack
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
