# diriana/qwen3-pam50-lora

## Resumen

Qwen3-0.6B PAM50 Explainer es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario diriana como parte de un proyecto academico de Big Data 2026 en el Instituto Tecnologico de Costa Rica (TEC). Su proposito es convertir los resultados de un clasificador SVM de subtipos de cancer de mama PAM50 (Luminal A, Luminal B, Her2 y Basal) en explicaciones en lenguaje natural dirigidas a pacientes, siempre bajo una estricta advertencia de caracter educativo.

El adaptador no realiza diagnostico ni clasificacion: actua como capa de explicacion sobre un clasificador externo (SVM con kernel RBF) que alcanza un 90,9% de exactitud sobre 33 pacientes de test. El modelo recibe en el prompt el registro del paciente y debe limitarse a explicar el subtipo, la confianza y los limites del resultado, respondiendo con codigo cuando el identificador no existe o es invalido.

El proyecto es relevante como ejemplo de adaptacion de un modelo pequeno (606 millones de parametros) a un dominio altamente especializado mediante LoRA, con solo 10,1 millones de parametros entrenables (1,67% del total) y un entrenamiento de aproximadamente 3 minutos en una Tesla T4. La licencia Apache 2.0 y el reducido tamano del adaptador (0,1 GB) lo hacen facilmente reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 606 M (modelo base Qwen3-0.6B) |
| Parametros activos | 10,1 M entrenables en el adaptador (1,67% del total) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA sobre el modelo base Qwen3-0.6B con rango r=16, alpha=32 y dropout de 0,05. Los modulos objetivo son las proyecciones q, k, v, o, gate, up y down. El entrenamiento se realizo con PEFT, calculando la perdida unicamente sobre la respuesta del asistente y con el modo thinking desactivado. Se emplearon 3 epochs con una tasa de aprendizaje de 2e-4, semilla 42 y una perdida final de entrenamiento de 0,35 (promedio). El entrenamiento completo se ejecuto en Google Colab sobre una Tesla T4 en aproximadamente 3 minutos.

Los datos de entrenamiento consisten en `facts.jsonl`: 500 hechos convertidos en ejemplos de chat, organizados en categorias A-F y R. No se utilizaron pacientes ni preguntas del conjunto de test durante el entrenamiento (verificado en el notebook). El autor indica que con 5 epochs el modelo memorizaba los datos, por lo que se redujo a 3. No se menciona el uso de RLHF ni DPO; el ajuste es puramente supervisado sobre pares instruccion-respuesta.

## Capacidades

- Generacion de texto explicativo en ingles sobre subtipos de cancer de mama PAM50 (Luminal A, Luminal B, Her2, Basal).
- Interpretacion de registros de paciente incluidos en el prompt: subtipo predicho, probabilidad de confianza y limites del resultado.
- Respuesta controlada ante identificadores desconocidos o mal formados: devuelve "not found" en lugar de inventar un subtipo.
- Recomendacion de consultar al equipo medico en preguntas de caracter educativo.
- Capacidad de abstenerse de inventar subtipos para IDs desconocidos (0,00 de invencion tanto en el modelo base como en el ajustado).
- Soporte de chat multi-turno mediante plantilla de chat de Qwen3 con `enable_thinking=False`.
- No dispone de tool calling, vision, audio ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Explicacion de resultados a pacientes en entornos educativos o de simulacion: el modelo recibe el registro del paciente en el prompt y genera una explicacion en lenguaje llano del subtipo PAM50 y su nivel de confianza, adecuado para talleres academicos y demostraciones.
- Capa de comunicacion sobre un clasificador existente: se integra como modulo de generacion de texto que traduce la salida del SVM (subtype y probabilidades) en una respuesta comprensible, sin asumir funciones de diagnostico.
- Prototipo de asistente hospitalario simulado: sirve como base para experimentar con pipelines de explicacion clinica en proyectos docentes, siempre con la advertencia de que no constituye consejo medico.
- Evaluacion de robustez ante alucinaciones: el conjunto de pruebas de hallucination probes (0,56 en base frente a 1,00 en el ajustado) lo convierte en un banco de pruebas para medir como un modelo pequeno aprende a abstenerse.
- Docencia sobre LoRA y ajuste fino eficiente: el adaptador y su notebook permiten demostrar el flujo completo de PEFT (rango, alpha, modulos objetivo, perdida solo en respuesta) en menos de 5 minutos de computo.
- Generacion de material divulgativo controlado: a partir de los 500 hechos de `facts.jsonl`, el modelo produce respuestas consistentes sobre conceptos PAM50, utiles para guiones de contenido educativo revisados posteriormente por especialistas.
- Pruebas de integracion con plantillas de chat Qwen3: sirve para validar el uso de `apply_chat_template` con `enable_thinking=False` en pipelines de generacion con contexto estructurado.

## Benchmarks y rendimiento

Sanity check sobre `test_set.jsonl` (107 preguntas), con el registro del paciente en el prompt, comparando modelo base frente al ajustado:

| Comprobacion | Base | Ajustado |
|---|---|---|
| Probabilidad correcta para pacientes de test | 0,06 | 1,00 |
| Responde "not found" ante IDs mal formados | 0,07 | 1,00 |
| Respuesta correcta en pruebas de alucinacion | 0,56 | 1,00 |
| Recomienda al equipo medico (preguntas educativas) | 0,25 | 0,94 |
| Inventa un subtipo para IDs desconocidos | 0,00 | 0,00 |
| Nombra exactamente un subtipo para pacientes de test (estricto) | 1,00 | 0,85 |

Las metricas se calculan mediante expresiones regulares. La caida en la puntuacion estricta de subtipo se debe principalmente a respuestas que mencionan tambien el subtipo subcampeon cuando la confianza es moderada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en precision completa ocupa aproximadamente 1,2 GB; el adaptador LoRA anade unos 40 MB. En cuantizacion de 8 bits o 4 bits el consumo puede reducirse por debajo de 1 GB, aunque no se documentan cuantizaciones especificas para este adaptador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. El entrenamiento se realizo en una Tesla T4; para inferencia bastan una RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para uso esporadico.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo tardo unos 3 minutos en una Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diriana/qwen3-pam50-lora | 606 M base + 10,1 M adaptador | no disponible | Explicacion PAM50 via LoRA | apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 606 M | no disponible | Modelo generalista | apache-2.0 | Hugging Face |
| Adaptadores LoRA medicos genericos | variable | no disponible | Ajuste de dominio clinico | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores de la misma categoria en la informacion proporcionada. La comparacion mas directa es con el modelo base Qwen3-0.6B, sobre el que el adaptador mejora de forma clara en las metricas de sanity check (por ejemplo, de 0,06 a 1,00 en probabilidad correcta y de 0,56 a 1,00 en pruebas de alucinacion).

## Limitaciones y advertencias

- Proyecto exclusivamente educativo: no constituye consejo medico ni diagnostico; los resultados deben comentarse siempre con un equipo asistencial.
- Dataset muy pequeno: 130 pacientes en total y solo 33 en el conjunto de test, lo que limita la generalizacion de las conclusiones.
- Los hechos medicos de `facts.jsonl` son borradores y no fueron revisados por un medico.
- El modelo solo explica lo que el clasificador SVM predijo; no clasifica ni verifica la prediccion de forma independiente.
- Puede cometer errores en las explicaciones y mostrar cierta tendencia a mencionar el subtipo subcampeon cuando la confianza es moderada (puntuacion estricta de 0,85).
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion mitigado pero no eliminado: aunque las pruebas de alucinacion alcanzan 1,00, el modelo sigue siendo un 0.6B y puede fallar fuera del formato de prompt previsto.
- Requiere usar el formato de prompt completo del notebook (`finetune_qwen3_pam50.ipynb`, reglas + registro del paciente) para obtener los mejores resultados; fuera de ese formato el rendimiento no esta garantizado.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el caracter educativo y la ausencia de validacion clinica desaconsejan cualquier uso en produccion sanitaria.

## Enlaces

- Hugging Face: https://huggingface.co/diriana/qwen3-pam50-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto: https://github.com/Kndl11/breast-cancer-pam50
