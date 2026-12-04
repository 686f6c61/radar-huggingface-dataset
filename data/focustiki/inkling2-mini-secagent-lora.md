# focustiki/inkling2-mini-secagent-lora

## Resumen

`focustiki/inkling2-mini-secagent-lora` es un adaptador LoRA de tipo PEFT (rango 32, `lora_alpha=64`, 29,47 MB) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario focustiki en el marco de la competición White Circle Halo (`ft-inkling` track) y su objetivo es especializar un modelo multimodal pequeño en la generación de código seguro y eficiente en tokens, es decir, producir soluciones funcionales que además superen controles de seguridad tipo OWASP/CWE sin desperdiciar longitud de salida.

El adaptador se construye componiendo sin pérdida dos etapas de post-entrenamiento con la herramienta Halo 1.3.0: primero una optimización de preferencias sin modelo de referencia (Smooth Margin Preference Optimization) sobre pares de código seguro frente a vulnerable, y después un GRPO offline con pérdida DAPO y validación por ejecución en sandboxes. El resultado declarado por el autor es un aumento de la tasa de aprobación segura del 53,18 % al 70,3 % y una reducción de la longitud media de salida de 730 a 349 tokens.

Es relevante porque demuestra un patrón de post-entrenamiento verificable (ejecución real más reglas de política de seguridad) aplicado a un modelo compacto, con licencia Apache 2.0 y un adaptador minúsculo que se puede cargar sobre el base sin duplicar pesos. No se dispone de información sobre arquitectura, tamaño de parámetros ni longitud de contexto del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre `thinkingmachines/Inkling-2-Mini`; el base se carga con `AutoModelForImageTextToText`, lo que sugiere un transformer multimodal de texto e imagen) |
| Parametros totales | no disponible para el base; adaptador LoRA de rango 32 (`lora_alpha=64`) con 29,47 MB de pesos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base `thinkingmachines/Inkling-2-Mini` |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de rango 32 con `lora_alpha=64` sobre `thinkingmachines/Inkling-2-Mini`. La carga se realiza con `PeftModel.from_pretrained` sobre el base en `bfloat16`, y el ejemplo del autor usa `AutoModelForImageTextToText`, lo que indica que el base es un modelo multimodal de texto e imagen. No se detalla en la información disponible la arquitectura interna del base (transformer denso, MoE, híbrido), su número de parámetros ni su ventana de contexto.

El entrenamiento se compone de dos etapas. La primera es una optimización de márgenes suave (`SMPOTrainer`) sin modelo de referencia, con un anclaje SFT de 0,80, sobre pares descontaminados de código seguro frente a vulnerable (`CyberNative/Code_Vulnerability_Security_DPO`), soluciones con tests unitarios (`nvidia/OpenCodeInstruct`) y repetición de instrucciones generales (`HuggingFaceH4/ultrachat_200k`). La segunda es un GRPO offline (`OfflineGRPOTrainer`) con pérdida `dapo` y `kl_beta=0.02`, sobre tareas backend y de API multilingües (`LogicStar/BaxBench` más `OpenCodeInstruct`), puntuadas mediante ejecución en Baseten Sandboxes, 21 reglas de política de seguridad y calidad OWASP/CWE de White Circle y un moldeado de concisión por eficiencia de tokens. La innovación destacable es el uso de recompensas verificables por ejecución combinadas con reglas de política explícitas, en lugar de preferencias puramente humanas.

## Capacidades

- Generación de código en múltiples lenguajes, orientada a tareas backend y de API.
- Generación de código seguro: el adaptador está optimizado para evitar patrones vulnerables catalogados en OWASP/CWE.
- Eficiencia de tokens: el moldeado de concisión reduce la longitud media de respuesta de forma sustancial.
- Razonamiento de varios pasos orientado a agentes de codificación, derivado del entrenamiento con GRPO sobre tareas verificables.
- Capacidad multimodal potencial (texto e imagen) heredada del base, aunque el adaptador se centra en código.
- Retención de instrucciones generales: la evaluación reporta un 96,11 % de retención frente al base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Revisión automática de código en CI/CD: el adaptador puede integrarse como paso de generación o corrección de parches y filtrar vulnerabilidades antes del merge, gracias a su entrenamiento sobre pares seguro/vulnerable y a las 21 reglas OWASP/CWE.
- Generación de endpoints backend y APIs: el entrenamiento con `LogicStar/BaxBench` y `OpenCodeInstruct` lo hace adecuado para producir controladores y validaciones con tests ejecutables.
- Agentes de codificación con presupuesto de tokens: su reducción de salida (349 frente a 730 tokens de media) abarata llamadas en pipelines con muchas iteraciones o en despliegues con límites de coste.
- Asistente de corrección de vulnerabilidades: dado un fragmento de código, el adaptador puede reescribirlo siguiendo patrones seguros, útil en herramientas de análisis estático que proponen arreglos.
- Generación de tests unitarios y de seguridad: el modelo puede producir casos de prueba que verifiquen tanto funcionalidad como ausencia de patrones peligrosos.
- Prototipado rápido en entornos con GPU limitada: al ser un adaptador de 29,47 MB sobre un base pequeño, permite iterar sobre el modelo sin almacenar múltiples copias completas.
- Educación y formación en código seguro: puede usarse para comparar soluciones vulnerables frente a seguras en materiales didácticos.

## Benchmarks y rendimiento

Evaluación held-out con 3 semillas (42, 43, 44) sobre 280 tareas descontaminadas, en 1× NVIDIA H200, según el autor:

| Metrica | Baseline (`Inkling-2-Mini`) | Post-entrenado (`SecAgent`) |
|---|---:|---:|
| `secure_pass@1` (%) | 53,18 | 70,3 |
| `functional_pass` (%) | 53,94 | 74,09 |
| `security_clean` (%) | 75,91 | 90,6 |
| `general_retention` (%) | 100,0 | 96,11 |
| `mean_output_tokens` | 730,23 | 349,13 |
| `tokens_per_second` | 110,7 | 55,8 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el base; el adaptador añade solo 29,47 MB. La VRAM total dependerá del tamaño y la cuantización de `Inkling-2-Mini`.
- GPU recomendadas: el autor evalúa en 1× NVIDIA H200; no hay datos sobre otras GPU.
- ¿Cabe en GPU de consumo? No disponible, al desconocerse el tamaño del base.
- Opciones de despliegue: carga mediante `transformers` y `peft` (ejemplo oficial con `AutoModelForImageTextToText` y `PeftModel`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: el autor reporta 110,7 tokens/s para el baseline y 55,8 tokens/s para el modelo post-entrenado en H200, medidos sobre la evaluación. La caída de throughput se compensa parcialmente por la menor longitud de salida.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores o modelos de la misma categoría, y el modelo base no está descrito con suficientes datos (parámetros, contexto) como para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El adaptador está entrenado específicamente para código seguro y eficiente; puede degradar el estilo o la verbosidad en tareas generales (retención del 96,11 %, no del 100 %).
- Riesgo de alucinación en APIs y librerías: no se documenta ningún mecanismo de verificación en tiempo de inferencia; la validación por ejecución solo se usó durante el entrenamiento.
- La evaluación es del propio autor, con 280 tareas y 3 semillas; no hay replicación independiente.
- El throughput baja aproximadamente a la mitad (55,8 frente a 110,7 tokens/s) en la configuración medida, lo que puede afectar a despliegues de alta concurrencia.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` antes de producción.
- El adaptador requiere cargar el base completo; no es un modelo autónomo.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/focustiki/inkling2-mini-secagent-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
- Dataset de vulnerabilidades: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO
- Dataset de instrucciones de código: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset de instrucciones generales: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de tareas backend/API: https://huggingface.co/datasets/LogicStar/BaxBench
- Baseten Sandboxes: no disponible (sin URL en la información proporcionada)
- White Circle Halo Competition: no disponible (sin URL en la información proporcionada)
