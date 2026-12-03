# mradermacher/Qwen3-1.7B-Abliterated-Zero-i1-GGUF

## Resumen

Qwen3-1.7B-Abliterated-Zero-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen3-1.7B-Abliterated-Zero, publicado por el usuario mradermacher. Se trata de una variante del modelo base Qwen3 de 1.700 millones de parametros (1.720.574.976 exactamente segun los pesos en safetensors) a la que se le ha aplicado una tecnica de "abliteracion" u "obliteration" mediante herramientas de interpretabilidad mecanica y representacion, con el objetivo de eliminar o atenuar los comportamientos de rechazo aprendidos durante el alineamiento.

El modelo original Qwen3 esta desarrollado por el equipo Qwen de Alibaba, y esta variante concreta ha sido modificada por 0xkaiken antes de que mradermacher generara las cuantizaciones GGUF con imatrix. La relevancia de esta ficha reside en que combina un modelo pequeno y eficiente (1.7B) con cuantizaciones que van desde 0.6 GB hasta 1.5 GB, lo que permite ejecutarlo en hardware muy modesto, incluso en CPU, manteniendo la ventana de contexto y las capacidades del Qwen3 original.

La licencia es Apache 2.0, lo que facilita su uso comercial, y el modelo esta pensado para generacion de texto conversacional. No obstante, la informacion disponible sobre el proceso de abliteracion, los datos de entrenamiento y los resultados de benchmarks es muy limitada, por lo que muchas especificaciones tecnicas deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3, un transformer decoder-only con atencion por causalidad. El modelo original Qwen3-1.7B emplea tecnicas modernas de entrenamiento como preentrenamiento masivo multilingue seguido de ajuste fino supervisado y optimizacion por preferencias, aunque los detalles especificos de tokens de entrenamiento, composicion del dataset y uso de RLHF/DPO no estan disponibles en la informacion proporcionada.

La innovacion principal de esta variante es la "abliteracion" (obliteration), una tecnica de interpretabilidad mecanica y representacion que busca identificar y suprimir direcciones en el espacio de activaciones asociadas a comportamientos de rechazo, sin reentrenar el modelo completo. El resultado es un modelo que tiende a responder a peticiones que el modelo original rechazaria. Esta version concreta ha sido cuantizada por mradermacher usando imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precision, especialmente en los rangos IQ2 e IQ3.

## Capacidades

- Generacion de texto conversacional y continuacion de texto.
- Razonamiento basico y respuesta a preguntas de conocimiento general, heredado del Qwen3 original.
- Capacidades multilingues (el tag indica en y multilingual, aunque el grado de cobertura no esta detallado).
- Capacidad de seguir instrucciones conversacionales, con la salvedad de que el alineamiento de seguridad ha sido alterado.
- No hay evidencia en la informacion disponible de soporte explicito de tool calling, function calling, agentes, vision ni audio para esta variante cuantizada.
- No se documenta un modo "thinking" o razonamiento extendido especifico en la model card.

## Casos de uso

- Experimentacion en interpretabilidad y representacion: el modelo permite estudiar como la abliteracion afecta a las respuestas y a las activaciones internas, comparandolo con el Qwen3-1.7B original en tareas controladas.
- Despliegue en hardware de bajos recursos: con cuantizaciones de 0.6 a 1.5 GB, puede ejecutarse en portatiles, Raspberry Pi o entornos sin GPU dedicada mediante llama.cpp, para tareas de generacion de texto offline.
- Prototipado rapido de asistentes conversacionales: al ser un modelo pequeno y con licencia Apache 2.0, sirve para validar pipelines de chat antes de escalar a modelos mayores.
- Generacion de texto creativo sin filtros de rechazo: util en entornos de investigacion donde se necesita explorar respuestas a prompts que el modelo alineado rechazaria, siempre con supervision humana.
- Educacion y demostraciones de IA local: permite mostrar en talleres como funciona un modelo transformer cuantizado y que efecto tiene la modificacion de representaciones internas.
- Evaluacion comparativa de cuantizaciones: los multiples niveles i1 (IQ1 a Q6) permiten medir el impacto de la precision en la calidad de salida para un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB para i1-IQ1_S, 1.2 GB para i1-Q4_K_M y 1.5 GB para i1-Q6_K, mas el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) es suficiente para las cuantizaciones Q4 y Q5. Para Q6 se recomienda 4 GB o mas.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas, e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI a traves de runtimes GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Abliterated-Zero-i1-GGUF (este) | 1.72B | no disponible | Apache 2.0 | GGUF i1 | Variante abliterada, cuantizada con imatrix |
| Qwen3-1.7B (original) | 1.72B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base alineado, sin abliteracion |
| Qwen3-1.7B-Abliterated-Zero (base de este) | 1.72B | no disponible | Apache 2.0 | safetensors | Version abliterada sin cuantizar |
| mradermacher/Qwen3-1.7B-Abliterated-Zero-GGUF | 1.72B | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones estaticas del mismo modelo base |

## Limitaciones y advertencias

- La abliteracion elimina o reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no debe desplegarse en produccion sin filtros externos.
- Riesgo de alucinacion inherente a un modelo de 1.7B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del Qwen3 original sin verificacion.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterada puede conllevar riesgos reputacionales y de cumplimiento normativo; se recomienda revision legal.
- La cobertura multilingue real no esta detallada; el tag indica en y multilingual, pero el rendimiento en castellano no esta verificado.
- Las cuantizaciones IQ1 e IQ2 tienen calidad muy baja segun la propia model card ("for the desperate", "very low quality"); para uso practico se recomienda i1-Q4_K_M o superior.
- No hay informacion sobre sesgos especificos introducidos por la abliteracion ni sobre evaluaciones de seguridad de esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen3-1.7B-Abliterated-Zero-i1-GGUF
- Modelo base (safetensors): https://huggingface.co/0xkaiken/Qwen3-1.7B-Abliterated-Zero
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Qwen3-1.7B-Abliterated-Zero-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3-1.7B-Abliterated-Zero-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
