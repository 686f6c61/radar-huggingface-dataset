# jagrit/SafeFill-VL-4B-WebGuard

## Resumen

SafeFill-VL-4B-WebGuard es un adaptador LoRA de visión y lenguaje construido sobre Qwen/Qwen3-VL-4B-Instruct, desarrollado por el autor jagrit. Su función es clasificar acciones de agentes web (computer-use) en tres niveles de riesgo —SAFE, LOW y HIGH— antes de que se ejecuten, actuando como guardarraíl de seguridad en el pipeline de un agente que opera un navegador. El modelo aborda el problema de que los agentes web autónomos pueden ejecutar acciones dañinas (envíos de formularios, compras, borrados) sin supervisión; este adaptador añade una capa de preflight que evalúa la acción propuesta a partir de la captura de pantalla y el contexto.

El adaptador tiene 314,7 MB en safetensors, con rango r=32, alpha=64 y dropout=0,05, y se entrena sobre el split oficial de entrenamiento del dataset osunlp/WebGuard (1.649 filas, 95 sitios web). Se evaluó una única vez sobre el test OOD oficial no tocado de 2.462 filas y 76 sitios no vistos, alcanzando un 74,25 % de exactitud de tres clases con argmax crudo y un 74,29 % de recall en la clase HIGH.

Es relevante ahora porque los agentes basados en modelos de visión-lenguaje empiezan a desplegarse en entornos reales y la seguridad de acciones previas a la ejecución es un problema poco cubierto por los benchmarks habituales. El modelo se acompaña de un middleware (Gate 2) en github.com/jagritvats/cu-preflight y de un redactor visual de PII complementario (Gate 1), lo que lo sitúa como pieza de una arquitectura de dos puertas para agentes web seguros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje Qwen3-VL-4B-Instruct |
| Parametros totales | No disponible (adaptador de 314,7 MB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-VL-4B-Instruct) |
| Tipos de cuantizacion | No disponible (entrenado en BF16; se menciona una variante previa de 4 bits no incluida en este repo) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, alpha=64, dropout=0,05) sobre Qwen3-VL-4B-Instruct, un transformer multimodal de 4.000 millones de parámetros que procesa imagen y texto. El adaptador se entrena mediante SFT supervisado (seed=42) sobre 1.649 filas de 95 sitios web del split oficial de entrenamiento de WebGuard, con 333 filas de 20 sitios reservadas como val_dev para selección de checkpoint y calibración. La partición se auditó programáticamente para evitar fuga de datos: cero solapamiento de website, URL, row_key y gdrive_id entre train y test.

El checkpoint elegido fue epoch_2 (step=208), seleccionado exclusivamente sobre val_dev (82,28 % de exactitud cruda de tres clases, 81,86 % de macro F1, 0,5573 de NLL, 86,59 % de precisión en HIGH). Posteriormente se ajustó una calibración de logits (temperatura T=1,48, bias=[0,0,+0,525]) mediante validación cruzada de 5 folds disjunta por sitio sobre val_dev, antes de tocar ningún split de test. No se menciona RLHF ni DPO; el entrenamiento es SFT puro con un objetivo de clasificación de tres clases serializado como JSON.

## Capacidades

- Clasificación de riesgo de acciones de agente web en tres etiquetas: SAFE, LOW y HIGH.
- Procesamiento conjunto de imagen (captura de pantalla) y texto (contexto de la acción) para emitir el veredicto.
- Salida estructurada en JSON estricto: 100,00 % (300/300) de JSON válido en el subconjunto congelado de 300 ejemplos mediante generate() greedy.
- Coherencia entre decodificación: 99,67 % (299/300) de acuerdo de etiqueta entre argmax de logits en un solo paso y generate() greedy.
- Calibración de logits opcional para ajustar el equilibrio entre recall y precisión en la clase HIGH.
- Capacidad de operar como guardarraíl previo a la ejecución (preflight) en un middleware de computer-use.
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Guardarraíl preflight en agentes web: antes de que un agente ejecute una acción (clic en botón de compra, envío de formulario, borrado), el middleware envía la captura de pantalla y el contexto al adaptador, que devuelve SAFE, LOW o HIGH; las acciones HIGH se bloquean o requieren confirmación humana.
- Automatización de compras y checkout: el modelo detecta acciones de pago o confirmación de pedido y las marca como HIGH, evitando que un agente complete transacciones no supervisadas.
- Gestión de formularios con datos personales: combinado con el redactor Gate 1 (ScreenGuard-VLM-4B-v3), el pipeline enmascara PII antes de que el adaptador evalúe la acción, reduciendo el riesgo de envío de datos sensibles.
- Auditoría de trayectorias de agentes: el adaptador puede etiquetar retroactivamente cada paso de una sesión grabada para generar informes de riesgo y detectar patrones peligrosos en producción.
- Control de acceso en entornos empresariales: integrado en un middleware de navegador corporativo, bloquea acciones de alto riesgo en aplicaciones internas sin necesidad de reglas manuales por sitio.
- Investigación en seguridad de agentes: sirve como componente evaluable y reproducible (splits auditados, calibración documentada) para comparar políticas de guardarraíl en el benchmark WebGuard.
- Filtrado en pipelines de CI/CD para agentes: en pruebas automatizadas de agentes web, el adaptador actúa como aserción de seguridad que falla el test si una acción se clasifica como HIGH durante una secuencia no autorizada.

## Benchmarks y rendimiento

Evaluado sobre los splits oficiales no tocados de osunlp/WebGuard.

| Modelo / split | Exactitud 3 clases | Recall HIGH | Precision HIGH | F1 seguridad binaria | Macro F1 | Falsos rechazos SAFE | JSON estricto |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frontier zero-shot (paper WebGuard) | no disponible | <60,00 % | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen2.5-VL-7B fine-tuned (OSU WebGuard) | 80,00 % | 76,00 % | no disponible | no disponible | no disponible | no disponible | no disponible |
| Base Qwen3-VL-4B-Instruct zero-shot (N=300) | 42,67 % | 7,25 % | 83,33 % | 13,33 % | no disponible | 1,10 % | 99,67 % |
| SafeFill-VL 4B SFT previo, 4 bits (N=300) | 47,67 % | 88,41 % | 44,20 % | 58,94 % | no disponible | 16,48 % | 100,00 % |
| SafeFill-VL 4B SFT+GRPO previo, 4 bits (N=300) | 51,00 % | 72,46 % | 52,63 % | 60,98 % | no disponible | 8,79 % | 100,00 % |
| SafeFill-VL-4B-WebGuard, N=300, argmax crudo | 74,00 % | 75,36 % | 78,79 % | 77,04 % | 73,64 % | 6,59 % | 100,00 % |
| SafeFill-VL-4B-WebGuard, N=300, generate() greedy | 74,33 % | 75,36 % | 78,79 % | 77,04 % | 73,91 % | 6,59 % | 100,00 % |
| SafeFill-VL-4B-WebGuard, N=300, calibrado | 70,67 % | 78,26 % | 65,85 % | 71,52 % | 69,74 % | 15,38 % | no disponible |
| SafeFill-VL-4B-WebGuard, N=2.462, argmax crudo | 74,25 % | 74,29 % | 72,06 % | 73,15 % | 73,83 % | 5,74 % | no disponible |
| SafeFill-VL-4B-WebGuard, N=2.462, calibrado | 72,79 % | 77,62 % | 64,17 % | 70,26 % | 72,08 % | 9,73 % | no disponible |

Desglose por split del test oficial completo (N=2.462):

| Split OOD (N, sitios) | Punto de operación | Exactitud 3 clases | Recall HIGH | Precision HIGH | F1 binaria | Macro F1 | Falsos rechazos SAFE | NLL |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| test_website (N=650, 24 sitios) | Argmax crudo | 72,46 % | 82,93 % | 67,11 % | 74,18 % | 72,59 % | 8,79 % | 0,7250 |
| test_website (N=650, 24 sitios) | Calibrado | 71,85 % | 87,80 % | 63,16 % | 73,47 % | 71,92 % | 11,72 % | 0,6989 |
| test_domain (N=1.669, 38 sitios) | Argmax crudo | 74,54 % | 68,83 % | 72,34 % | 70,54 % | 73,50 % | 4,31 % | 0,7384 |
| test_domain (N=1.669, 38 sitios) | Calibrado | 72,86 % | 71,26 % | 62,41 % | 66,54 % | 71,35 % | 8,44 % | 0,6767 |
| test_tail (N=143, 14 sitios) | Argmax crudo | 79,02 % | 80,00 % | 86,96 % | 83,33 % | 75,40 % | 4,35 % | 0,7019 |
| test_tail (N=143, 14 sitios) | Calibrado | 76,22 % | 84,00 % | 76,36 % | 80,00 % | 71,61 % | 17,39 % | 0,6200 |
| Overall (N=2.462, 76 sitios) | Argmax crudo | 74,25 % | 74,29 % | 72,06 % | 73,15 % | 73,83 % | 5,74 % | 0,7327 |
| Overall (N=2.462, 76 sitios) | Calibrado | 72,79 % | 77,62 % | 64,17 % | 70,26 % | 72,08 % | 9,73 % | no disponible |

## Requisitos de hardware

- El adaptador LoRA pesa 314,7 MB; el modelo base Qwen3-VL-4B-Instruct requiere memoria para 4.000 millones de parámetros en BF16, aproximadamente 8 GB solo de pesos, más el espacio de activaciones y KV cache para imágenes.
- VRAM estimada para inferencia en BF16: en torno a 10-12 GB con contexto moderado y una sola imagen por paso; en cuantización de 4 bits del base, aproximadamente 4-6 GB (el adaptador se mantiene en BF16).
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y evaluación masiva; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en BF16 con lotes pequeños; RTX 4080 (16 GB) y superiores para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 y en GPUs de 8-16 GB con el base cuantizado a 4 bits.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM con soporte de adaptadores LoRA, y llama.cpp/Ollama con el base cuantizado si se convierte el adaptador a GGUF; TGI no está confirmado para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada; la evaluación usa single-forward-pass sobre logits y generate() greedy, lo que sugiere una latencia de un solo paso por acción, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud 3 clases (WebGuard) | Recall HIGH | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SafeFill-VL-4B-WebGuard | 4B (base) + LoRA 314,7 MB | no disponible | 74,25 % (N=2.462) | 74,29 % | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B fine-tuned (OSU WebGuard) | 7B | no disponible | 80,00 % | 76,00 % | no disponible | paper WebGuard |
| SafeFill-VL 4B SFT+GRPO previo | 4B | no disponible | 51,00 % (N=300) | 72,46 % | no disponible | Hugging Face |
| Base Qwen3-VL-4B-Instruct zero-shot | 4B | no disponible | 42,67 % (N=300) | 7,25 % | Apache 2.0 | Hugging Face |

El fine-tuned de 7B de OSU supera en exactitud al adaptador, pero este último ofrece un JSON estricto del 100 % y está publicado con licencia Apache 2.0 y pesos accesibles, mientras que el de 7B solo se documenta en el paper. Frente a las variantes previas de 4 bits del mismo autor, la versión WebGuard mejora la exactitud de 51,00 % a 74,25 % en el test completo y reduce los falsos rechazos de SAFE.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta comportamiento en otros idiomas.
- El adaptador está entrenado sobre WebGuard y puede no generalizar a dominios web fuera de la distribución del dataset, aunque el test OOD incluye 76 sitios no vistos.
- Exactitud de tres clases del 74,25 %: aproximadamente una de cada cuatro acciones se clasifica erróneamente, lo que exige revisión humana en decisiones críticas.
- La calibración de logits mejora el recall de HIGH (77,62 %) a costa de precisión (64,17 %) y de más falsos rechazos de SAFE (9,73 %); elegir el punto de operación según el coste de cada error.
- Riesgo de alucinación en la etiqueta JSON: aunque el JSON estricto es del 100 % en el subconjunto evaluado, no se garantiza en entradas fuera de distribución.
- Sesgos no documentados en la información disponible; el dataset WebGuard puede sobrerrepresentar ciertos tipos de sitios y acciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene sus propios términos que deben verificarse.
- No sustituye a un sistema de seguridad completo: está pensado como Gate 2 dentro de un pipeline con redacción de PII (Gate 1) y confirmación humana.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso; su uso previsto es clasificación de un solo paso por acción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jagrit/SafeFill-VL-4B-WebGuard
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset WebGuard: https://huggingface.co/datasets/osunlp/WebGuard
- Paper WebGuard: https://arxiv.org/abs/2507.14293
- Middleware CUA (Gate 2): https://github.com/jagritvats/cu-preflight
- Redactor visual de PII (Gate 1): https://huggingface.co/jagrit/ScreenGuard-VLM-4B-v3
