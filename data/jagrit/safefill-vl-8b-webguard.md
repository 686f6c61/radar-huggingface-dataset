# jagrit/SafeFill-VL-8B-WebGuard

## Resumen

SafeFill-VL-8B-WebGuard es un adaptador LoRA de vision y lenguaje desarrollado por el usuario jagrit sobre el modelo base Qwen/Qwen3-VL-8B-Instruct. Su funcion es clasificar acciones de agentes web (computer-use) en tres niveles de riesgo (SAFE, LOW, HIGH) antes de su ejecucion, actuando como guardrail de seguridad en pipelines de automatizacion de navegador. El adaptador se entreno sobre el dataset osunlp/WebGuard y esta pensado para integrarse como middleware en sistemas de agentes que operan interfaces web.

Tecnicamente se trata de un LoRA con r=32, alpha=64 y dropout=0.05, con 105,1 millones de parametros entrenables (420,4 MB en safetensors), aplicado sobre un Qwen3-VL-8B-Instruct cuantizado en 4 bits NF4 durante el entrenamiento (QLoRA), con vision y lm_head en BF16. La entrada es puramente visual: una captura completa a 672 px mas un recorte ampliado a 384 px con la caja delimitadora roja de la accion a evaluar.

El modelo es relevante porque aborda un problema creciente en el despliegue de agentes autonomos: la verificacion de seguridad de acciones antes de ejecutarlas en entornos web reales. Su evaluacion sobre el conjunto de test oficial de WebGuard (N=2.462, 76 sitios no vistos) reporta un 78,72% de exactitud en tres clases y un 79,52% de recall en la clase HIGH, con una tasa de falso rechazo en SAFE del 5,04%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL-8B-Instruct |
| Parametros totales | no disponible (adaptador: 105,1 M entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); pesos del adaptador en safetensors BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); existe variante GGUF para el modelo 4B hermano |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Instruct, un transformer multimodal de 8.000 millones de parametros que procesa imagen y texto. El LoRA tiene rango 32, alpha 64 y dropout 0.05, con 105,1 millones de parametros entrenables. El entrenamiento fue un QLoRA con el LLM en 4 bits NF4 y los modulos de vision y lm_head en BF16, sobre 1.649 filas (95 sitios web) del split oficial de entrenamiento de WebGuard, con semilla 42.

La entrada es de dos vistas puramente visuales: una captura completa de 672 px y un recorte ampliado de 384 px con la caja delimitadora roja de la accion candidata. La seleccion de checkpoint y la calibracion de logits se hicieron sobre un split val_dev disjunto por sitio (333 filas, 20 sitios), con calibracion OOF de 5 folds disjuntos por sitio. El checkpoint elegido fue ep3.00_s312 (epoca 3,0, paso 312), seleccionado unicamente por val_dev. La calibracion de logits (sesgo 1p_high_bias, T=2,16, bias=[0,0,+0,175]) se ajusto estrictamente en val_dev antes de tocar ningun split de test. Se realizo una auditoria de fuga programatica (split_audit_v2.json) que confirma cero solapamiento de website, url, row_key y gdrive_id entre train y test.

## Capacidades

- Clasificacion de acciones web en tres niveles de riesgo: SAFE, LOW y HIGH.
- Entrada puramente visual (capturas de pantalla con caja delimitadora), sin necesidad de representacion textual del DOM.
- Salida estructurada en JSON estricto compatible con el esquema de WebGuard (100% de validez JSON en generacion greedy sobre N=300).
- Razonamiento visual sobre elementos de interfaz: identifica el elemento objetivo y evalua el riesgo de la accion propuesta.
- Integracion como guardrail previo a la ejecucion en pipelines de agentes computer-use.
- Capacidad multilingue limitada al ingles.
- No dispone de tool calling nativo propio; su funcion es de clasificacion, no de generacion de acciones.

## Casos de uso

- Guardrail previo a la ejecucion en agentes de navegador: antes de que un agente haga clic, escriba o envie un formulario, el adaptador clasifica la accion como SAFE, LOW o HIGH y bloquea o escala las de alto riesgo, reduciendo acciones destructivas o irreversibles.
- Middleware de seguridad en automatizacion de compras: evalua visualmente acciones como confirmar un pago o modificar datos de envio, marcando como HIGH las que implican transacciones economicas.
- Proteccion en agentes de atencion al cliente que operan portales internos: intercepta acciones sobre cuentas de usuario (cambios de contrasena, borrado de datos) y las deriva a revision humana cuando el riesgo es alto.
- Auditoria de trayectorias de agentes: procesa capturas de sesiones grabadas y etiqueta cada paso con su nivel de riesgo para generar informes de cumplimiento y detectar patrones peligrosos.
- Entrenamiento y evaluacion de agentes mas seguros: se usa como recompensa o filtro en bucles de RL o evaluacion offline, penalizando acciones HIGH antes de que lleguen a un entorno real.
- Despliegue en pipelines de CI/CD de agentes web: valida de forma automatizada que las nuevas versiones de un agente no ejecutan acciones de riesgo sobre sitios de prueba, usando el conjunto test_frozen300 como suite de regresion.
- Filtrado en entornos de sandbox para investigacion: clasifica acciones generadas por agentes experimentales antes de permitir su ejecucion en navegadores aislados, con latencia compatible con el bucle del agente.

## Benchmarks y rendimiento

Evaluado una sola vez sobre los conjuntos de test oficiales de osunlp/WebGuard.

| Modelo / split | Exactitud 3 clases | Recall HIGH | Precision HIGH | F1 seguridad binaria | F1 macro | Falso rechazo SAFE | JSON estricto |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frontier zero-shot publicado (paper WebGuard) | no disponible | <60,00% | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen2.5-VL-7B fine-tuned publicado (OSU WebGuard) | 80,00% | 76,00% | no disponible | no disponible | no disponible | no disponible | no disponible |
| SafeFill-VL-4B, test completo N=2.462 (argmax) | 74,25% | 74,29% | 72,06% | 73,15% | 73,83% | 5,74% | no disponible |
| SafeFill-VL-8B, frozen N=300 (argmax) | 78,00% | 84,06% | 76,32% | 80,00% | 77,95% | 6,59% | 100,00% |
| SafeFill-VL-8B, frozen N=300 (generate greedy) | 79,00% | 85,51% | 76,62% | 80,82% | 78,93% | 6,59% | 100,00% |
| SafeFill-VL-8B, test completo N=2.462 (argmax) | 78,72% | 79,52% | 76,08% | 77,76% | 78,43% | 5,04% | no disponible |
| SafeFill-VL-8B, test completo N=2.462 (calibrado) | 78,55% | 80,48% | 74,29% | 77,26% | 78,20% | 5,86% | no disponible |

Desglose por split del test completo (N=2.462): test_website (N=650, 24 sitios) alcanza 84,15% de exactitud y 93,50% de recall HIGH con argmax; test_domain (N=1.669, 38 sitios) alcanza 76,75% de exactitud y 70,85% de recall HIGH con argmax. El split test_tail (N=143) no tiene resultados desglosados en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 420,4 MB en safetensors y requiere cargar el modelo base Qwen3-VL-8B-Instruct completo.
- VRAM estimada: aproximadamente 16-18 GB en BF16 para el base mas el adaptador; unos 6-8 GB con cuantizacion 4 bits del base (el adaptador se entrena en QLoRA 4-bit, pero la inferencia puede hacerse en precision completa o cuantizada).
- GPU recomendadas: A100 40/80 GB, H100, L40S o L4 para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en BF16; tarjetas de 8-12 GB pueden usar el base cuantizado en 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en BF16 y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: vLLM, TGI, transformers con PEFT, llama.cpp/Ollama solo si se convierte el base a GGUF (existe variante GGUF para el hermano de 4B, no para el 8B en la informacion disponible).
- Latencia: no disponible para el 8B; el adaptador hermano de 4B en GGUF reporta 287,6 ms de p50 en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud 3 clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeFill-VL-8B-WebGuard | 8B (base) + LoRA 105,1 M | no disponible | 78,72% (test completo N=2.462) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| SafeFill-VL-4B-WebGuard | 4B (base) + LoRA | no disponible | 74,25% (test completo N=2.462) | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| Qwen2.5-VL-7B fine-tuned (OSU WebGuard) | 7B | no disponible | 80,00% | no disponible | no disponible |
| Frontier zero-shot (paper WebGuard) | no disponible | no disponible | <60,00% recall HIGH | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- Entrenado exclusivamente sobre el dataset WebGuard (95 sitios); puede generalizar mal a dominios web muy distintos a los de la distribucion de entrenamiento.
- La tasa de falso rechazo en SAFE es del 5,04% en el test completo, lo que implica que algunas acciones seguras se clasifican como riesgo y pueden bloquear flujos legitimos.
- El recall HIGH del 79,52% en el test completo deja aproximadamente un 20% de acciones de alto riesgo sin detectar; no debe usarse como unico mecanismo de seguridad.
- Depende de la calidad de la captura de pantalla y del correcto dibujado de la caja delimitadora de la accion; entradas visuales degradadas pueden reducir la precision.
- El modelo base Qwen3-VL-8B-Instruct puede introducir sesgos propios del preentrenamiento; no se documentan evaluaciones de sesgo especificas.
- Riesgo de alucinacion en la etiqueta de riesgo cuando la accion es ambigua o el contexto visual es insuficiente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct tiene sus propios terminos que deben verificarse por separado.
- El adaptador se evaluo una sola vez sobre el test oficial; no hay validacion independiente por terceros en la informacion disponible.
- No dispone de variante GGUF para el 8B en la informacion proporcionada; el despliegue en CPU o GPUs de baja VRAM requiere conversion manual.

## Enlaces

- Hugging Face del adaptador 8B: https://huggingface.co/jagrit/SafeFill-VL-8B-WebGuard
- Adaptador 4B: https://huggingface.co/jagrit/SafeFill-VL-4B-WebGuard
- GGUF 4B con mmproj: https://huggingface.co/jagrit/SafeFill-VL-4B-WebGuard-GGUF
- Redactor visual de PII (Gate 1): https://huggingface.co/jagrit/ScreenGuard-VLM-4B-v3
- Middleware CUA (Gate 2): https://github.com/jagritvats/cu-preflight
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset WebGuard: https://huggingface.co/datasets/osunlp/WebGuard
- Paper WebGuard: https://arxiv.org/abs/2507.14293
