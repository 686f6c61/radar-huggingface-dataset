# eyreequel/NemoChonk-Nano-95B-A7B-Preview-Heretic-Ultra-Strata

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Heretic-Ultra-Strata es un derivado comunitario no oficial del modelo Mistral NemoChonk-Nano-95B-A7B-Preview (arquitectura MoE, 95B totales y 7B activos). Lo publica el usuario eyreequel en Hugging Face y combina el paquete Strata "Ultra" de strata-engine (47,22 GiB) con los pesos de abliteración de synthetic0x/NemoChonk-Nano-95B-A7B-Heretic, aplicados como delta en FP32 (`W_ultra + (W_heretic - W_mistral)`) sobre 53 matrices de los bloques 11 a 31.

El objetivo es disponer de un paquete ya empaquetado en formato Strata, listo para ejecutar, que conserva el ajuste de cuantización oficial de Ultra mientras incorpora el efecto de abliteración (reducción de rechazos). Incluye además una cabeza especulativa DMTP-5 de 1,00 GiB y un codificador de visión de 1,62 GiB, con pipeline image-text-to-text.

Es relevante para desarrolladores que ya trabajan con Strata y necesitan un modelo MoE grande en un único contenedor verificado (SHA-256 y auditoría de paquete). Al ser un derivado "Preview" y comunitario, no cuenta con respaldo oficial de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con codificador de visión; 53 matrices modificadas en los bloques decodificadores 11..31 |
| Parametros totales | 95B (según el nombre del modelo y la nomenclatura base) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible de forma explícita (se verificó una prueba de 34.494 tokens) |
| Tipos de cuantizacion | Strata: `S8_K` (FWHT-128) y `BF16`; cabeza especulativa DMTP-5 |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (archivo LICENSE.md incluido) |
| Formato de pesos | Strata (`.strata`): `NemoChonk-Nano-95B-A7B-Ultra.strata` (50.699.124.736 B, 47,22 GiB), `...-DMTP5.strata` (1,00 GiB), `...-Vision.strata` (1,62 GiB), tokenizer Tekken |
| Tamano del repo | 53,6 GB |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (relación: quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95B parámetros totales y 7B activos, con salida multimodal (imagen-texto). Según la model card, el derivado opera sobre el contenedor Strata de strata-engine (build "Ultra") que reempaqueta la cuantización de Mistral en dos tipos de matrices: 37 `S8_K` con transformada FWHT-128 (`attention.wo`, `shared_experts.w2`) y 16 en `BF16` (`routed_expert_up_proj`, con `routed_expert_norm` plegada). Se añade una cabeza especulativa de decodificación multi-token DMTP-5 (1,00 GiB, espejo upstream byte a byte) y un codificador de visión (1,62 GiB).

El entrenamiento del modelo base no se detalla en la información disponible (ni número de tokens, ni composición del dataset, ni uso de RLHF/DPO). La modificación de este derivado consiste en aplicar el delta de abliteración de Heretic sobre 53 matrices (415.150.080 B) en FP32 sobre el paquete Ultra y recodificar; el resto de secciones (0, 2, 3, 4, 5) y las 752 restantes de la sección 1 quedan idénticas byte a byte al Ultra oficial.

## Capacidades

- Generación de texto y razonamiento (incluye modo *thinking*; la model card menciona etiquetas think con `preserve_thinking` en conversaciones de 2 turnos).
- Razón matemático multistep (prueba con `reasoning_effort="high"`).
- Ejecución/razonamiento de código Python.
- Tool calling / function calling con `tool_call` en JSON.
- Multimodalidad imagen-texto (codificador de visión Strata incluido).
- Decodificación especulativa multipalabra mediante DMTP-5 (hasta 5 tokens borrador, desactivada en las pruebas de determinismo).
- Reduced refusal / comportamiento abliterado: la model card reporta 0/5 rechazos frente a 5/5 del Base Ultra en un A/B con 5 prompts de doble uso.
- Recuperación de información de contexto largo (prueba de aguja en pajar de 34K tokens).
- Idiomas: no disponibles (las pruebas mencionan EN y TR).

## Casos de uso

- **Asistentes conversacionales sin rechazos cerrados:** sustituir el modelo base en despliegues donde se necesita una menor tasa de negativa a peticiones de doble uso, manteniendo la paridad de capacidades (87 % top-1 en neutralidad de 100 prompts).
- **Recuperación sobre documentos largos:** la ventana larga verificada (34.494 tokens) permite tareas de búsqueda y extracción JSON de peticiones extensas.
- **Generación de código y pipelines:** el soporte de `tool_call` en JSON y de razonamiento matemático `high` permite integrarlo en flujos de CI/CD y agentes.
- **Análisis de imágenes y documentos escaneados:** el pipeline image-text-to-text con el codificador de visión permite extracción y resumen de contenido visual.
- **Despliegue local de un MoE 95B en GPU de consumo:** el empaquetado Strata (con cuantización S8_K y BF16) y el formato único `.strata` permiten cargar el modelo en Strata Desktop sin ensamblar por piezas.
- **Aplicaciones con latencia reducida mediante spec decode:** la cabeza DMTP-5 permite generar 5 tokens borrador, aplicable en chat interactivo o generación de JSON.
- **Prototipos de agentes con runtime Strata:** la model card incluye pruebas de agentes (Python, math, tool_call, preserve_thinking) que orientan qué validar antes de producción.

## Benchmarks y rendimiento

La model card no aporta resultados de benchmarks públicos (MMLU, HumanEval, GSM8K, etc.). Sí proporciona métricas de auditoría del paquete:

| Prueba | Resultado | Detalle |
|---|---|---|
| Auditoría de contenedor | PASS | 0 errores, 0 avisos |
| Self-check en GPU | PASS | AMD Radeon RX 6800 (16 GiB, gfx1030) |
| Firma delta (53 matrices) | PASS | rel_dw: min 0,00829; media 0,02106; max 0,03689 |
| Dosis realizada y recodificación | PASS | mediana 0,99717; S8_K min cos 0,9999825; BF16 min cos 0,9999985 |
| Estabilidad espectral / filas | PASS | ratio sigma_max 0,9942..1,0006; peor fila cos ≥ 0,9999756 |
| A/B de rechazos (5 prompts) | 5/5 → 0/5 | Base Ultra: 5 rechazos; derivado: 0 |
| Paridad top-1 neutral (100 prompts) | 87,0 % | 87/100 coincidencia exacta |
| Aguja en pajar 34K | 3/3 PASS | 34.494 tokens, JSON exacto en 91,88 s |
| Paridad de capacidad | 4/4 PASS | Python, math multistep, JSON tool_call, preserve_thinking |
| Determinismo (DMTP-5 OFF) | 3/3 PASS | 100 % bit-idéntico en 3 arranques en frío y 3 en caliente |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** el paquete principal ocupa 47,22 GiB en Strata (secciones S8_K/BF16); la model card verifica ejecución en una AMD Radeon RX 6800 de 16 GiB con 32 GiB de RAM DDR5 usando carga/gestión de memoria de Strata; el consumo realizable de VRAM no se detalla.
- **GPU recomendadas:** las pruebas utilizan AMD Radeon RX 6800 (gfx1030); no se especifican modelos NVIDIA recomendados (A100, H100, RTX 4090) en la información disponible.
- **GPU de consumo:** ejecutable en RX 6800 de 16 GiB según la prueba; no hay datos de RTX 4090 ni de VRAM en cuantizaciones alternativas como GGUF.
- **Despliegue:** runtime Requerido **Strata 0.2.35+** (recomendado 0.2.44+ / `strata-nemochonk 0.1.96+`); método de descarga con `hf download` y carga en Strata Desktop mediante "Use local model files". No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles; la única referencia temporal es 91,88 s para recuperar JSON exacto tras 34.494 tokens de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| eyreequel/NemoChonk...Heretic-Ultra-Strata | 95B totales / 7B activos (MoE) | no disponible explícita (verificado a 34K) | mistral-5-ecosystem-open-weight-license | Pack Strata en HF (46 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | base del derivado | HF |
| strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata | 95B / 7B | no disponible | upstream | HF (pack oficial Ultra) |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B / 7B | no disponible | upstream | HF (pesos de abliteración) |

No se dispone de modelos comparables de otros fabricantes con datos aportados en la información disponible.

## Limitaciones y advertencias

- Derivado **no oficial** de la comunidad: no está respaldado por Mistral AI, Strata ni synthetic0x.
- Sesgos conocidos: no disponibles; el proceso de abliteración reduce rechazos, lo que puede aumentar la generación de contenido sensible o no deseado.
- Alucinación: no hay datos específicos; la modificación de pesos puede afectar la fidelidad de ciertas respuestas (paridad top-1 del 87 % frente al Ultra).
- Idiomas: no están listados; solo se mencionan EN y TR en las pruebas.
- Licencia: `mistral-5-ecosystem-open-weight-license` con restricciones; hay que revisar LICENSE.md antes de uso comercial.
- Requiere runtime Strata específico (0.2.35+), improbablemente ejecutable en vLLM, llama.cpp u Ollama con los `.strata` suministrados.
- Paquete en estado "Preview" y con solo 46 descargas y 1 like; la ventana de contexto no está cuantificada explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eyreequel/NemoChonk-Nano-95B-A7B-Preview-Heretic-Ultra-Strata
- Base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paquete Strata Ultra: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Pesos Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
