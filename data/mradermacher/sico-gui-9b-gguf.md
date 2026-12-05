# mradermacher/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B-GGUF es la version cuantizada en formato GGUF del modelo Sico-GUI-9B, desarrollado originalmente por Microsoft y convertido por mradermacher. Se trata de un modelo de lenguaje conversacional de aproximadamente 8.950 millones de parametros (8,95 B), pensado para tareas de dialogo y generacion de texto. La ficha del repositorio no especifica la arquitectura base ni el contexto, pero el tamano y la nomenclatura son coherentes con un transformer decoder-only de la familia de los modelos de 8-9 B.

La relevancia de esta publicacion reside en que ofrece una version lista para inferencia local mediante el ecosistema llama.cpp y derivados (Ollama, LM Studio, etc.), con un conjunto amplio de cuantizaciones que van desde Q2_K hasta Q8_0 y f16. Esto permite desplegar el modelo en hardware consumer con distintos compromisos de calidad y memoria. El repositorio fue creado el 5 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni likes.

No se dispone de informacion publica sobre el entrenamiento, los datos utilizados, la licencia ni los idiomas soportados en la informacion proporcionada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, no confirmado) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 19,5 GB) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo original Sico-GUI-9B de Microsoft. Por el numero de parametros (8,95 B) y el uso de la etiqueta "conversational", se trata con alta probabilidad de un transformer decoder-only ajustado para dialogo, pero no se confirma en la model card disponible. Tampoco se especifican el numero de capas, la dimension oculta, el numero de cabezas de atencion ni el vocabulario.

Respecto al entrenamiento, no hay datos sobre el volumen de tokens, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion. La unica informacion tecnica relevante es la relativa al proceso de cuantizacion: la model card indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que los pesos se convirtieron desde el formato Hugging Face original y se cuantizaron con la version 2 del pipeline de llama.cpp. No se menciona ninguna innovacion arquitectonica adicional (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational", por lo que su uso previsto es el dialogo multi-turno.
- Generacion de texto general: al ser un modelo de 9 B, se espera capacidad de redaccion, resumen y respuesta a preguntas, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declaran idiomas en la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; no se documentan.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp u Ollama en una maquina personal para mantener conversaciones multi-turno sin depender de APIs externas, gracias a las cuantizaciones Q4_K_M e inferiores que reducen el requisito de memoria.
- Prototipado de chatbots: al estar disponible en GGUF, permite integrar un chatbot en aplicaciones de escritorio o web mediante bindings de llama.cpp, con un coste de infraestructura bajo.
- Generacion de texto en entornos sin conectividad: la version Q4_K_M o Q5_K_M puede ejecutarse en portatiles con GPU consumer, lo que habilita redaccion asistida en entornos aislados o con requisitos de privacidad.
- Experimentacion e investigacion: las multiples cuantizaciones (de Q2_K a f16) permiten estudiar el impacto de la cuantizacion en la calidad de las respuestas sobre un mismo modelo base.
- Educacion y demos: el tamano de 9 B y los distintos niveles de cuantizacion facilitan demostraciones en aulas o talleres con hardware modesto.
- Evaluacion comparativa de cuantizaciones: al incluir IQ4_XS, Q4_K_S y Q4_K_M, entre otras, sirve para analizar el equilibrio entre tamano y fidelidad en pipelines de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y pesos de 8,95 B):
  - f16: en torno a 18 GB de pesos, mas overhead; requiere GPU de 24 GB o superior.
  - Q8_0: en torno a 9,5 GB; cabe en GPU de 12-16 GB.
  - Q6_K: en torno a 7,3 GB; cabe en GPU de 8-10 GB.
  - Q5_K_M: en torno a 6,3 GB; cabe en GPU de 8 GB.
  - Q4_K_M: en torno a 5,4 GB; cabe en GPU de 6-8 GB.
  - Q3_K_M: en torno a 4,3 GB; cabe en GPU de 6 GB.
  - Q2_K: en torno a 3,2 GB; ejecutable en GPU de 4 GB o en CPU.
- GPU recomendadas: A100 o H100 para f16 y despliegues de alta concurrencia; RTX 4090 (24 GB) para f16 o Q8_0; RTX 3090/4080 (16-24 GB) para Q8_0; RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) para Q6_K y Q5_K_M.
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones a partir de Q4_K_M en GPU de 8 GB, y en Q2_K/Q3_K_M en GPU de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo OpenAI.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-GGUF | 8,95 B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Alternativas de ~8-9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada, por lo que no es posible establecer una comparativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: al no especificarse la licencia, no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo original microsoft/Sico-GUI-9B antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real; el rendimiento en castellano no esta garantizado.
- Contexto no documentado: se desconoce la ventana de contexto maxima, lo que impide planificar aplicaciones con documentos largos.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de 9 B, puede generar contenido factualmente incorrecto, especialmente en cuantizaciones agresivas (Q2_K, Q3_K_S).
- Perdida de calidad por cuantizacion: las variantes Q2_K y Q3_K_S degradan la fidelidad respecto a f16; para produccion se recomienda Q4_K_M o superior.
- Sesgos: no se documentan sesgos conocidos, pero al no haber informacion sobre el dataset de entrenamiento no se pueden evaluar.
- Modelo derivado: esta ficha describe una conversion de terceros (mradermacher); la responsabilidad sobre el comportamiento del modelo recae en el modelo original de Microsoft.
- Sin benchmarks: no hay evidencia publicada de rendimiento que respalde afirmaciones de calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sico-GUI-9B-GGUF
- Modelo original: https://huggingface.co/microsoft/Sico-GUI-9B
