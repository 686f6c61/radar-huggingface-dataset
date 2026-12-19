# market-oracle/Argos-1.0

## Resumen

Argos-1.0 es un adaptador LoRA (PEFT) publicado por market-oracle sobre el modelo base Qwen/Qwen3.5-9B, orientado a tareas de finanzas, gestión de carteras y asset management, con soporte explícito de tool calling. No es un modelo completo: se distribuye como pesos de adaptador que deben cargarse sobre el checkpoint base de Qwen, lo que reduce el almacenamiento y permite reutilizar las capacidades generales del modelo subyacente. Los idiomas declarados son español e inglés.

El modelo está pensado para asistentes financieros que necesitan invocar herramientas (APIs de cotizaciones, cálculo de métricas de cartera, generación de órdenes simuladas) dentro de flujos de razonamiento multi-paso. Su relevancia radica en que aplica un ajuste específico de dominio sobre un modelo de 9B de la familia Qwen 3.5, un tamaño que cabe en GPUs de consumo con cuantización agresiva y que resulta viable para despliegues locales en entornos con requisitos de privacidad sobre datos financieros.

La ficha se elabora a partir de la información pública disponible en Hugging Face. El acceso al repositorio está restringido (gated): es necesario aceptar condiciones en la plataforma antes de descargar los pesos. No se han publicado detalles sobre el dataset de ajuste, hiperparámetros del LoRA ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (depende del rango y módulos del LoRA; el modelo base tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible (el adaptador puede combinarse con cuantizaciones del modelo base: 4-bit, 8-bit, GGUF) |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA (safetensors del adaptador); requiere cargar el modelo base Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

Argos-1.0 es un adaptador LoRA entrenado mediante PEFT sobre Qwen/Qwen3.5-9B. Al tratarse de un adaptador, la arquitectura efectiva en inferencia es la del modelo base (transformer decoder-only con atención completa y ventana de contexto definida por Qwen3.5-9B) más las matrices de bajo rango inyectadas en las capas seleccionadas durante el ajuste. No se especifican en la información disponible el rango del LoRA, los módulos objetivo (q_proj, k_proj, v_proj, etc.), la tasa de aprendizaje ni el número de épocas.

Tampoco se documenta la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de alineación adicionales (RLHF, DPO) sobre el adaptador. El etiquetado del repositorio indica especialización en finanzas, portfolio-management, asset-management y tool-calling, lo que sugiere un dataset orientado a instrucciones financieras y llamadas a funciones, pero no hay detalles públicos verificables. La innovación principal del proyecto es, por tanto, el ajuste de dominio sobre un modelo de 9B con soporte de herramientas, no una arquitectura novedosa.

## Capacidades

- Generación de texto en español e inglés con especialización declarada en dominio financiero.
- Tool calling / function calling: etiqueta explícita en el repositorio, orientada a invocar APIs de datos de mercado, cálculos de cartera y otras herramientas.
- Razonamiento multi-paso y soporte de agentes: implícito en el caso de uso de portfolio management, aunque no se documenta el esquema de agente concreto.
- Gestión de carteras y asset management: análisis de asignación de activos, cálculo de métricas (rentabilidad, volatilidad, drawdown) y generación de informes, siempre que el modelo base y el adaptador lo permitan.
- Capacidades generales heredadas de Qwen3.5-9B: generación de código, matemáticas y razonamiento general, no verificadas específicamente tras el ajuste.
- Capacidades multimodales, de audio o visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de análisis de cartera: el modelo interpreta una consulta en lenguaje natural ("¿cuál es mi exposición a renta variable europea?") y llama a una herramienta que calcula la asignación a partir de las posiciones del usuario, devolviendo un resumen con cifras concretas.
- Generación de informes periódicos: integrado en un pipeline que recibe datos de mercado vía API y produce un resumen en español o inglés con métricas de rendimiento, usando el tool calling para obtener los datos antes de redactar.
- Simulación de órdenes y what-if: el adaptador puede estructurar llamadas a funciones que simulan el impacto de una compra o venta sobre la cartera, útil en entornos de asesoramiento con validación humana posterior.
- Extracción estructurada de datos financieros: a partir de documentos o noticias, el modelo genera JSON con entidades (ticker, importe, fecha) que alimentan bases de datos internas, aprovechando el soporte de function calling.
- Chatbot de atención al cliente en banca: conversaciones multi-turno en español sobre productos de inversión, con derivación a herramientas internas para consultar saldos o condiciones, siempre con supervisión y trazabilidad.
- Evaluación de riesgo y checklist de cumplimiento: el modelo responde a preguntas sobre perfiles de riesgo y genera listas de verificación, útil como primera capa en flujos de onboarding de clientes.
- Prototipado local con datos sensibles: al ser un adaptador sobre un modelo de 9B, puede desplegarse en una GPU de consumo con cuantización 4-bit, permitiendo pruebas con datos financieros que no deben salir de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-9B en FP16 requiere aproximadamente 18 GB de VRAM; en cuantización 8-bit, unos 9-10 GB; en 4-bit, unos 5-6 GB. El adaptador LoRA añade una sobrecarga mínima (decenas o cientos de MB según el rango).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 o 8-bit; RTX 3090/4080 (16-24 GB) para 8-bit; RTX 4060 Ti 16GB o RTX 3060 12GB para 4-bit.
- Cabe en GPU de consumo: sí, con cuantización 4-bit en GPUs de 8-12 GB, y en 8-bit en GPUs de 16 GB o más.
- Opciones de despliegue: vLLM y TGI para servir el modelo base con el adaptador cargado (soporte PEFT); llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF; Transformers + PEFT para prototipado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argos-1.0 (adaptador sobre Qwen3.5-9B) | 9B base + LoRA | No disponible | Finanzas, tool calling | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Generalista | Apache 2.0 (según el base) | Público |
| Modelos financieros de 7-9B (p. ej. ajustes LoRA sobre Llama o Mistral) | 7-9B | Variable | Finanzas | Variable | Variable |

La comparativa se limita a señalar que Argos-1.0 comparte arquitectura y tamaño con su modelo base y que su diferenciación es el ajuste de dominio y el soporte de tool calling, sin datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Riesgo de alucinación en cifras financieras: cualquier dato numérico generado debe validarse contra fuentes externas; el modelo no tiene acceso a mercados en tiempo real salvo a través de herramientas.
- Sesgos del modelo base: Qwen3.5-9B puede arrastrar sesgos de sus datos de entrenamiento; el ajuste LoRA no los elimina necesariamente.
- Cobertura lingüística limitada a español e inglés; otros idiomas pueden degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero deben cumplirse las condiciones del modelo base Qwen3.5-9B, que pueden incluir requisitos adicionales.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; esto puede afectar a la reproducibilidad y a la automatización de despliegues.
- Ausencia de documentación de entrenamiento: no se conocen el dataset, los hiperparámetros ni las evaluaciones, lo que dificulta auditar el comportamiento del adaptador.
- No apto como asesoramiento financiero regulatorio sin supervisión humana: los outputs deben tratarse como borradores sujetos a revisión.
- El adaptador requiere cargar el modelo base; no es un checkpoint autónomo y no puede desplegarse sin Qwen/Qwen3.5-9B.

## Enlaces

- Hugging Face: https://huggingface.co/market-oracle/Argos-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería PEFT: https://huggingface.co/docs/peft
