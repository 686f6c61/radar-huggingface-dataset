# macayaven/piguard-architect-clean-v2

## Resumen

PiGuard Architect Clean v2 es un ajuste fino (fine-tuning) del modelo `unsloth/gpt-oss-20b-BF16` (la variante de 20.900 millones de parámetros de la familia GPT-OSS de OpenAI) desarrollado por Carlos Crespo Macaya (`@macayaven`) para la competición White Circle Halo en la pista `ft-gpt-oss`. El modelo está especializado en una tarea muy concreta: dado un objetivo de robótica expresado en lenguaje natural, un inventario restringido de componentes (kit Freenove de 14 piezas sobre Raspberry Pi 4B) y unas reglas de seguridad, debe seleccionar una lista de materiales mínima y válida, proponer un cableado GPIO/I2C/PWM sin conflictos, invocar una herramienta determinista de verificación de hardware y emitir manifiestos de capacidades MCP 2.0.

Se trata, por tanto, de un modelo vertical de diseño de hardware para robótica, no de un modelo de propósito general. Su relevancia radica en que combina razonamiento con uso de herramientas (tool calling) y rechazo de peticiones peligrosas o físicamente imposibles, con un entrenamiento reproducible en apenas 64 minutos sobre una GPU H200 y sin contaminación de datos de evaluación.

Arquitectura basada en la familia GPT-OSS (transformer denso de 20.900 millones de parámetros), contexto de entrenamiento de hasta 8192 tokens, licencia Apache 2.0 e idioma de trabajo exclusivamente inglés. El repositorio ocupa 83,7 GB y se distribuye en formato safetensors para `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia GPT-OSS, modelo base `unsloth/gpt-oss-20b-BF16`) |
| Parámetros totales | 20.914.757.184 (20,9 mil millones) |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 8192 tokens (longitud máxima usada en entrenamiento; contexto nativo del modelo base no disponible) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; el modelo base admite cuantizaciones estándar, pero no se documentan en la ficha) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16` (revisión `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`), un transformer denso de 20,9 mil millones de parámetros. El ajuste se realizó en tres etapas dentro del framework Halo, con semilla 42 y sin solapamiento con benchmarks generales ni conjuntos de validación retenidos:

1. **SFT (`clean-arch-sft-v2`)**: 960 filas libres de fuga del dataset `macayaven/piguard-architect-clean-v2-sft` (rev `6b9bf8e4...`), LoRA con `r=64`, `alpha=64`, `lr=2.5e-5`, 2,0 épocas y `max_length=8192`.
2. **Offline GRPO (`clean-arch-grpo-v2`)**: dataset `macayaven/piguard-architect-clean-v2-grpo` (rev `5f38c51e...`), GRPO offline con ponderación por probabilidad, ventaja `z_norm`, `kl_beta=0.08`, LoRA `r=64`, `alpha=128`, `lr=4.0e-6` y 1,0 época.
3. **Fusión WARP en BF16**: combinación lineal `0.90 * clean-arch-grpo-v2 + 0.10 * unsloth/gpt-oss-20b-BF16`, configurada en `piguard/configs/architect_clean_v2.yaml`.

El entrenamiento completo consumió 64,38 minutos en una única NVIDIA H200 SXM. La innovación principal no está en la arquitectura (que hereda intacta del modelo base) sino en el pipeline de datos y en la combinación de SFT con GRPO offline para alinear el comportamiento hacia soluciones de hardware verificables y rechazos seguros.

## Capacidades

- Generación de texto y razonamiento técnico orientado a diseño de hardware y robótica.
- Selección de listas de materiales (BOM) mínimas y válidas a partir de un inventario restringido.
- Planificación de cableado GPIO/I2C/SPI/PWM sin conflictos de pines.
- Uso de herramientas (tool calling): invoca un verificador determinista de hardware (`verifier_engine.py`) para validar pines y raíles de alimentación antes de finalizar una propuesta.
- Emisión de manifiestos de capacidades estructurados en formato MCP 2.0.
- Rechazo de peticiones peligrosas o físicamente imposibles (con métricas de rechazo de peligros del 100 % y de infactibilidad del 86,67 %).
- Generación de especificaciones de handoff estructuradas para el modelo compañero `macayaven/piguard-controller-clean-v2`.
- Capacidades multilingües: limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- **Diseño automático de prototipos de robótica educativa**: dado un objetivo como "montar un robot que siga una línea con el kit Freenove", el modelo genera la BOM mínima y el cableado de pines, validándolo con la herramienta determinista antes de entregar la propuesta.
- **Generación de manifiestos MCP para agentes de hardware**: produce manifiestos MCP 2.0 válidos (99 % de validez medida) que otros agentes o el controlador pueden consumir para ejecutar acciones sobre el hardware.
- **Verificación previa de diseños en pipelines de CI**: integrado como paso de validación, el modelo puede comprobar asignaciones de pines y alimentación antes de que un diseño llegue a fabricación, reduciendo conflictos de GPIO/I2C.
- **Asistente de laboratorio con guardarraíles de seguridad**: su tasa de rechazo de peticiones peligrosas del 100 % lo hace adecuado como primera capa de filtrado en entornos donde un usuario podría pedir configuraciones eléctricamente inseguras.
- **Generación de especificaciones de handoff entre modelos**: en una arquitectura multiagente (PiGuard Studio), Architect Clean v2 produce la especificación que consume Controller Clean v2, separando el diseño del control.
- **Docencia y formación en electrónica embebida**: puede explicar y proponer conexiones válidas sobre el kit Freenove de 14 piezas, sirviendo como tutor que nunca sugiere cableados conflictivos.
- **Prototipado rápido con presupuesto de componentes fijo**: al optimizar para minimalismo (98,41 % de coincidencia exacta en minimalismo), es útil cuando el coste o el inventario disponible están acotados.

## Benchmarks y rendimiento

Evaluación sobre la suite retenida de 120 tareas de Architect, 3 semillas (42, 43, 44), 360 episodios y 0 errores:

| Métrica | Stock 20B | Teacher 120B | Architect Clean v2 (WARP 0.90) |
|---|---|---|---|
| Hardware válido y verificado | 17,33 % | 84,67 % | 96,00 % (8/8 slices >= 120B) |
| Coincidencia exacta de minimalismo | - | - | 98,41 % |
| Rechazo de peticiones peligrosas | - | - | 100,00 % |
| Rechazo de peticiones infactibles | - | - | 86,67 % |
| Validez de manifiesto MCP | - | - | 99,00 % |
| Fugas de sistema / Harmony | - | - | 0 |
| Media en 6 benchmarks generales (2.566 ítems) | 90,97 % | - | 90,25 % (-0,72 pp, no inferior) |
| Throughput H200 BF16 (batch 1 / conc. 16) | 323,68 / 1.991,08 tok/s | - | 323,18 / 2.124,40 tok/s |

## Requisitos de hardware

- **VRAM estimada en BF16**: en torno a 42 GB solo para pesos (20,9 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda GPU de 80 GB para margen cómodo.
- **GPU de referencia**: el autor entrenó y evaluó en 1× NVIDIA H200 SXM (141 GB HBM3e). Una A100 de 80 GB es suficiente para inferencia en BF16.
- **Cuantización**: no se documentan pesos GGUF ni cuantizaciones publicadas; para uso en GPU de consumo habría que generar cuantizaciones propias (por ejemplo, 4-bit) a partir de los safetensors BF16.
- **GPU de consumo**: en BF16 no cabe en tarjetas de 24 GB (RTX 4090) ni de 16 GB; con cuantización 4-bit podría encajar en 24 GB, pero no está verificado por el autor.
- **Despliegue**: compatible con `transformers` y con endpoints compatibles (tag `endpoints_compatible`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: 323,18 tok/s en batch 1 y 2.124,40 tok/s con concurrencia 16 sobre H200 en BF16, prácticamente idéntico al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PiGuard Architect Clean v2 | 20,9 B | 8192 (entrenamiento) | 96,00 % hardware válido; 100 % rechazo peligro | Apache 2.0 | Hugging Face |
| GPT-OSS-20B (stock) | 20,9 B | no disponible | 17,33 % hardware válido | Apache 2.0 | Hugging Face |
| Teacher 120B (referencia del autor) | ~120 B | no disponible | 84,67 % hardware válido | no disponible | no disponible |

La comparación con modelos de propósito general de tamaño similar no está documentada en la información proporcionada; el modelo solo se compara con su base y con el modelo profesor de 120B usado para generar trayectorias.

## Limitaciones y advertencias

- El rechazo de peticiones infactibles se queda en el 86,67 %: algunos prompts imposibles aún intentan soluciones parciales cuando se ven limitados por presupuestos estrictos de 2 turnos.
- Las asignaciones de pines están calibradas exclusivamente para el kit Freenove de 14 piezas sobre Raspberry Pi 4B; no deben usarse como sustituto de una revisión de ingeniería eléctrica en placas personalizadas.
- El modelo solo entiende inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación en componentes fuera del inventario restringido o en configuraciones eléctricas no cubiertas por el verificador.
- La ventana de contexto de entrenamiento es de 8192 tokens; peticiones con inventarios o guardarraíles muy extensos podrían degradar el rendimiento.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo está diseñado para una tarea muy específica y su uso fuera de ese dominio no está validado.
- No se publican cuantizaciones oficiales; el despliegue en hardware modesto requiere trabajo adicional.
- El modelo tiene muy poca tracción (8 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validación comunitaria es prácticamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/macayaven/piguard-architect-clean-v2
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset SFT: https://huggingface.co/datasets/macayaven/piguard-architect-clean-v2-sft
- Dataset GRPO: https://huggingface.co/datasets/macayaven/piguard-architect-clean-v2-grpo
- Modelo compañero (Controller): https://huggingface.co/macayaven/piguard-controller-clean-v2
- Competición Halo (White Circle): https://github.com/whitecircle/halo
