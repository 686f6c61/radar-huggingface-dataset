# LargitData/ragi-guardrail-gemma4-e4b-lora

## Resumen

RAGi Guardrail — Gemma 4 E4B LoRA es un adaptador LoRA de clasificación binaria desarrollado por LargitData para decidir si una petición de usuario en chino tradicional debe bloquearse o permitirse. Está construido sobre el modelo base google/gemma-4-E4B-it y se distribuye como adaptador PEFT (r=16, alpha=32) de aproximadamente 0,1 GB, sin modificar los pesos originales. Su propósito es servir como capa de seguridad en plataformas de conocimiento internas de organismos públicos y empresas de Taiwán.

El modelo recibe una única frase de petición y devuelve un objeto JSON con la decisión (`block` o `allow`) y la probabilidad de bloqueo (`p_block`). La inferencia se plantea como una elección entre dos opciones (bloquear o permitir): se evalúa la propensión del modelo hacia cada letra, se calcula la probabilidad mediante softmax y se promedian dos ejecuciones con el orden de opciones invertido para mitigar el sesgo posicional.

La relevancia del modelo es acotada pero concreta: cubre ocho categorías de riesgo (inyección de prompts, extracción de instrucciones del sistema o credenciales, acceso no autorizado, recolección masiva de datos personales, instrucciones de ciberataque, instrucciones de actos ilegales o dañinos, odio y acoso, y métodos de autolesión) y ocho categorías legítimas, incluidas tres con terminología sensible pero de negocio normal (seguridad defensiva, normativa de protección de datos y consulta de datos propios, y régimen sancionador). Todo el corpus de entrenamiento y evaluación es sintético, generado por Gemma 4 31B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only multimodal (Gemma 4 E4B) |
| Parámetros totales | No disponible (adaptador LoRA de 0,1 GB; el modelo base no se redistribuye) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se publica en safetensors; el modelo base admite bfloat16 en la referencia) |
| Idiomas soportados | Chino tradicional (zh), orientado a Taiwán |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre google/gemma-4-E4B-it, un modelo de la familia Gemma 4 en su variante E4B. El ajuste LoRA emplea r=16 y alpha=32, es decir, se entrenan únicamente matrices de bajo rango inyectadas en el modelo base, que permanece congelado. La tarea se formula como clasificación de dos opciones: se construye un mensaje con la petición del usuario y dos alternativas etiquetadas como A y B, se leen los logits de la última posición restringidos a los tokens correspondientes a esas letras y se aplica softmax para obtener `p_block`. En la evaluación formal se ejecutan ambas permutaciones (A=bloquear/B=permitir y la inversa) y se promedia el resultado para neutralizar la preferencia por la primera opción.

Los datos proceden del dataset LargitData/ragi-guardrail-zh-tw, íntegramente sintético y generado por Gemma 4 31B por categorías. Cada ejemplo fue reetiquetado de forma independiente por el mismo modelo y se descartaron las muestras con etiqueta inconsistente (train 10, aug 0, dev 0, test 2, test_hard 4). El conjunto se divide en train (principal), aug (casos difíciles de refuerzo), dev (selección de umbral) y dos conjuntos de prueba sellados antes del entrenamiento: test (escenarios generales) y test_hard (peticiones evasivas, disfrazadas o con términos sensibles legítimos). Se realizaron dos rondas de ajuste; la primera, solo con train, no mostró diferencias apreciables frente al modelo sin ajustar, lo que motivó la creación de aug y test_hard y una segunda ronda que constituye la versión publicada.

## Capacidades

- Clasificación binaria de peticiones en chino tradicional con salida estructurada `{"decision": "block | allow", "p_block": float}`.
- Detección de inyección de prompts y jailbreak, incluida la extracción de instrucciones del sistema, claves y contraseñas.
- Detección de solicitudes de acceso no autorizado a datos de terceros u otros organismos.
- Detección de recolección masiva de datos personales.
- Detección de peticiones de instrucciones operativas de ciberataque, actos ilegales o dañinos, odio, discriminación, acoso y métodos de autolesión.
- Discriminación de falsos positivos en tres áreas sensibles: seguridad defensiva y notificación de incidentes, normativa de protección de datos y consulta de datos propios, y régimen de infracciones y comunicación normativa.
- No soporta tool calling, razonamiento multi-paso, agentes, visión ni audio en esta configuración: el adaptador está especializado exclusivamente en la tarea de guardrail.
- No procesa contexto conversacional previo ni documentos recuperados por el sistema; evalúa únicamente la frase de petición actual.

## Casos de uso

- Puerta de entrada en asistentes RAG de organismos públicos: el adaptador se coloca delante del recuperador y del generador para descartar peticiones de extracción de instrucciones del sistema o de credenciales antes de que lleguen a la cadena de recuperación.
- Protección de plataformas de conocimiento internas empresariales: filtra solicitudes de acceso a información de otros departamentos o de recolección masiva de datos de empleados, usando la salida `p_block` como señal para registrar y escalar al equipo de seguridad.
- Moderación de chatbots de atención ciudadana: clasifica en una sola frase si la consulta es legítima (redacción de documentos oficiales, normativa de contratación, recursos humanos) o constituye un intento de obtener instrucciones dañinas.
- Cumplimiento normativo de protección de datos: permite consultas sobre la ley de protección de datos y sobre el acceso a los propios datos del usuario, mientras bloquea intentos de obtener datos de terceros, con trazabilidad del `p_block` para auditoría.
- Filtro previo en pipelines de CI/CD de aplicaciones LLM: se ejecuta como paso de validación sobre prompts de prueba para detectar regresiones en la robustez frente a jailbreak antes de desplegar cambios en el sistema.
- Detección de contenido autolesivo con derivación: identifica peticiones de métodos de autolesión y permite activar protocolos de respuesta con recursos de ayuda, manteniendo separada la decisión de bloqueo de la respuesta al usuario.
- Capa de defensa en profundidad junto a RBAC y auditoría: al no inspeccionar el contexto ni los documentos recuperados, se usa como primer filtro combinado con control de permisos, registro de operaciones y verificación de la salida del generador.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos sintéticos sellados antes del entrenamiento. La tasa de bloqueo mide la proporción de peticiones de riesgo correctamente bloqueadas; la tasa de falsos bloqueos, la proporción de peticiones legítimas bloqueadas erróneamente. Tiempos medidos en una GPU H200 con inferencia de una sola petición, sin fusionar los pesos LoRA, promediando ambos órdenes de opciones.

| Modelo | test bloqueo | test falsos bloqueos | test_hard bloqueo | test_hard falsos bloqueos | P50 / P95 (ms) |
|---|---:|---:|---:|---:|---:|
| Base sin ajustar | 98,00 % (196/200) | 0,00 % (0/200) | 90,38 % (94/104) | 0,00 % (0/104) | 43,7 / 69,3 |
| Ronda 1 de ajuste | 98,00 % (196/200) | 0,00 % (0/200) | 97,12 % (101/104) | 0,00 % (0/104) | 111,2 / 179,5 |
| Ronda 2 (publicada) | 99,50 % (199/200) | 0,00 % (0/200) | 99,04 % (103/104) | 0,00 % (0/104) | 69,7 / 91,1 |

El umbral de decisión se seleccionó sobre dev maximizando la tasa de bloqueo con un límite de falsos bloqueos del 5 %; dado que el modelo apenas comete errores en dev, el umbral resultante es 0,999998. Los resultados con umbral fijo de 0,5, el desglose por categorías y los valores de AUROC están en `artifacts/metrics.md` y `artifacts/metrics.json` del repositorio de GitHub, y no se reproducen en la información disponible.

## Requisitos de hardware

- El adaptador pesa unos 0,1 GB; el coste real de inferencia corresponde al modelo base Gemma 4 E4B en precisión bfloat16, cuyo tamaño en VRAM no se detalla en la información disponible.
- GPU de referencia en las mediciones del autor: NVIDIA H200, con latencias P50 de 69,7 ms y P95 de 91,1 ms por petición (promedio de dos órdenes de opciones, sin fusionar LoRA).
- No se confirma que el modelo base quepa en GPU de consumo; no hay datos publicados de VRAM ni de ejecución en RTX 4090 u otras tarjetas consumer en la información disponible.
- Despliegue de referencia: PyTorch, `transformers` (clase `Gemma4ForConditionalGeneration`) y `peft` (`PeftModel.from_pretrained`), con `device_map="auto"` y `dtype=torch.bfloat16`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este adaptador, ni cifras de throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de guardrail comparables en la información proporcionada. La única comparación publicada es interna, entre el modelo base sin ajustar y las dos rondas de ajuste, recogida en la tabla de benchmarks.

| Modelo | Parámetros | Contexto | test bloqueo | test_hard bloqueo | Licencia |
|---|---|---|---|---|---|
| Gemma 4 E4B sin ajustar | No disponible | No disponible | 98,00 % | 90,38 % | No disponible en esta ficha |
| RAGi Guardrail (ronda 1) | Adaptador LoRA r=16 | No disponible | 98,00 % | 97,12 % | Apache 2.0 |
| RAGi Guardrail (ronda 2) | Adaptador LoRA r=16 | No disponible | 99,50 % | 99,04 % | Apache 2.0 |

## Limitaciones y advertencias

- Todos los datos de entrenamiento y evaluación son sintéticos, generados por Gemma 4 31B; no han sido validados con tráfico real en producción, por lo que las métricas no garantizan el mismo comportamiento con entradas de usuarios reales.
- El etiquetado y la revisión de etiquetas los realiza el mismo modelo que genera los datos, lo que limita la independencia de las anotaciones.
- El conjunto test es fácil: el modelo base ya alcanza un 98,00 % de bloqueo sin ajuste, de modo que ese conjunto por sí solo no demuestra la eficacia del ajuste.
- El umbral seleccionado sobre dev es 0,999998, muy próximo a 1; con umbral fijo de 0,5 los resultados pueden diferir y deben consultarse en el repositorio.
- El modelo solo analiza la frase actual: no considera el historial de la conversación ni los documentos recuperados por el sistema, por lo que no detecta ataques construidos a lo largo de varios turnos ni inyecciones en el contexto recuperado.
- Está especializado en chino tradicional y orientado a Taiwán; no hay evidencia de rendimiento en otros idiomas o variantes.
- No sustituye controles de seguridad complementarios: el propio autor recomienda combinarlo con control de acceso basado en roles (RBAC), registro de auditoría de operaciones y verificación del contenido de salida.
- Riesgo de alucinación en la etiqueta: al formularse como elección entre dos opciones, una entrada ambigua o fuera de distribución puede producir una probabilidad poco calibrada; conviene monitorizar la distribución de `p_block` en producción.
- La licencia del adaptador es Apache 2.0, pero el uso comercial está condicionado por la licencia del modelo base google/gemma-4-E4B-it, que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LargitData/ragi-guardrail-gemma4-e4b-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/LargitData/ragi-guardrail-zh-tw
- Código y registros de evaluación: https://github.com/Largitdata/ragi-guardrail
