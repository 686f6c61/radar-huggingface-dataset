# muvon/hindsight

## Resumen

hindsight-v4 es un verificador no generativo y calibrado para sesiones de agentes de código. Desarrollado por el usuario muvon y publicado bajo licencia Apache 2.0, no produce texto: recibe la traza canónica de eventos de una sesión (turnos de usuario, mensajes del agente, llamadas a herramientas con sus resultados y diffs) y predice, en cada frontera de turno de usuario, si el siguiente turno será una corrección y de qué tipo (not-done, unrequested, rule-violation, blind-action, drift, communication, damage, quality, ungrounded).

El modelo parte de microsoft/unixcoder-base, un encoder de código, y lo afina de extremo a extremo. Sobre esa representación añade un segundo nivel: una GRU que procesa los últimos 24 vectores de evento con una lectura por atención condicionada a la última petición del usuario, y cabezas de clasificación calibradas con Platt sobre una partición reservada. La innovación conceptual es que se entrena con etiquetas hindsight (lo que el usuario hizo realmente después), nunca con las afirmaciones del propio agente, lo que evita el sesgo de autoinforme.

Es relevante porque ataca un problema poco cubierto: detectar de forma anticipada cuándo un agente de código va por mal camino, como señal de ranking o de rechazo dentro de un pipeline de agentes. El repositorio ocupa 1,6 GB e incluye pesos en safetensors para el encoder, un checkpoint PyTorch para el nivel 2 y una exportación ONNX pensada para ejecución en CPU mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder UniXCoder-base afinado + GRU sobre ventana de 24 eventos con lectura por atención y cabezas de clasificación |
| Parametros totales | no disponible (repo de 1,6 GB; el encoder base es uniXCoder-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 24 eventos en el nivel 2; longitud de tokens del encoder no disponible |
| Tipos de cuantizacion | fp32 (recomendado), int8 y ONNX comparados en quant_bench.json; el autor indica mantener fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (encoder), model.pt (nivel 2 y cabezas), ONNX (encoder.onnx, level2.onnx) |

## Arquitectura y entrenamiento

El modelo es un verificador en dos niveles. El nivel 1 es microsoft/unixcoder-base afinado de extremo a extremo, que convierte cada evento (texto más un vector de características estructurales) en un vector normalizado. El nivel 2 es una GRU que consume los últimos 24 vectores de evento y produce una lectura por atención condicionada a la última petición del usuario; sobre esa lectura se aplican cabezas de clasificación calibradas con Platt sobre una partición reservada. Las entradas son únicamente textos de evento y características estructurales: no hay etiquetadores ni identificador de fuente (se usa el slot de fuente desconocida), de modo que el modelo puede operar sobre trazas de cualquier harness.

El entrenamiento usa etiquetas hindsight, es decir, lo que el usuario hizo realmente en el turno siguiente, en lugar de las afirmaciones del agente. La partición de test está separada por repositorio y por usuario. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplica a un modelo no generativo). La exportación ONNX (encoder.onnx, level2.onnx, tokenizer.json, hindsight.json) es la que carga octolib::hindsight en Rust sobre ONNX Runtime en CPU, y funciona sin los etiquetadores de nivel 1 (sus slots se rellenan con ceros) alimentando el slot de fuente desconocida.

## Capacidades

- Predicción de corrección en cada frontera de turno de usuario, con una cabeza global any-correction y nueve cabezas de clase: not_done, unrequested, rule_violation, blind_action, drift, communication, damage, quality y ungrounded.
- Verificación no generativa: no produce texto ni razonamiento libre, solo logits y probabilidades calibradas.
- Procesamiento de trazas multimodales a nivel de evento: turnos de usuario, mensajes del agente, llamadas a herramientas con resultados y diffs.
- Ventana temporal de 24 eventos con lectura condicionada a la última petición del usuario.
- Independencia de harness: sin identificador de fuente, con slot de fuente desconocida, lo que permite usarlo sobre trazas de Claude Code, Codex u otros entornos.
- Calibración Platt de las cabezas para usar las salidas como señal de ranking o de rechazo.
- Ejecución en CPU vía ONNX Runtime, sin necesidad de GPU.
- No dispone de tool calling, function calling, capacidades de agente, multilingües declaradas ni modo thinking.

## Casos de uso

- Señal de rechazo en pipelines de agentes de código: en cada turno del usuario, consultar la cabeza any-correction y descartar o marcar la trayectoria cuando la probabilidad supere un umbral, dado que la cobertura a 80 % de precisión es 0,04 y el uso previsto es como ranking.
- Detección temprana de tareas no completadas: la cabeza not_done (AUROC 0,798 global, 0,817 en Claude Code local) permite avisar al orquestador antes de que el usuario tenga que repetir la petición.
- Control de acciones no solicitadas: la cabeza unrequested (AUROC 0,794 global, 0,885 en Claude Code local) sirve para frenar agentes que modifican ficheros o ejecutan comandos fuera del alcance pedido.
- Auditoría de violaciones de reglas del repositorio: la cabeza rule_violation (AUROC 0,735 global, 0,884 en Claude Code local) se integra en revisiones automáticas de sesiones para marcar turnos que incumplen convenciones del proyecto.
- Monitorización de deriva y calidad en producción: las cabezas drift y quality permiten agregar métricas por sesión y detectar degradación del comportamiento del agente a lo largo del tiempo.
- Evaluación comparativa de harnesses: al no depender de la fuente y funcionar sobre trazas canónicas, se puede aplicar el mismo verificador a sesiones de Claude Code, Codex y SWE-chat para comparar tasas de corrección por entorno.
- Filtrado de datos para reentrenamiento: usar las predicciones como etiqueta débil para seleccionar sesiones problemáticas antes de incluirlas en un conjunto de mejora del agente.
- Despliegue ligero en herramientas locales: la exportación ONNX en CPU permite incorporar el verificador dentro de un CLI en Rust sin infraestructura de GPU.

## Benchmarks y rendimiento

AUROC en la partición de test reservada, separada por repositorio y usuario, con escalado Platt:

| Cabeza | Todas las fuentes | Claude Code local | Codex local | SWE-chat |
|---|---|---|---|---|
| correction | 0,732 | 0,769 | 0,758 | 0,722 |
| not_done | 0,798 | 0,817 | 0,667 | 0,793 |
| unrequested | 0,794 | 0,885 | 0,653 | 0,811 |
| rule_violation | 0,735 | 0,884 | 0,806 | 0,727 |
| blind_action | 0,675 | 0,297 | 0,842 | 0,662 |
| communication | 0,630 | 0,679 | 0,852 | 0,597 |
| quality | 0,699 | 0,786 | 0,754 | 0,662 |
| ungrounded | 0,652 | 0,566 | 0,773 | 0,657 |

Cobertura a 80 % de precisión en la cabeza any-correction: 0,04. La cabeza other no es utilizable. En quant_bench.json se comparan fp32, int8 y ONNX en CPU, con recomendación del autor de mantener fp32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el encoder base es de tamaño base y el nivel 2 es una GRU pequeña, por lo que la huella es reducida en fp32.
- GPU recomendadas: no se especifican; el autor recomienda fp32 y la ruta de despliegue principal es CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM, aunque no se publican cifras exactas.
- Opciones de despliegue: ONNX Runtime en CPU mediante octolib::hindsight (Rust), exportación ONNX (encoder.onnx, level2.onnx, tokenizer.json, hindsight.json), transformers para el encoder en safetensors y PyTorch para model.pt.
- Latencia y throughput: no disponibles; quant_bench.json contiene la comparación fp32 frente a int8 y ONNX en CPU, pero los valores no se detallan en la información proporcionada.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de verificación de sesiones de agentes de código con etiquetas hindsight. Como referencia del componente base:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muvon/hindsight | Verificador de sesiones de agente (encoder + GRU) | no disponible | ventana de 24 eventos | Apache 2.0 | Hugging Face, ONNX |
| microsoft/unixcoder-base | Encoder de código | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de verificación de agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cobertura a 80 % de precisión en any-correction es solo 0,04: el modelo debe usarse como señal de ranking o rechazo, no como clasificador binario de alta precisión.
- La cabeza other no es utilizable.
- Rendimiento muy desigual por fuente: blind_action cae a AUROC 0,297 en Claude Code local, mientras que communication baja a 0,597 en SWE-chat y not_done a 0,667 en Codex local.
- El modelo no genera texto ni explicaciones; solo devuelve logits y probabilidades calibradas.
- No se declaran idiomas soportados, lo que impide garantizar comportamiento multilingüe.
- Depende de la calidad y el formato de la traza canónica de eventos; trazas incompletas o con esquema distinto pueden degradar las predicciones.
- En la exportación ONNX sin etiquetadores de nivel 1, los slots correspondientes se rellenan con ceros, lo que puede alterar la calibración respecto a la versión completa.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en las cabezas.
- No se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base microsoft/unixcoder-base, cuya licencia no se detalla en la información proporcionada.
- El autor recomienda fp32; int8 y ONNX se comparan pero no se aconsejan como configuración principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muvon/hindsight
- Modelo base: https://huggingface.co/microsoft/unixcoder-base
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
