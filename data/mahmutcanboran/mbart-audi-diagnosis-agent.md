# MahmutCanBoran/mbart-audi-diagnosis-agent

## Resumen

mbart-audi-diagnosis-agent es un modelo de generacion texto-a-texto obtenido mediante ajuste fino de facebook/mbart-large-50-many-to-many-mmt, publicado por el usuario MahmutCanBoran. Su proposito concreto es convertir descripciones en lenguaje natural de sintomas de vehiculos Audi en diagnosticos tecnicos probables, cubriendo tanto averias de motor de combustion como de vehiculos electricos. El modelo se distribuye como pesos safetensors con licencia MIT y esta pensado para integrarse en una aplicacion Streamlit de demostracion incluida en la model card.

El ajuste se realizo sobre aproximadamente 10.000 pares sinteticos de sintoma y explicacion generados a partir de patrones de reparacion del mundo real. Con 611 millones de parametros, hereda la arquitectura encoder-decoder de mBART-50 large y su tokenizador SentencePiece, lo que lo hace adecuado para despliegues en una unica GPU de gama media. Es relevante ahora porque ejemplifica el patron de especializacion vertical de modelos seq2seq multilingues para dominios tecnicos acotados, con un coste de inferencia bajo y un caso de uso muy definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50 large) |
| Parametros totales | 611.129.542 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (mBART-50 base admite hasta 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada) |
| Idiomas soportados | en (segun metadatos del Hub; el modelo base mBART-50 es multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | facebook/mbart-large-50-many-to-many-mmt |
| Tamano del repositorio | 17,1 GB |
| Tarea | Text2Text generation (sintoma a diagnostico) |

## Arquitectura y entrenamiento

El modelo parte de facebook/mbart-large-50-many-to-many-mmt, un transformer encoder-decoder de 611 millones de parametros con tokenizador SentencePiece y vocabulario multilingue. La model card indica que el ajuste fino se realizo sobre aproximadamente 10.000 pares sinteticos de sintoma y explicacion, generados a partir de patrones de reparacion reales y cubriendo averias de motores de combustion y de vehiculos electricos. No se documentan hiperparametros, numero de tokens de entrenamiento, regimen de precision ni si hubo etapas de RLHF o DPO.

La innovacion practica no reside en la arquitectura, sino en la especializacion del dominio: el modelo traduce frases coloquiales sobre ruidos, avisos del cuadro de instrumentos o comportamientos anomalos en explicaciones tecnicas concisas. La aplicacion de referencia usa AutoModelForSeq2SeqLM con generacion autoregresiva y max_new_tokens=96, lo que sugiere respuestas cortas y directas.

## Capacidades

- Generacion de texto texto-a-texto orientada a diagnosticos tecnicos de vehiculos Audi.
- Interpretacion de descripciones de sintomas en lenguaje natural (ruidos, vibraciones, avisos, perdidas de potencia).
- Cobertura de averias en motores de combustion y en vehiculos electricos, segun la model card.
- Respuestas en lenguaje tecnico natural, con longitud acotada por max_new_tokens.
- Soporte de inferencia en tiempo real con Hugging Face Transformers.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: los metadatos declaran solo en, aunque el modelo base mBART-50 es multilingue; no hay evidencia de rendimiento en otros idiomas.

## Casos de uso

- Asistente de diagnostico para talleres: el modelo recibe la descripcion del cliente y devuelve una hipotesis de averia que el mecanico usa como punto de partida, reduciendo el tiempo de triaje inicial.
- Aplicacion web de autodiagnostico para propietarios: integrado en un Streamlit como el de la model card, permite al usuario introducir un sintoma y obtener una orientacion antes de acudir al taller.
- Clasificacion previa de tickets de soporte: en un concesionario o flota, el modelo convierte el texto libre del cliente en una categoria de averia para enrutar el caso al equipo adecuado.
- Base para un chatbot de atencion al cliente automotriz: al ser seq2seq y generar respuestas concisas, puede encadenarse con un sistema de recuperacion documental para responder dudas frecuentes sobre sintomas.
- Generacion de fichas tecnicas resumidas: a partir de notas informales de reparacion, el modelo produce explicaciones estructuradas reutilizables en documentacion interna.
- Prototipado rapido de asistentes de dominio: sirve como plantilla para adaptar mBART-50 a otros dominios tecnicos (electrodomesticos, maquinaria industrial) con un conjunto sintetico similar.
- Investigacion sobre ajuste fino de seq2seq multilingues: el repositorio y la app asociada documentan un flujo completo de generacion de datos sinteticos, entrenamiento y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,5 GB solo para pesos, mas activaciones y cache; en la practica entre 4 y 6 GB.
- VRAM estimada en fp16/bf16: alrededor de 1,3 GB para pesos, con un total practico de 2 a 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en tarjetas consumer desde 4 GB de VRAM en fp16.
- Opciones de despliegue: Hugging Face Transformers con AutoModelForSeq2SeqLM (metodo documentado en la model card), accelerate con device_map="auto", y potencialmente ONNX Runtime o TGI; no se documenta soporte de llama.cpp ni Ollama al no ser un modelo GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 611 millones de parametros y respuestas de hasta 96 tokens, se espera inferencia interactiva en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbart-audi-diagnosis-agent | 611 M | no disponible (base: 1024) | Diagnostico automotriz texto-a-texto | MIT | Hugging Face Hub |
| facebook/mbart-large-50-many-to-many-mmt | 611 M | 1024 tokens | Traduccion multilingue | MIT | Hugging Face Hub |
| facebook/mbart-large-50 | 611 M | 1024 tokens | Traduccion multilingue | MIT | Hugging Face Hub |
| mT5-large | 1,2 B | 1024 tokens | Generacion texto-a-texto multilingue | Apache 2.0 | Hugging Face Hub |

La comparativa se limita a modelos de la misma familia o categoria seq2seq multilingue; no se dispone de datos de rendimiento especifico del modelo ajustado frente a estas alternativas.

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos: los diagnosticos pueden no reflejar la distribucion real de averias y contienen riesgo de alucinacion tecnica.
- No es un sistema de diagnostico certificado: no debe usarse como unica fuente para decisiones de reparacion o seguridad en vehiculos.
- Idiomas: los metadatos declaran solo ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Longitud de contexto: no documentada para el modelo ajustado; las respuestas estan limitadas por max_new_tokens en la aplicacion de referencia.
- Licencia MIT: permite uso comercial, pero el modelo base mBART-50 tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- Sesgos: al derivar de patrones de reparacion y datos sinteticos, puede sobrerrepresentar averias frecuentes en Audi y omitir casos atipicos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Repositorio de 17,1 GB: el peso del repo es desproporcionado respecto al modelo, probablemente por artefactos de entrenamiento; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MahmutCanBoran/mbart-audi-diagnosis-agent
- Aplicacion Streamlit: https://huggingface.co/spaces/MahmutCanBoran/audi-ai-diagnosis
- Modelo base: https://huggingface.co/facebook/mbart-large-50-many-to-many-mmt
- Paper mBART: https://arxiv.org/abs/2001.08210
- Streamlit: https://streamlit.io/
