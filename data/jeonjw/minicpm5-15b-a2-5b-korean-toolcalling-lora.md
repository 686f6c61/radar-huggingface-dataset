# jeonjw/MiniCPM5-15B-A2.5B-Korean-ToolCalling-LoRA

## Resumen

MiniCPM5-15B-A2.5B Korean Tool-Calling LoRA es un adaptador PEFT LoRA desarrollado por el usuario jeonjw sobre el modelo base `openbmb/MiniCPM5-15B-A2.5B` de OpenBMB. El adaptador especializa el modelo base para la generacion de llamadas a herramientas (tool calling / function calling) en coreano, ingles y mezcla de codigo coreano-ingles, sobre un catalogo de 40 herramientas de asistente cotidiano.

El modelo base es un MoE de 15B parametros totales con 2.5B activos y una ventana de contexto de 512K tokens, distribuido bajo licencia Apache-2.0. El adaptador anade solo 9.4M parametros entrenables (el 0.063% del modelo) mediante LoRA con rango 16 sobre las proyecciones de atencion, y se entreno con QLoRA en Int4 sobre una unica Tesla T4 de 16GB.

Su relevancia radica en que demuestra que es posible adaptar un MoE grande con recursos muy limitados (una GPU consumer de gama media-alta, ~6.6 horas de entrenamiento) para una tarea especifica de agentes con salida estructurada XML nativa de MiniCPM5, mejorando significativamente la exactitud en nombres de herramienta y argumentos frente al modelo base en pruebas sinteticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer; adaptador LoRA PEFT sobre proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) |
| Parametros totales | 15B (modelo base); 9.4M parametros entrenables en el adaptador (0.063%) |
| Parametros activos | 2.5B (modelo base MoE) |
| Longitud de contexto | 512K tokens (modelo base) |
| Tipos de cuantizacion | Int4 NF4 (usada en el entrenamiento QLoRA); no se especifican otras cuantizaciones del adaptador |
| Idiomas soportados | Coreano (ko), ingles (en), mezcla de codigo coreano-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA adapter); libreria `peft` |
| Rango LoRA | r=16, lora_alpha=32, lora_dropout=0.0 |
| Libreria | peft |
| Tamano del repositorio | 0.0 GB (adaptador ligero) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `openbmb/MiniCPM5-15B-A2.5B`, un modelo MoE con 15B parametros totales y 2.5B activos y contexto de 512K tokens. El adaptador LoRA aplica rango 16 con alpha 32 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de la atencion, sin tocar las capas de MLP ni los expertos. Ello da un total de 9.4M parametros entrenables.

El entrenamiento se realizo con Unsloth QLoRA en cuantizacion Int4 (NF4) sobre una unica Tesla T4 de 16GB en Kaggle, en precision fp16 (bf16 no soportado en T4), con `max_length=1024`, batch size 1 y acumulacion de gradientes de 8, learning rate 2e-4 con schedule coseno y warmup del 3%, durante 1 epoca y 250 pasos, con una duracion aproximada de 6.6 horas. La perdida cayo de 0.60 a 0.18 (media de los ultimos 10 pasos: 0.27).

Los datos de entrenamiento son sinteticos, generados con un modelo profesor (`deepseek-ai/deepseek-v4.1-flash-1214`) y validados contra JSON Schema (campos `required`, `type`, `enum`, `additionalProperties`), con deduplicacion entre splits. El conjunto comprende 2,000 ejemplos de entrenamiento, 246 de validacion y 248 de test, repartidos en cinco categorias: `single_tool` (50%), `multi_turn` (20%), `parallel_tools` (10%), `clarification` (10%) y `no_tool` (10%). La distribucion linguistica es 55% coreano, 30% ingles y 15% code-switching coreano-ingles. La salida esperada utiliza el formato XML nativo de MiniCPM5 con etiquetas `<function>` y `<param>` que el modelo registra como tokens especiales.

## Capacidades

- Generacion de llamadas a herramientas en formato XML nativo de MiniCPM5 a partir de un listado de funciones estilo OpenAI.
- Soporte de function calling en coreano, ingles y mezcla de codigo coreano-ingles.
- Llamada a una unica herramienta (`single_tool`), llamadas paralelas a 2 o mas herramientas (`parallel_tools`) y conversaciones multi-turno con resultados de herramientas (`multi_turn`).
- Capacidad de pedir aclaraciones cuando faltan argumentos o son ambiguos, sin emitir llamada (`clarification`).
- Capacidad de abstenerse de llamar a herramientas en charla casual o peticiones fuera de alcance (`no_tool`).
- Reduccion de llamadas falsas: en la evaluacion reportada, `false_call_rate` pasa de 0.333 en el base a 0.00 con el adaptador.
- Razonamiento extendido: el modelo base dispone de modo de pensamiento, aunque la evaluacion se realizo con el modo de pensamiento desactivado (`enable_thinking=False`).
- Capacidades de generacion de texto y codigo heredadas del modelo base (no especificadas en la model card del adaptador).

## Casos de uso

- **Asistentes de atencion al cliente en coreano**: el adaptador puede recibir un catalogo de funciones de negocio (consultas de pedidos, incidencias, devoluciones) y emitir llamadas estructuradas en coreano o en mezcla coreano-ingles, con mejor exactitud en nombres y argumentos que el modelo base (arg_exact_acc 0.947 frente a 0.765 en la evaluacion reportada).
- **Agentes de asistente personal coreano**: con un catalogo de 40 herramientas de uso cotidiano (meteorologia, reparto, calendario, transporte, finanzas, informacion publica, correo, traduccion, documentos), el adaptador esta entrenado directamente para este dominio y detecta cuando no debe llamar a una herramienta.
- **Gestion de llamadas paralelas**: en consultas como "dame el tiempo en Seul y el trafico hacia el aeropuerto", el adaptador puede emitir dos llamadas simultaneas; la exactitud en `parallel_tools` sube de 0.0 (base) a 0.667 con el adaptador.
- **Dialogue con aclaraciones**: cuando falta un argumento obligatorio (por ejemplo la ciudad en una consulta de meteorologia), el modelo formula una pregunta de clarificacion en lugar de inventar el valor; la exactitud en `clarification` sube de 0.667 a 1.00.
- **Integracion en pipelines de agentes via vLLM**: el modelo base puede servirse con vLLM (`vllm serve openbmb/MiniCPM5-15B-A2.5B --enable-auto-tool-choice`) y el adaptador puede cargarse como LoRA adicional para exponer una API compatible con OpenAI en produccion.
- **Prototipado rapido en entornos con GPU limitada**: gracias a que el adaptador pesa pocos MB (repositorio de 0.0 GB) y se entreno en una T4, cualquier equipo con una consumer GPU puede aplicar el adaptador sobre la version cuantizada del base para iterar rapidamente sobre esquemas de herramientas.
- **Exportacion a categorias de llamada unica**: con exactitud 1.00 en `single_tool` en la evaluacion, es adecuado para flujos con una unica funcion por turno, como consultas de estado o activacion de acciones concretas.

## Benchmarks y rendimiento

Evaluacion sobre un subconjunto retenido sintetico de 20 ejemplos del split de test (248 ejemplos), mismo formato de prompt con el modo de pensamiento desactivado:

| Metrica | Base | + Adaptador |
|---|---:|---:|
| `parse_ok_rate` | 1.00 | 0.95 |
| `tool_name_acc` | 0.85 | 0.95 |
| `arg_exact_acc` | 0.765 | 0.947 |
| `exact_match_rate` | 0.65 | 0.90 |
| `false_call_rate` | 0.333 | 0.00 |

Exactitud por categoria:

| Categoria | Base | + Adaptador |
|---|---:|---:|
| `single_tool` (n=10) | 0.80 | 1.00 |
| `clarification` (n=3) | 0.667 | 1.00 |
| `parallel_tools` (n=3) | 0.0 | 0.667 |
| `multi_turn` (n=4) | 0.75 | 0.75 |

Cambios de comportamiento observados en ejemplos de test: el modelo base emitia `Tokyo` / `Seoul` / `Busan` mientras que el adaptador emite `도쿄` / `서울` / `부산` para prompts en coreano y en code-switching.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint base en BF16 ocupa aproximadamente 30GB. Con cuantizacion Int4 NF4 puede ejecutarse en una GPU de 16GB (la model card indica el setup oficial de Unsloth Int4 QLoRA para T4 de 16GB).
- **GPU recomendadas**: el entrenamiento del adaptador se realizo en una Tesla T4 de 16GB. Para inferencia en BF16 se recomienda A100 40/80GB o H100; para inferencia cuantizada, cualquier GPU con 16GB o mas (RTX 4090, T4, A10).
- **Consumer GPU**: cabe en una RTX 4090 (24GB) en cuantizacion Int4; cabe en una T4 de 16GB con el setup de Unsloth descrito en la model card. En tarjetas de 8GB no hay datos publicados.
- **Opciones de despliegue**: Transformers + PEFT (requiere `transformers>=5.25.0` para soporte nativo de `minicpm5_moe`), vLLM (`vllm serve` con `--enable-auto-tool-choice`), Unsloth (para fine-tuning y cuantizacion Int4). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponible.
- **Nota de decodificacion**: el modelo registra `<function`, `<param` y similares como tokens especiales; es obligatorio decodificar con `skip_special_tokens=False` para que las etiquetas XML no desaparezcan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base) | 15B totales / 2.5B activos | 512K | Apache-2.0 | Hugging Face (openbmb) | Base sin adaptador; exact_match_rate 0.65 en tool calling coreano |
| MiniCPM5-15B-A2.5B + Korean Tool-Calling LoRA (este) | 15B + 9.4M entrenables | 512K | Apache-2.0 | Hugging Face (jeonjw) | exact_match_rate 0.90; `false_call_rate` 0.00 |
| Otros modelos de tool calling coreano | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La evaluacion reportada usa un subconjunto de **20 ejemplos** de un conjunto de test sintetico; los numeros deben tomarse como una senal indicativa antes/despues, no como un benchmark completo.
- El modelo fallo el parseo XML en 1 de 20 salidas del adaptador (`parse_ok_rate` 0.95), lo que implica un riesgo de salida mal formada en produccion.
- La categoria `multi_turn` no mostro mejora en la evaluacion (0.75 en base y 0.75 con adaptador).
- El dataset es completamente sintetico, generado por un modelo profesor y validado con JSON Schema; no esta validado sobre trafico real de usuarios.
- El idioma de entrenamiento es coreano e ingles (55/30/15 incluyendo code-switching); el comportamiento en castellano u otros idiomas no se ha evaluado.
- Las etiquetas XML nativas del modelo dependen de decodificar con `skip_special_tokens=False`; un pipeline que elimine tokens especiales rompe la salida de tool calling.
- El adaptador solo modifica las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`); las capacidades generales del modelo base (razonamiento, matemáticas, etc.) permanecen sin cambios.
- La licencia Apache-2.0 del adaptador permite uso comercial; el dataset asociado se distribuye bajo CC-BY-4.0.
- Requiere `transformers>=5.25.0` para el soporte nativo de `minicpm5_moe`; versiones anteriores no pueden cargar el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; es un adaptador recien publicado, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeonjw/MiniCPM5-15B-A2.5B-Korean-ToolCalling-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset de tool calling coreano: https://huggingface.co/datasets/jeonjw/minicpm5-ko-toolcall-data
- Documentacion de fine-tuning Unsloth para MiniCPM5-15B-A2.5B: `OpenBMB/MiniCPM` `docs/finetune/minicpm5-15b-a2.5b/unsloth.md`
- Modelo profesor citado: `deepseek-ai/deepseek-v4.1-flash-1214` (referencia en la model card, sin enlace explicito)
