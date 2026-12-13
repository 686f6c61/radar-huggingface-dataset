# eschatialabs/Karar-4B

## Resumen

Karar-4B es un modelo de lenguaje turco de 4.539 millones de parámetros (4B) desarrollado por Eschatia Labs, un laboratorio independiente sin ánimo de lucro, y afinado a partir de internlm/Intern-Decision-4B. Su propósito no es la generación libre de texto, sino la clasificación de texto y la toma de decisiones con probabilidades calibradas: recibe un estado (un texto, una consulta, un ticket de soporte), una pregunta y un conjunto de opciones, y devuelve una distribución de probabilidad sobre las opciones. Está etiquetado en Hugging Face con la pipeline `text-classification` y los tags `decision-model`, `calibration`, `conformal-prediction` y `uncertainty`.

El modelo forma parte del ecosistema JevAlt, que incluye un servidor local (JevAlt server) sobre llama.cpp, un evaluador (JevOss) y un conjunto de benchmarks (jevalt-bench). Según la model card, alcanza un 96,8 % de precisión en decisiones turcas reservadas frente al 87,1 % de Kev-4B, con un Brier score de 0,058 frente a 0,214, lo que indica una calibración notablemente mejor. La versión Q4_K_M ocupa 2,71 GB y consume 3,03 GB de RAM en contexto de 4k, lo que lo hace apto para ejecución local en hardware de consumo.

Es relevante ahora porque cubre un nicho poco atendido: modelos pequeños, multilingües (turco e inglés) y con salida probabilística calibrada para enrutamiento, triaje y clasificación en producción, en lugar de generación abierta. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de internlm/Intern-Decision-4B, tag `qwen3_5`); no se detalla más en la información disponible |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra oficial; la model card documenta ejecución con contexto de 4k |
| Tipos de cuantizacion | GGUF Q4_K_M documentado; se distribuyen pesos full-precision en safetensors y builds GGUF aparte |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo eschatialabs/Karar-4B-GGUF) |

## Arquitectura y entrenamiento

La información disponible indica que Karar-4B es un fine-tune de internlm/Intern-Decision-4B, un modelo de decisión de 4B parámetros. Los tags del repositorio incluyen `qwen3_5` y `qwen3.5`, lo que sugiere que la base arquitectónica deriva de la familia Qwen 3.5, aunque la model card no detalla la arquitectura interna (número de capas, dimensiones, tipo de atención). No se especifica si emplea attention lineal, decodificación especulativa u otras innovaciones de eficiencia.

El entrenamiento se realizó sobre el dataset mertkayacs/jevalt-data (también referenciado como eschatialabs/jevalt-data), con datos en turco e inglés. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. Sí se documenta que el modelo preserva un formato de "decision-token" y una calibración específica, gestionada por el backend de JevAlt, y que el servidor local lee las probabilidades de decisión y carga la calibración correspondiente. El test set de evaluación proviene del mismo pipeline de datos que el de entrenamiento, lo que el propio autor advierte implícitamente.

## Capacidades

- Clasificación de texto con salida probabilística calibrada sobre un conjunto de opciones definido por el usuario.
- Decisiones de tipo choice (elección entre varias opciones), yes/no (sí/no) y puntuaciones ordenadas.
- Soporte de opción `unknown` mediante el parámetro `abstain: true`, para casos en que el modelo no debe decidir.
- Modo de razonamiento opcional mediante el parámetro `reasoning` (on/off); la model card no detalla el formato interno.
- Enrutamiento y triaje: asignación de tickets o consultas a equipos o categorías.
- Detección de instrucciones inyectadas en el texto de entrada (planted instruction flips), con una tasa del 19,0 % frente al 36,0 % de Kev-4B.
- Capacidades multilingües limitadas a turco e inglés.
- Integración con tooling local: servidor JevAlt sobre llama.cpp, API compatible con endpoints, y despliegue vía Ollama, LM Studio, Docker Hub, ModelScope y Kaggle.
- No se documentan capacidades de visión, audio ni generación libre de texto; el pipeline declarado es text-classification.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket, una pregunta ("¿Qué equipo debe gestionarlo?") y un conjunto de opciones (facturación, soporte técnico, ventas, cuenta), y devuelve la probabilidad de cada una. El ejemplo registrado en la model card asigna un ticket de cobro duplicado a "Fatura" con un 91,4 % de confianza.
- Enrutamiento de leads comerciales: clasificación de contactos entrantes en categorías como "Sıcak" (caliente), "Tibio" o "Frío", con probabilidad asociada, para priorizar el trabajo del equipo de ventas.
- Verificación de políticas de devolución: preguntas de sí/no con umbral de confianza, por ejemplo si un caso cumple la ventana de devolución de 14 días (ejemplo registrado: "Hayır" con 97,0 %).
- Detección de phishing y correos maliciosos: clasificación de correos en cuarentena o legítimos, con resistencia parcial a instrucciones inyectadas en el cuerpo del mensaje (ejemplo registrado: "Karantina" con 84,2 %).
- Clasificación de severidad de incidencias: asignación de niveles como "Kritik" a caídas de checkout u otros eventos operativos, con probabilidad calibrada para decidir la escalada.
- Detección de información faltante: uso de `abstain: true` para marcar mensajes que no contienen los datos necesarios (por ejemplo, un mensaje de hotel sin el detalle de la reserva), derivando el caso a revisión humana.
- Procesamiento local y en dispositivo: despliegue con Q4_K_M (2,71 GB, 3,03 GB de RAM a 4k de contexto) en portátiles o máquinas sin GPU dedicada, con el servidor JevAlt sobre llama.cpp.

## Benchmarks y rendimiento

| Metrica | Karar-4B | Kev-4B |
|---|---|---|
| Precisión en decisiones turcas reservadas | 96,8 % | 87,1 % |
| Brier score | 0,058 | 0,214 |
| Instrucciones inyectadas que alteran la decisión (planted instruction flips) | 19,0 % | 36,0 % |
| Test en vivo (4 de octubre de 2026) | 113/130 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que el conjunto de test proviene del mismo pipeline de datos que el de entrenamiento.

## Requisitos de hardware

- Inferencia en full precision: el repo principal ocupa 9,4 GB, por lo que requiere al menos ~10 GB de VRAM o memoria unificada para cargar los pesos safetensors.
- Versión Q4_K_M: archivo de 2,71 GB y pico de RAM de 3,03 GB con contexto de 4k, según la model card.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM puede ejecutar la versión Q4_K_M; también funciona en CPU.
- Opciones de despliegue: llama.cpp mediante el servidor JevAlt (`jevalt serve --model mertkayacs/Karar-4B-GGUF`), backend Transformers (`jevalt serve --backend hf`), Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub, ModelScope y Kaggle.
- Latencia y throughput: no disponibles en la información proporcionada.
- El servidor JevAlt añade la API Jev y las probabilidades calibradas; Ollama responde con la letra de la opción, sin calibración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión turca reservada | Brier score | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Karar-4B | 4,54B | no disponible (4k documentado) | 96,8 % | 0,058 | Apache-2.0 | HF, GGUF, Ollama, LM Studio, Docker Hub |
| Kev-4B | no disponible | no disponible | 87,1 % | 0,214 | no disponible | no disponible |
| internlm/Intern-Decision-4B (base) | 4B (según model card) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de clasificación con calibración en turco en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test proviene del mismo pipeline de datos que el de entrenamiento, lo que puede inflar la precisión reportada (96,8 %) respecto a datos reales.
- La tasa de instrucciones inyectadas que consiguen alterar la decisión es del 19,0 %, es decir, aproximadamente una de cada cinco; no es una defensa robusta frente a prompt injection.
- El modelo está diseñado para turco e inglés; el rendimiento en otros idiomas no está documentado.
- No se documentan sesgos conocidos, pero al ser un fine-tune sobre datos generados por un pipeline propio, puede heredar sesgos de ese dataset.
- Riesgo de alucinación: aunque el formato de salida es de clasificación, el modelo es un LLM y podría producir respuestas fuera del conjunto de opciones si no se usa el servidor JevAlt con el formato de decision-token.
- La calibración de probabilidades depende del backend JevAlt; usar Ollama directamente devuelve solo la letra de la opción, sin probabilidades calibradas.
- La longitud de contexto oficial no está especificada; la documentación solo avala 4k en el ejemplo de ejecución local.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (internlm/Intern-Decision-4B) y del dataset de entrenamiento.
- El proyecto es muy reciente (creado en octubre de 2026) y con pocas descargas (41 en el momento de la consulta), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/eschatialabs/Karar-4B
- GGUF builds: https://huggingface.co/eschatialabs/Karar-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Página del proyecto Karar-4B: https://jevalt.mertkayacs.com/models/karar-4b/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Demo Emberwick: https://emberwick.mertkayacs.com
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Guía de ejecución local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
