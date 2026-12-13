# Dino21/financial-risk-extractor-phi3-qlora

## Resumen

Dino21/financial-risk-extractor-phi3-qlora es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base microsoft/Phi-3-mini-4k-instruct, desarrollado por el usuario Dino21. Su propósito es la extracción de factores de riesgo estructurados a partir de texto corporativo con estilo de declaración regulatoria (filings). Recibe un pasaje de texto y devuelve un JSON con cada riesgo identificado, su categoría dentro de una taxonomía cerrada de doce elementos, el disparador, el impacto potencial y una severidad.

El modelo es relevante como ejemplo práctico y reproducible de ajuste fino eficiente: el autor documenta el pipeline completo, la generación sintética del dataset, el análisis de diversidad y la evaluación en un repositorio de GitHub. El entrenamiento se realizó en una única GPU T4 de Colab en 6,2 minutos, lo que lo convierte en una referencia útil para quienes quieren evaluar el coste real de un adaptador QLoRA para extracción estructurada.

Se trata, sin embargo, de un proyecto de portafolio con 120 ejemplos sintéticos y sin validación en documentos regulatorios reales. El autor lo declara explícitamente como no apto para producción. La arquitectura subyacente es un transformer denso de Phi-3-mini con 3.821.079.552 parámetros y contexto de 4K tokens, y el adaptador se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-3-mini) con adaptador LoRA sobre el modelo base |
| Parametros totales | 3.821.079.552 (modelo base; el adaptador LoRA añade un número no especificado de parámetros entrenables) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (heredada de Phi-3-mini-4k-instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantización (QLoRA); el adaptador se publica en safetensors. No se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Phi-3-mini-instruct, un transformer denso de aproximadamente 3,8 mil millones de parámetros con ventana de contexto de 4096 tokens. El ajuste se realizó con QLoRA en 4-bit NF4 con doble cuantización, con rango LoRA r=16, alpha=32, dropout de 0,05 y módulos objetivo qkv_proj, o_proj, gate_up_proj y down_proj. Se entrenaron 2 épocas seleccionadas por pérdida de validación, que descendió de 0,6284 a 0,6098; una ejecución previa de 3 épocas mostró sobreajuste en la tercera, con la pérdida de validación al alza mientras la de entrenamiento seguía bajando.

El conjunto de datos consta de 120 ejemplos sintéticos (96 de entrenamiento, 12 de validación y 12 de prueba) generados por un modelo profesor. Los pasajes son inventados, no provienen de filings reales y no mencionan empresas reales. No se documenta el uso de RLHF ni DPO, ni innovaciones técnicas adicionales más allá del propio esquema de extracción con taxonomía cerrada.

## Capacidades

- Extracción de información estructurada: genera JSON con riesgos, categoría taxonómica, disparador, impacto y severidad.
- Clasificación en una taxonomía cerrada de doce categorías: market_risk, credit_risk, liquidity_risk, operational_risk, regulatory_risk, cybersecurity_risk, supply_chain_risk, concentration_risk, geopolitical_risk, technology_risk, litigation_risk y environmental_risk.
- Generación de texto conversacional heredada del modelo base Phi-3-mini-instruct.
- Capacidad de seguir instrucciones y formato de salida definido en el prompt.
- No se documenta soporte de tool calling ni function calling específico para este adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de extracción de riesgos en documentos financieros: el adaptador convierte pasajes con estilo de filing en JSON estructurado con categorías cerradas, útil para validar un esquema de datos antes de invertir en anotación humana.
- Generación de datasets etiquetados de forma asistida: se puede usar como primer paso para preetiquetar grandes volúmenes de texto y luego revisar manualmente, reduciendo el coste de anotación.
- Demostración educativa de QLoRA: sirve como referencia reproducible para cursos y talleres sobre ajuste fino eficiente, dado que el pipeline completo y el análisis de diversidad están publicados.
- Evaluación de pipelines de extracción estructurada: permite comparar estrategias de prompting frente a ajuste fino en una tarea concreta y con una taxonomía bien definida.
- Integración en herramientas de análisis documental internas: puede incrustarse en un flujo que procese borradores o textos de prueba, siempre con revisión humana y sin uso sobre documentación regulatoria real.
- Base para un ajuste posterior con datos reales: al ser un adaptador LoRA pequeño, es un punto de partida para reentrenar con un corpus anotado propio y una taxonomía adaptada al dominio.
- Experimentación con formatos de salida JSON: útil para probar validadores de esquema y mecanismos de reintento ante salidas malformadas en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de validación, que descendió de 0,6284 a 0,6098 en dos épocas.

## Requisitos de hardware

- El adaptador LoRA es pequeño (repo de 7,6 GB, que incluye el adaptador y artefactos), pero requiere cargar el modelo base Phi-3-mini de aproximadamente 3,8 mil millones de parámetros.
- En FP16, el modelo base requiere alrededor de 7,6 GB de VRAM solo para pesos; con overhead de activaciones y caché KV, se recomienda al menos 10-12 GB para inferencia cómoda.
- En cuantización 4-bit (por ejemplo, GGUF Q4), el modelo base ocupa aproximadamente 2,3-2,5 GB, por lo que cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090.
- GPU recomendadas para producción: A100, H100 o L40S si se necesita throughput alto; para pruebas, una T4 de 16 GB es suficiente, como demuestra el propio entrenamiento.
- Opciones de despliegue: el adaptador es compatible con la librería PEFT; para servir el modelo fusionado se puede usar vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF. No se documentan integraciones específicas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dino21/financial-risk-extractor-phi3-qlora | 3,8 B (base) + adaptador LoRA | 4096 | Extracción de riesgos financieros con taxonomía cerrada | MIT | Hugging Face |
| microsoft/Phi-3-mini-4k-instruct | 3,8 B | 4096 | Modelo generalista de instrucciones | MIT | Hugging Face |
| Modelos de extracción de información financiera de gran escala | No disponible | No disponible | Extracción y análisis financiero | Varía | No disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado con solo 120 ejemplos sintéticos generados por un modelo profesor; los pasajes son inventados y no reflejan la distribución real de filings regulatorios.
- El autor declara explícitamente que no está validado para uso en producción sobre documentación regulatoria real.
- Riesgo elevado de alucinación y de generalización deficiente fuera del estilo de texto sintético empleado.
- No se han reportado evaluaciones con métricas estándar (precisión, recall, F1) sobre datos reales.
- Soporte limitado al inglés; no se documentan capacidades multilingües.
- Ventana de contexto de 4096 tokens, insuficiente para documentos largos sin fragmentación previa.
- El adaptador requiere cargar el modelo base por separado, lo que añade complejidad de despliegue.
- Licencia MIT permite uso comercial, pero la falta de validación desaconseja su uso en decisiones financieras o regulatorias sin revisión humana.
- No es asesoramiento financiero; el autor lo indica de forma explícita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dino21/financial-risk-extractor-phi3-qlora
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Repositorio del pipeline y evaluación: https://github.com/Dinojan9901/llm-financial-research-agents
